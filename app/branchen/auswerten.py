"""Nennquote-Branchenreport, Schritt 2: Auswertung, Report (Druck-HTML) und öffentliche Kurzfassung.
Nutzung: python3 auswerten.py <raw.json> <canon.json> <summary.json> <report.html> <kurzfassung.html>
canon.json ordnet jedem gefundenen Namen den Anbieter zu (null = kein Anbieter). Unbekannte Namen brechen den Lauf ab."""
import collections, html, json, math, sys, urllib.parse

e = html.escape
SHORT = {"ChatGPT (API)": "ChatGPT", "Perplexity (API)": "Perplexity"}


def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    m, h = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0, m - h), min(1, m + h)


def domain(u):
    try:
        h = urllib.parse.urlparse(u).hostname or ""
    except ValueError:
        return ""
    return h.removeprefix("www.")


def pct(x):
    return f"{round(x * 100)} %"


def de(x):
    return str(round(x, 1)).replace(".", ",")


def ranked(cnt):
    return sorted(cnt.items(), key=lambda t: (-t[1], t[0].lower()))


def analyse(raw, canon):
    ok = [r for r in raw["results"] if "error" not in r]
    unknown = sorted({b for r in ok for b in r["brands"]} - set(canon))
    if unknown:
        sys.exit("Nicht zugeordnete Namen in canon.json ergänzen:\n" + json.dumps(unknown, ensure_ascii=False))
    for r in ok:
        r["vendors"] = {canon[b] for b in r["brands"]} - {None}
        # Anbieter, die schon in der Frage stehen, zählen bei dieser Frage nicht (config "in_frage_genannt")
        r["skip"] = set(raw["config"].get("in_frage_genannt", {}).get(r["segment"], {}).get(str(r["q"]), []))
        r["vendors"] -= r["skip"]
        r["domains"] = {d for d in map(domain, r["urls"]) if "." in d}
    out = {"title": raw["config"]["title"], "slug": raw["config"]["slug"], "measured": raw["measured"], "runs": raw["config"]["runs"], "ausnahme": raw["config"].get("ausnahme", "Sie nennen keinen Anbieter. "),
           "answers": len(ok), "queries": len(raw["results"]), "vendors": len({v for r in ok for v in r["vendors"]}), "segments": []}
    for seg, questions in raw["config"]["segments"].items():
        rs = [r for r in ok if r["segment"] == seg]
        n = len(rs)
        cnt = collections.Counter(v for r in rs for v in r["vendors"])
        eng = {s: [r for r in rs if r["engine"] == k] for k, s in SHORT.items()}
        vendors = []
        for v, k in ranked(cnt):
            basis = [r for r in rs if v not in r["skip"]]
            lo, hi = wilson(k, len(basis))
            vendors.append({"name": v, "k": k, "n": len(basis), "share": k / len(basis), "lo": lo, "hi": hi,
                            "engine": {s: sum(v in r["vendors"] for r in x) / sum(v not in r["skip"] for r in x) for s, x in eng.items()},
                            "q": [sum(v in r["vendors"] for r in rs if r["q"] == i) / max(1, sum(r["q"] == i for r in rs)) for i in range(len(questions))]})
        vendors.sort(key=lambda v: (-v["share"], v["name"].lower()))
        # Nur ChatGPT liefert über die Schnittstelle Links je Antwort
        dom = collections.Counter(d for r in eng["ChatGPT"] for d in r["domains"])
        out["segments"].append({
            "name": seg, "questions": questions, "answers": n, "per_answer": sum(cnt.values()) / n, "vendors": vendors,
            "domains": [{"domain": d, "k": k, "share": k / len(eng["ChatGPT"])} for d, k in ranked(dom)],
            "top5_shared": len({v for v, _ in ranked(collections.Counter(v for r in eng["ChatGPT"] for v in r["vendors"]))[:5]}
                               & {v for v, _ in ranked(collections.Counter(v for r in eng["Perplexity"] for v in r["vendors"]))[:5]})})
    return out


