"""Nennquote: Auswertung und HTML-Bericht für das Gratis-Audit.

analyze() verdichtet die Rohantworten zu Kennzahlen, render() baut daraus einen
eigenständigen HTML-Bericht (inline CSS, keine externen Ressourcen, druckbar als PDF).
Wird von audit.py und worker.py genutzt; render_sample.py erzeugt damit den Beispiel-Report.
"""
import collections, html, re, time, urllib.parse

ENGINE_LABEL = {"ChatGPT (API)": "ChatGPT", "Perplexity (API)": "Perplexity", "Claude (API)": "Claude"}
SITE = "https://www.nennquote.com"
CONTACT = "kontakt@nennquote.com"

# Externe Fakten für den Abschnitt "Warum das zählt" (geprüft am 17.12.2026, Quelle verlinkt).
FACTS = [
    ("900 Mio.", "Menschen nutzen ChatGPT jede Woche (Angabe von OpenAI, Februar 2026).",
     "TechCrunch, 27.02.2026", "https://techcrunch.com/2026/02/27/chatgpt-reaches-900m-weekly-active-users"),
    ("68 %", "der Deutschen starten mindestens einmal täglich eine Suche über einen KI-Assistenten.",
     "YouGov, Juli 2026, n = 1.005", "https://yougov.com/de-de/artikel/55191-neue-studie-zur-web-suche-in-deutschland-ki-assistenten-sind-wichtiger-erganzender-suchkanal-doch-suchmaschinen-bleiben-fuhrend"),
    ("21 %", "beenden ihre Suche direkt nach der KI-Antwort. Nur 23 % klicken auf die genannten Quellen.",
     "YouGov, Juli 2026", "https://yougov.com/de-de/artikel/55191-neue-studie-zur-web-suche-in-deutschland-ki-assistenten-sind-wichtiger-erganzender-suchkanal-doch-suchmaschinen-bleiben-fuhrend"),
]


def norm(s):
    return re.sub(r"[^a-z0-9äöüß]+", " ", str(s).lower()).strip()


def _dom(u):
    try:
        return urllib.parse.urlparse(u).netloc.lower().replace("www.", "")
    except Exception:
        return ""


def _pct(x):
    return f"{x * 100:.0f} %"


def _x(v):
    return f"{v:.1f}".replace(".0", "").replace(".", ",")


def verdict(q):
    if q < 0.10:
        return "Kaum sichtbar", "low"
    if q < 0.30:
        return "Teilweise sichtbar", "mid"
    if q < 0.60:
        return "Gut sichtbar", "good"
    return "Sehr präsent", "top"


