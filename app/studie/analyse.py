"""Wertet studie.py-Rohdaten aus und erzeugt die Studienseite.
Nutzung: python3 analyse.py <raw.json> <summary.json> <seite.html>"""
import json, sys, os, re, collections, urllib.parse, html, datetime
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "audit"))
import audit
from stadtseiten import slug as stadt_slug

ENG = ["ChatGPT (API)", "Perplexity (API)", "Claude (API)"]
SHORT = {"ChatGPT (API)": "ChatGPT", "Perplexity (API)": "Perplexity", "Claude (API)": "Claude"}


def canon_map(city, names):
    """Varianten zusammenführen, Nicht-Agenturen (Plattformen, Tools, Verzeichnisse) entfernen."""
    p = (f"Die folgenden Namen wurden von KI-Assistenten auf Fragen nach Marketing-, SEO- oder Webagenturen in {city} genannt. "
         "Ordne jedem Namen den kanonischen Agenturnamen zu (Schreibvarianten und Kurzformen derselben Agentur auf EINEN Namen, "
         "in der gängigsten Schreibweise, ohne Rechtsform). Wenn der Name KEINE Agentur bzw. kein Dienstleister ist "
         "(z. B. Google, Google Ads, Meta, WordPress, TYPO3, Clutch, Sortlist, Verzeichnisse, Portale, Software, Verbände, generische Begriffe), "
         "ordne null zu. Antworte nur mit einem JSON-Objekt {\"Name\": \"Kanonisch\" oder null}.\n\n" + json.dumps(sorted(names), ensure_ascii=False))
    t, _ = audit.claude(p, model="claude-sonnet-5-5", max_tokens=8000)
    return json.loads(t[t.find("{"): t.rfind("}") + 1])


def domain(u):
    try:
        h = urllib.parse.urlparse(u).hostname or ""
        return h[4:] if h.startswith("www.") else h
    except Exception:
        return ""


def analyse(raw):
    res = [r for r in raw["results"] if "error" not in r]
    out = {"cities": [], "n_ok": len(res), "n_total": len(raw["results"]), "questions": raw["questions"], "runs": raw["runs"]}
    for city in raw["cities"]:
        rs = [r for r in res if r["city"] == city]
        names = {b for r in rs for b in r["brands"]}
        cm = canon_map(city, names)
        per_ans = []
        for r in rs:
            ags = {cm.get(b) for b in r["brands"]} - {None}
            per_ans.append((r["engine"], ags, r))
        n = len(per_ans)
        cnt = collections.Counter(a for _, ags, _ in per_ans for a in ags)
        n_eng = collections.Counter(e for e, _, _ in per_ans)
        by_eng = {e: collections.Counter(a for ee, ags, _ in per_ans if ee == e for a in ags) for e in ENG}
        top = []
        for a, c in cnt.most_common(12):
            top.append({"name": a, "share": c / n, "by_engine": {SHORT[e]: (by_eng[e][a] / n_eng[e] if n_eng[e] else None) for e in ENG}})
        dom = collections.Counter()
        for _, _, r in per_ans:
            dom.update({d for d in (domain(u) for u in r["urls"]) if len(d.split(".")[0]) > 2})
        # Überlappung Top-5 je Assistentenpaar
        top5 = {e: {a for a, _ in by_eng[e].most_common(5)} for e in ENG}
        ov = {}
        for i, a in enumerate(ENG):
            for b in ENG[i + 1:]:
                u = top5[a] | top5[b]
                ov[f"{SHORT[a]}/{SHORT[b]}"] = len(top5[a] & top5[b]) / len(u) if u else None
        out["cities"].append({
            "city": city, "answers": n, "distinct_agencies": len(cnt),
            "avg_agencies_per_answer": sum(len(ags) for _, ags, _ in per_ans) / n if n else 0,
            "answers_without_agency": sum(1 for _, ags, _ in per_ans if not ags) / n if n else 0,
            "top": top, "top_domains": [{"domain": d, "share": c / n} for d, c in dom.most_common(8)],
            "top5_overlap": ov, "canon": cm,
        })
    return out


def pct(x):
    return "–" if x is None else f"{round(x * 100)} %"