def bar(v):
    """Balken mit Schwankungsbereich, Skala 0 bis 100 %."""
    return (f'<span class="track"><span class="fill" style="width:{v["share"]*100:.1f}%"></span>'
            f'<span class="ci" style="left:{v["lo"]*100:.1f}%;width:{(v["hi"]-v["lo"])*100:.1f}%"></span></span>')


METHOD = ("Alle Fragen sind auf Deutsch gestellt. {ausnahme}Jede Frage ging {runs}-mal an ChatGPT (OpenAI gpt-5.4-mini mit Websuche) "
          "und {runs}-mal an Perplexity (Agent API), jeweils über die offizielle Schnittstelle. Anbieternamen wurden per KI aus den Antworten gelesen, "
          "Schreibvarianten und Produkte desselben Anbieters danach zusammengeführt. Allgemeine Werkzeuge wie Gmail, Trello oder Zapier zählen nicht als Anbieter. Die Nennquote ist der Anteil der Antworten, in denen ein Anbieter als Lösung genannt wird. Bloße Erwähnungen, etwa als Schnittstelle, zählen nicht.")
LIMITS = ("Antworten über die Schnittstellen weichen von den Apps ab: In unserem Vergleich vom Dezember 2026 fanden sich 58 bis 65 % der Marken aus der "
          "ChatGPT-App auch in den API-Antworten. Die Werte sind eine Momentaufnahme. Kleine Unterschiede zwischen zwei Anbietern sind nicht belastbar. "
          "Der Report misst Nennungen und sagt nichts über die Qualität einer Software.")

REPORT_CSS = """@page{size:A4;margin:17mm 16mm}*{box-sizing:border-box}body{margin:0;font:10.3pt/1.5 'Liberation Sans',Arial,sans-serif;color:#14202b}
h1{font-size:32pt;line-height:1.1;letter-spacing:-.02em;margin:0 0 5mm}h2{font-size:18pt;margin:0 0 3mm;letter-spacing:-.01em}h3{font-size:11.5pt;margin:6mm 0 2mm;break-after:avoid}
p{margin:0 0 3mm}.mut{color:#5b6875}.cover{height:255mm;display:flex;flex-direction:column;justify-content:space-between}.logo{font-size:15pt;font-weight:700}.logo span{color:#1f6f5c}
section{break-before:page}table{border-collapse:collapse;width:100%;font-size:9pt}th{text-align:left;color:#5b6875;font-weight:600;border-bottom:1.2pt solid #14202b;padding:1.4mm 1.5mm;vertical-align:bottom}
td{border-bottom:.5pt solid #dcd9d1;padding:1.35mm 1.5mm;vertical-align:middle}tr{break-inside:avoid}.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.track{display:block;position:relative;height:3.4mm;width:52mm;background:#efede7}.fill{position:absolute;inset:0 auto 0 0;background:#1f6f5c}.ci{position:absolute;top:1.4mm;height:.6mm;background:#14202b}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;border-top:1.2pt solid #14202b;padding-top:4mm}.facts b{display:block;font-size:20pt;line-height:1.15}li{margin-bottom:1.8mm}ul,ol{margin:0 0 3mm;padding-left:5mm}"""


