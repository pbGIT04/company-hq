"""Erzeugt je Stadt eine Detailseite aus den Studiendaten (keine API-Aufrufe).
Nutzung: python3 stadtseiten.py <raw.json> <summary.json> <ausgabeordner>"""
import json, sys, os, collections, html, urllib.parse

ENG = ["ChatGPT (API)", "Perplexity (API)", "Claude (API)"]
SHORT = {"ChatGPT (API)": "ChatGPT", "Perplexity (API)": "Perplexity", "Claude (API)": "Claude"}
TOPIC = ["Online-Marketing-Agentur", "SEO-Agentur", "Google Ads & Social Media für kleine Unternehmen", "Webagentur für den Mittelstand"]
e = html.escape


def slug(city):
    return "ki-agentur-empfehlungen-" + city.lower().replace("ü", "ue").replace("ö", "oe").replace("ä", "ae")


def pct(x):
    return "–" if x is None else f"{round(x * 100)} %"


def domain(u):
    h = urllib.parse.urlparse(u).hostname or ""
    return h[4:] if h.startswith("www.") else h


def top(cnt, k):
    """Deterministisch: nach Häufigkeit, bei Gleichstand nach Name."""
    return sorted(cnt.items(), key=lambda t: (-t[1], t[0].lower()))[:k]


