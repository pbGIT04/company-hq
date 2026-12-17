# Nennquote-Studie „Welche Agenturen empfehlen KI-Assistenten?“

- `studie.py <raw.json>` misst 8 Städte × 4 Fragen × 3 Assistenten × 4 Läufe (384 Abfragen, ca. 5–8 USD). `--retry` wiederholt Fehlläufe.
- `analyse.py <raw.json> <summary.json> <app/web/studie/agenturen-ki-empfehlungen.html>` führt Namensvarianten zusammen (Claude Sonnet), filtert Nicht-Agenturen und erzeugt die Seite.
- Rohdaten: `/mnt/project-files/research/studie_agenturen/`.
- Seite erst veröffentlichen, wenn alle Städte vollständig gemessen sind (sonst verzerrt). Danach Links in index.html, sitemap.xml, llms.txt, Ratgeber-Navigation ergänzen.
