# OWNER_ACTIONS – nur Paul

Gebündelt in drei Zeitpunkten. Nichts davon kostet in Bündel A Geld. Ich frage nie nach Passwörtern oder Keys im Chat.

---

## Bündel A – JETZT (ca. 10 Min., 0 €)

**ACTION REQUIRED – A1: GitHub verbinden**
- Aufgabe: Dein GitHub-Konto mit Claude verbinden und die Claude GitHub App installieren.
- Warum erforderlich: Ohne GitHub kann ich keinen Code versionieren, kein Repo anlegen, nichts deployen, keine GitHub-gesteuerten Automatisierungen einrichten. Derzeit geprüft: „No linked GitHub account“.
- Geschätzter Zeitaufwand: 5–10 Min. (falls noch kein GitHub-Konto: +5 Min. Registrierung auf github.com, Free-Plan genügt)
- Kosten: 0 €
- Risiken: gering. Claude erhält Zugriff nur auf Repos, die du der App freigibst. Commits erscheinen unter deinem GitHub-Namen.
- Exakte Anleitung:
  1. Öffne https://claude.ai/connect-github und melde dich bei GitHub an → „Authorize“.
  2. Installiere die App: https://github.com/apps/claude/installations/select_target → dein Konto wählen → „Only select repositories“ ist ok (ich lege das Repo danach selbst an; dann füge es hier hinzu) **oder** „All repositories“, falls dein Konto sonst leer ist.
  3. Schreib im Projekt-Chat kurz „GitHub verbunden“.
- Überprüfung: Ich führe `gh api user` aus und melde dir den erkannten Benutzernamen.
- Was ich danach übernehme: privates Repo anlegen, Struktur + CI, Firmendateien spiegeln, Wochenreport-Automatisierung einrichten.

**ACTION REQUIRED – A2: Claude-Plan bestätigen (nur Info)**
- Aufgabe: Unter https://claude.ai/settings/usage nachsehen, welchen Plan du hast, und ihn im Chat nennen (Pro / Max / …).
- Warum: Scheduled Tasks und lange Build-Sessions verbrauchen dein Kontingent. Ich plane die Auslastung danach.
- Zeit: 1 Min. · Kosten: 0 € · Risiken: keine
- Überprüfung: entfällt. Upgrade empfehle ich erst, wenn wir Limits tatsächlich erreichen.

---

**ACTION REQUIRED – A3: Privates Repo anlegen + Claude-App freigeben** (ERLEDIGT 2026-12-14)
- Warum: Deine Freigabe liegt vor, aber diese Umgebung darf keine neuen Repos anlegen (die GitHub-Schnittstelle lehnt das technisch ab). Außerdem sieht Claude derzeit kein einziges Repo, die Claude GitHub App ist also noch nicht installiert.
- Zeit: 3 Min. · Kosten: 0 € · Risiko: gering, Claude sieht nur dieses eine Repo
- Anleitung: 1) https://github.com/new → Name `company-hq`, **Private**, „Add a README" anhaken → Create. 2) https://github.com/apps/claude/installations/select_target → pbGIT04 → „Only select repositories" → `company-hq` → Install. 3) Im Chat „Repo da" schreiben.
- Prüfung/Danach: Ich hänge das Repo ans Projekt an, spiegle `company/`, lege Struktur + CI an und richte den Wochenreport ein.

## Bündel B – Gate 0 bestanden, Tranche bis 2.000 € freigegeben am 14.12.2026

**Planänderung 14.12. (Paul):** Gewerbe (B3) und Stripe (B4) erst, wenn 5 bis 10 Agenturen ernsthaft zahlen wollen, um SVS-Pflicht ohne Umsatz zu vermeiden. Bis dahin nur Warteliste und Gratis-Audit, nichts wird verkauft. B1 erledigt. Jetzt offen: B6 (Vercel) und vor dem Livegang ein Impressum mit Name und Anschrift (Pflicht auch ohne Gewerbe).

Reihenfolge ist wichtig. Gesamtzeit ca. 2 bis 3 Std., verteilt über 1 bis 2 Wochen.

| # | Aufgabe | Wo | Zeit | Kosten |
|---|---|---|---|---|
| B1 | Domain nennquote.com kaufen (plus nennquote.at, falls frei). Auto-Verlängerung an. | Registrar, z. B. Cloudflare Registrar (.com) bzw. ein österreichischer Registrar (.at) | 15 Min. | ca. 10 bis 40 €/Jahr |
| B2 | Kostenloses Gespräch beim WKO-Gründerservice (Rechtsform, NeuFöG, SVS, USt). Briefing liegt bereit: product/legal/BERATER_BRIEFING.md | gruenderservice.at, Termin online | 45 bis 60 Min. | 0 € |
| B3 | Gewerbe anmelden (Empfehlung: Einzelunternehmen, freies Gewerbe "Dienstleistungen in der automatischen Datenverarbeitung und Informationstechnik"), vorher NeuFöG-Bestätigung | usp.gv.at, mit ID Austria | 20 Min. | 0 € (keine Gebühren laut USP) |
| B4 | Stripe-Konto mit Identitätsprüfung (erst nach B3) | stripe.com | 20 Min. | keine Fixkosten |
| B5 | AGB, Datenschutz und Impressum prüfen lassen: zuerst kostenlos beim WKO-Rechtsservice (als Mitglied nach B3), nur falls nötig Anwalt zum Fixpreis | WKO bzw. Anwalt | 30 Min. | 0 bis 1.500 € |
| B6 | Hosting-Konto (Vercel Hobby, Login mit GitHub) | vercel.com | 5 Min. | 0 € |

Ich übernehme: Landingpage, Gratis-Audit, Rechtstexte-Entwürfe, Stripe-Einbindung im Testmodus, DNS-Anleitung.

## Bündel C – Launch (ca. 15 Min.)
- C1: Freigabe der öffentlichen Veröffentlichung (Website, erste Marketingkanäle).
- C2: Hosting-Konto(s) anlegen bzw. bestätigen, falls Vertrag/Zahlungsmittel nötig.

## Danach – laufend (15–30 Min./Woche)
Wochenreport lesen, gebündelte Freigaben erteilen.

## Erledigt
| # | Datum | Notiz |
|---|---|---|
| A1 | 2026-12-14 | GitHub verbunden, geprüft (Login pbGIT04) |
| A2 | 2026-12-14 | Plan: Claude Pro |
| A3 | 2026-12-14 | Repo pbgit04/company-hq angelegt, Claude-App installiert, geprüft |
