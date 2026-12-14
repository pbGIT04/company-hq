# AGENT_REGISTRY

Legende Umsetzung: **ECHT-THREAD** = eigener paralleler Arbeitsstrang im Projekt · **ECHT-SUB** = unabhängiger Sub-Agent mit eigenem Kontext, on demand · **ECHT-TASK** = Scheduled Task, läuft ohne offenen Chat · **ROLLE** = simulierte Expertenrolle innerhalb einer Session (keine Parallelität, keine Unabhängigkeit)

Prinzip: Nur so viele echte Agenten wie Unabhängigkeit oder Parallelität Wert schaffen. Rollen werden nach der Modellwahl angepasst.

| Rolle | Umsetzung | Verantwortung | Liest | Schreibt |
|---|---|---|---|---|
| CEO / Lead | ECHT-THREAD (Projekt-Koordinator) | Strategie, Priorisierung, Koordination, Entscheidungen, Kontakt zu Paul | alles | MASTER_PLAN, CURRENT_STATE, DECISION_LOG, OWNER_ACTIONS, WEEKLY_REPORT |
| CTO | ECHT-THREAD (dieser Thread, später Build-Threads) | Architektur, Infrastruktur, Code-Qualität | AGENTS, INFRASTRUCTURE | INFRASTRUCTURE, PHASE0, Repo |
| Strategy + Market Research | ECHT-THREAD (Research-Thread) | Ideen, Märkte, Wettbewerb, Zahlungsbereitschaft | research/ | research/, DECISION_LOG (Vorschlag) |
| CFO | ROLLE (Research/CEO-Thread) + ECHT-SUB zur Gegenprüfung | Finanzmodell, Unit Economics, Kosten, Liquidität | KPI, FINANCIAL_MODEL | FINANCIAL_MODEL, KPI_DASHBOARD |
| CPO | ROLLE (Build-Thread) | Produktstrategie, UX, Roadmap | VALIDATION_LOG | PRODUCT_ROADMAP |
| Software Engineering | ECHT-THREAD(s) je Arbeitspaket + ECHT-SUB für Parallelarbeit | Frontend, Backend, DB, Tests, Deploy | CLAUDE.md, Repo | Repo |
| Growth & Marketing | ROLLE ab Validierung, später ECHT-TASK (Content/SEO-Läufe) | Akquise, SEO, Experimente | VALIDATION_LOG, KPI | VALIDATION_LOG |
| Sales | ROLLE (nur falls B2B-Modell) | Pricing, Vertriebsprozess | – | – |
| Operations & Automation | ECHT-TASK (Wochenreport, KPI-Pull, Monitoring) | Prozesse, Support-Automatisierung | AUTOMATION_MAP | AUTOMATION_MAP, WEEKLY_REPORT |
| Legal, Compliance & Security | ROLLE + ECHT-SUB vor Launch | Recht/Datenschutz/Sicherheit, Beraterunterlagen; markiert, was ein Profi prüfen muss | RISK_REGISTER | RISK_REGISTER |
| Quality Assurance | ECHT-SUB (unabhängig, sieht Vorbewertung nicht) | Tests, Prüfung Finanzmodelle & wichtiger Ergebnisse | Ergebnis + Rohdaten | Review-Notiz |
| Red Team | ECHT-SUB (unabhängig, Auftrag: widersprechen) | Annahmen angreifen, Scheiternsgründe finden | Ergebnis | Review-Notiz, RISK_REGISTER |

Nicht vorgesehen: Agent Teams (experimentell, nur interaktive CLI). Neubewertung, falls stabil.