def report(s, notes):
    facts = [(s["answers"], "ausgewertete KI-Antworten"), (s["vendors"], "genannte Anbieter"), (sum(len(g["questions"]) for g in s["segments"]), "Kundenfragen"), (len(s["segments"]), "Segmente")]
    d = ".".join(reversed(s["measured"].split("-")))
    o = [f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>KI-Branchenreport {e(s["title"])}</title><style>{REPORT_CSS}</style></head><body>',
         f'<div class="cover"><div class="logo">Nenn<span>quote</span></div><div><h1>KI-Branchenreport<br>{e(s["title"])} Deutschland</h1>'
         f'<p style="font-size:14pt;max-width:150mm">Welche Anbieter ChatGPT und Perplexity empfehlen, wenn Unternehmen nach Software fragen, und auf welche Quellen sie sich stützen.</p></div>'
         f'<div><div class="facts">{"".join(f"<div><b>{a}</b>{e(b)}</div>" for a, b in facts)}</div><p class="mut" style="margin-top:8mm">Messung vom {d} · Musterausgabe</p></div></div>',
         f'<section><h2>Die wichtigsten Ergebnisse</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in notes["findings"])}</ul><h3>Anbieter mit der höchsten Nennquote je Segment</h3><table><tr><th>Segment</th><th>Platz 1</th><th>Platz 2</th><th>Platz 3</th></tr>'
         + "".join(f'<tr><td><b>{e(g["name"])}</b></td>' + "".join(f'<td>{e(v["name"])} ({pct(v["share"])})</td>' for v in g["vendors"][:3]) + "</tr>" for g in s["segments"])
         + f'</table><h3>Was Anbieter daraus ableiten können</h3><ol>{"".join(f"<li>{e(x)}</li>" for x in notes["actions"])}</ol></section>']
    for g in s["segments"]:
        shown = [v for v in g["vendors"] if v["k"] >= 2][:15]
        o.append(f'<section><h2>{e(g["name"])}</h2><p class="mut">{g["answers"]} Antworten · {len(g["vendors"])} Anbieter · im Schnitt {de(g["per_answer"])} Anbieter pro Antwort · {g["top5_shared"]} gemeinsame Anbieter in den Top 5 beider Assistenten</p>'
                 '<table><tr><th></th><th>Anbieter</th><th>Nennquote mit Schwankungsbereich</th><th class="n">gesamt</th><th class="n">ChatGPT</th><th class="n">Perplexity</th></tr>'
                 + "".join(f'<tr><td class="n">{i}</td><td>{e(v["name"])}</td><td>{bar(v)}</td><td class="n"><b>{pct(v["share"])}</b></td><td class="n">{pct(v["engine"]["ChatGPT"])}</td><td class="n">{pct(v["engine"]["Perplexity"])}</td></tr>' for i, v in enumerate(shown, 1))
                 + '</table><p class="mut" style="font-size:8.5pt;margin-top:2mm">Die schwarze Linie zeigt den ungefähren 95-%-Schwankungsbereich (Wilson-Intervall). Überlappen sich die Linien zweier Anbieter, ist ihre Reihenfolge nicht gesichert.</p></section>')
        q = "".join(f'<tr><td>{e(t)}</td><td>{", ".join(f"{e(v["name"])} {pct(v["q"][i])}" for v in sorted(g["vendors"], key=lambda v: (-v["q"][i], v["name"].lower()))[:5] if v["q"][i] > 0)}</td></tr>' for i, t in enumerate(g["questions"]))
        o.append(f'<section><h2>{e(g["name"])}: Fragen und Quellen</h2><h3 style="margin-top:0">Wer bei welcher Frage genannt wird</h3><table><tr><th style="width:45%">Frage</th><th>Meistgenannt</th></tr>{q}</table>'
                 f'<h3>Meistzitierte Websites in ChatGPT-Antworten</h3><table><tr><th>Website</th><th class="n">in Antworten</th><th class="n">Anteil</th></tr>{"".join(f"<tr><td>{e(x["domain"])}</td><td class=n>{x["k"]}</td><td class=n>{pct(x["share"])}</td></tr>" for x in g["domains"][:12])}</table></section>')
    o.append('<section><h2>Alle genannten Anbieter</h2><p class="mut">Zahl der Antworten je Segment</p>' + "".join(
        f'<h3>{e(g["name"])}</h3><p>{", ".join(f"{e(v["name"])} ({v["k"]})" for v in g["vendors"])}</p>' for g in s["segments"]) + "</section>")
    o.append(f'<section><h2>Methodik und Grenzen</h2><p>{e(METHOD.format(runs=s["runs"], ausnahme=s["ausnahme"]))}</p><p>Ausgewertet wurden {s["answers"]} von {s["queries"]} Abfragen vom {d}.</p><p>{e(LIMITS)}</p>'
             '<p>Die Schwankungsbereiche behandeln alle Antworten als unabhängig. Antworten auf dieselbe Frage ähneln sich aber, die tatsächliche Unsicherheit ist deshalb eher größer.</p>'
             '<p>Als Quelle zählt eine Website, wenn ChatGPT sie in der Antwort verlinkt. Perplexity gab über die Schnittstelle keine auswertbaren Links aus.</p>'
             '<p class="mut">Nennquote · nennquote.com · kontakt@nennquote.com<br>Marken gehören ihren Inhabern. Es besteht keine Verbindung zu den genannten Anbietern.</p></section></body></html>')
    return "\n".join(o)