def analyze(brand, website, qs, res):
    ok = [r for r in res if "error" not in r]
    n = len(ok)
    nb = norm(brand)
    dom = _dom(website if "://" in website else "https://" + website)
    engines = [e for e in ENGINE_LABEL if any(r["engine"] == e for r in ok)] or sorted({r["engine"] for r in ok})

    def is_own(name):
        k = norm(name)
        if len(nb) < 3:  # sehr kurze oder nicht-lateinische Namen: nur exakter Treffer
            return bool(nb) and k == nb
        return len(k) >= 3 and (re.search(r"(^| )" + re.escape(nb) + r"( |$)", k) is not None or k in nb)

    def hit(r):
        return any(is_own(b) for b in r.get("brands", []))

    # Markennamen vereinheitlichen: "Lexware Office" und "Lexware" zählen gemeinsam, Anzeige = häufigste Schreibweise.
    spell = collections.defaultdict(collections.Counter)
    for r in ok:
        for b in r.get("brands", []):
            if not is_own(b) and len(norm(b)) >= 2:
                spell[norm(b)][b.strip()] += 1
    keys = sorted(spell, key=len)
    canon = {}
    for k in keys:
        base = next((c for c in keys if len(c) >= 4 and c != k and k.startswith(c + " ") and canon.get(c, c) == c), None)
        canon[k] = canon.get(base, base) if base else k
    display = {}
    for k, c in canon.items():
        display.setdefault(c, collections.Counter()).update(spell[k])

    comp = collections.Counter()
    for r in ok:
        comp.update({canon[norm(b)] for b in r.get("brands", []) if norm(b) in canon})
    own_hits = sum(hit(r) for r in ok)
    total = own_hits / n if n else 0.0

    ranking = [dict(name=display[k].most_common(1)[0][0], key=k, count=c, share=c / n, own=False) for k, c in comp.most_common(12)]
    ranking.append(dict(name=brand, key=nb, count=own_hits, share=total, own=True))
    ranking.sort(key=lambda x: (-x["count"], not x["own"]))
    rank = next(i for i, x in enumerate(ranking) if x["own"]) + 1 if own_hits else None
    brands_total = len(comp) + (1 if own_hits else 0)

    per_engine = {}
    for e in engines:
        v = [r for r in ok if r["engine"] == e]
        per_engine[e] = dict(n=len(v), hits=sum(hit(r) for r in v), quote=(sum(hit(r) for r in v) / len(v)) if v else 0.0)

    questions = []
    for i, q in enumerate(qs):
        v = [r for r in ok if r["q"] == i]
        cells = {}
        for e in engines:
            ve = [r for r in v if r["engine"] == e]
            cells[e] = (sum(hit(r) for r in ve), len(ve))
        c = collections.Counter()
        for r in v:
            c.update({canon[norm(b)] for b in r.get("brands", []) if norm(b) in canon})
        top = [display[k].most_common(1)[0][0] for k, _ in c.most_common(3)]
        questions.append(dict(text=q, hits=sum(hit(r) for r in v), n=len(v), cells=cells, top=top))

    src = collections.Counter()
    for r in ok:
        src.update({_dom(u) for u in r.get("urls", []) if u and _dom(u)})
    comp_keys = [k for k, _ in comp.most_common(15)]

    def kind(d):
        if dom and (d == dom or d.endswith("." + dom)):
            return "own"
        stem = re.sub(r"[^a-z0-9]", "", d.split(".")[-2] if d.count(".") >= 1 else d)
        if any(len(stem) >= 4 and re.sub(r"[^a-z0-9]", "", k) in (stem,) or (len(stem) >= 5 and stem in re.sub(r"[^a-z0-9]", "", k)) for k in comp_keys):
            return "comp"
        return "third"

    sources = [dict(domain=d, count=c, share=c / n, kind=kind(d)) for d, c in src.most_common(10)]
    own_src = sum(c for d, c in src.items() if kind(d) == "own")
    with_src = sum(1 for r in ok if r.get("urls"))

    return dict(brand=brand, website=website, domain=dom, n=n, n_total=len(res), total=total, own_hits=own_hits,
                rank=rank, brands_total=brands_total, ranking=ranking, engines=engines, per_engine=per_engine,
                questions=questions, sources=sources, own_src=own_src, own_src_share=own_src / n if n else 0,
                with_src=with_src, top_comp=ranking[0] if ranking and not ranking[0]["own"] else (ranking[1] if len(ranking) > 1 else None),
                ok=ok, hit=hit)


def summary(a):
    """Kurzfassung für die E-Mail."""
    eng = sorted(a["per_engine"].items(), key=lambda x: -x[1]["quote"])
    tc = a["top_comp"]
    return dict(total=a["total"], verdict=verdict(a["total"])[0], own_hits=a["own_hits"], n=a["n"], rank=a["rank"],
                brands_total=a["brands_total"], best=(ENGINE_LABEL.get(eng[0][0], eng[0][0]), eng[0][1]["quote"]) if eng else None,
                top_comp=(tc["name"], tc["share"]) if tc else None,
                gaps=sum(1 for q in a["questions"] if q["n"] and q["hits"] == 0), questions=len(a["questions"]))


def _plain(text, limit=420):
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"[*_#>`|]+", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t if len(t) <= limit else t[:limit].rsplit(" ", 1)[0] + " …"


