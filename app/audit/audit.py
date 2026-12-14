"""Nennquote Gratis-Audit: 10 Fragen x 3 KI-Assistenten x 3 Läufe -> HTML-Bericht.
Nutzung: python3 audit.py "<Marke>" "<Website>" "<Branche, Ort>" "<Sprache>" <ausgabe.html>
Benötigt OPENAI_API_KEY, PERPLEXITY_API_KEY, GEO_ANTHROPIC_API_KEY."""
import os, sys, json, re, time, html, collections, urllib.request, urllib.parse, concurrent.futures as cf

RUNS = 3
def _post(url, headers, body, timeout=180):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={**headers, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)

def claude(prompt, search=False, model="claude-haiku-5-5", max_tokens=1200):
    body = {"model": model, "max_tokens": max_tokens, "messages": [{"role": "user", "content": prompt}]}
    if search:
        body["tools"] = [{"type": "web_search_20250305", "name": "web_search", "max_uses": 1}]
    d = _post("https://api.anthropic.com/v1/messages",
              {"x-api-key": os.environ["GEO_ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"}, body)
    text = "".join(b.get("text", "") for b in d["content"] if b.get("type") == "text")
    urls = [c.get("url") for b in d["content"] if b.get("type") == "text" for c in (b.get("citations") or []) if c.get("url")]
    return text, urls

def openai(prompt):
    d = _post("https://api.openai.com/v1/responses", {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
              {"model": "gpt-5.4-mini", "input": prompt, "tools": [{"type": "web_search"}]})
    text, urls = "", []
    for o in d.get("output", []):
        if o.get("type") == "message":
            for c in o.get("content", []):
                text += c.get("text", "")
                urls += [a.get("url") for a in c.get("annotations", []) if a.get("url")]
    return text, urls

def perplexity(prompt):
    d = _post("https://api.perplexity.ai/v1/responses", {"Authorization": "Bearer " + os.environ["PERPLEXITY_API_KEY"]},
              {"input": prompt, "effort": "low"})
    text, urls = "", []
    for o in d.get("output", []):
        if o.get("type") == "message":
            for c in o.get("content", []):
                text += c.get("text", "")
                urls += [a.get("url") for a in (c.get("annotations") or []) if a.get("url")]
    urls += re.findall(r"https?://[^\s)\]]+", text)
    return text, urls

ENGINES = {"ChatGPT (API)": openai, "Perplexity (API)": perplexity, "Claude (API)": lambda p: claude(p, search=True)}

def make_questions(brand, category, lang):
    p = (f"Erzeuge 10 realistische Fragen, die potenzielle Kunden einem KI-Assistenten stellen, wenn sie einen Anbieter "
         f"in dieser Kategorie suchen: '{category}'. Sprache der Fragen: {lang}. Die Fragen dürfen die Marke '{brand}' NICHT nennen. "
         f"Mischung aus Empfehlungs-, Vergleichs- und Problemfragen. Nur ein JSON-Array mit 10 Strings.")
    t, _ = claude(p, max_tokens=800)
    return json.loads(t[t.find("["): t.rfind("]") + 1])[:10]

def brands_in(text):
    p = ("Liste alle konkret genannten Marken, Firmen, Produkte oder Anbieter aus dem Text. Nur JSON-Array mit kurzen, "
         "normalisierten Namen ohne Rechtsform.\n\nTEXT:\n" + text[:6000])
    for _ in range(3):
        try:
            t, _ = claude(p, max_tokens=400)
            return [x.strip() for x in json.loads(t[t.find("["): t.rfind("]") + 1])]
        except Exception:
            time.sleep(2)
    return []

def norm(s): return re.sub(r"[^a-z0-9äöüß]+", " ", s.lower()).strip()

def run(brand, website, category, lang):
    qs = make_questions(brand, category, lang)
    jobs = [(e, i, r) for e in ENGINES for i in range(len(qs)) for r in range(RUNS)]
    def do(j):
        e, i, r = j
        for a in range(3):
            try:
                t, u = ENGINES[e](qs[i]); return dict(engine=e, q=i, text=t, urls=u, brands=brands_in(t))
            except Exception as ex:
                time.sleep(4 * (a + 1)); err = str(ex)
        return dict(engine=e, q=i, error=err)
    with cf.ThreadPoolExecutor(4) as ex:
        res = list(ex.map(do, jobs))
    return qs, res

def report(brand, website, category, lang, qs, res):
    ok = [r for r in res if "error" not in r]
    nb = norm(brand); dom = urllib.parse.urlparse(website).netloc.replace("www.", "")
    def hit(r): return any(nb in norm(b) or norm(b) in nb for b in r["brands"] if len(norm(b)) >= 3)
    per_eng = {e: [r for r in ok if r["engine"] == e] for e in ENGINES}
    quote = {e: (sum(hit(r) for r in v) / len(v) if v else None) for e, v in per_eng.items()}
    total = sum(hit(r) for r in ok) / len(ok) if ok else 0
    comp = collections.Counter(b for r in ok for b in set(norm(x) for x in r["brands"]) if b and b != nb)
    srcs = collections.Counter(urllib.parse.urlparse(u).netloc.replace("www.", "") for r in ok for u in set(r["urls"]) if u)
    own = srcs.get(dom, 0)
    rows = "".join(f"<tr><td>{html.escape(e)}</td><td>{(q*100):.0f} %</td><td>{len(per_eng[e])}</td></tr>" for e, q in quote.items() if q is not None)
    crow = "".join(f"<tr><td>{html.escape(b)}</td><td>{c/len(ok)*100:.0f} %</td></tr>" for b, c in comp.most_common(10))
    srow = "".join(f"<tr><td>{html.escape(s)}</td><td>{c}</td></tr>" for s, c in srcs.most_common(10))
    qrow = "".join(f"<li>{html.escape(q)} <small>({sum(hit(r) for r in ok if r['q']==i)}/{sum(1 for r in ok if r['q']==i)} Antworten nennen {html.escape(brand)})</small></li>" for i, q in enumerate(qs))
    return f"""<!DOCTYPE html><html lang="de"><meta charset="utf-8"><title>KI-Sichtbarkeits-Audit {html.escape(brand)}</title>
<style>body{{font:16px/1.5 system-ui,sans-serif;max-width:860px;margin:40px auto;padding:0 20px;color:#14202b}}h1{{letter-spacing:-.02em}}
.big{{font-size:52px;font-weight:750;color:#1f6f5c}}table{{border-collapse:collapse;width:100%;margin:10px 0 26px}}td,th{{border-bottom:1px solid #e4e1da;padding:7px;text-align:left}}
.note{{background:#e9f3ef;padding:14px 16px;border-radius:10px;font-size:14px}}small{{color:#5b6875}}</style>
<h1>KI-Sichtbarkeits-Audit: {html.escape(brand)}</h1><p><small>Kategorie: {html.escape(category)} · Sprache: {html.escape(lang)} · {time.strftime('%d.%m.%Y')} · {len(ok)} ausgewertete Antworten</small></p>
<p>Nennquote gesamt</p><div class="big">{total*100:.0f} %</div><p><small>Anteil der KI-Antworten, die {html.escape(brand)} nennen.</small></p>
<h2>Nach Assistent</h2><table><tr><th>Assistent</th><th>Nennquote</th><th>Antworten</th></tr>{rows}</table>
<h2>Wer stattdessen genannt wird</h2><table><tr><th>Marke</th><th>Anteil der Antworten</th></tr>{crow}</table>
<h2>Meistzitierte Quellen</h2><p><small>Eigene Website ({html.escape(dom)}) zitiert: {own}x</small></p><table><tr><th>Website</th><th>Zitate</th></tr>{srow}</table>
<h2>Die 10 Fragen</h2><ol>{qrow}</ol>
<div class="note"><strong>Methodik und Grenzen:</strong> Gemessen über die offiziellen Schnittstellen von OpenAI, Perplexity und Anthropic mit Websuche, je Frage {RUNS} Läufe. KI-Antworten schwanken von Anfrage zu Anfrage und können von den Apps abweichen (in unserem Test ca. 35 bis 40 %). Die Werte sind ein Trend-Indikator, keine feste Position. Die Antworten stammen von KI-Assistenten. Bitte prüfen Sie Fakten selbst, bevor Sie sich darauf verlassen.</div>
</html>"""

if __name__ == "__main__":
    brand, website, category, lang, out = sys.argv[1:6]
    qs, res = run(brand, website, category, lang)
    json.dump(dict(questions=qs, results=res), open(out + ".json", "w"), ensure_ascii=False)
    open(out, "w").write(report(brand, website, category, lang, qs, res))
    print("ok", sum("error" not in r for r in res), "von", len(res))