def city_page(c, rs, s, allc):
    city, cm = c["city"], c["canon"]
    ans = [(r, {cm.get(b) for b in r["brands"]} - {None}) for r in rs]
    # pro Frage Top 5
    qblocks = []
    for qi, topic in enumerate(TOPIC):
        sub = [a for r, a in ans if r["q"] == qi]
        if not sub:
            continue
        cnt = collections.Counter(x for a in sub for x in a)
        none = sum(1 for a in sub if not a)
        li = "".join(f"<li>{e(n)}: {k} von {len(sub)} Antworten</li>" for n, k in top(cnt, 5))
        qblocks.append(f'<h3>{e(topic)}</h3><p class="meta">Frage: „{e(s["questions"][qi].format(c=city))}“ · {len(sub)} Antworten'
                       + (f", davon {none} ohne konkrete Agentur" if none else "") + f'</p><ol>{li}</ol>')
    # pro Assistent Top 3
    eng_rows = []
    for en in ENG:
        sub = [a for r, a in ans if r["engine"] == en]
        cnt = collections.Counter(x for a in sub for x in a)
        top3 = ", ".join(f"{e(n)} ({pct(k / len(sub))})" for n, k in top(cnt, 3)) if sub else "–"
        eng_rows.append(f"<tr><td>{SHORT[en]}</td><td class='n'>{len(sub)}</td><td class='n'>{len(cnt)}</td><td>{top3}</td></tr>")
    # alle genannten Agenturen
    allcnt = collections.Counter(x for _, a in ans for x in a)
    all_list = ", ".join(f"{e(n)} ({k})" for n, k in sorted(allcnt.items(), key=lambda t: (-t[1], t[0].lower())))
    rows = "".join(
        f'<tr><td>{i+1}</td><td>{e(t["name"])}</td><td class="n">{pct(t["share"])}</td>'
        + "".join(f'<td class="n">{pct(v)}</td>' for v in t["by_engine"].values()) + "</tr>"
        for i, t in enumerate(c["top"][:10]))
    doms = "".join(f"<li>{e(d['domain'])}: in {pct(d['share'])} der Antworten zitiert</li>" for d in c["top_domains"])
    ov = c["top5_overlap"]
    others = " · ".join(f'<a href="/studie/{slug(o["city"])}">{e(o["city"])}</a>' for o in allc if o["city"] != city)
    top1 = c["top"][0]
    url = f"https://www.nennquote.com/studie/{slug(city)}"
    title = f"Welche Agentur in {city} empfiehlt ChatGPT? KI-Studie Dezember 2026"
    desc = (f"Wir haben ChatGPT, Perplexity und Claude {c['answers']}-mal nach Marketing-, SEO- und Webagenturen in {city} gefragt. "
            f"{c['distinct_agencies']} Agenturen wurden genannt, die häufigste in {pct(top1['share'])} der Antworten. Alle Ergebnisse und Quellen.")
    faq = [
        (f"Welche Agentur in {city} empfiehlt ChatGPT?", f"Es gibt keine feste Empfehlung. In unserer Messung (Dezember 2026) wurde {top1['name']} über alle drei Assistenten am häufigsten genannt, aber nur in {pct(top1['share'])} der Antworten. Insgesamt kamen {c['distinct_agencies']} verschiedene Agenturen vor."),
        ("Ist das ein Ranking der besten Agenturen?", "Nein. Gemessen wurde nur, wie oft KI-Assistenten eine Agentur nennen. Über die Qualität sagt das nichts aus."),
        (f"Wie wird meine Agentur in {city} von KI-Assistenten genannt?", "Die Assistenten stützen sich auf das, was sie bei ihrer Websuche finden: Verzeichnisse, Bestenlisten, Bewertungsportale und die eigene Website. Präsenz dort und klare Angaben zu Leistung und Ort erhöhen die Chance. Ob es wirkt, zeigt nur eine wiederholte Messung."),
    ]
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)
    art_ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": title, "inLanguage": "de",
                         "datePublished": "2026-12-17", "dateModified": "2026-12-17",
                         "author": {"@type": "Organization", "name": "Nennquote", "url": "https://www.nennquote.com/"},
                         "publisher": {"@type": "Organization", "name": "Nennquote"}, "mainEntityOfPage": url}, ensure_ascii=False)
    src = "stadt-" + slug(city).rsplit("-", 1)[1]
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} – Nennquote</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="article"><meta property="og:url" content="{url}">
<link rel="stylesheet" href="/assets/content.css">
<script type="application/ld+json">{art_ld}</script>
<script type="application/ld+json">{faq_ld}</script>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script>
</head><body>
<header><div class="w"><a class="logo" href="/">Nenn<span>quote</span></a>
<nav><a href="/studie/agenturen-ki-empfehlungen">Studie</a><a href="/ratgeber/ki-sichtbarkeit-messen">Ratgeber</a><a href="/#preise">Preise</a><a href="/?src={src}#audit">Gratis-Audit</a></nav></div></header>
<article class="w">
<p class="kicker">Nennquote-Studie · {e(city)} · Dezember 2026</p>
<h1>Welche Agentur in {e(city)} empfehlen ChatGPT, Perplexity und Claude?</h1>
<p class="lead">Wir haben die drei KI-Assistenten {c["answers"]}-mal gefragt, welche Marketing-, SEO- oder Webagentur in {e(city)} sie empfehlen. Genannt wurden {c["distinct_agencies"]} verschiedene Agenturen. Hier sind alle Ergebnisse für {e(city)}, je Frage und je Assistent, mit den Quellen, auf die sich die Antworten stützen.</p>
<p class="meta">Stand: 17. Dezember 2026 · Teil der Studie <a href="/studie/agenturen-ki-empfehlungen">„Welche Agenturen empfehlen KI-Assistenten?“</a> (8 Städte) · keine Bewertung der Qualität einer Agentur</p>

<h2>{e(city)} in Zahlen</h2>
<ul>
<li><b>{c["answers"]} Antworten</b> ausgewertet, im Schnitt {str(round(c["avg_agencies_per_answer"], 1)).replace(".", ",")} Agenturen pro Antwort</li>
<li><b>{pct(c["answers_without_agency"])} der Antworten nannten gar keine konkrete Agentur</b>, sondern nur Tipps oder Verzeichnisse</li>
<li>Meistgenannt: <b>{e(top1["name"])}</b> in {pct(top1["share"])} der Antworten</li>
<li>Einigkeit der Assistenten (Überschneidung der Top 5): ChatGPT/Perplexity {pct(ov.get("ChatGPT/Perplexity"))}, ChatGPT/Claude {pct(ov.get("ChatGPT/Claude"))}, Perplexity/Claude {pct(ov.get("Perplexity/Claude"))}</li>
</ul>