def _findings(a):
    b = html.escape(a["brand"])
    out = []
    pe = a["per_engine"]
    if a["own_hits"]:
        out.append(f"<b>{b}</b> wird in <b>{a['own_hits']} von {a['n']}</b> KI-Antworten genannt. "
                   f"Damit liegt die Marke auf <b>Platz {a['rank']}</b> von {a['brands_total']} genannten Anbietern.")
    elif a["brands_total"]:
        out.append(f"In <b>keiner der {a['n']}</b> KI-Antworten wird <b>{b}</b> genannt. "
                   f"Stattdessen empfehlen die Assistenten {a['brands_total']} andere Anbieter.")
    else:
        out.append(f"In <b>keiner der {a['n']}</b> KI-Antworten wird <b>{b}</b> genannt.")
    tc = a["top_comp"]
    if tc and tc["count"]:
        if a["own_hits"] and tc["count"] > a["own_hits"]:
            out.append(f"<b>{html.escape(tc['name'])}</b> wird <b>{_x(tc['count'] / a['own_hits'])}-mal so oft</b> genannt wie {b} ({_pct(tc['share'])} der Antworten).")
        elif a["own_hits"]:
            out.append(f"{b} wird mindestens so oft genannt wie der stärkste Wettbewerber <b>{html.escape(tc['name'])}</b> ({_pct(tc['share'])}). Diese Position gilt es zu halten.")
        else:
            out.append(f"Am häufigsten empfohlen wird <b>{html.escape(tc['name'])}</b>: in {_pct(tc['share'])} aller Antworten.")
    if len(pe) > 1:
        s = sorted(pe.items(), key=lambda x: -x[1]["quote"])
        hi, lo = s[0], s[-1]
        if hi[1]["quote"] - lo[1]["quote"] >= 0.1:
            out.append(f"Die Assistenten sehen {b} sehr unterschiedlich: <b>{ENGINE_LABEL.get(hi[0], hi[0])} {_pct(hi[1]['quote'])}</b>, "
                       f"<b>{ENGINE_LABEL.get(lo[0], lo[0])} {_pct(lo[1]['quote'])}</b>. Jeder Assistent stützt sich auf andere Quellen.")
    gaps = [q for q in a["questions"] if q["n"] and q["hits"] == 0]
    if gaps:
        out.append(f"Bei <b>{len(gaps)} von {len(a['questions'])} Kundenfragen</b> nennt kein Assistent {b}. Hier gewinnen derzeit nur andere.")
    if a["sources"]:
        top = a["sources"][0]
        own = "nicht ein einziges Mal" if not a["own_src"] else ("in 1 Antwort" if a["own_src"] == 1 else f"in {a['own_src']} Antworten")
        out.append(f"Die eigene Website ({html.escape(a['domain'] or 'nicht angegeben')}) wird {own} als Quelle zitiert. "
                   f"Meistzitierte Quelle ist <b>{html.escape(top['domain'])}</b> ({top['count']} Antworten).")
    return out[:5]


def _actions(a):
    b = html.escape(a["brand"])
    acts = []
    gaps = [q for q in a["questions"] if q["n"] and q["hits"] == 0]
    third = [s for s in a["sources"] if s["kind"] == "third"][:4]
    if gaps:
        li = "".join(f"<li>„{html.escape(q['text'])}“</li>" for q in gaps[:3])
        acts.append(("Antworten auf die Fragen liefern, bei denen " + b + " fehlt",
                     "KI-Assistenten nennen Anbieter, die eine Frage auf ihrer Website oder in Fachquellen klar beantworten. "
                     "Ein Ratgeber- oder FAQ-Abschnitt pro Frage, mit konkreten Fakten (Preise, Einsatzgebiet, Region, Unterschiede), "
                     f"ist der direkteste Hebel:<ul>{li}</ul>", "hoch"))
    if third:
        names = ", ".join(f"<b>{html.escape(s['domain'])}</b>" for s in third)
        acts.append(("Auf den Quellen vertreten sein, die die KI liest",
                     f"Diese Websites werden am häufigsten zitiert: {names}. Prüfen Sie, ob {b} dort mit aktuellem Eintrag, "
                     "Bewertungen oder einem Fachbeitrag vorkommt. Präsenz auf zitierten Drittquellen wirkt oft schneller als eigene Inhalte.", "hoch"))
    if a["own_src_share"] < 0.1:
        acts.append(("Die eigene Website zitierfähig machen",
                     "Die Assistenten greifen kaum auf die eigene Website zurück. Hilfreich sind eindeutige Leistungs- und Vergleichsseiten, "
                     "eine FAQ in der Sprache der Kunden, strukturierte Daten (Schema.org: Organization, Product/Service, FAQPage) "
                     "und gut lesbare Fakten statt reiner Werbesprache.", "mittel"))
    tc = a["top_comp"]
    if tc and tc["count"] > a["own_hits"]:
        acts.append((f"Von {html.escape(tc['name'])} lernen",
                     f"Sehen Sie sich an, auf welchen Seiten und mit welchen Aussagen {html.escape(tc['name'])} in den Antworten auftaucht. "
                     "Wiederkehrende Argumente der KI (z. B. Preis, Spezialisierung, Bewertungen) zeigen, welche Botschaften für die Empfehlung zählen.", "mittel"))
    acts.append(("Regelmäßig messen statt einmal schauen",
                 "KI-Antworten schwanken von Anfrage zu Anfrage. Ob Maßnahmen wirken, zeigt erst der Verlauf über mehrere Wochen "
                 "mit denselben Fragen und mehr Läufen pro Frage.", "laufend"))
    return acts[:5]