def offer(s, preis):
    """Unverbindliche Vormerkung per E-Mail. Kein Verkauf: Preis und Hinweis nur nach Freigabe durch Paul ändern."""
    if not preis:
        return ""
    q = urllib.parse.quote
    subject = f"Vormerkung KI-Branchenreport {s['title']}"
    body = (f"Guten Tag,\r\n\r\nbitte merken Sie uns unverbindlich für den vollständigen KI-Branchenreport {s['title']} vor ({preis} € netto).\r\n\r\n"
            "Unternehmen:\r\nProdukt:\r\n")
    return (f'<div class="cta" id="vollreport"><h2>Der vollständige Report: {preis}&nbsp;€ netto</h2>'
            f'<p>Bis zu 15 Anbieter je Segment mit Schwankungsbereich, die Ergebnisse zu allen {sum(len(g["questions"]) for g in s["segments"])} Fragen, die meistzitierten Websites und die Liste aller {s["vendors"]} genannten Anbieter. 12 Seiten als PDF.</p>'
            '<p>Der Report ist noch nicht im Verkauf. Die Vormerkung ist unverbindlich und kostet nichts. Wir melden uns per E-Mail, sobald er erhältlich ist.</p>'
            f'<a class="btn" href="mailto:kontakt@nennquote.com?subject={q(subject)}&amp;body={q(body)}">Per E-Mail vormerken</a>'
            '<p class="meta" style="margin:14px 0 0">Oder direkt an kontakt@nennquote.com schreiben. Ihre Angaben nutzen wir nur für diese Vormerkung.</p></div>\n')


