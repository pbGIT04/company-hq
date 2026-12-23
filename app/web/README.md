# Nennquote – Landingpage (Entwurf)

Statische Seite `index.html`. **Nicht veröffentlicht.** Livegang erst nach Gewerbe, Impressum, geprüften Rechtstexten und ausdrücklichem OK des Inhabers.

- Formular postet an `/api/audit` (Backend folgt: Double-Opt-in, dann Audit per E-Mail).
- Hosting geplant: Vercel, Domain über IONOS-DNS (siehe `/mnt/project-files/product/DOMAIN_VERCEL_ANLEITUNG.md`).

## Besucherstatistik
Vercel Web Analytics (cookielos). Jede HTML-Seite lädt im `<head>` `/_vercel/insights/script.js`; neue Seiten (auch die Generatoren in `app/studie/`) brauchen dieselben zwei Script-Zeilen. Funktioniert erst, wenn im Vercel-Projekt `company-hq-web` unter **Analytics** „Enable“ geklickt wurde. Die API-Seiten (Bestätigung, Report) sind bewusst ohne Statistik.

## Interne Links
Nach jedem Neubau einer Seite `python3 app/verlinken.py` ausführen (setzt den Block „Weiterlesen“). Neue Inhaltsseiten dort in `SEITEN` eintragen.