def _excerpts(a):
    ok, hit = a["ok"], a["hit"]
    out = []
    pos = [r for r in ok if hit(r) and r.get("text")]
    tc = a["top_comp"]
    neg = [r for r in ok if not hit(r) and r.get("text") and tc and any(norm(b).startswith(tc["key"]) for b in r.get("brands", []))]
    if neg:
        out.append((neg[0], False))
    if pos:
        out.append((pos[0], True))
    return out


CSS = """
:root{--ink:#14202b;--mut:#5b6875;--bg:#f6f4ef;--card:#fff;--line:#e4e1da;--acc:#1f6f5c;--acc2:#e9f3ef;--acc3:#cfe5dc;--bar:#9aa7b2;--warn:#9a5b13;--warn2:#fbf1e4}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--ink);background:var(--bg)}
.wrap{max-width:900px;margin:0 auto;padding:28px 20px 60px}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:18px}
.logo{font-weight:750;letter-spacing:-.02em;font-size:19px;color:var(--ink);text-decoration:none}.logo span{color:var(--acc)}
.print{font:inherit;font-size:14px;background:none;border:1px solid var(--line);border-radius:8px;padding:7px 12px;color:var(--mut);cursor:pointer}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:28px 30px;margin:0 0 18px;box-shadow:0 1px 2px rgba(20,32,43,.04)}
.hero{display:grid;grid-template-columns:200px 1fr;gap:30px;align-items:center;padding:34px 34px}
.kicker{font-size:13px;font-weight:650;letter-spacing:.07em;text-transform:uppercase;color:var(--acc);margin:0 0 6px}
h1{font-size:32px;line-height:1.15;letter-spacing:-.02em;margin:0 0 8px}
h2{font-size:22px;letter-spacing:-.01em;margin:0 0 6px}
.sub{color:var(--mut);margin:0 0 18px;font-size:15px}
.meta{color:var(--mut);font-size:14px;margin:0}
.ring{position:relative;width:200px;height:200px}
.ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.ring .v{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.ring b{font-size:46px;font-weight:780;letter-spacing:-.03em;line-height:1}
.ring small{color:var(--mut);font-size:13px;margin-top:4px}
.pill{display:inline-block;font-size:13px;font-weight:650;padding:4px 11px;border-radius:99px;margin:0 0 12px}
.pill.low{background:var(--warn2);color:var(--warn)}.pill.mid{background:#fff4d6;color:#7a5a00}.pill.good,.pill.top{background:var(--acc2);color:var(--acc)}
.kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:18px}
.kpi{background:var(--bg);border-radius:12px;padding:12px 14px}.kpi b{display:block;font-size:22px;letter-spacing:-.01em}.kpi span{font-size:13px;color:var(--mut)}
.find{list-style:none;padding:0;margin:0;display:grid;gap:12px}
.find li{display:flex;gap:12px;align-items:flex-start}
.find li i{flex:0 0 26px;height:26px;border-radius:50%;background:var(--acc2);color:var(--acc);display:grid;place-items:center;font-style:normal;font-weight:700;font-size:13px}
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.why div{border-left:3px solid var(--acc);padding:2px 0 2px 14px}
.why b{display:block;font-size:28px;letter-spacing:-.02em;color:var(--acc)}
.why p{margin:4px 0 4px;font-size:14.5px}.why a{font-size:12px;color:var(--mut)}
.eng{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.eng>div{background:var(--bg);border-radius:12px;padding:16px}
.eng b{font-size:30px;letter-spacing:-.02em}.eng span{display:block;font-size:13px;color:var(--mut)}
.meter{height:8px;background:var(--line);border-radius:4px;margin:10px 0 6px;overflow:hidden}.meter i{display:block;height:100%;background:var(--acc);border-radius:4px}
.bars{display:grid;gap:7px;margin:8px 0 0}
.bar{display:grid;grid-template-columns:190px 1fr 52px;gap:12px;align-items:center;font-size:14.5px}
.bar .n{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.bar .t{height:18px;background:transparent;position:relative}
.bar .t i{display:block;height:100%;background:var(--bar);border-radius:0 4px 4px 0;min-width:2px}
.bar.own .n{font-weight:700}.bar.own .t i{background:var(--acc)}
.bar .p{text-align:right;font-variant-numeric:tabular-nums;color:var(--mut)}
.bar.own .p{color:var(--ink);font-weight:650}
.tag{font-size:11px;font-weight:650;padding:2px 7px;border-radius:99px;margin-left:6px;vertical-align:1px}
.tag.own{background:var(--acc2);color:var(--acc)}.tag.comp{background:#eef0f3;color:var(--mut)}
.mx{width:100%;border-collapse:separate;border-spacing:3px;font-size:14px}
.mx th{font-size:12.5px;color:var(--mut);font-weight:600;text-align:center;padding:4px}
.mx th:first-child{text-align:left}
.mx td{padding:8px 10px;vertical-align:middle}
.mx td.q{background:var(--bg);border-radius:8px;line-height:1.35}
.mx td.q small{display:block;color:var(--mut);font-size:12.5px;margin-top:3px}
.mx td.c{width:92px;text-align:center;border-radius:8px;font-variant-numeric:tabular-nums;font-weight:650}
.c0{background:#f3f1ec;color:#9a9a92}.c1{background:#d8ebe3;color:#1f4f43}.c2{background:#9fcfbd;color:#123a31}.c3{background:#1f6f5c;color:#fff}
.legend{display:flex;gap:14px;font-size:12.5px;color:var(--mut);margin-top:10px;flex-wrap:wrap}
.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-2px;margin-right:5px}
.quote{border-left:3px solid var(--line);margin:14px 0 0;padding:4px 0 4px 16px;color:#36424e;font-size:15px}
.quote cite{display:block;font-style:normal;font-size:12.5px;color:var(--mut);margin-bottom:6px}
.quote.pos{border-color:var(--acc)}
.acts{counter-reset:a;display:grid;gap:14px;list-style:none;padding:0;margin:0}
.acts>li{background:var(--bg);border-radius:12px;padding:16px 18px 14px 56px;position:relative}
.acts>li:before{counter-increment:a;content:counter(a);position:absolute;left:16px;top:15px;width:26px;height:26px;border-radius:50%;background:var(--acc);color:#fff;display:grid;place-items:center;font-weight:700;font-size:13px}
.acts h3{margin:0 0 4px;font-size:16.5px}.acts p{margin:0;color:#36424e;font-size:15px}.acts ul{margin:8px 0 0;padding-left:18px;color:var(--mut);font-size:14.5px}
.prio{font-size:11.5px;font-weight:650;color:var(--acc);text-transform:uppercase;letter-spacing:.05em;margin-left:8px}
.cta{background:linear-gradient(135deg,#14202b,#1f3b45);color:#fff;border:0}
.cta h2{color:#fff;font-size:24px}.cta .sub{color:#c6d0d8}
.cmp{width:100%;border-collapse:collapse;font-size:14.5px;margin:8px 0 20px}
.cmp th,.cmp td{padding:9px 10px;border-bottom:1px solid rgba(255,255,255,.12);text-align:left}
.cmp th{font-size:12.5px;color:#c6d0d8;font-weight:600}.cmp td:last-child{color:#bff0dc;font-weight:600}
.btn{display:inline-block;background:#2fa37f;color:#fff;padding:13px 22px;border-radius:9px;text-decoration:none;font-weight:650}
.btn.sec{background:transparent;border:1.5px solid rgba(255,255,255,.5);margin-left:8px}
.cta small{display:block;color:#c6d0d8;margin-top:14px;font-size:13px}
.method{font-size:13.5px;color:var(--mut)}.method h2{font-size:16px;color:var(--ink)}
.foot{text-align:center;color:var(--mut);font-size:13px;margin-top:24px}.foot a{color:var(--mut)}
@media(max-width:720px){.hero{grid-template-columns:1fr;justify-items:center;text-align:center;padding:26px 20px}.kpis,.why,.eng{grid-template-columns:1fr}
.card{padding:22px 18px}.bar{grid-template-columns:120px 1fr 44px}h1{font-size:26px}.mx{border-spacing:2px;font-size:13px}.mx th{font-size:11px;padding:2px}.mx td{padding:7px 6px}.mx td.c{width:auto;padding:7px 2px;font-size:12px}.cmp{font-size:12.5px;table-layout:fixed}.cmp th,.cmp td{padding:8px 4px;overflow-wrap:anywhere;hyphens:auto}.cmp th:first-child,.cmp td:first-child{width:28%}.acts>li{padding:14px 14px 12px 48px}.acts>li:before{left:12px}.acts ul{padding-left:16px}.mx td.q small{display:none}.btn.sec{margin:10px 0 0}}
@media print{body{background:#fff}.print,.noprint{display:none}.card{box-shadow:none;break-inside:avoid;border-color:#ddd}.cta{background:#14202b !important;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.mx td,.bar .t i,.meter i,.acts li:before,.pill{-webkit-print-color-adjust:exact;print-color-adjust:exact}.wrap{padding:0}}
"""


