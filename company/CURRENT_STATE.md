# CURRENT_STATE

Zuletzt aktualisiert: 2026-12-14 18:00 UTC · von: Research/CEO-Thread

## Phase
Geschäftsmodell gewählt: **Nennquote**, ein GEO-Reporting für Agenturen (siehe /mnt/project-files/research/06_ENTSCHEIDUNG.md). Gate 0 bestanden (knapp). Jetzt: Vorbereitung von Landingpage und Vorverkauf (V2).

## Zahlen
| Kennzahl | Wert |
|---|---|
| Umsatz gesamt | 0 € |
| Kosten gesamt (zusätzlich zum Claude-Abo) | ca. 6 USD API-Verbrauch + Domain (IONOS, Betrag offen) |
| Gewinn gesamt | negativ, ca. −20 € |
| Freigegebenes Budget | 60 € (Gate 0) + bis 2.000 € schrittweise |
| Zahlende Kunden | 0 |

## Erledigt
- Recherche, 44 Ideen, Entscheidung, Finanzmodell, Validierungsplan: /mnt/project-files/research/
- Gate 0: Messtest (480 Abfragen) + Handvergleich ChatGPT, AGB-Prüfung → bestanden
- Name Nennquote, Domain gekauft (IONOS), Landingpage-Entwurf, Gratis-Audit (funktioniert), Rechtstexte-Entwürfe
- Code im Repo: app/web, app/audit (Branch claude/nennquote-web)

## Blocker / wartet auf Paul (OWNER_ACTIONS Bündel B)
- WKO-Gründerservice, Gewerbeanmeldung, Stripe, Vercel-Konto, Prüfung der Rechtstexte
- Veröffentlichung erst nach Gewerbe, Impressum und geprüften Rechtstexten **und** ausdrücklichem Ok von Paul

## Nächster Schritt
1. Audit-Backend (Formular → Double-Opt-in → Audit-Mail) im Testmodus bauen
2. Stripe-Checkout (Testmodus) für Gründungsagenturen
3. Nach Pauls Ok: Vercel-Projekt, DNS laut product/DOMAIN_VERCEL_ANLEITUNG.md, Launch
