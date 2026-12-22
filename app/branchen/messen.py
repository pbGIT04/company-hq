"""Nennquote-Branchenreport, Schritt 1: Messung.
Nutzung: python3 messen.py <branche.json> <raw.json>   (API-Keys wie app/audit/audit.py)
Bricht der Lauf ab oder gibt es Fehler: gleichen Befehl erneut starten, fertige Antworten bleiben erhalten."""
import json, os, sys, time, concurrent.futures as cf
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit"))
import audit


ENGINES = {k: audit.ENGINES[k] for k in ("ChatGPT (API)", "Perplexity (API)")}


def brands_in(text):
    """Genannte Anbieter per OpenAI extrahieren (ohne Websuche). Fehler werden gemeldet, nicht als leere Liste gezählt."""
    d = audit._post("https://api.openai.com/v1/responses", {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
                    {"model": "gpt-5.4-mini", "input":
                     "Liste alle konkret genannten Softwareprodukte und Anbieter aus dem Text, die als Lösung vorgeschlagen werden. "
                     "Keine Quellenportale, Behörden oder Gesetze. Antworte nur mit einem JSON-Array kurzer Namen ohne Rechtsform; "
                     "leeres Array, wenn keine vorkommen.\n\nTEXT:\n" + text[:9000]})
    t = "".join(c.get("text", "") for o in d["output"] if o.get("type") == "message" for c in o["content"])
    return sorted({x.strip() for x in json.loads(t[t.index("["): t.rindex("]") + 1]) if x.strip()})


def one(job, questions):
    seg, qi, engine, run = job
    base = {"segment": seg, "q": qi, "engine": engine, "run": run}
    err = ""
    for a in range(3):
        try:
            text, urls = ENGINES[engine](questions[seg][qi])
            if not text.strip():
                raise ValueError("leere Antwort")
            return {**base, "text": text, "urls": urls, "brands": brands_in(text)}
        except Exception as e:
            err = str(e)[:300]
            time.sleep(4 * (a + 1))
    return {**base, "error": err}


def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    questions, runs = cfg["segments"], cfg["runs"]
    done = {}
    if os.path.exists(out):
        done = {(r["segment"], r["q"], r["engine"], r["run"]): r for r in json.load(open(out))["results"] if "error" not in r}
    jobs = [(s, i, e, r) for r in range(runs) for s in questions for i in range(len(questions[s])) for e in ENGINES]
    todo = [j for j in jobs if j not in done]
    save = lambda: json.dump({"config": cfg, "measured": time.strftime("%Y-%m-%d"),
                              "results": [done[j] for j in jobs if j in done]}, open(out, "w"), ensure_ascii=False)
    # 5 parallel, verteilt auf zwei Anbieter; darüber drosseln Perplexity und OpenAI (429)
    with cf.ThreadPoolExecutor(5) as ex:
        for i, r in enumerate(ex.map(lambda j: one(j, questions), todo), 1):
            done[(r["segment"], r["q"], r["engine"], r["run"])] = r
            if i % 12 == 0:
                save(); print(i, "/", len(todo), flush=True)
    save()
    bad = [r for r in done.values() if "error" in r]
    print("fertig:", len(jobs), "Abfragen,", len(bad), "Fehler", {r["error"][:80] for r in bad})


if __name__ == "__main__":
    main(*sys.argv[1:3])