def _ring(q):
    r, c = 80, 2 * 3.14159 * 80
    return (f'<svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="{r}" fill="none" stroke="#e4e1da" stroke-width="18"/>'
            f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#1f6f5c" stroke-width="18" stroke-linecap="round" '
            f'stroke-dasharray="{max(q, 0.004) * c:.1f} {c:.1f}"/></svg>')


def _cell(h, n):
    if not n:
        return '<td class="c c0">–</td>'
    r = h / n
    cls = "c0" if h == 0 else "c1" if r < 0.34 else "c2" if r < 0.67 else "c3"
    return f'<td class="c {cls}" title="{h} von {n} Antworten nennen die Marke">{h}/{n}</td>'


def render(brand, website, category, lang, qs, res, runs=3, date=None):
    a = analyze(brand, website, qs, res)
    b = html.escape(brand)
    date = date or time.strftime("%d.%m.%Y")
    vlabel, vcls = verdict(a["total"])
    eng_names = [ENGINE_LABEL.get(e, e) for e in a["engines"]]
    eng_text = " und ".join([", ".join(eng_names[:-1]), eng_names[-1]]) if len(eng_names) > 1 else "".join(eng_names)
    SRC = {"ChatGPT": "OpenAI (ChatGPT-Modell mit Websuche)", "Perplexity": "Perplexity", "Claude": "Anthropic (Claude mit Websuche)"}
    src_l = [SRC.get(n, n) for n in eng_names]
    src_text = " und ".join([", ".join(src_l[:-1]), src_l[-1]]) if len(src_l) > 1 else "".join(src_l)
    missing = [ENGINE_LABEL[e] for e in ENGINE_LABEL if e not in a["engines"]]
    miss_text = (f" {' und '.join(missing)} war zum Messzeitpunkt über die Schnittstelle nicht erreichbar und ist in diesem Bericht nicht enthalten." if missing else "")

    kpis = (f'<div class="kpi"><b>{a["own_hits"]} / {a["n"]}</b><span>Antworten nennen {b}</span></div>'
            f'<div class="kpi"><b>{"Platz " + str(a["rank"]) if a["rank"] else "nicht genannt"}</b><span>unter {a["brands_total"]} genannten Anbietern</span></div>'
            f'<div class="kpi"><b>{a["own_src"]}</b><span>Zitate der eigenen Website</span></div>')

    why = "".join(f'<div><b>{v}</b><p>{html.escape(t)}</p><a href="{u}" rel="noopener" target="_blank">{html.escape(s)}</a></div>' for v, t, s, u in FACTS)

    eng = "".join(f'<div><span>{html.escape(ENGINE_LABEL.get(e, e))}</span><b>{_pct(v["quote"])}</b>'
                  f'<div class="meter"><i style="width:{v["quote"] * 100:.1f}%"></i></div><span>{v["hits"]} von {v["n"]} Antworten</span></div>'
                  for e, v in a["per_engine"].items())

    top = a["ranking"][:10]
    if not any(x["own"] for x in top):
        top = top[:9] + [x for x in a["ranking"] if x["own"]]
    mx = max([x["share"] for x in top] + [0.01])
    bars = "".join(f'<div class="bar{" own" if x["own"] else ""}" title="{html.escape(x["name"])}: {x["count"]} von {a["n"]} Antworten">'
                   f'<span class="n">{html.escape(x["name"])}</span><span class="t"><i style="width:{x["share"] / mx * 100:.1f}%"></i></span>'
                   f'<span class="p">{_pct(x["share"])}</span></div>' for x in top)

    rows = ""
    for q in a["questions"]:
        others = ", ".join(html.escape(t) for t in q["top"]) or "keine Marken"
        rows += (f'<tr><td class="q">{html.escape(q["text"])}<small>Meistgenannt: {others}</small></td>'
                 + "".join(_cell(*q["cells"][e]) for e in a["engines"]) + "</tr>")
    head = "".join(f"<th>{html.escape(x)}</th>" for x in eng_names)

    srows = ""
    if a["sources"]:
        smx = max(s["count"] for s in a["sources"])
        for s in a["sources"]:
            tag = '<span class="tag own">eigene Website</span>' if s["kind"] == "own" else '<span class="tag comp">Wettbewerber</span>' if s["kind"] == "comp" else ""
            srows += (f'<div class="bar{" own" if s["kind"] == "own" else ""}"><span class="n">{html.escape(s["domain"])}{tag}</span>'
                      f'<span class="t"><i style="width:{s["count"] / smx * 100:.1f}%"></i></span><span class="p">{s["count"]}</span></div>')
    own_line = (f"Die eigene Website <b>{html.escape(a['domain'])}</b> wurde in <b>{a['own_src']}</b> von {a['n']} Antworten zitiert."
                if a["domain"] else "")

    ex = ""
    for r, positive in _excerpts(a):
        label = f'{ENGINE_LABEL.get(r["engine"], r["engine"])} auf die Frage „{html.escape(qs[r["q"]])}“'
        ex += (f'<blockquote class="quote{" pos" if positive else ""}"><cite>{"Hier wird " + b + " genannt" if positive else "Hier fehlt " + b}: {label}</cite>'
               f"{html.escape(_plain(r['text']))}</blockquote>")

    finds = "".join(f"<li><i>{i + 1}</i><span>{f}</span></li>" for i, f in enumerate(_findings(a)))
    acts = "".join(f'<li><h3>{t}<span class="prio">{p}</span></h3><p>{d}</p></li>' for t, d, p in _actions(a))

    mail = (f"mailto:{CONTACT}?subject=" + urllib.parse.quote(f"Pilot: Nennquote für {brand}")
            + "&body=" + urllib.parse.quote("Hallo Nennquote-Team,\n\nwir interessieren uns für den Pilot. Bitte schicken Sie uns die Konditionen.\n\nAgentur:\nAnzahl Kundenmarken (ca.):\n"))

    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>KI-Sichtbarkeits-Audit: {b} – Nennquote</title><style>{CSS}</style></head><body><div class="wrap">
