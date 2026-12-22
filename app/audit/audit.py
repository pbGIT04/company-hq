"""Nennquote Gratis-Audit: 10 Fragen x 3 KI-Assistenten x 3 Läufe -> HTML-Bericht.
Nutzung: python3 audit.py "<Marke>" "<Website>" "<Branche, Ort>" "<Sprache>" <ausgabe.html>
Benötigt OPENAI_API_KEY, PERPLEXITY_API_KEY, GEO_ANTHROPIC_API_KEY."""
import os, sys, json, re, time, urllib.request, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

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

def openai_plain(prompt, max_tokens=1200):
    d = _post("https://api.openai.com/v1/responses", {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
              {"model": "gpt-5.4-mini", "input": prompt, "max_output_tokens": max_tokens})
    return "".join(c.get("text", "") for o in d.get("output", []) if o.get("type") == "message" for c in o.get("content", [])), []

CLAUDE_OK = None  # wird pro Lauf einmal geprüft

def claude_available():
    """Prüft einmal, ob die Anthropic-API erreichbar ist (z. B. 403 durch Netzwerkrichtlinie)."""
    global CLAUDE_OK
    if CLAUDE_OK is None:
        try:
            claude("ok", max_tokens=5); CLAUDE_OK = True
        except Exception as ex:
            CLAUDE_OK = False
            print("WARNUNG: Anthropic-API nicht erreichbar, Audit ohne Claude:", str(ex)[:120])
    return CLAUDE_OK

def helper(prompt, max_tokens=800):
    """Hilfsaufgaben (Fragen, Markenerkennung): Claude, sonst OpenAI ohne Websuche."""
    if claude_available():
        try:
            return claude(prompt, max_tokens=max_tokens)
        except Exception:
            pass
    return openai_plain(prompt, max_tokens=max_tokens)

def engines():
    return {k: v for k, v in ENGINES.items() if k != "Claude (API)" or claude_available()}

def make_questions(brand, category, lang):
    p = (f"Erzeuge 10 realistische Fragen, die potenzielle Kunden einem KI-Assistenten stellen, wenn sie einen Anbieter "
         f"in dieser Kategorie suchen: '{category}'. Sprache der Fragen: {lang}. Die Fragen dürfen die Marke '{brand}' NICHT nennen. "
         f"Mischung aus Empfehlungs-, Vergleichs- und Problemfragen. Nur ein JSON-Array mit 10 Strings.")
    t, _ = helper(p, max_tokens=800)
    return json.loads(t[t.find("["): t.rfind("]") + 1])[:10]

def brands_in(text):
    p = ("Liste alle konkret genannten Marken, Firmen, Produkte oder Anbieter aus dem Text. Nur JSON-Array mit kurzen, "
         "normalisierten Namen ohne Rechtsform.\n\nTEXT:\n" + text[:6000])
    for _ in range(3):
        try:
            t, _ = helper(p, max_tokens=400)
            return [x.strip() for x in json.loads(t[t.find("["): t.rfind("]") + 1])]
        except Exception:
            time.sleep(2)
    return []

def norm(s): return re.sub(r"[^a-z0-9äöüß]+", " ", s.lower()).strip()

def run(brand, website, category, lang):
    qs = make_questions(brand, category, lang)
    eng = engines()
    jobs = [(e, i, r) for e in eng for i in range(len(qs)) for r in range(RUNS)]
    def do(j):
        e, i, r = j
        for a in range(3):
            try:
                t, u = eng[e](qs[i]); return dict(engine=e, q=i, text=t, urls=u, brands=brands_in(t))
            except Exception as ex:
                time.sleep(4 * (a + 1)); err = str(ex)
        return dict(engine=e, q=i, error=err)
    with cf.ThreadPoolExecutor(4) as ex:
        res = list(ex.map(do, jobs))
    return qs, res

def report(brand, website, category, lang, qs, res):
    import report as _r
    return _r.render(brand, website, category, lang, qs, res, runs=RUNS)

if __name__ == "__main__":
    brand, website, category, lang, out = sys.argv[1:6]
    qs, res = run(brand, website, category, lang)
    json.dump(dict(questions=qs, results=res), open(out + ".json", "w"), ensure_ascii=False)
    open(out, "w").write(report(brand, website, category, lang, qs, res))
    print("ok", sum("error" not in r for r in res), "von", len(res))
