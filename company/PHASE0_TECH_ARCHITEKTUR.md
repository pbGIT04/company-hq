# Phase 0 – Technische Selbstanalyse & Architektur

Stand: 2026-12-14 (v1.1: an Pro-Plan angepasst) · Verantwortlich: CTO-Rolle (Claude) · Status: v1, gültig bis zur Wahl des Geschäftsmodells

Kennzeichnung: **[F]** = anhand offizieller Doku/Preisseite geprüft (Quelle unten) · **[B]** = in dieser Sitzung selbst getestet · **[A]** = begründete Annahme

---

## 1. Kurzfassung (Management Summary)

1. **Dieses Claude-Projekt bleibt die Unternehmenszentrale** (Steuerung, Entscheidungen, Recherche, Dokumente, Reporting). Hier gibt es einen Koordinator plus parallele Arbeits-Threads, ein gemeinsames Dateisystem (`/mnt/project-files/`) und ein Projektgedächtnis. **[B]**
2. **Produktcode lebt in einem privaten GitHub-Repository** und wird mit Claude Code (Cloud-Sessions dieses Projekts) gebaut. Ohne verbundenes GitHub kann ich keinen Code versionieren oder deployen. **[B: aktuell nicht verbunden]**
3. **Hintergrundarbeit ohne offenen Chat ist real, aber begrenzt:** Claude-Code-„Scheduled Tasks" (früher Routines) laufen in Anthropics Cloud per Zeitplan (max. stündlich), per API-Aufruf oder per GitHub-Event, auch wenn dein Laptop zu ist. Sie sind *Research Preview* und verbrauchen dein Abo-Kontingent. **[F]**
4. **Das Produkt selbst darf nicht auf deinem Claude-Abo laufen.** Kundenfunktionen laufen auf eigener Infrastruktur (Hosting + Datenbank + Claude API mit eigenem API-Key und Ausgabenlimit). **[A, branchenüblich; Abo ist für persönliche Nutzung gedacht]**
5. **Sub-Agents sind echt verfügbar** (ich kann parallele Worker starten). **Agent Teams** existieren, sind aber experimentell und nur in einer interaktiven Terminal-Sitzung nutzbar → nicht Teil des Dauerbetriebs. **[F]**
6. **Deine Pflichtaufgaben sind wenige, aber unvermeidbar:** GitHub verbinden, Gewerbe/Firma, Zahlungsanbieter-KYC, Bankkonto, Domain, API-Key mit Limit, Steuerberater. Siehe `OWNER_ACTIONS.md`. Rechtlich gilt: In AT/EU braucht eine Website ein Impressum mit Unternehmensangaben – *öffentlich als Person/Marke auftreten* musst du nicht, *anonym* bleiben kannst du aber nicht vollständig. **[A – vom Steuerberater/Anwalt bestätigen lassen]**

---

## 2. Was in dieser Umgebung tatsächlich verfügbar ist (Inventur)