def page(s, notes, preis=None):
    url = f"https://www.nennquote.com/studie/ki-empfehlungen-{s['slug']}"
    d = ".".join(reversed(s["measured"].split("-")))
    title = f"Welche {s['title']} empfiehlt ChatGPT? KI-Studie {s['measured'][:4]}"
    desc = f"Wir haben ChatGPT und Perplexity {s['answers']}-mal nach {s['title']} gefragt: {', '.join(g['name'] for g in s['segments'])}. {s['vendors']} Anbieter wurden genannt. Die Top 5 je Segment."
    faq = [("Ist das ein Ranking der besten Software?", "Nein. Gemessen wird nur, wie oft KI-Assistenten einen Anbieter nennen. Über die Qualität sagt das nichts aus."),
           ("Unser Produkt fehlt oder ist falsch zugeordnet. Was tun?", "Schreiben Sie an kontakt@nennquote.com. Zuordnungen und Schreibweisen prüfen wir. Die gemessenen Werte ändern wir nicht."),
           ("Kann man sich eine bessere Platzierung kaufen?", "Nein. Kein Anbieter hat für die Nennung bezahlt, und es gibt keine Partnerlinks auf dieser Seite.")]
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "inLanguage": "de", "datePublished": s["measured"], "dateModified": s["measured"], "mainEntityOfPage": url,
           "author": {"@type": "Organization", "name": "Nennquote", "url": "https://www.nennquote.com/"}, "publisher": {"@type": "Organization", "name": "Nennquote"}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    ld = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False).replace("</", "<\\/")}</script>' for x in ld)
    segs = "".join(
        f'<h2 id="{e(g["name"].lower())}">{e(g["name"])}</h2><p>{g["answers"]} Antworten ausgewertet · {len(g["vendors"])} Anbieter genannt · im Schnitt {de(g["per_answer"])} Anbieter pro Antwort</p>'
        '<div style="overflow-x:auto"><table><tr><th>#</th><th>Anbieter</th><th>Nennquote gesamt</th><th>ChatGPT</th><th>Perplexity</th></tr>'
        + "".join(f'<tr><td>{i}</td><td>{e(v["name"])}</td><td class="n"><span class="bar" style="width:{max(4, round(v["share"]*120))}px"></span>{pct(v["share"])}</td><td class="n">{pct(v["engine"]["ChatGPT"])}</td><td class="n">{pct(v["engine"]["Perplexity"])}</td></tr>' for i, v in enumerate(g["vendors"][:5], 1))
        + f'</table></div><p class="meta">Meistzitierte Websites in ChatGPT: {", ".join(f"{e(x["domain"])} ({pct(x["share"])})" for x in g["domains"][:4])}</p>' for g in s["segments"])
    qs = "".join(f"<li><b>{e(g['name'])}:</b> {' · '.join(e(q) for q in g['questions'])}</li>" for g in s["segments"])
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} – Nennquote</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:type" content="article"><meta property="og:url" content="{url}">
<link rel="stylesheet" href="/assets/content.css">{ld}
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script></head><body>
<header><div class="w"><a class="logo" href="/">Nenn<span>quote</span></a>
<nav><a href="/beispiel-audit">Beispiel-Report</a><a href="/ratgeber/ki-sichtbarkeit-messen">Ratgeber</a><a href="/#preise">Preise</a><a href="/?src=studie-{s['slug']}#audit">Gratis-Audit</a></nav></div></header>
<article class="w">
<p class="kicker">Nennquote-Studie · Dezember 2026</p>
<h1>Welche {e(s["title"])} empfehlen ChatGPT und Perplexity?</h1>
<p class="lead">{s["answers"]} KI-Antworten auf {sum(len(g["questions"]) for g in s["segments"])} typische Fragen von Unternehmen in Deutschland, von der Personalakte bis zum Bewerbermanagement.</p>
<p class="meta">Stand: {d} · Messung über offizielle Schnittstellen mit Websuche · keine Bewertung der Qualität</p>
<h2>Die wichtigsten Ergebnisse</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in notes["findings"])}</ul>
{segs}
{offer(s, preis)}<div class="cta"><h2>Wie oft nennt die KI Ihr Produkt?</h2><p>Wir messen Ihre Marke mit 10 passenden Kundenfragen, inklusive Wettbewerbern und Quellen. Kostenlos.</p><a class="btn" href="/?src=studie-{s['slug']}#audit">Gratis-Audit anfordern</a></div>
<h2>Methodik</h2><p>{e(METHOD.format(runs=s["runs"], ausnahme=s["ausnahme"]))} Ausgewertet: {s["answers"]} von {s["queries"]} Abfragen.</p><p>{e(LIMITS)}</p><ul>{qs}</ul>
<h2>Häufige Fragen</h2>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)}
</article>
<footer><div class="w">© Nennquote · <a href="/impressum.html">Impressum</a> · <a href="/datenschutz.html">Datenschutz</a></div></footer>
</body></html>
'''


if __name__ == "__main__":
    raw_p, canon_p, sum_p, rep_p, page_p = sys.argv[1:6]
    c = json.load(open(canon_p))
    cfg = json.load(open(canon_p.replace(".canon.json", ".json")))
    raw = json.load(open(raw_p))
    s = analyse(raw, c["names"])
    json.dump(s, open(sum_p, "w"), ensure_ascii=False, indent=1)
    open(rep_p, "w").write(report(s, c["texte"]))
    open(page_p, "w").write(page(s, c["texte"], cfg.get("preis_netto")))
    print("ok", s["answers"], "Antworten,", s["vendors"], "Anbieter")