<div class="top"><a class="logo" href="{SITE}/">Nenn<span>quote</span></a><button class="print" onclick="window.print()">Als PDF speichern</button></div>

<section class="card hero">
<div class="ring">{_ring(a["total"])}<div class="v"><b>{a["total"] * 100:.0f} %</b><small>Nennquote</small></div></div>
<div><p class="kicker">KI-Sichtbarkeits-Audit</p><h1>{b}</h1>
<span class="pill {vcls}">{vlabel}</span>
<p class="meta">{html.escape(category)} · Fragen auf {html.escape(lang)} · {date}<br>{len(qs)} Kundenfragen × {len(eng_names)} KI-Assistenten × {runs} Läufe = {a["n"]} ausgewertete Antworten</p>
<div class="kpis">{kpis}</div></div>
</section>

<section class="card"><h2>Das Wichtigste in Kürze</h2><p class="sub">Die Nennquote ist der Anteil der KI-Antworten, in denen {b} vorkommt.</p>
<ul class="find">{finds}</ul></section>

<section class="card"><h2>Warum das zählt</h2><p class="sub">Immer mehr Kaufentscheidungen beginnen mit einer Frage an einen KI-Assistenten. Wer in der Antwort fehlt, kommt in die engere Wahl oft gar nicht erst hinein.</p>
<div class="why">{why}</div></section>

