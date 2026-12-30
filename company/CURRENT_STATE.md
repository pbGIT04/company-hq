# CURRENT_STATE

Zuletzt aktualisiert: 2026-12-30 08:15 Wien · von: Täglicher Arbeitstermin (AU-007)

## Phase
**Nennquote ist live** (www.nennquote.com seit 14.12.): Warteliste + kostenloses KI-Sichtbarkeits-Audit, nichts wird verkauft. Jetzt: **Nachfrage erzeugen** ohne Kaltakquise (GROWTH_PLAN.md). Zweites Standbein im Test: KI-Branchenreports (T-019). Gewerbe/Stripe erst bei 5 bis 10 ernsthaften Agenturen.

## Zahlen
| Kennzahl | Wert |
|---|---|
| Umsatz gesamt | 0 € |
| Zahlende Kunden | 0 |
| Echte Audit-Anfragen / Warteliste / Verzeichnis-Anträge | 0 / 0 / 0 (Redis, 30.12.) |
| Formular gesehen (Zähler seit 22.12.) | 0 echte; der eine Eintrag vom 23.12. „direkt“ ist ein eigener Test |

## Engpass
Besucher, nicht das Formular: Formular, Zähler und Seiten funktionieren (25.12. live mit Testadresse getestet, Hauptformular von Absenden bis Warteschlange), aber fast niemand kommt bis dorthin.

## Erledigt
- 14. bis 17.12.: Website, Double-Opt-in, Audit-Worker (AU-006), Ratgeber, Agentur-Studie + 8 Stadtseiten, Search Console/Bing, OMR + AlternativeTo eingereicht
- 22.12.: Formular-Trichter (PR 16), GEO-Agenturverzeichnis (PR 17), Audit-Worker ohne Claude (PR 18), HR-Software-Studie (PR 19)
- 23.12.: Inhaltsseiten untereinander verlinkt, HR-Studie von Startseite erreichbar (PR 20, live geprüft)

- 24.12.: Audit-Zusagen auf Website und in Mails nennen nur noch ChatGPT + Perplexity (PR 22, live geprüft); Anzeigentexte im Ads-Plan angepasst
- 25.12.: Live-Selbsttest bestanden (T-022): Hauptformular, Bestätigung, Audit-Warteschlange, Wartelisten-Button; Verzeichnis-Formular bis zum Absenden. Alle 18 Seiten der Sitemap erreichbar, nicht für Google gesperrt, keine toten internen Links. Testdaten entfernt. Nicht getestet: Ankunft der Mail in einem echten Postfach, Audit-Erstellung.

- 28.12.: Auffindbarkeit geprüft (T-023): Startseite, HR-Studie und Tool-Vergleich antworten auf die Kennungen von Google, Bing, ChatGPT-Suche und Perplexity mit 200. Unsere Websuche findet trotzdem keine einzige Seite von nennquote.com. Ob Google sie aufgenommen hat, ist damit nicht bewiesen, das zeigt nur die Search Console.
- 29.12.: Technische Suchmaschinen-Prüfung ohne Fehler: alle 18 Sitemap-Seiten antworten mit 200, 16 Inhaltsseiten mit passender Canonical-Adresse, eigenem Titel und einer H1; Weiterleitungen (ohne www, http, .html) führen zur richtigen Adresse. Nichts geändert, weil nichts zu beheben war. Weitere Schritte hängen am Search-Console-Screenshot.
- 30.12.: Kein neuer Schritt. Keine Anfragen, keine neuen Formularaufrufe, 4 Hauptseiten antworten mit 200, keine offenen Pull Requests; Search-Console-Screenshot steht noch aus.

## Wartet auf Paul
- Search Console: Screenshot „Seiten“ + Indexierung für 4 Seiten beantragen (OWNER_ACTIONS Bündel F, 28.12.)
- Anzahl Vormerkungen HR-Report im IONOS-Postfach (Bitte im Wochenreport 28.12.)
- 07.01.2027: Ads-Neustart (Anleitung kommt per Erinnerung)

## Bekannte Probleme
- Anthropic-API lehnt den Projektschlüssel aus Cloud-Sitzungen ab (403, auch 23.12.). Audits laufen nur mit ChatGPT + Perplexity, Website und Mails sagen das seit 24.12. auch so. Die Anzeige in Google Ads nennt Claude noch, bis Paul am 07.01. Schritt 4 der Neustart-Anleitung macht. Datenschutzerklärung nennt Anthropic weiter (Rechtstext, unverändert).
- api.indexnow.org und bing.com sind aus Cloud-Sitzungen gesperrt; IndexNow-Meldung daher nicht möglich.

## Nächster Schritt
0. Screenshot der Search Console auswerten: Seiten nicht indexiert → Ursache laut Bericht beheben, bevor neue Inhalte entstehen
1. 07.01.: Ads-Neustart inkl. korrigierter Anzeigentexte
2. Ab 12.01. Trichter und Suchdaten auswerten
