# GEO-Agenturverzeichnis (/geo-agenturen)

Agenturen tragen sich über das Formular auf /geo-agenturen ein (POST /api/audit mit `listing=1`, Double-Opt-in).
Nach Bestätigung: Audit der eigenen Agentur wie jedes Audit, Antrag in Redis `dir:applications` (Hash, Schlüssel = E-Mail), Hinweis-Mail an kontakt@nennquote.com.

Freigabe (Claude): Antrag prüfen (Website erreichbar, echte Agentur im DACH-Raum, Leistungen plausibel, kein Spam),
Eintrag in `agenturen.json` ergänzen, `python3 render.py`, PR. Abgelehnte/erledigte Anträge mit `HDEL dir:applications <email>` entfernen.
Keine Rangfolge, keine Bewertungen, keine bezahlten Plätze. Löschwunsch per Mail → Eintrag entfernen.

## Interne Links
Nach jedem Neubau einer Seite `python3 app/verlinken.py` ausführen (setzt den Block „Weiterlesen“). Neue Inhaltsseiten dort in `SEITEN` eintragen.
