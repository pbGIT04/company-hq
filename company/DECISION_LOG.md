# DECISION_LOG

Format: ID · Datum · Entscheidung · Begründung · Alternativen · Stufe · reversibel? · Entschieden von

| ID | Datum | Entscheidung | Begründung | Alternativen | Stufe | Reversibel | Von |
|---|---|---|---|---|---|---|---|
| D-001 | 2026-12-14 | Claude-Projekt bleibt Unternehmenszentrale; `company/` im Projektordner ist die einzige Wahrheit | Einziges Werkzeug mit Koordinator, parallelen Threads, gemeinsamem Speicher und Connectors | Notion, Google Drive als Zentrale | 0 | ja | CTO |
| D-002 | 2026-12-14 | Code in privatem GitHub-Repo, gebaut mit Claude-Code-Cloud-Threads | Versionierung, CI, Wiederherstellung, GitHub-Trigger | Code nur im Projektordner | 0 | ja | CTO |
| D-003 | 2026-12-14 | Dauerbetrieb = Produkt auf eigenem Hosting + Claude Code Scheduled Tasks; keine Agent Teams im Kernbetrieb | Agent Teams experimentell & nur interaktiv; Scheduled Tasks laufen ohne offenen Chat | Eigener 24/7-Agentenserver mit Agent SDK (später, falls nötig) | 0 | ja | CTO |
| D-004 | 2026-12-14 | Kundenseitige KI über Claude API mit eigenem Key & Ausgabenlimit, nicht über das Abo | Abo ist für persönliche Nutzung; Kosten müssen pro Kunde messbar sein | – | 0 | ja | CTO |
| D-005 | 2026-12-14 | Zahlungsabwicklung: Merchant of Record (z. B. Paddle) bevorzugt, finale Wahl nach Modellentscheidung | Übernimmt weltweite USt.-Abwicklung → minimiert Paul-Aufwand; Mehrkosten vs. Stripe (~3,5 %-Punkte) werden bei Launch gegen Steuerberaterkosten abgewogen | Stripe + Stripe Tax + OSS | 0 (Vorentscheidung) | ja | CTO |
| D-006 | 2026-12-14 | Keine Werkzeuge vorab buchen (kein n8n, keine Zusatz-MCPs) | Erst Nutzen nachweisen | – | 0 | ja | CTO |
| D-007 | 2026-12-14 | Betrieb auf Claude Pro auslegen: sparsame Sub-Agents, nur Wochenreport als Scheduled Task, Upgrade auf Max 5x nur bei nachgewiesenem Engpass | Paul hat Pro; Kosten minimieren | sofort Max 5x | 0 | ja | CTO |

## 2026-12-14 – Gate 0 bestanden, Name Nennquote, Tranche bis 2.000 €
- Gate 0 bestanden (knapp): 58 bis 65 % der ChatGPT-App-Nennungen auch in API-Läufen (Schwelle 50 %). Auflagen: ≥8 Läufe, Häufigkeiten statt Rangliste, Preis 49 €/Projekt. Details: research/gate0/GATE0_BERICHT.md
- Paul hat Tranche bis 2.000 € schrittweise freigegeben (Entscheidungskarte 17:28).
- Name: Nennquote (nennquote.com frei laut RDAP). Begründung: product/BRAND.md
- Shopify-Nebenprojekt verworfen (gesättigt): research/gate0/NEBENPROJEKT_SHOPIFY_PRUEFUNG.md

## 2026-12-17 – Mail-Zustellbarkeit (Spam)
- DNS geprüft [F, dns.google 17.12.]: SPF send.nennquote.com (amazonses), DKIM resend._domainkey, DMARC über IONOS-CNAME (p=none), MX IONOS. Keine DNS-Änderung nötig.
- Code (PR 4): Textversion, Reply-To kontakt@nennquote.com, Bestätigungslink als sichtbare URL, Audit als Link /api/report?t=… (30 Tage) statt HTML-Anhang.
- Rest ist Domain-Reputation (neue Domain), bessert sich mit Zeit und „Kein Spam“-Markierungen.

## 2026-12-17 – Wachstum ohne Kaltakquise (CEO)
- Befund [F]: 0 echte Audit-Anfragen seit Livegang 14.12. (Worker-Log). Ursache: kein Besucherkanal.
- Entscheidung (Stufe 0/1): Content- und Datenkanal zuerst. Ratgeber „KI-Sichtbarkeit messen“, Studie „Welche Agenturen empfehlen KI-Assistenten?“ (8 Städte AT/DE/CH, 384 Abfragen, ca. 5 USD API, Stufe 1 aus Tranche 2), robots/sitemap/llms.txt/strukturierte Daten. Plan: GROWTH_PLAN.md.
- Begründung Studie: Agenturen suchen nach sich selbst und teilen Ergebnisse; einzigartige Daten verdienen Links; die Studie demonstriert das Produkt. Keine Qualitätsbewertung von Agenturen, nur Nennhäufigkeit mit Methodik.
- An Paul (Bündel D): Search Console/Bing, Google-Ads-Test max. 300 € vorziehen, Verzeichniskonten.

## 2026-12-17 – Budget & Umsatzpfad
- Paul: „Was du für wichtig hältst aus den 2.000 €, machen wir.“ CEO-Empfehlung: nur Google-Ads-Test max. 300 € jetzt; Anwalt erst bei Verkauf. AlternativeTo Priority Review 25 USD (Paul, 17.12.).
- API-Guthaben +40 USD (Paul, 17.12.).
- Pilot-Einladung in jeder Audit-Mail; Gewerbe ab 3 ernsthaften Pilot-Zusagen (Vorschlag, Pauls Regel war 5–10).

## 2026-12-22 – Täglicher Arbeitstermin (AU-007)
- Mo–Fr 08:07 Wien, ein umsatznaher Schritt je Lauf. Paul hat einen täglichen Termin freigestellt (22.12.), CEO hat sich dafür entschieden. Ergänzt D-007 (bisher möglichst wenige Scheduled Tasks); Läufe bleiben sparsam, ohne Sub-Agents.

## 2026-12-22 – Zweite Einnahmequelle: KI-Branchenreports
- Entscheidung (Stufe 0): Branchenreports aus den eigenen KI-Messungen, erster Test HR-Software. Verworfen: Apify-Marktplatz, E-Rechnungs-Konverter, E-Books. Begründung, Abbruchkriterium und Quellen: product/branchenreport/ENTSCHEIDUNG.md.
- Preis 290 € netto und unverbindliche Vormerkung per E-Mail: Paul hat am 23.12. zugestimmt, live seit 23.12.
