# INFRASTRUCTURE

Architektur-Details & Begründungen: `PHASE0_TECH_ARCHITEKTUR.md`.

## Systeme
| System | Zweck | Status | Kosten/Monat | Konto-Inhaber | Secrets wo |
|---|---|---|---|---|---|
| Claude-Projekt „1 Million $ Project" | Zentrale, Threads, Memory, project-files | aktiv | im Abo | Paul | – |
| Connectors Gmail, Drive, Sheets, Notion, Claude Docs | Reporting, Dashboard, Dokumente | verbunden | 0 € | Paul | OAuth (claude.ai) |
| GitHub (privates Repo pbgit04/company-hq) | Code, Versionierung, Spiegel company/ | aktiv, im Projekt gespeichert | 0 € | Paul | – |
| Claude Code Scheduled Tasks | Hintergrundautomatisierung | AU-001 Wochenreport aktiv | im Abo | Paul | Task-Token nur im Aufrufer-Secret-Store |
| Hosting + Datenbank | Produktbetrieb | offen (nach Modellwahl) | Free-Tier-Ziel | Paul | Provider-Secret-Store |
| Claude API | Produkt-KI | offen (B6) | nutzungsabhängig, Limit | Paul | Umgebungsvariable `ANTHROPIC_API_KEY` |
| Zahlungsanbieter | Checkout | offen (B4) | Gebühr/Transaktion | Paul | Provider-Secret-Store |
| Domain + Mail | Marke, Support | offen (B5) | ~1–2 € | Paul | – |
| Monitoring/Analytics | Fehler, Uptime, Conversion | offen | Free-Tier-Ziel | Paul | – |

## Umgebungen
- `dev`: Claude-Cloud-Container + Preview-Deploys
- `prod`: erst nach Launch-Freigabe (C1)
- Zahlungen ausschließlich im Testmodus bis zur Launch-Freigabe.

## Backups & Wiederherstellung
- Firmendateien: kanonisch `/mnt/project-files/company/`, versionierter Spiegel in `company-hq/company` (Spiegel am Session-Ende).
- Datenbank: tägliches Backup über Provider (bei Auswahl prüfen).
