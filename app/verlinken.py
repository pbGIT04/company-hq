#!/usr/bin/env python3
"""Setzt auf allen Inhaltsseiten den Block „Weiterlesen“ (interne Links) vor den Footer.

Nach jedem Neubau einer Seite (app/studie, app/verzeichnis, app/branchen) erneut ausführen; mehrfaches Ausführen ist unschädlich.
Neue Inhaltsseite: in SEITEN eintragen, dann verlinken alle anderen Seiten automatisch darauf.
"""
import pathlib
import re

WEB = pathlib.Path(__file__).parent / "web"
START, ENDE = "<!-- weiterlesen -->", "<!-- /weiterlesen -->"
SEITEN = [
    ("/ratgeber/geo-tools-vergleich", "GEO-Tools für Agenturen im Vergleich", "Preise und Leistungen von Peec AI, Otterly, Profound und weiteren"),
    ("/ratgeber/in-chatgpt-gefunden-werden", "In ChatGPT gefunden werden", "7 Hebel aus den Quellen, die KI-Assistenten zitieren"),
    ("/ratgeber/ki-sichtbarkeit-messen", "KI-Sichtbarkeit messen", "Leitfaden für Agenturen mit Daten aus 480 Testabfragen"),
    ("/studie/agenturen-ki-empfehlungen", "Welche Agenturen empfehlen KI-Assistenten?", "Studie mit 8 Städten in Österreich, Deutschland und der Schweiz"),
    ("/studie/ki-empfehlungen-hr-software", "Welche HR-Software empfiehlt ChatGPT?", "Studie mit 192 Abfragen an ChatGPT und Perplexity"),
    ("/geo-agenturen", "GEO-Agenturen im DACH-Raum", "Verzeichnis mit kostenlosem Eintrag"),
    ("/beispiel-audit", "Beispiel-Report", "So sieht ein fertiges KI-Sichtbarkeits-Audit aus"),
]


def block(eigene):
    punkte = "\n".join(f'<li><a href="{u}">{t}</a><span>{b}</span></li>' for u, t, b in SEITEN if u != eigene)
    return f'{START}\n<nav class="w more" aria-label="Weiterlesen"><h2>Weiterlesen</h2><ul>\n{punkte}\n</ul></nav>\n{ENDE}\n'


def main():
    dateien = sorted([*WEB.glob("ratgeber/*.html"), *WEB.glob("studie/*.html"), WEB / "geo-agenturen.html"])
    for f in dateien:
        alt = f.read_text(encoding="utf-8")
        s = re.sub(re.escape(START) + r".*?" + re.escape(ENDE) + r"\n", "", alt, flags=re.S)
        if s.count("<footer>") != 1:
            raise SystemExit(f"{f}: genau ein <footer> erwartet")
        s = s.replace("<footer>", block("/" + f.relative_to(WEB).with_suffix("").as_posix()) + "<footer>")
        if s != alt:
            f.write_text(s, encoding="utf-8")
            print("aktualisiert:", f.relative_to(WEB))


if __name__ == "__main__":
    main()
