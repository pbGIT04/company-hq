# CLAUDE.md

Dieses Repo/Verzeichnis gehört zum „1 Million $ Project“.
Lies vor jeder Arbeit `company/AGENTS.md` und `company/CURRENT_STATE.md` – sie sind verbindlich.

Repo-Konventionen (gelten ab Anlage des GitHub-Repos):
- Struktur: `/app` Produkt · `/infra` Infrastruktur · `/ops` Automatisierungen & Scheduled-Task-Prompts · `/company` Spiegel der Unternehmensdateien
- Arbeit auf Branches `claude/<thema>`, nie direkt auf `main`. PRs mit Tests.
- Keine Secrets im Code; Konfiguration über Umgebungsvariablen (`.env.example` pflegen, `.env` nie committen).
- Jede neue Automatisierung in `company/AUTOMATION_MAP.md` eintragen.
