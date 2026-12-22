"""Audit-Worker: holt bestätigte Anfragen aus der Warteschlange, erstellt das Audit
legt den HTML-Bericht 30 Tage unter einem Zufallslink ab und schickt den Link per E-Mail
(kein HTML-Anhang: Anhänge und nackte HTML-Mails landen bei neuen Domains oft im Spam). Läuft alle 6 Stunden als Claude Scheduled Task, max. MAX_JOBS pro Lauf.

Umgebungsvariablen: OPENAI_API_KEY, PERPLEXITY_API_KEY, GEO_ANTHROPIC_API_KEY,
UPSTASH_REDIS_REST_URL, UPSTASH_REDIS_REST_TOKEN, RESEND_API_KEY, optional MAIL_FROM, MAIL_REPLY_TO, SITE_URL, MAX_JOBS.
"""
import html, json, os, secrets, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit  # noqa: E402
import report  # noqa: E402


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
    # Bewusst schlicht (Zustellbarkeit): ein Dokument, Inline-Styles, keine Bilder, keine Tracking-Pixel.
    return ('<!doctype html><html lang="de"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Nennquote</title></head>'
            '<body style="margin:0;padding:0;background:#f6f4ef">'
            '<div style="max-width:560px;margin:0 auto;padding:28px 20px;font:16px/1.6 Arial,Helvetica,sans-serif;color:#14202b">'
            '<p style="margin:0 0 18px;font-size:19px;font-weight:bold;letter-spacing:-.3px">Nenn<span style="color:#1f6f5c">quote</span></p>'
            '<div style="background:#ffffff;border:1px solid #e4e1da;border-radius:12px;padding:26px 24px">' + inner + '</div>'
            '<p style="margin:18px 0 0;font-size:12px;color:#5b6875">Nennquote · KI-Sichtbarkeit für Agenturen · '
            '<a href="https://www.nennquote.com" style="color:#5b6875">nennquote.com</a> · kontakt@nennquote.com</p>'
            '</div></body></html>')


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


def _headline(brand, sm):
    """Ein Satz mit dem Kernergebnis, damit die Mail selbst schon Neugier weckt."""
    if not sm:
        return ""
    p = f"{sm['total'] * 100:.0f} %"
    if sm["own_hits"] == 0:
        s = f"In keiner von {sm['n']} KI-Antworten wird {brand} genannt."
    else:
        s = f"{brand} wird in {sm['own_hits']} von {sm['n']} KI-Antworten genannt (Nennquote {p}, Platz {sm['rank']} von {sm['brands_total']} Anbietern)."
    if sm.get("top_comp") and sm["top_comp"][1] > sm["total"]:
        s += f" Am häufigsten empfohlen wird {sm['top_comp'][0]} ({sm['top_comp'][1] * 100:.0f} %)."
    if sm.get("gaps"):
        s += f" Bei {sm['gaps']} von {sm.get('questions', 10)} Kundenfragen fehlt {brand} komplett."
    return s


def audit_mail(brand, link, sm=None):
    b = html.escape(brand)
    l = html.escape(link)
    head = _headline(brand, sm)
    box = ""
    if sm:
        box = ('<table role="presentation" cellpadding="0" cellspacing="0" style="width:100%;margin:6px 0 18px;background:#e9f3ef;border-radius:10px">'
               f'<tr><td style="padding:16px 18px;width:96px;font-size:34px;font-weight:bold;color:#1f6f5c;white-space:nowrap">{sm["total"] * 100:.0f} %</td>'
               f'<td style="padding:16px 18px 16px 0;font-size:14.5px;line-height:1.5;color:#14202b"><b>{html.escape(sm["verdict"])}</b><br>{html.escape(head)}</td></tr></table>')
    btn = (f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin:4px 0 18px"><tr><td style="background:#1f6f5c;border-radius:8px">'
           f'<a href="{l}" style="display:inline-block;padding:13px 22px;color:#ffffff;text-decoration:none;font-weight:bold">Audit ansehen</a></td></tr></table>')
    body_html = (f'<p style="margin:0 0 14px">Guten Tag,</p><p style="margin:0 0 14px">Ihr KI-Sichtbarkeits-Audit für <b>{b}</b> ist fertig. '
                 "Wir haben führenden KI-Assistenten 10 typische Kundenfragen mehrfach gestellt und ausgewertet, wer empfohlen wird.</p>"
                 f"{box}{btn}"
                 "<p style=\"margin:0 0 14px;font-size:14.5px;color:#36424e\">Im Bericht: Nennquote je Assistent, die Wettbewerber, die stattdessen genannt werden, "
                 "das Ergebnis je Frage, die meistzitierten Quellen und konkrete nächste Schritte.</p>"
                 f'<p style="margin:0 0 14px;font-size:13px;color:#5b6875">Der Link ist 30 Tage gültig: <a href="{l}" style="color:#5b6875">{l}</a></p>'
                 f'<p style="margin:18px 0 14px;padding:14px 16px;border-left:3px solid #1f6f5c;background:#f6f4ef;font-size:14.5px"><b>Für Agenturen:</b> {PILOT}</p>'
                 '<p style="margin:0">Fragen? Antworten Sie einfach auf diese E-Mail.</p><p style="margin:14px 0 0">Viele Grüße<br>Nennquote</p>')
    body_text = (f"Guten Tag,\n\nIhr KI-Sichtbarkeits-Audit für {brand} ist fertig.\n\n" + (head + "\n\n" if head else "") +
                 f"Audit ansehen (30 Tage gültig):\n{link}\n\n"
                 "Im Bericht: Nennquote je Assistent, Wettbewerber, Ergebnis je Frage, meistzitierte Quellen und konkrete nächste Schritte.\n\n"
                 f"Für Agenturen: {PILOT}\n\nFragen? Antworten Sie einfach auf diese E-Mail.\n\nViele Grüße\nNennquote\n")
    return body_html, body_text