<section class="card"><h2>Nennquote nach Assistent</h2><p class="sub">{eng_text} nutzen unterschiedliche Quellen und kommen deshalb oft zu unterschiedlichen Empfehlungen.</p>
<div class="eng">{eng}</div></section>

<section class="card"><h2>Wer stattdessen empfohlen wird</h2><p class="sub">Anteil der {a["n"]} Antworten, in denen ein Anbieter genannt wird. {b} ist grün hervorgehoben.</p>
<div class="bars">{bars}</div>{ex}</section>

<section class="card"><h2>Ergebnis je Kundenfrage</h2><p class="sub">Wie oft nennt jeder Assistent {b} bei dieser Frage? Jede Frage wurde {runs}-mal gestellt.</p>
<table class="mx"><thead><tr><th>Frage</th>{head}</tr></thead><tbody>{rows}</tbody></table>
<div class="legend"><span><i class="c0"></i>nie genannt</span><span><i class="c1"></i>selten</span><span><i class="c2"></i>oft</span><span><i class="c3"></i>immer</span></div></section>

<section class="card"><h2>Welche Quellen die KI heranzieht</h2><p class="sub">Websites, die in den Antworten am häufigsten als Quelle verlinkt wurden (Anzahl Antworten). {own_line}</p>
<div class="bars">{srows or '<p class="sub">In diesen Antworten wurden keine Quellen verlinkt.</p>'}</div></section>

