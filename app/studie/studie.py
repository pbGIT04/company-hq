"""Nennquote-Studie: Welche Agenturen nennen ChatGPT, Perplexity und Claude je Stadt?
Nutzung: python3 studie.py <ausgabe.json>   (braucht die API-Keys wie app/audit/audit.py)"""
import json, sys, os, collections, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "audit"))
import audit

CITIES = ["Wien", "Graz", "Linz", "Salzburg", "Berlin", "München", "Hamburg", "Zürich"]
QUESTIONS = [
    "Welche Online-Marketing-Agentur in {c} kannst du empfehlen?",
    "Ich suche eine gute SEO-Agentur in {c}. Welche kommen infrage?",
    "Welche Agentur in {c} hilft kleinen Unternehmen bei Google Ads und Social Media?",
    "Welche Webagentur in {c} ist für ein mittelständisches Unternehmen empfehlenswert?",
]
RUNS = 4

def one(job):
    city, qi, engine, run = job
    q = QUESTIONS[qi].format(c=city)
    for _ in range(3):
        try:
            text, urls = audit.ENGINES[engine](q)
            return {"city": city, "q": qi, "engine": engine, "run": run, "text": text, "urls": urls, "brands": audit.brands_in(text)}
        except Exception as e:
            err = str(e)
    return {"city": city, "q": qi, "engine": engine, "run": run, "error": err}

def retry(out):
    """Fehlgeschlagene Läufe (meist Ratenlimits) mit wenig Parallelität wiederholen."""
    import time
    d = json.load(open(out))
    idx = [i for i, r in enumerate(d["results"]) if "error" in r]
    def job(i):
        time.sleep(2)
        r = d["results"][i]
        return i, one((r["city"], r["q"], r["engine"], r["run"]))
    with cf.ThreadPoolExecutor(3) as ex:
        for i, r in ex.map(job, idx):
            d["results"][i] = r
    json.dump(d, open(out, "w"), ensure_ascii=False)
    print("Rest-Fehler:", sum(1 for r in d["results"] if "error" in r))

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "--retry":
        retry(out); sys.exit()
    jobs = [(c, qi, e, r) for c in CITIES for qi in range(len(QUESTIONS)) for e in audit.ENGINES for r in range(RUNS)]
    res = []
    with cf.ThreadPoolExecutor(6) as ex:
        for i, r in enumerate(ex.map(one, jobs)):
            res.append(r)
            if i % 40 == 0:
                print(i, len(jobs), flush=True)
                json.dump(res, open(out, "w"), ensure_ascii=False)
    json.dump({"cities": CITIES, "questions": QUESTIONS, "runs": RUNS, "results": res}, open(out, "w"), ensure_ascii=False)
    print("fertig", sum(1 for r in res if "error" in r), "Fehler")