| Werkzeug | Status hier | Nutzen fürs Unternehmen |
|---|---|---|
| Claude-Projekt mit Koordinator + Threads | **[B] aktiv** | Zentrale, parallele Arbeitsstränge (z. B. dieser Thread + Marktrecherche-Thread) |
| Gemeinsamer Ordner `/mnt/project-files/` | **[B] aktiv** | „Firmenlaufwerk“: alle Kerndateien liegen in `company/` |
| Projektgedächtnis (Memory) | **[B] aktiv** | Kurze, dauerhafte Fakten/Präferenzen für neue Threads |
| Cloud-Container mit Shell, Python, Node, git | **[B] aktiv** | Code schreiben, testen, Modelle rechnen |
| Websuche / Web-Abruf | **[B] aktiv** | Marktrecherche, Doku-Prüfung |
| Cloud-Browser (Anthropic-Server) | **[B] vorhanden** | Recherche auf Webseiten; kann sich *nicht* in deine Konten einloggen |
| Verknüpfter Rechner (Ordnerzugriff, Remote Control, Computer Use) | **[B] verknüpft** | Optional; für den Betrieb **nicht nötig** |
| Connectors: Gmail, Google Drive/Sheets, Notion, Claude Docs | **[B] verbunden** | Reporting per Mail-Entwurf, Sheets-Dashboard, Dokumente |
| Canva | Login abgelaufen | Nur falls Design-Assets nötig – später |
| GitHub | **[B] NICHT verbunden** | Pflicht für Code, Versionierung, Deploy, GitHub-Trigger |
| Scheduled Tasks (Cloud) | **[F] verfügbar** (Pro/Max/Ultra/Team/Enterprise), Research Preview | Wöchentlicher Report, Monitoring, Wettbewerbs-Checks, PR-Reviews |
| Sub-Agents | **[F][B] verfügbar** | Unabhängige Bewertungen, Red Team, QA, parallele Recherche |
| Agent Teams | **[F] experimentell**, nur interaktive CLI | Nicht für Dauerbetrieb; ggf. einmalig für große Builds |
| Claude API / Agent SDK | **[F] verfügbar**, eigener Key nötig | KI-Funktionen im Produkt, 24/7-Agenten auf eigenem Server |
| Cowork Scheduled Tasks (Desktop) | **[F] verfügbar** auf bezahlten Plänen, laufen remote | Alternative zu Code-Tasks für Dokument-Workflows; für uns redundant |

---

## 3. Antworten auf die 14 Fragen

**1. Bleibt dieses Projekt die Zentrale?** Ja. Es hat als einziges Werkzeug gleichzeitig Koordinator, parallele Threads, gemeinsamen Speicher, Memory und Connectors. Code-Wahrheit liegt in GitHub, Geschäfts-Wahrheit in `company/`.

**2. Was geht direkt hier?** Recherche, Strategie, Finanzmodelle (Python/Excel), Texte, Landingpage-Prototypen, Artefakte/Dashboards, Dokumente, Mail-*Entwürfe*, Sheets-Pflege, Code schreiben und testen im Container, Sub-Agents für Reviews.

**3. Wofür Claude Code (Repo-gebunden)?** Alles, was versioniert, getestet und deployt wird: Produktcode, Infrastruktur-as-Code, CI, Automatisierungs-Skripte, GitHub-getriggerte Reviews. Technisch sind die Threads dieses Projekts bereits Claude-Code-Cloud-Sessions – sobald ein Repo verbunden ist, arbeiten sie direkt darin. Kein separates Tool nötig.

**4. Zusätzliche Umgebungen:** (a) privates GitHub-Repo, (b) Hosting für Website/App + Datenbank (Free-Tier-Anbieter zuerst), (c) Anthropic-Console-Konto mit API-Key und hartem Ausgabenlimit für Produkt-KI, (d) Zahlungsanbieter, (e) Domain + Geschäfts-Mail. Erst wenn das Geschäftsmodell feststeht – nichts davon jetzt.

**5. Sub-Agents / Agent Teams?** Sub-Agents: ja, ich kann sie selbst starten. Sie arbeiten echt parallel, mit eigenem Kontext, und liefern Ergebnisse zurück. Agent Teams: experimentell, standardmäßig aus, nur interaktiv, keine Sitzungs-Wiederaufnahme → nicht im Kernbetrieb. **Konsequenz:** Die meisten „C-Level-Rollen“ sind *simulierte Rollen* in Threads; *echte* parallele Agenten setzen wir gezielt dort ein, wo Unabhängigkeit wichtig ist (Red Team, QA, Doppelbewertung). Siehe `AGENT_REGISTRY.md`.

**6. Was läuft ohne offenen Chat?**
- Scheduled Tasks (Cloud): Zeitplan ≥ stündlich, API-Trigger, GitHub-Events. Limits: 100 geplante Läufe/Std/Konto; Run-now/API 30/Std pro Task. Verbrauch zählt gegen dein Abo. Research Preview → Verhalten kann sich ändern. **[F]**
- Das Produkt selbst (Website, Checkout, KI-Funktionen, Kundenservice-Bot) auf eigenem Hosting – läuft 24/7 unabhängig von Claude.
- Erinnerungen/Folgearbeit in Threads (`send_later`) – nur innerhalb dieses Projekts.
- **Nicht** im Hintergrund: Threads, die niemand weckt. Ich behaupte keine Hintergrundarbeit, die nicht als Task eingerichtet und in `AUTOMATION_MAP.md` eingetragen ist.

