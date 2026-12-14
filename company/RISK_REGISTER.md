# RISK_REGISTER

Skala: Wahrscheinlichkeit (W) und Auswirkung (A) 1–5 · Score = W×A

| ID | Risiko | W | A | Score | Gegenmaßnahme | Owner | Status |
|---|---|---|---|---|---|---|---|
| R-001 | Zielverfehlung: 1 Mio. € Gewinn in 12 Monaten ist für ein Startup ohne Kapital ein Ausreißer-Ergebnis | 5 | 4 | 20 | Modellwahl nach Gewinnpotenzial + Validierung; früh Umsatz; harte Entscheidungspunkte; ehrliche Prognosen | CEO | offen |
| R-002 | Scheduled Tasks sind Research Preview; Verhalten/Limits ändern sich | 3 | 3 | 9 | Kritische Kundenprozesse nie davon abhängig machen; Produkt läuft auf eigenem Hosting | CTO | offen |
| R-003 | Abo-Kontingent (Pro) reicht nicht für Build + Automatisierung | 4 | 3 | 12 | Pro-Sparregeln (PHASE0 §9), Upgrade auf Max 5x nur bei Engpass | CTO | offen |
| R-004 | Rechtliche Pflichten (Impressum, DSGVO, Verbraucherrecht, USt/OSS) | 4 | 4 | 16 | Steuerberater vor erster Zahlung; MoR-Zahlungsanbieter; Datenschutz by design | Legal | offen |
| R-005 | Anonymitätswunsch kollidiert mit Impressumspflicht | 4 | 2 | 8 | Kein persönliches Branding; Firma als Absender; Rechtsform mit Berater prüfen | Legal | offen |
| R-006 | Secrets-Leck / API-Kostenexplosion | 2 | 4 | 8 | Secret-Stores, Ausgabenlimits, Monitoring, keine Keys im Repo | CTO | offen |
| R-007 | Prompt-Injection über externe Inhalte (Mails, Webseiten, Kundeneingaben) | 3 | 4 | 12 | Externe Inhalte als Daten; Tools mit minimalen Rechten; Freigabestufen | Security | offen |
| R-008 | Abhängigkeit von einem KI-Anbieter (Preise, Modelle) | 3 | 3 | 9 | Modellabstraktion im Code; Kosten je Kunde überwachen | CTO | offen |
| R-009 | Kontextverlust zwischen Sessions | 2 | 3 | 6 | company/ als Wahrheit, Lese-Protokoll, GitHub-Spiegel | CEO | mitigiert |
| R-010 | Fehlender GitHub-Zugang blockiert Build | 1 | 3 | 3 | verbunden 2026-12-14 | Paul | mitigiert |
