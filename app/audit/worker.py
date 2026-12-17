"""Audit-Worker: holt bestätigte Anfragen aus der Warteschlange, erstellt das Audit
legt den HTML-Bericht 30 Tage unter einem Zufallslink ab und schickt den Link per E-Mail
(kein HTML-Anhang: Anhänge und nackte HTML-Mails landen bei neuen Domains oft im Spam). Läuft alle 6 Stunden als Claude Scheduled Task, max. MAX_JOBS pro Lauf.

Umgebungsvariablen: OPENAI_API_KEY, PERPLEXITY_API_KEY, GEO_ANTHROPIC_API_KEY,
UPSTASH_REDIS_REST_URL, UPSTASH_REDIS_REST_TOKEN, RESEND_API_KEY, optional MAIL_FROM, MAIL_REPLY_TO, SITE_URL, MAX_JOBS.
"""
import html, json, os, secrets, sys, urllib.request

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


def wrap_html(inner):
    return ('<!doctype html><html lang="de"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Nennquote</title></head>'
            '<body style="margin:0;padding:24px;font:16px/1.6 Arial,Helvetica,sans-serif;color:#1a1d24;background:#ffffff">'
            '<div style="max-width:560px">' + inner + '</div></body></html>')


def send(to, subject, body_html, body_text):
    payload = {"from": os.environ.get("MAIL_FROM", "Nennquote <audit@nennquote.com>"), "to": [to],
               "reply_to": os.environ.get("MAIL_REPLY_TO", "kontakt@nennquote.com"),
               "subject": subject, "html": wrap_html(body_html), "text": body_text}
    req = urllib.request.Request("https://api.resend.com/emails", data=json.dumps(payload).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["RESEND_API_KEY"],
                                          "Content-Type": "application/json", "User-Agent": UA})
    urllib.request.urlopen(req, timeout=60).read()


PILOT = ("Wir suchen 10 Gründungsagenturen für einen Pilot: wöchentliche Messung für Ihre Kundenmarken, "
         "Reports unter Ihrem Logo, Einrichtung durch uns, dauerhaft 40 % unter Listenpreis. "
         "Interesse? Antworten Sie einfach mit „Pilot“, dann schicken wir Ihnen die Konditionen. Unverbindlich.")


def audit_mail(brand, link):
    b = html.escape(brand)
    l = html.escape(link)
    body_html = (f"<p>Guten Tag,</p><p>Ihr kostenloses Audit für <b>{b}</b> ist fertig. Sie können es hier ansehen:</p>"
                 f'<p><a href="{l}">{l}</a></p>'
                 "<p>Der Link ist 30 Tage gültig.</p>"
                 "<p>Fragen oder Anmerkungen? Antworten Sie einfach auf diese E-Mail.</p>"
                 f"<p><b>Für Agenturen:</b> {PILOT}</p><p>Viele Grüße<br>Nennquote</p>")
    body_text = (f"Guten Tag,\n\nIhr kostenloses Audit für {brand} ist fertig. Sie können es hier ansehen:\n\n{link}\n\n"
                 "Der Link ist 30 Tage gültig.\n\nFragen oder Anmerkungen? Antworten Sie einfach auf diese E-Mail.\n\n"
                 f"Für Agenturen: {PILOT}\n\nViele Grüße\nNennquote\n")
    return body_html, body_text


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
            # Token bleibt bei Wiederholungen gleich (wird mit d zurück in die Queue gelegt).
            d.setdefault("view_token", secrets.token_urlsafe(24))
            redis("SET", "report_view:" + d["view_token"], rep, "EX", 30 * 86400)
            link = os.environ.get("SITE_URL", "https://nennquote.com") + "/api/report?t=" + d["view_token"]
            send(d["email"], f"Ihr Nennquote-Audit für {d['brand']}", *audit_mail(d["brand"], link))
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
