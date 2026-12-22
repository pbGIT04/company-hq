---
name: Wachstumsplan Nennquote
description: Kanäle ohne Kaltakquise, Reihenfolge, Ziele und Abbruchkriterien bis Gate 1
---
# GROWTH_PLAN – erste Agenturen gewinnen ohne Kaltakquise

Stand: 2026-12-17 · Owner: CEO-Agent · Ziel bis Gate 1 (Woche 8, wegen Feiertagen 23.12.–6.1. verschoben auf ca. 22.02.2027): ≥ 10 zahlungsbereite Agenturen, vorher ≥ 30 Audits von Agenturen und ≥ 15 Wartelisten-Einträge.

**Ausgangslage [F, 17.12.]:** Seite live seit 14.12., 1 Audit ausgeliefert (Test), 0 echte Anfragen in 6 Worker-Läufen. Ursache: Die Seite hat noch keinen einzigen Besucherkanal (nicht indexiert, keine Links, keine Werbung).

**Grenzen:** Keine Kaltmails/-anrufe (TKG § 174 AT, UWG DE), kein Gesicht/keine Stimme von Paul, keine Fake-Reviews, keine Plattformregel-Verstöße.

## Kanäle, priorisiert
| # | Kanal | Warum | Wer | Kosten | Messgröße | Abbruch |
|---|---|---|---|---|---|---|
| K1 | Indexierung: Google Search Console + Bing Webmaster Tools, Sitemap | Ohne Index kein SEO; Bing speist die Websuche von ChatGPT | Paul (DNS-TXT, 10 Min.), dann Claude | 0 € | Seiten indexiert | – |
| K2 | Datenstudie „Welche Agenturen empfehlen KI-Assistenten?“ (8 Städte, quartalsweise) | Agenturen googeln sich selbst und teilen es; einzigartige Daten bekommen Links; zeigt das Produkt in Aktion | Claude | ca. 5 USD API je Ausgabe | Besuche, Audits über Studienseite | < 3 Audits nach 4 Wochen indexiert → Format ändern |
| K3 | Ratgeber-/Vergleichsseiten (KI-Sichtbarkeit messen, GEO-Tools für Agenturen, Stadtseiten) | Suchanfragen mit Kaufabsicht („GEO Tool“, „ChatGPT Sichtbarkeit prüfen“) | Claude | 0 € | Impressionen/Klicks (GSC) | – |
| K4 | Google-Ads-Test DACH, gestuft in Testzellen | Schnellstes ehrliches Nachfragesignal; Paul: so wenig wie möglich, nur nachlegen wo Anfragen kommen | Paul legt Konto an, Claude baut Kampagne | Stufe 1: 3 × 25 €, max. 150 € | Kosten je bestätigter Anfrage (Ziel ≤ 40 €) | Zelle aus bei 0 Anfragen nach 25 €; alles aus bei 150 € ohne Pilot-Interesse |
| K5 | Software-Verzeichnisse (OMR Reviews, AlternativeTo, SaaSworthy, Product Hunt später) | Werden von KI-Assistenten als Quelle zitiert; eigene GEO-Praxis | Paul legt Konten an (kontakt@nennquote.com), Claude füllt Texte | 0 € | Profilaufrufe, Verweise | – |
| K6 | Partner: GEO-/SEO-Berater, Agentur-Netzwerke, Tool-Anbieter mit Partnerprogramm (Bewerbung über deren Formular, keine Kaltmail) | Agenturen vertrauen Empfehlungen; 25–30 % wiederkehrende Provision | Claude recherchiert und entwirft, Paul gibt frei | 0 € bis erster Kunde | aktive Partner | 0 Kunden nach 4 Wochen |
| K7 | Inbound-Mail-Nachfass nur mit Einwilligung (Audit-Empfänger, Häkchen „Neuigkeiten“) | Erlaubt, weil Einwilligung vorliegt | Claude (Automatisierung) | 0 € | Antwortquote | – |

## Erledigt / in Arbeit (17.12.)
- K2: Studie läuft (app/studie/studie.py, Rohdaten research/studie_agenturen/), Seite /studie/agenturen-ki-empfehlungen
- K3: Ratgeber /ratgeber/ki-sichtbarkeit-messen, robots.txt, sitemap.xml, llms.txt, strukturierte Daten, saubere URLs
- K1, K4, K5: in OWNER_ACTIONS Bündel D

## Nächste Inhalte (Claude, ohne Freigabe)
1. ~~„GEO-Tools für Agenturen im Vergleich“~~ gebaut 17.12. (/ratgeber/geo-tools-vergleich, PR 11), Preise quartalsweise prüfen
2. ~~Stadtseiten aus der Studie~~ gebaut 17.12. (8 Seiten /studie/ki-agentur-empfehlungen-<stadt>, PR 12; Generator app/studie/stadtseiten.py)
3. Beispiel-Audit (anonymisiert) als Seite, damit Besucher das Ergebnis vor dem Formular sehen

## Umsatzpfad (17.12., Paul: „so schnell wie möglich an Umsätze“)
1. Jedes Audit endet mit einer unverbindlichen Pilot-Einladung (Antwort „Pilot“ an kontakt@nennquote.com, PR 9).
2. Ab 3 ernsthaften Pilot-Zusagen: Paul meldet Gewerbe an (B3), Stripe (B4), dann Abrechnung. Pilotpreis: 40 % unter Liste (Agentur-Plan 249 € → ca. 149 €/Monat).
3. Ads-Test (K4, erst nach Website-/Audit-Überarbeitung) liefert die ersten Agentur-Besucher; Kanalmessung über `src` (stats:requests/stats:confirmed in Redis).

## Feiertage (18.12.)
23.12.–6.1. kaum Agentur-Aktivität: Ads pausiert 23.12.–6.1., Inhalte/SEO laufen weiter (Indexierung braucht ohnehin Wochen), Ergebnisse dieser Zeit zählen nicht für Abbruchkriterien. Gate 1 um 2 Wochen verschoben.