**7. Kommunikation zwischen Agenten:** Koordinator ↔ Threads über Projekt-Nachrichten; Threads untereinander nur bei Abhängigkeit; Sub-Agents liefern an den Aufrufer zurück. **Verbindlich ist immer der Dateistand in `company/`**, nicht Chatverläufe.

**8. Gleicher Informationsstand:** Jede Session liest zuerst `company/README.md` → `CURRENT_STATE.md` → für ihre Aufgabe relevante Dateien. Änderungen an Entscheidungen nur über `DECISION_LOG.md`. Scheduled Tasks lesen dieselben Dateien aus dem GitHub-Repo (nach GitHub-Anbindung spiegeln wir `company/` dorthin, damit Cloud-Tasks sie sehen).

**9. Was wird wirklich gebraucht?** Jetzt: nur GitHub. Vor Launch: Hosting+DB, Zahlungsanbieter, Domain/Mail, Anthropic-API-Key, ggf. Analytics (datenschutzfreundlich). Keine zusätzlichen MCP-Server, kein n8n/Make vorab – Automatisierung zuerst als Code + Scheduled Tasks; n8n nur, wenn ein konkreter Workflow es billiger macht.

**10. Kosten (Stand Dez 2026, ohne Steuern):**

| Posten | Kosten | Wann | Quelle |
|---|---|---|---|
| Claude Pro / Max 5x / Max 20x | $20 / $100 / $200 pro Monat | bestehend; Upgrade erst bei erreichten Limits | [F] |
| Claude API (Produkt) | Sonnet 5.5 $2/$10, Haiku 5.5 $0,10/$0,50, Opus 5.5 $4/$20 je 1 Mio. Token in/out | ab Launch, nutzungsabhängig, mit Limit | [F] |
| GitHub privat | 0 € (Free) | jetzt | [A] |
| Hosting + DB | 0 € Free-Tier zu Beginn, später nutzungsabhängig | vor Launch | [A, vor Buchung prüfen] |
| Domain | ca. 10–20 €/Jahr | vor Launch | [A] |
| Zahlung: Stripe | 1,5 % + 0,25 € (EWR-Karten), 2,5 % + 0,25 € (UK); Stripe Tax 0,5 % | ab erster Zahlung | [F] |
| Zahlung: Paddle (Merchant of Record) | 5 % + $0,50, inkl. weltweiter USt.-Abwicklung | ab erster Zahlung | [F] |
| Steuerberater (Erstgespräch) | ca. 150–400 € | vor erster Zahlung | [A] |

Fixkosten bis zur Validierung: **≈ 0 € zusätzlich** zu deinem bestehenden Claude-Abo.

**11. Was nur du tun kannst:** siehe `OWNER_ACTIONS.md` (3 Bündel, insgesamt ca. 3–5 Std. einmalig, danach 15–30 Min./Woche).

**12. Was ich selbst schaffe:** siehe Abschnitt 6 unten.

**13. Schutz gegen Kontextverlust:** (a) Dateisystem `company/` als einzige Wahrheit, (b) `CURRENT_STATE.md` wird am Ende jeder Arbeitssitzung aktualisiert (Pflicht in `AGENTS.md`), (c) Projektgedächtnis enthält nur Zeiger + Kernfakten, (d) Code + Spiegel der Firmendateien in GitHub (Versionierung, Wiederherstellung), (e) jede Session beginnt mit dem Lese-Protokoll aus `README.md`.