def page(s):
    e = html.escape
    allc = s["cities"]
    tot_answers = sum(c["answers"] for c in allc)
    avg_top1 = sum(c["top"][0]["share"] for c in allc if c["top"]) / len(allc)
    avg_dist = sum(c["distinct_agencies"] for c in allc) / len(allc)
    ov_vals = [v for c in allc for v in c["top5_overlap"].values() if v is not None]
    avg_ov = sum(ov_vals) / len(ov_vals) if ov_vals else 0
    dom_all = collections.Counter()
    for c in allc:
        for d in c["top_domains"]:
            dom_all[d["domain"]] += 1
    common_domains = [d for d, k in dom_all.most_common(6)]
    toc = " · ".join(f'<a href="#{e(c["city"].lower())}">{e(c["city"])}</a>' for c in allc)
    sections = []
    for c in allc:
        rows = "".join(
            f'<tr><td>{i+1}</td><td>{e(t["name"])}</td><td class="n"><span class="bar" style="width:{max(4, round(t["share"]*120))}px"></span>{pct(t["share"])}</td>'
            + "".join(f'<td class="n">{pct(v)}</td>' for v in t["by_engine"].values()) + "</tr>"
            for i, t in enumerate(c["top"][:10]))
        doms = ", ".join(f'{e(d["domain"])} ({pct(d["share"])})' for d in c["top_domains"][:6])
        sections.append(f'''<h2 id="{e(c["city"].lower())}">{e(c["city"])}</h2>
<p>{c["answers"]} Antworten ausgewertet · {c["distinct_agencies"]} verschiedene Agenturen genannt · im Schnitt {str(round(c["avg_agencies_per_answer"], 1)).replace(".", ",")} Agenturen pro Antwort</p>
<div style="overflow-x:auto"><table><tr><th>#</th><th>Agentur</th><th>Nennquote gesamt</th><th>ChatGPT</th><th>Perplexity</th><th>Claude</th></tr>{rows}</table></div>
<p class="meta">Meistzitierte Quellen: {doms}</p>
<p><a href="/studie/{stadt_slug(c["city"])}">Alle Ergebnisse für {e(c["city"])}: je Frage, je Assistent, alle genannten Agenturen →</a></p>''')
    date = datetime.date.today().strftime("%d.%m.%Y")
    faq = [
        ("Ist das ein Ranking der besten Agenturen?", "Nein. Die Studie misst nur, wie häufig KI-Assistenten eine Agentur auf typische Fragen nennen. Über die Qualität einer Agentur sagt das nichts aus."),
        ("Wie wurde gemessen?", f"{len(s['questions'])} Fragen pro Stadt, je {s['runs']} Läufe auf ChatGPT, Perplexity und Claude über die offiziellen Schnittstellen mit Websuche. Die Nennquote ist der Anteil der Antworten, in denen eine Agentur vorkommt."),
        ("Meine Agentur fehlt oder ist falsch geschrieben. Was tun?", "Schreiben Sie an kontakt@nennquote.com. Wir prüfen Schreibvarianten gern. Die Werte selbst ändern wir nicht, sie stammen aus den Antworten der Assistenten."),
    ]
    faq_ld = json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False)
    faq_html = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faq)
    qs = "".join(f"<li>{e(q.format(c='[Stadt]'))}</li>" for q in s["questions"])
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Welche Agenturen empfehlen ChatGPT, Perplexity und Claude? Studie 2026 – Nennquote</title>
<meta name="description" content="Wir haben ChatGPT, Perplexity und Claude {tot_answers}-mal nach Marketing-, SEO- und Webagenturen in {len(allc)} Städten gefragt: Wien, Graz, Linz, Salzburg, Berlin, München, Hamburg, Zürich. Wer wird genannt, und welche Quellen zählen?">
<link rel="canonical" href="https://www.nennquote.com/studie/agenturen-ki-empfehlungen">
<meta property="og:title" content="Welche Agenturen empfehlen KI-Assistenten? Studie in 8 Städten">
<meta property="og:type" content="article"><meta property="og:url" content="https://www.nennquote.com/studie/agenturen-ki-empfehlungen">
<link rel="stylesheet" href="/assets/content.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"Article","headline":"Welche Agenturen empfehlen ChatGPT, Perplexity und Claude?","inLanguage":"de","datePublished":"2026-12-17","dateModified":str(datetime.date.today()),"author":{"@type":"Organization","name":"Nennquote","url":"https://www.nennquote.com/"},"publisher":{"@type":"Organization","name":"Nennquote"}}, ensure_ascii=False)}</script>
<script type="application/ld+json">{faq_ld}</script>
<script>window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}};</script><script defer src="/_vercel/insights/script.js"></script>
</head><body>
<header><div class="w"><a class="logo" href="/">Nenn<span>quote</span></a>
<nav><a href="/beispiel-audit">Beispiel-Report</a><a href="/ratgeber/ki-sichtbarkeit-messen">Ratgeber</a><a href="/#preise">Preise</a><a href="/?src=studie#audit">Gratis-Audit</a></nav></div></header>
<article class="w">
<p class="kicker">Nennquote-Studie · Dezember 2026</p>
<h1>Welche Agenturen empfehlen ChatGPT, Perplexity und Claude?</h1>
<p class="lead">Wir haben die drei KI-Assistenten {tot_answers}-mal gefragt, welche Marketing-, SEO- und Webagentur sie in {len(allc)} Städten in Österreich, Deutschland und der Schweiz empfehlen. Das Ergebnis zeigt, wie zufällig und wie unterschiedlich KI-Empfehlungen sind, und welche Quellen darüber entscheiden.</p>
<p class="meta">Stand: {date} · Messung über offizielle Schnittstellen mit Websuche · keine Bewertung der Qualität einer Agentur</p>

