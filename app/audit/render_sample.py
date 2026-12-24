"""Erzeugt den öffentlichen Beispiel-Report app/web/beispiel-audit.html aus echten Messdaten.
Grundlage: Audit "Buchhaltungssoftware für Selbständige" vom 14.12.2026 (90 Antworten). Ausgewertet wird
eine mittelgroße Marke aus diesen Daten; ihr Name wird durch "Beispielmarke" ersetzt (alle anderen Namen bleiben).
Nutzung: python3 render_sample.py <rohdaten.json> <ausgabe.html>"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report  # noqa: E402

REAL, ALIAS, DOMAIN = "Papierkram", "Beispielmarke", "beispielmarke.de"


def anon(d):
    pat = re.compile(re.escape(REAL), re.I)
    for r in d["results"]:
        if "error" in r:
            continue
        r["text"] = pat.sub(ALIAS, r["text"])
        r["brands"] = [pat.sub(ALIAS, b) for b in r["brands"]]
        r["urls"] = [re.sub(r"papierkram\.de", DOMAIN, u, flags=re.I) for u in r["urls"]]
    return d


if __name__ == "__main__":
    src, out = sys.argv[1:3]
    d = anon(json.load(open(src)))
    page = report.render(ALIAS, "https://" + DOMAIN, "Buchhaltungssoftware für Selbständige, Deutschland", "Deutsch",
                         d["questions"], d["results"], date="14.12.2026")
    page = page.replace('<div class="wrap">', '<div class="wrap"><div style="background:#fff4d6;color:#5c4400;border-radius:12px;padding:12px 16px;margin:0 0 16px;font-size:14.5px"><b>Beispiel-Report</b> aus echten Messdaten (14.12.2026). Der Name der ausgewerteten Marke wurde durch „Beispielmarke“ ersetzt. Dieses Beispiel enthält zusätzlich Claude, aktuelle Gratis-Audits messen ChatGPT und Perplexity. <a href="/#audit" style="color:#5c4400">Eigenes Gratis-Audit anfordern</a></div>', 1)
    page = page.replace('<meta name="robots" content="noindex">', '<link rel="canonical" href="https://www.nennquote.com/beispiel-audit">')
    open(out, "w").write(page)
    print("ok", out)