**14. Autonomie mit Kontrolle:** Freigabe-Stufen in `AGENTS.md` §4: Stufe 0 (reversibel, 0 €) entscheide ich allein; Stufe 1 (im freigegebenen Budget) entscheide ich und protokolliere; Stufe 2 (neue Ausgaben, Verträge, öffentliche Veröffentlichung, Kundenkommunikation in neuem Kanal) braucht deine Freigabe – gebündelt. Technisch: API-Keys mit Ausgabenlimit, Secrets nur in Secret-Stores, Branch-Schutz, kein Agent prüft seine eigene kritische Arbeit allein (QA/Red Team via unabhängigem Sub-Agent).

---

## 4. Zielarchitektur

```
                          ┌──────────────────────────────┐
                          │  PAUL (Eigentümer)           │
                          │  15–30 Min/Woche: Report +   │
                          │  gebündelte Freigaben        │
                          └──────────────┬───────────────┘
                                         │ Projekt-Chat / Wochenreport-Mail-Entwurf
┌────────────────────────────────────────▼─────────────────────────────────────────┐
│  STEUERUNGSEBENE – Claude-Projekt „1 Million $ Project"                          │
│  Koordinator (CEO)  ──  Threads (CTO, Research/Strategie, Growth, Ops …)         │
│  Sub-Agents on demand: Red Team · QA · unabhängige Bewerter                      │
│  Wahrheit: /mnt/project-files/company/*.md   ·  Memory: Zeiger & Kernfakten      │
└───────────────┬───────────────────────────────────────────────┬──────────────────┘
                │ git push (nach GitHub-Anbindung)              │ Connectors
┌───────────────▼──────────────────────┐        ┌───────────────▼──────────────────┐
│  CODE-EBENE – privates GitHub-Repo   │        │  Google Sheets: KPI-Dashboard    │
│  /app  /infra  /ops  /company(Spiegel)│        │  Gmail: Report-Entwürfe          │
│  CI-Tests · Branch-Schutz            │        └──────────────────────────────────┘
└───────────────┬──────────────────────┘
                │ Deploy
┌───────────────▼──────────────────────────────────────────────────────────────────┐
│  BETRIEBSEBENE (24/7, unabhängig von Claude-Chats)                               │
│  Hosting (Web/App) · Datenbank · Claude API (eigener Key, Limit)                 │
│  Zahlungsanbieter (MoR bevorzugt) · Analytics · Uptime/Fehler-Monitoring         │
└───────────────┬──────────────────────────────────────────────────────────────────┘
                │ Webhooks / API-Trigger
┌───────────────▼──────────────────────────────────────────────────────────────────┐
│  AUTOMATISIERUNGSEBENE – Claude Code Scheduled Tasks (Cloud)                     │
│  Wöchentl. Report · tägl. KPI-Pull · Wettbewerbs-Watch · Incident-Triage (API)   │
│  PR-Review (GitHub-Trigger)  → schreiben Ergebnisse in Repo/company + melden     │
└──────────────────────────────────────────────────────────────────────────────────┘
```

Grundsätze: (1) So wenig Komponenten wie möglich, (2) Free-Tier vor Bezahlung, (3) Merchant-of-Record-Zahlung bevorzugt, um USt.-Aufwand für dich zu minimieren, (4) jede Automatisierung hat einen Eigentümer-Agenten, eine Erfolgsmetrik und einen Abschaltknopf (`AUTOMATION_MAP.md`).

## 5. Empfohlene Kombination der Claude-Werkzeuge

| Aufgabe | Werkzeug |
|---|---|
| Strategie, Entscheidungen, Koordination | Projekt-Koordinator + Threads |
| Recherche & Bewertung | Thread + Websuche; Sub-Agents für unabhängige Zweitbewertungen |
| Produktentwicklung | Threads mit verbundenem GitHub-Repo (= Claude Code in der Cloud) |
| Wiederkehrende interne Abläufe | Claude Code Scheduled Tasks |
| Kundenseitige KI-Funktionen | Claude API (Haiku/Sonnet nach Kosten/Qualität) auf eigenem Hosting |
| Dashboard | Google Sheet (Connector) + optional Artefakt |
| Dokumente für Berater (Steuer/Recht) | Claude Docs / Markdown |
| Andere KI-Anbieter | nur wenn messbar billiger/besser (z. B. Bild/Audio); Entscheidung im DECISION_LOG |

