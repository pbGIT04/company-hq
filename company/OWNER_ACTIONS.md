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

## Bündel D – Besucher auf die Seite bringen (17.12.2026, ca. 30 Min. gesamt)

Die Seite ist live, hat aber 0 echte Anfragen, weil noch kein Kanal Besucher bringt. Details: GROWTH_PLAN.md.

**ACTION REQUIRED – D0: API-Guthaben aufladen** (ERLEDIGT 2026-12-17 11:15 UTC, je 20 USD bei Anthropic und OpenAI; alle 3 APIs getestet)
- Warum: Seit 17.12. ca. 11:30 UTC sind die Guthaben bei Anthropic und OpenAI leer [F: API-Antwort „credit balance too low“ bzw. „insufficient_quota“]. Verbraucht hat sie zuletzt die Agentur-Studie. Neue Audit-Anfragen bleiben ohne Guthaben in der Warteschlange hängen.
- Zeit: 5 Min. · Kosten: Empfehlung je 20 USD (zusammen ca. 37 €, aus Tranche 2) · Auto-Aufladung AUS lassen
- Anleitung: 1) console.anthropic.com → Billing → Add credits → 20 USD. 2) platform.openai.com/settings/organization/billing → Add credit → 20 USD. 3) Im Chat „Guthaben da“ schreiben.
- Danach: Ich prüfe die Audit-Warteschlange, schließe die Studie ab (ca. 6 USD) und veröffentliche sie. Rest reicht für ca. 30 Audits.

**ACTION REQUIRED – D1: Google Search Console + Bing Webmaster Tools** (ERLEDIGT 2026-12-17, Sitemap eingereicht, Bing importiert)
- Warum: Ohne Anmeldung indexiert Google die neuen Ratgeber- und Studienseiten nur langsam. Bing ist zusätzlich die Suchquelle von ChatGPT, also unser eigenes GEO.
- Zeit: 10 Min. · Kosten: 0 € · Risiko: keins
- Anleitung: 1) search.google.com/search-console → Property hinzufügen → „Domain“ → nennquote.com → den angezeigten TXT-Eintrag bei IONOS unter Domain → DNS als TXT-Eintrag für @ anlegen → Bestätigen. 2) Sitemap eintragen: https://www.nennquote.com/sitemap.xml. 3) bing.com/webmasters → „Aus Google Search Console importieren“. 4) Im Chat „Search Console da“ schreiben.
- Danach: Ich werte wöchentlich Suchbegriffe und Klicks aus (falls du mir Lesezugriff gibst, sonst per Screenshot im Wochenreport).

**ACTION REQUIRED – D2: Google-Ads-Test, gestuft, max. 150 € (aus Tranche 2) – ERLEDIGT: live seit 17.12. 21:10 Wien (1 Kampagne/1 Anzeigengruppe, Details in GOOGLE_ADS_KAMPAGNE.md „Ist-Stand“); laufend: montags Screenshot der Keyword-Ansicht** – Paul hat 17.12. zugestimmt („wenn du sagst wir brauchen das“).
- Warum: Schnellster ehrlicher Test, ob Agenturen das Audit wollen. 3 Testzellen (Tool, Agentur, Vergleich) à 25 €, 5 €/Tag; Zelle ohne bestätigte Anfrage nach 25 € wird pausiert, nachgelegt nur bei ≤ 40 € je bestätigter Anfrage, hart Schluss bei 150 €.
- Zeit: ca. 15 Min. einmalig, dann montags 1 Screenshot · Kosten: max. 150 € · Risiko: Geld weg ohne Signal (begrenzt)
- Anleitung: product/ads/GOOGLE_ADS_KAMPAGNE.md, Abschnitt „Klickanleitung“ (Schritte 1–11, alle Texte zum Kopieren drin). Danach im Thread „Ads live“ schreiben.

**ACTION REQUIRED – D3: Einträge in Software-Verzeichnissen** (ERLEDIGT 17.12.: OMR Reviews eingereicht, AlternativeTo eingereicht mit Priority Review 25 USD)
- Warum: KI-Assistenten zitieren solche Verzeichnisse häufig als Quelle; Agenturen suchen dort Tools.
- Zeit: 10 Min. · Kosten: 0 € · Risiko: gering (Konto unter kontakt@nennquote.com, kein Gesicht)
- Anleitung: Konten anlegen bei OMR Reviews (omr.com/de/reviews, „Produkt eintragen“) und AlternativeTo. Texte, Logo und Kategorie liefere ich in product/verzeichnisse/ (folgt).
- Danach: Ich halte die Profile aktuell.

## Bündel E – Morgen früh (18.12.2026, ca. 20 Min., 0 €)

**ACTION REQUIRED – E1: PR 15 mergen** (1 Klick) – https://github.com/pbGIT04/company-hq/pull/15: Ratgeber „In ChatGPT gefunden werden“ (zielt auf denselben Suchbegriff wie die Ads) + Vergleichsseite um SE Visible, Rankscale, blinq erweitert.

**ACTION REQUIRED – E2: Eintrag bei Capterra** (ca. 10 Min., 0 €) – ein Eintrag erscheint auch auf GetApp und Software Advice; KI-Assistenten zitieren diese Portale oft.
- Anleitung: Google „Capterra vendor sign up“ → kostenloses Basis-Listing (kein PPC/Bezahlplan wählen) → Konto mit kontakt@nennquote.com → Texte + Logo aus product/verzeichnisse/PROFILTEXTE.md → Kategorie „SEO Software“ bzw. „AI visibility“. Im Thread „Capterra drin“ schreiben.

**ACTION REQUIRED – E3: Eintrag bei SaaSHub** (ca. 5 Min., 0 €) – saashub.com → „Submit a product“ → gleiche Texte; als Alternativen Peec AI, Otterly.AI, Profound angeben.

## Bündel F – Search Console (28.12.2026, ca. 5 Min., 0 €)

**ACTION REQUIRED – F1: Indexierung prüfen und beantragen** – Warum: Unsere Websuche findet keine Seite von nennquote.com; nur die Search Console zeigt, ob Google sie aufgenommen hat.
1. https://search.google.com/search-console/index?resource_id=sc-domain:nennquote.com öffnen, Screenshot in den Thread „Täglicher Arbeitstermin“ vom 28.12. schicken.
2. Oben im Suchfeld nacheinander einfügen, Enter, dann „Indexierung beantragen“ (nur wenn dort „URL ist nicht auf Google“ steht): https://www.nennquote.com/ · https://www.nennquote.com/ratgeber/geo-tools-vergleich · https://www.nennquote.com/studie/ki-empfehlungen-hr-software · https://www.nennquote.com/geo-agenturen
- Danach: Claude wertet den Bericht aus und behebt gemeldete Ursachen.

## Danach – laufend (15–30 Min./Woche)
Wochenreport lesen, gebündelte Freigaben erteilen.

## Erledigt
| # | Datum | Notiz |
|---|---|---|
| A1 | 2026-12-14 | GitHub verbunden, geprüft (Login pbGIT04) |
| A2 | 2026-12-14 | Plan: Claude Pro |
| A3 | 2026-12-14 | Repo pbgit04/company-hq angelegt, Claude-App installiert, geprüft |
