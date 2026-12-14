"""Audit-Worker: holt bestätigte Anfragen aus der Warteschlange, erstellt das Audit
und schickt den HTML-Bericht per E-Mail. Läuft alle 6 Stunden als Claude Scheduled Task, max. MAX_JOBS pro Lauf.

Umgebungsvariablen: OPENAI_API_KEY, PERPLEXITY_API_KEY, GEO_ANTHROPIC_API_KEY,
UPSTASH_REDIS_REST_URL, UPSTASH_REDIS_REST_TOKEN, RESEND_API_KEY, optional MAIL_FROM, MAX_JOBS.
"""
import base64, html, json, os, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit  # noqa: E402


def _env(*names):
    for n in names:
        if os.environ.get(n):
            return os.environ[n]
    for k, v in os.environ.items():
        if v and "READ_ONLY" not in k and any(k.endswith("_" + n) for n in names):
            return v
    raise KeyError(names[0])


UA = "nennquote-audit-worker/1.0"


def redis(*cmd):
    url = _env("UPSTASH_REDIS_REST_URL", "KV_REST_API_URL")
    tok = _env("UPSTASH_REDIS_REST_TOKEN", "KV_REST_API_TOKEN")
    req = urllib.request.Request(url, data=json.dumps(cmd).encode(),
                                 headers={"Authorization": "Bearer " + tok,
                                          "Content-Type": "application/json", "User-Agent": UA})
    return json.load(urllib.request.urlopen(req, timeout=30))["result"]


def send(to, subject, body_html, filename, attachment_html):
    payload = {"from": os.environ.get("MAIL_FROM", "Nennquote <audit@nennquote.com>"), "to": [to],
               "subject": subject, "html": body_html,
               "attachments": [{"filename": filename,
                                "content": base64.b64encode(attachment_html.encode()).decode()}]}
    req = urllib.request.Request("https://api.resend.com/emails", data=json.dumps(payload).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["RESEND_API_KEY"],
                                          "Content-Type": "application/json", "User-Agent": UA})
    urllib.request.urlopen(req, timeout=60).read()


def main():
    done = 0
    for _ in range(int(os.environ.get("MAX_JOBS", "5"))):
        raw = redis("LPOP", "queue:audit")
        if not raw:
            break
        d = json.loads(raw)
        try:
            key = "report:" + d["email"] + "|" + d["brand"] + "|" + d["confirmed_at"]
            rep = redis("GET", key)  # bei Wiederholung nur Versand erneut, kein neues Audit
            if not rep:
                qs, res = audit.run(d["brand"], d["url"], d["category"], d["lang"])
                ok = sum("error" not in r for r in res)
                if ok < len(res) * 0.7:
                    raise RuntimeError(f"zu viele Fehler: {ok}/{len(res)}")
                rep = audit.report(d["brand"], d["url"], d["category"], d["lang"], qs, res)
                redis("SET", key, rep, "EX", 7 * 86400)
                print("ok", ok, "von", len(res))
            b = html.escape(d["brand"])
            send(d["email"], f"Ihr Nennquote-Audit: {d['brand']}",
                 f"<p>Guten Tag,</p><p>anbei Ihr kostenloses Audit für <b>{b}</b>. Öffnen Sie die Datei im Browser.</p>"
                 "<p>Fragen oder Anmerkungen? Antworten Sie einfach auf diese E-Mail.</p><p>Nennquote</p>",
                 "nennquote-audit.html", rep)
            redis("HSET", "audits_done", d["email"] + "|" + d["brand"], d["confirmed_at"])
            redis("DEL", key)
            done += 1
        except Exception as ex:
            d["attempts"] = d.get("attempts", 0) + 1
            redis("RPUSH", "queue:audit" if d["attempts"] < 3 else "queue:failed", json.dumps(d))
            print("fehler:", type(ex).__name__, str(ex)[:200])
    print("fertig, Audits:", done)


if __name__ == "__main__":
    main()