def subject(brand, sm):
    if sm:
        return f"Ihr KI-Audit für {brand}: Nennquote {sm['total'] * 100:.0f} %"
    return f"Ihr Nennquote-Audit für {brand}"


def main():
    done = 0
    for _ in range(int(os.environ.get("MAX_JOBS", "5"))):
        raw = redis("LPOP", "queue:audit")
        if not raw:
            break
        d = json.loads(raw)
        try:
            key = "report:" + d["email"] + "|" + d["brand"] + "|" + d["confirmed_at"]
            cached = redis("GET", key)  # bei Wiederholung nur Versand erneut, kein neues Audit
            if cached and cached.lstrip().startswith("{"):
                c = json.loads(cached); rep, sm = c["html"], c.get("summary")
            elif cached:
                rep, sm = cached, None  # älteres Cache-Format (nur HTML)
            else:
                qs, res = audit.run(d["brand"], d["url"], d["category"], d["lang"])
                ok = sum("error" not in r for r in res)
                if ok < len(res) * 0.7:
                    raise RuntimeError(f"zu viele Fehler: {ok}/{len(res)}")
                rep = audit.report(d["brand"], d["url"], d["category"], d["lang"], qs, res)
                sm = report.summary(report.analyze(d["brand"], d["url"], qs, res))
                redis("SET", key, json.dumps({"html": rep, "summary": sm}), "EX", 7 * 86400)
                print("ok", ok, "von", len(res))
            # Token bleibt bei Wiederholungen gleich (wird mit d zurück in die Queue gelegt).
            d.setdefault("view_token", secrets.token_urlsafe(24))
            redis("SET", "report_view:" + d["view_token"], rep, "EX", 30 * 86400)
            link = os.environ.get("SITE_URL", "https://nennquote.com") + "/api/report?t=" + d["view_token"]
            send(d["email"], subject(d["brand"], sm), *audit_mail(d["brand"], link, sm))
            redis("HSET", "audits_done", d["email"] + "|" + d["brand"], d["confirmed_at"])
            redis("DEL", key)
            done += 1
        except Exception as ex:
            d["attempts"] = d.get("attempts", 0) + 1
            redis("RPUSH", "queue:audit" if d["attempts"] < 3 else "queue:failed", json.dumps(d))
            if d["attempts"] >= 3:  # nicht still versanden lassen: Hinweis an kontakt@
                try:
                    send(os.environ.get("ALERT_TO", "kontakt@nennquote.com"), f"Audit fehlgeschlagen: {d['brand']}",
                         f"<p>Audit für {html.escape(d['brand'])} ist nach 3 Versuchen fehlgeschlagen und liegt in queue:failed.</p><p>Fehler: {html.escape(str(ex)[:300])}</p>",
                         f"Audit für {d['brand']} nach 3 Versuchen fehlgeschlagen (queue:failed). Fehler: {str(ex)[:300]}")
                except Exception as ex2:
                    print("Hinweis-Mail fehlgeschlagen:", str(ex2)[:120])
            print("fehler:", type(ex).__name__, str(ex)[:200])
    print("fertig, Audits:", done)


if __name__ == "__main__":
    main()
