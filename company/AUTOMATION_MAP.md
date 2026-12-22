# AUTOMATION_MAP

Nur eingetragene Automatisierungen existieren. Status „aktiv“ erst nach erfolgreichem Testlauf.

| ID | Name | Typ | Auslöser | Tut | Owner | Erfolgsmetrik | Kosten | Abschalten | Status |
|---|---|---|---|---|---|---|---|---|---|
| AU-001 | Wochenreport | Claude Code Scheduled Task | Mo 07:07 Europe/Vienna | Liest company/ + KPI, schreibt WEEKLY_REPORT, erstellt Mail-Entwurf an Paul | Ops | pünktlich, korrekt | Abo-Kontingent | claude.ai/code/routines → Task deaktivieren | eingerichtet 2026-12-14 (ID trig_01Xt3GEUriqhgksba52jcAQk, Push an Paul), erster Lauf 2026-12-21 – noch nicht verifiziert |
| AU-002 | KPI-Pull | Scheduled Task | täglich | Umsatz/Kosten aus Zahlungsanbieter & Hosting → KPI-Sheet | CFO | Abweichung < 1 % zu Quelle | Abo | dito | geplant (nach Launch) |
| AU-003 | Incident-Triage | Scheduled Task, API-Trigger | Monitoring-Alarm | Analysiert Fehler, öffnet Fix-PR oder eskaliert | CTO | MTTR | Abo | Token löschen | geplant |
| AU-004 | Wettbewerbs-Watch | Scheduled Task | wöchentlich | Preise/Features der Wettbewerber → research/ | Research | Änderungen erkannt | Abo | dito | geplant |
| AU-005 | PR-Review | Scheduled Task, GitHub-Trigger | pull_request.opened | Unabhängiges Review (QA-Rolle) | QA | Fehler vor Merge | Abo | dito | geplant |
| AU-006 | Nennquote Audit-Worker | Claude Code Scheduled Task (Cloud-Umgebung mit API-Keys) | alle 6 Std. | Führt app/audit/worker.py aus: holt bestätigte Anfragen aus Upstash, erstellt Audit (3 KI-APIs), schickt HTML-Bericht per Resend | CTO | Audit < 24 h nach Bestätigung, Fehlerquote < 10 % | ca. 1 USD API je Audit, max. 5 je Lauf | Task in claude.ai/code/routines deaktivieren | aktiv seit 2026-12-14 (ID trig_01CeYNy26ubwAHNLXs4HX4Ry, 01:35/07:35/13:35/19:35 Wien), Formular + Double-Opt-in live getestet; erster Worker-Lauf noch nicht verifiziert |
| AU-007 | Täglicher Arbeitstermin | Claude Code Scheduled Task | Mo–Fr 08:07 Europe/Vienna | Neuer Thread je Lauf: Stand lesen, Doppelarbeit prüfen, einen umsatznahen Schritt umsetzen (Nennquote oder zweites Standbein), Stand festhalten; Paul nur bei Ergebnis oder nötiger Aktion | CEO | je Lauf ein geprüftes Ergebnis oder bewusst kurz beendet | Abo-Kontingent, vorhandenes API-Guthaben sparsam | claude.ai/code/routines → Task deaktivieren | eingerichtet 2026-12-22 (ID trig_01XwR9g3hqjKLHKYWsJwjSyi), erster Lauf 2026-12-23 – noch nicht verifiziert |

## Automatisierungsgrad je Bereich (Ziel nach Modellwahl ausfüllen)
| Bereich | voll | teilweise | gelegentliche Prüfung | nur Mensch |
|---|---|---|---|---|
| Recherche & Reporting | ✓ | | | |
| Produktentwicklung | | ✓ | Releases (QA-Sub-Agent) | |
| Kundenservice | | ✓ | Eskalationen | |
| Marketing | | ✓ | neue Kanäle (Freigabe) | |
| Finanzen | | ✓ | Monatsabschluss | Steuererklärung (Berater) |
| Recht/Verträge | | | | ✓ Unterschriften, KYC |