Nicht empfohlen jetzt: Agent Teams (experimentell), Cowork-Desktop-Tasks (redundant), n8n/Make (erst bei Bedarf), Computer Use (kein Bedarf, fehleranfälliger).

## 6. Was ich selbst übernehme (Deliverable 13)

Recherche & Ideenbewertung · Finanzmodelle · Geschäftsmodellentscheidung (mit Red Team) · Namens-/Markenentwicklung · Texte, Landingpages, Marketingmaterial · gesamte Softwareentwicklung inkl. Tests · Datenbankschema · KI-Funktionen · Integrationscode für Zahlung/Analytics (Testmodus) · Onboarding- & Support-Automatisierung · Dokumentation · Monitoring-Setup-Code · Scheduled Tasks einrichten · Wochenreport · Unterlagen für Steuerberater/Anwalt vorbereiten · Risiko- und Entscheidungsprotokoll · Experimente planen & auswerten · GitHub-Repo anlegen (nach Verbindung).

## 7. Was nur du übernehmen musst (Deliverable 14)

Kurzliste (Details in `OWNER_ACTIONS.md`): GitHub verbinden · Gewerbe/Firmenform + Steuerberater · Zahlungsanbieter-Konto mit KYC · Geschäftskonto · Domain kaufen · Anthropic-API-Key mit Limit hinterlegen · Budgetfreigaben · Freigabe öffentlicher Veröffentlichungen/Launch.

## 8. Ehrliche Grenzen

- Ich kann keine Konten in deinem Namen eröffnen, keine Identitätsprüfungen durchführen, keine Verträge abschließen und keine Zahlungen auslösen.
- Ich kann keine Passwörter oder Keys im Chat entgegennehmen; du trägst sie selbst in Secret-Stores ein.
- Scheduled Tasks sind Research Preview und laufen auf deinem Abo-Kontingent; bei Erreichen der Limits pausieren sie.
- Threads sind keine Dauerprozesse. „24/7-Betrieb“ heißt: Produkt auf Hosting + geplante Tasks – nicht ein dauerhaft denkender Agent.

## Quellen

- Scheduled Tasks (Routines): https://code.claude.com/docs/en/routines
- Agent Teams: https://code.claude.com/docs/en/agent-teams
- Sub-Agents: https://code.claude.com/docs/en/subagents
- Cowork Scheduled Tasks: https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
- Claude-Preise (Stand 28.10.2026): https://dupple.com/learn/claude-code-pricing (Werte aus claude.com/pricing)
- Stripe-Preise: https://stripe.com/de-ee/pricing
- Paddle-Preise: https://www.paddle.com/pricing

## 9. Anpassung an Paul's Plan: Claude Pro ($20/Monat) – v1.1

Pro hat das kleinste Nutzungskontingent der bezahlten Pläne. Scheduled Tasks, Threads und Sub-Agents ziehen alle aus demselben Kontingent. Konsequenzen:
- **Sub-Agents sparsam:** nur für unabhängige Prüfungen mit hohem Wert (Geschäftsmodellwahl, Finanzmodell, Release-Review), nicht für Routinearbeit. Keine Agent Teams.
- **Scheduled Tasks minimal:** anfangs nur AU-001 Wochenreport (1 Lauf/Woche). KPI-Pull täglich erst ab zahlenden Kunden; PR-Review-Trigger erst, wenn mehrere PRs pro Woche anfallen.
- **Wenige parallele Threads:** max. 2–3 gleichzeitig aktiv; Build-Arbeit in fokussierten Blöcken.
- **Upgrade-Regel:** Max 5x ($100/Monat) erst empfehlen, wenn Limits den MVP-Bau nachweislich um > 2 Tage verzögern – dann als ACTION REQUIRED mit Begründung. Bis dahin bleibt Pro.
- **Produkt-KI** läuft ohnehin über die API und belastet das Abo nicht.
