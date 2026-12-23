# KI-Branchenreports

Zweites Angebot neben den Agentur-Reports: je Branche ein Report darüber, welche Anbieter ChatGPT und Perplexity empfehlen. Die Kurzfassung (Top 5 je Segment) steht öffentlich auf der Website, der vollständige Report ist das geplante Produkt.

1. `python3 messen.py hr-software.json <raw.json>`: 16 Fragen × 2 Assistenten × 6 Läufe. Bei Fehlern oder Abbruch einfach erneut starten.
2. `python3 auswerten.py <raw.json> hr-software.canon.json <summary.json> <report.html> ../web/studie/ki-empfehlungen-hr-software.html`. Bricht ab, solange gefundene Namen in `canon.json` fehlen. Die Zuordnung wird von Hand geprüft, `null` heißt „kein Anbieter“.
   Danach `python3 ../verlinken.py`, sonst fehlt der Block „Weiterlesen“. `preis_netto` in der Branchendatei blendet die unverbindliche Vormerkung ein; Preisänderungen gibt Paul frei.
3. `report.html` im Browser als PDF drucken (A4, Hintergrundgrafiken an).

Neue Branche: beide JSON-Dateien kopieren und anpassen, `texte` in canon.json erst nach der Auswertung schreiben. Die Einleitung in `page()` nennt HR-Themen und muss dann ebenfalls angepasst werden. Seite danach in sitemap.xml und llms.txt eintragen.

Claude fehlt als dritter Assistent, weil die Anthropic-API den Projektschlüssel aus den Cloud-Sitzungen ablehnt (Stand 22.12.2026).
Rohdaten: `/mnt/project-files/research/branchen_hr/`.

## Interne Links
Nach jedem Neubau einer Seite `python3 app/verlinken.py` ausführen (setzt den Block „Weiterlesen“). Neue Inhaltsseiten dort in `SEITEN` eintragen.