<section class="card"><h2>Empfohlene nächste Schritte</h2><p class="sub">Abgeleitet aus den Ergebnissen oben, nach erwarteter Wirkung geordnet.</p>
<ol class="acts">{acts}</ol></section>

<section class="card cta noprint"><p class="kicker" style="color:#7fd8b6">Für Agenturen</p><h2>Aus einem Schnappschuss wird ein Verlauf</h2>
<p class="sub">Dieses Audit ist eine Momentaufnahme. Mit Nennquote messen Sie künftig die KI-Sichtbarkeit Ihrer Kundenmarken jede Woche und zeigen, was Ihre Arbeit bewirkt, in Reports unter Ihrem Logo.</p>
<table class="cmp"><thead><tr><th></th><th>Gratis-Audit</th><th>Nennquote-Pilot</th></tr></thead><tbody>
<tr><td>Messung</td><td>einmalig</td><td>jede Woche, mit Verlauf</td></tr>
<tr><td>Läufe je Frage</td><td>{runs}</td><td>mindestens 8 (stabilere Werte)</td></tr>
<tr><td>Fragen je Marke</td><td>{len(qs)}, automatisch gewählt</td><td>15, mit Ihnen abgestimmt</td></tr>
<tr><td>Wettbewerber</td><td>Momentaufnahme</td><td>Verlauf im direkten Vergleich</td></tr>
<tr><td>Report</td><td>Nennquote-Layout</td><td>Ihr Logo, Ihre Farben</td></tr>
</tbody></table>
<a class="btn" href="{html.escape(mail)}">Pilot-Konditionen anfragen</a><a class="btn sec" href="{SITE}/#audit">Weitere Marke prüfen</a>
<small>Wir suchen 10 Gründungsagenturen: Einrichtung durch uns, dauerhaft 40 % unter Listenpreis. Unverbindlich, Sie können auch einfach auf die E-Mail mit diesem Bericht antworten.</small></section>

<section class="card method"><h2>Methodik und Grenzen</h2>
<p>Gemessen am {date} über die offiziellen Schnittstellen von {src_text}.{miss_text} Die {len(qs)} Fragen wurden für die Kategorie „{html.escape(category)}“ formuliert, ohne den Markennamen zu nennen; jede Frage wurde {runs}-mal je Assistent gestellt. Genannte Marken wurden per KI aus den Antworten ausgelesen und Schreibvarianten zusammengeführt. Ausgewertet: {a["n"]} von {a["n_total"]} Anfragen.</p>
<p>KI-Antworten schwanken von Anfrage zu Anfrage. Antworten über die Schnittstellen können von den Apps abweichen; in unserem Vergleich fanden sich 58 bis 65 % der Marken aus der ChatGPT-App auch in den Schnittstellen-Antworten. Die Werte sind ein Trend-Indikator, keine feste Position. Zitierte Antworten stammen von KI-Assistenten; bitte prüfen Sie Fakten selbst, bevor Sie sich darauf verlassen. <a href="{SITE}/ratgeber/ki-sichtbarkeit-messen">Mehr zur Methodik</a></p></section>

<p class="foot">Erstellt von <a href="{SITE}/">Nennquote</a> · {CONTACT}</p>
</div></body></html>"""
