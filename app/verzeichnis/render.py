"""Schreibt die geprüften Einträge aus agenturen.json in app/web/geo-agenturen.html (zwischen den LISTE-Markern).
Eintrag: {"name": "...", "url": "https://...", "city": "Wien", "services": ["GEO / KI-Sichtbarkeit", "SEO"], "added": "2027-01-07"}
Nutzung: python3 render.py"""
import json, html, os, re, collections

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "..", "web", "geo-agenturen.html")
e = html.escape


def render(entries):
    if not entries:
        return ('<p class="meta">Das Verzeichnis ist neu (Dezember 2026). Die ersten Einträge werden nach Prüfung hier veröffentlicht. '
                'Tragen Sie Ihre Agentur jetzt ein, um von Anfang an dabei zu sein.</p>')
    by_city = collections.defaultdict(list)
    for x in entries:
        by_city[x["city"]].append(x)
    out = []
    for city in sorted(by_city):
        rows = "".join(
            f'<tr><td><a href="{e(x["url"])}" rel="nofollow noopener" target="_blank">{e(x["name"])}</a></td><td>{e(", ".join(x.get("services", [])))}</td></tr>'
            for x in sorted(by_city[city], key=lambda x: x["name"].lower()))
        out.append(f'<h3>{e(city)}</h3><div style="overflow-x:auto"><table><tr><th>Agentur</th><th>Leistungen</th></tr>{rows}</table></div>')
    return "\n".join(out)


if __name__ == "__main__":
    entries = json.load(open(os.path.join(HERE, "agenturen.json")))
    s = open(PAGE).read()
    s = re.sub(r"<!--LISTE-->.*?<!--/LISTE-->", "<!--LISTE-->" + render(entries) + "<!--/LISTE-->", s, flags=re.S)
    open(PAGE, "w").write(s)
    print(len(entries), "Einträge")
