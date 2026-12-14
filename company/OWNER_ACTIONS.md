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

## Bündel B – NACH Geschäftsmodellwahl, VOR erster Zahlung (ca. 2–4 Std. verteilt, Kosten s. u.)

Wird präzisiert, sobald das Modell feststeht. Absehbar:

| # | Aufgabe | Wo | Warum nur du | Kosten (Schätzung [A]) |
|---|---|---|---|---|
| B1 | Erstgespräch Steuerberater (Rechtsform Einzelunternehmen vs. GmbH, Gewerbe, USt/OSS, Kleinunternehmerregelung, Impressumspflicht) – ich liefere die Unterlagen | Steuerberater deiner Wahl | rechtlich persönlich | ca. 150–400 € |
| B2 | Gewerbeanmeldung bzw. Gründung | USP.gv.at (Unternehmensserviceportal) / Notar bei GmbH | Identität | EU ab 0 €; GmbH deutlich mehr |
| B3 | Geschäftskonto | Bank deiner Wahl | KYC | 0–15 €/Monat |
| B4 | Zahlungsanbieter-Konto (Paddle oder Stripe) inkl. Identitätsprüfung | paddle.com / stripe.com | KYC, Vertrag | keine Fixkosten; Gebühren pro Transaktion |
| B5 | Domain registrieren + Geschäfts-E-Mail | Registrar deiner Wahl | Vertrag/Zahlung | ca. 10–20 €/Jahr Domain |
| B6 | Anthropic-Console-Konto, API-Key mit Monatslimit, Key selbst als Umgebungsvariable eintragen | console.anthropic.com → Limits; Project settings → Cloud environment | Zahlungsmittel, Vertrag | nutzungsabhängig, Limit z. B. 50 € |
| B7 | Startbudget freigeben (Empfehlung kommt aus Phase 5) | Chat | Geld | – |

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
