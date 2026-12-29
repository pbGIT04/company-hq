# TASK_BOARD

Status: TODO · DOING · BLOCKED · DONE (nur wenn verifiziert)

| ID | Aufgabe | Rolle | Status | Abhängig von | Notiz |
|---|---|---|---|---|---|
| T-001 | Phase-0-Analyse & Architektur | CTO | DONE | – | PHASE0_TECH_ARCHITEKTUR.md |
| T-002 | Unternehmensdateien anlegen | CTO | DONE | – | company/ |
| T-003 | ≥40 Ideen recherchieren & bewerten | Research/Strategie | DOING | – | Research-Thread |
| T-004 | Top 10 → Top 3 → Auswahl inkl. Red Team | CEO + Sub-Agents | TODO | T-003 | |
| T-005 | Finanzmodell 4 Szenarien + Startbudget | CFO | TODO | T-004 | FINANCIAL_MODEL.md |
| T-006 | GitHub verbinden | Paul | DONE | – | OWNER_ACTIONS A1 |
| T-007 | Privates Repo anlegen, company/ spiegeln, CI-Grundgerüst | CTO | DONE | – | pbgit04/company-hq, Struktur + Spiegel gepusht; CI folgt mit erstem Code |
| T-008 | Scheduled Task „Wochenreport“ (Mo 07:07 Wien) einrichten | Ops | DONE | – | eingerichtet; Verifikation nach erstem Lauf 21.12. |
| T-009 | KPI-Dashboard als Google Sheet anlegen | CFO | TODO | T-004 | via Connector |
| T-010 | Unterlagen für Steuerberater (Rechtsform, USt/OSS, Kleinunternehmer, Impressum) | Legal | TODO | T-004 | Paul nimmt Termin wahr |
| T-011 | Produktinfrastruktur konkretisieren | CTO | TODO | T-004 | |
| T-012 | Website live + Audit-Worker | CTO | DONE | – | 14./15.12., AU-006 |
| T-013 | Wachstumsplan ohne Kaltakquise | CEO | DONE | – | GROWTH_PLAN.md |
| T-014 | Ratgeber + Datenstudie + SEO-Grundlagen | Marketing | DONE | – | PR 7 + PR 8 gemergt 17.12., Studie live |
| T-015 | Search Console/Bing (DONE 17.12.), Verzeichniskonten (Texte da), Ads-Test | Paul | DOING | Paul | OWNER_ACTIONS Bündel D |
| T-016 | Vergleichsseite GEO-Tools, Stadtseiten, Beispiel-Audit-Seite | Marketing | DONE | T-014 | PR 10/11/12/15 live |
| T-017 | Partnerliste + Bewerbungsentwürfe | CEO | DOING | – | research/LISTEN_UND_PARTNER.md; Partnerprogramm erst ab 3 Piloten; GEO-Agenturverzeichnis /geo-agenturen gebaut 22.12. (PR 17), Anträge in Redis dir:applications, Freigabe per app/verzeichnis |
| T-018 | Formular-Trichter messen, Hürden senken | CTO | DONE | – | PR 16 live 22.12. (stats:ev:*) |
| T-019 | KI-Branchenreport HR-Software testen | CEO | DOING | – | Kurzfassung live 22.12., Preis + Vormerkung per E-Mail an kontakt@nennquote.com live 23.12.; ab 12.01. stats:requests und stats:ev:* nach studie-hr-software prüfen; Abbruch < 3 Vormerkungen mit sichtbarem Preis bis 28.02.; product/branchenreport/ENTSCHEIDUNG.md |
| T-020 | Interne Verlinkung der Inhaltsseiten (PR 20) | CTO | DONE | – | live geprüft 23.12.; app/verlinken.py nach jedem Seiten-Neubau ausführen |
| T-021 | Audit-Zusagen an tatsächliche Messung anpassen | CTO | DONE | – | PR 22 live geprüft 24.12.; Anzeige in Google Ads ändert Paul am 07.01. (Schritt 4 im Ads-Plan); kommt die Anthropic-API zurück, Texte wieder ergänzen |
| T-022 | Anfrageweg live testen (Formulare, Bestätigung, Warteschlange) | CTO | DONE | – | 25.12. ohne Fehler; Testadresse delivered@resend.dev mit ?src=selbsttest, danach Testeinträge in Redis löschen; vor dem Ads-Neustart 07.01. wiederholen, falls Formular oder api/ geändert wurde |
| T-023 | Prüfen, ob Google unsere Seiten aufgenommen hat | CEO | BLOCKED | Paul | Technisch erreichbar (28.12.), Canonicals, Titel und Weiterleitungen in Ordnung (29.12.), in unserer Websuche 0 Treffer; Search-Console-Screenshot nötig (Bündel F). Bis dahin keine neuen Inhaltsseiten |