<h2>Die wichtigsten Ergebnisse</h2>
<ul>
<li><b>Selbst die meistgenannte Agentur einer Stadt kommt im Schnitt nur in {pct(avg_top1)} der Antworten vor.</b> Eine „Nummer 1 in ChatGPT“ gibt es nicht.</li>
<li><b>Im Schnitt {avg_dist:.0f} verschiedene Agenturen pro Stadt</b> wurden genannt. Die Empfehlungen sind breit gestreut.</li>
<li><b>Die Assistenten sind sich selten einig:</b> Ihre Top-5-Listen überschneiden sich im Schnitt nur zu {pct(avg_ov)}.</li>
<li><b>Verzeichnisse und Bestenlisten prägen die Antworten.</b> Häufig zitiert: {", ".join(e(d) for d in common_domains)}.</li>
</ul>
<div class="note"><b>Was heißt das für Agenturen?</b> Wer bei KI-Assistenten genannt werden will (für sich selbst oder für Kunden), muss dort präsent sein, wo die Assistenten nachsehen, und die Wirkung über viele Läufe messen, nicht über einen Screenshot.</div>
<p>Springen zu: {toc}</p>
{"".join(sections)}
<div class="cta"><h2>Wie oft nennt die KI Ihre Kunden?</h2><p>Eine solche Messung für eine Marke Ihrer Wahl: 10 Kundenfragen an ChatGPT und Perplexity, mehrere Läufe, mit Wettbewerbern und Quellen. Kostenlos.</p><a class="btn" href="/?src=studie#audit">Gratis-Audit anfordern</a></div>
<h2>Methodik</h2>
<p>Pro Stadt dieselben {len(s["questions"])} Fragen auf Deutsch:</p><ul>{qs}</ul>
<p>Jede Frage wurde {s["runs"]}-mal an ChatGPT (OpenAI gpt-5.4-mini mit Websuche), Perplexity (Agent API) und Claude (Haiku 5.5 mit Websuche) gestellt. Ausgewertet: {s["n_ok"]} von {s["n_total"]} Abfragen (Rest: Ratenlimits der Anbieter). Genannte Namen wurden per KI extrahiert, Schreibvarianten zusammengeführt und Plattformen, Tools und Verzeichnisse herausgefiltert. Die Nennquote ist der Anteil der Antworten, in denen eine Agentur vorkommt. Antworten über die Schnittstellen weichen von den Apps teilweise ab; in einem früheren Vergleich fanden sich 58 bis 65 % der Marken aus der ChatGPT-App auch in den API-Antworten (<a href="/ratgeber/ki-sichtbarkeit-messen">mehr dazu</a>). Die Werte sind eine Momentaufnahme mit Zufallsschwankung.</p>
<h2>Häufige Fragen</h2>{faq_html}
</article>
<footer><div class="w">© Nennquote · <a href="/impressum.html">Impressum</a> · <a href="/datenschutz.html">Datenschutz</a></div></footer>
</body></html>'''


if __name__ == "__main__":
    raw = json.load(open(sys.argv[1]))
    if os.path.exists(sys.argv[2]) and "--reuse" in sys.argv:
        s = json.load(open(sys.argv[2]))
    else:
        s = analyse(raw)
        json.dump(s, open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
    open(sys.argv[3], "w").write(page(s))
    print("ok")