<h2>Die meistgenannten Agenturen in {e(city)}</h2>
<div style="overflow-x:auto"><table><tr><th>#</th><th>Agentur</th><th>Nennquote gesamt</th><th>ChatGPT</th><th>Perplexity</th><th>Claude</th></tr>{rows}</table></div>
<p class="meta">Nennquote = Anteil der Antworten, in denen die Agentur vorkommt. Je Assistent rund 16 Antworten, daher schwanken Einzelwerte stark.</p>

<h2>Ergebnisse je Frage</h2>
{"".join(qblocks)}

<h2>Jeder Assistent empfiehlt andere Agenturen</h2>
<div style="overflow-x:auto"><table><tr><th>Assistent</th><th>Antworten</th><th>verschiedene Agenturen</th><th>Top 3</th></tr>{"".join(eng_rows)}</table></div>

<h2>Diese Quellen nutzen die Assistenten für {e(city)}</h2>
<ul>{doms}</ul>
<p>Wer in {e(city)} von KI-Assistenten genannt werden will, sollte auf diesen Seiten gut vertreten sein. Die Liste ist zugleich ein Arbeitsplan für Agenturen, die GEO (Generative Engine Optimization) für Kunden anbieten.</p>

<div class="cta"><h2>Wie oft nennt die KI Ihre Agentur, oder Ihre Kunden?</h2><p>Eine solche Messung für eine Marke Ihrer Wahl: 10 Kundenfragen an ChatGPT und Perplexity, mehrere Läufe, mit Wettbewerbern und zitierten Quellen. Kostenlos und unverbindlich.</p><a class="btn" href="/?src={src}#audit">Gratis-Audit anfordern</a> <a href="/beispiel-audit" style="margin-left:14px">Beispiel-Report ansehen</a></div>

<h2>Alle genannten Agenturen in {e(city)}</h2>
<p>Ihre Agentur fehlt oder soll öfter genannt werden? <a href="/geo-agenturen#eintragen">Kostenlos ins Verzeichnis der GEO-Agenturen eintragen</a> und ein KI-Audit der eigenen Agentur erhalten.</p>
<p class="meta">Anzahl der Antworten mit Nennung in Klammern: {all_list}</p>

<h2>Häufige Fragen</h2>
{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)}

<h2>Methodik</h2>
<p>{len(s["questions"])} Fragen auf Deutsch, je {s["runs"]} Läufe auf ChatGPT (OpenAI gpt-5.4-mini mit Websuche), Perplexity (Agent API) und Claude (Haiku 5.5 mit Websuche), über die offiziellen Schnittstellen. Namen per KI extrahiert, Schreibvarianten zusammengeführt, Plattformen und Verzeichnisse herausgefiltert. Antworten der Schnittstellen weichen von den Apps teilweise ab (<a href="/ratgeber/ki-sichtbarkeit-messen">mehr dazu</a>). Momentaufnahme mit Zufallsschwankung. Agentur fehlt oder falsch geschrieben? kontakt@nennquote.com</p>
<p>Weitere Städte: {others}</p>
</article>
<footer><div class="w">© Nennquote · <a href="/impressum">Impressum</a> · <a href="/datenschutz">Datenschutz</a></div></footer>
</body></html>'''


if __name__ == "__main__":
    raw = json.load(open(sys.argv[1]))
    s = json.load(open(sys.argv[2]))
    res = [r for r in raw["results"] if "error" not in r]
    os.makedirs(sys.argv[3], exist_ok=True)
    for c in s["cities"]:
        rs = [r for r in res if r["city"] == c["city"]]
        open(os.path.join(sys.argv[3], slug(c["city"]) + ".html"), "w").write(city_page(c, rs, s, s["cities"]))
        print(slug(c["city"]))
