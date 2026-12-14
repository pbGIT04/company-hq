# CLAUDE.md – company-hq

Verbindliche Regeln: `company/AGENTS.md`. Aktueller Stand: `company/CURRENT_STATE.md`. Lies beide vor jeder Arbeit.

- Struktur: `/app` Produkt · `/infra` Infrastruktur · `/ops` Automatisierungen & Prompts der Scheduled Tasks · `/company` Spiegel der Unternehmensdateien
- Kanonische Firmendateien liegen im Projektordner `/mnt/project-files/company/`; `/company` hier ist der versionierte Spiegel. Wer dort ändert, spiegelt am Session-Ende hierher (und umgekehrt, falls nur das Repo erreichbar ist).
- Arbeit auf Branches `claude/<thema>`; Ausnahme: reine Spiegel-Commits von `company/` direkt auf `main`.
- Keine Secrets im Code; Konfiguration über Umgebungsvariablen (`.env.example` pflegen, `.env` nie committen).
- Jede neue Automatisierung in `company/AUTOMATION_MAP.md` eintragen.
