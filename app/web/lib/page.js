// Gemeinsames Layout für die Seiten der API (Bestätigung, Fehler). Gleiche Markenfarben wie index.html.
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const CSS = `:root{--ink:#14202b;--mut:#5b6875;--bg:#fbfaf7;--card:#fff;--line:#e4e1da;--acc:#1f6f5c;--acc2:#e9f3ef;--warn:#9a5b12;--warn2:#fbf1e3}
*{box-sizing:border-box}body{margin:0;font:17px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--acc)}
header{padding:18px 0;border-bottom:1px solid var(--line);background:var(--bg)}
.w{max-width:720px;margin:0 auto;padding:0 22px}
.logo{font-weight:750;letter-spacing:-.02em;color:var(--ink);text-decoration:none;font-size:18px}.logo span{color:var(--acc)}
main{padding:48px 0 64px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:40px 36px;box-shadow:0 1px 2px rgba(20,32,43,.04),0 12px 32px -18px rgba(20,32,43,.18)}
.ico{width:64px;height:64px;border-radius:50%;background:var(--acc2);display:grid;place-items:center;margin-bottom:22px}
.ico.warn{background:var(--warn2)}.ico svg{width:30px;height:30px}
.ico.pulse{animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 rgba(31,111,92,.25)}50%{box-shadow:0 0 0 12px rgba(31,111,92,0)}}
h1{font-size:32px;line-height:1.15;letter-spacing:-.02em;margin:0 0 12px}
.lead{font-size:19px;color:var(--mut);margin:0 0 28px}.lead b{color:var(--ink)}
ol.steps{list-style:none;margin:0 0 30px;padding:0;display:grid;gap:0}
ol.steps li{display:grid;grid-template-columns:32px 1fr;gap:14px;position:relative;padding-bottom:18px}
ol.steps li:not(:last-child)::before{content:"";position:absolute;left:15px;top:32px;bottom:2px;width:2px;background:var(--line)}
ol.steps li.done:not(:last-child)::before{background:var(--acc)}
.dot{width:32px;height:32px;border-radius:50%;border:2px solid var(--line);background:#fff;display:grid;place-items:center;font-size:14px;font-weight:700;color:var(--mut)}
li.done .dot{background:var(--acc);border-color:var(--acc);color:#fff}
li.now .dot{border-color:var(--acc);color:var(--acc);box-shadow:0 0 0 4px var(--acc2)}
.st b{display:block;font-size:16px;padding-top:4px}.st span{font-size:15px;color:var(--mut)}
li.now .st b{color:var(--acc)}
.box{background:var(--acc2);border-radius:12px;padding:18px 20px;margin:0 0 18px}
.box h2{font-size:16px;margin:0 0 8px}.box ul{margin:0;padding-left:20px;color:var(--ink)}.box li{margin:3px 0;font-size:15.5px}
.box.plain{background:var(--bg);border:1px solid var(--line)}
.hint{font-size:14.5px;color:var(--mut);margin:0}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:600;font-size:16px}
.btn.sec{background:transparent;color:var(--acc);border:1.5px solid var(--acc)}
.acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}
footer{padding:0 0 36px;color:var(--mut);font-size:14px;text-align:center}footer a{color:var(--mut)}
@media(max-width:600px){.card{padding:28px 20px}h1{font-size:26px}.lead{font-size:17px}main{padding:28px 0 48px}}`;

const ICONS = {
  mail: `<svg viewBox="0 0 24 24" fill="none" stroke="#1f6f5c" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>`,
  check: `<svg viewBox="0 0 24 24" fill="none" stroke="#1f6f5c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5 10 17 19 7.5"/></svg>`,
  warn: `<svg viewBox="0 0 24 24" fill="none" stroke="#9a5b12" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5M12 16.5h.01"/></svg>`,
};

// Fortschritt: 4 Schritte, `at` = Index des aktuellen Schritts (0-basiert).
const STEPS = [
  ["Anfrage gesendet", "Ihre Angaben sind bei uns."],
  ["E-Mail bestätigen", "Ein Klick auf den Link in unserer E-Mail."],
  ["Audit wird erstellt", "Wir stellen 10 Kundenfragen mehrfach an ChatGPT, Perplexity und Claude."],
  ["Bericht im Postfach", "Meist innerhalb weniger Stunden, spätestens nach 24 Stunden."],
];
function steps(at) {
  return `<ol class="steps">${STEPS.map(([t, s], i) =>
    `<li class="${i < at ? "done" : i === at ? "now" : ""}"><div class="dot">${i < at ? "✓" : i + 1}</div><div class="st"><b>${t}</b><span>${s}</span></div></li>`).join("")}</ol>`;
}

function layout(title, inner) {
  return `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${esc(title)} – Nennquote</title><style>${CSS}</style></head>
<body><header><div class="w"><a class="logo" href="/">Nenn<span>quote</span></a></div></header>
<main><div class="w"><div class="card">${inner}</div></div></main>
<footer>© Nennquote · <a href="/impressum.html">Impressum</a> · <a href="/datenschutz.html">Datenschutz</a></footer></body></html>`;
}

// Einfache Meldung (Fehler, Hinweise). Signatur wie bisher: page(title, bodyHtml).
function page(title, body, { icon = "warn" } = {}) {
  return layout(title, `<div class="ico ${icon === "warn" ? "warn" : ""}">${ICONS[icon] || ICONS.warn}</div><h1>${esc(title)}</h1>${body}<div class="acts"><a class="btn sec" href="/">Zur Startseite</a></div>`);
}

const AUDIT_CONTENT = `<div class="box"><h2>Das steht in Ihrem Audit</h2><ul>
<li>Wie oft die Marke genannt wird, je Assistent und je Frage</li>
<li>Welche Wettbewerber stattdessen genannt werden</li>
<li>Welche Websites die Assistenten als Quellen zitieren</li>
<li>Konkrete nächste Schritte für mehr KI-Sichtbarkeit</li></ul></div>`;

// Nach dem Absenden des Formulars.
function sentPage({ brand, email }) {
  return layout("Bitte E-Mail bestätigen", `<div class="ico pulse">${ICONS.mail}</div>
<h1>Fast geschafft: Bitte bestätigen Sie Ihre E&#8209;Mail</h1>
<p class="lead">Wir haben eine E-Mail an <b>${esc(email)}</b> geschickt. Ein Klick auf „Audit bestätigen“ genügt, dann starten wir das Audit für <b>${esc(brand)}</b>.</p>
${steps(1)}
<div class="box plain"><p class="hint"><b>Keine E-Mail da?</b> Sehen Sie bitte im Spam- oder Werbe-Ordner nach. Absender ist audit@nennquote.com. Der Link gilt 48 Stunden; ohne Bestätigung löschen wir Ihre Angaben automatisch.</p></div>`);
}

// Nach dem Klick auf den Bestätigungslink.
function confirmedPage({ brand, waitlist, joinToken }) {
  return layout("Audit gestartet", `<div class="ico">${ICONS.check}</div>
<h1>Danke! Das Audit für ${esc(brand)} ist in Arbeit</h1>
<p class="lead">Ihre E-Mail-Adresse ist bestätigt. Sie müssen nichts weiter tun: Der fertige Bericht kommt als HTML-Datei per E-Mail, meist innerhalb weniger Stunden.</p>
${steps(2)}
${AUDIT_CONTENT}
${waitlist
    ? `<div class="box plain"><p class="hint"><b>Warteliste:</b> Sie stehen unverbindlich auf der Warteliste für Gründungsagenturen und erhalten zum Start ein Angebot mit dauerhaft 40 % Rabatt.</p></div>`
    : `<div class="box plain"><p class="hint" style="margin-bottom:12px"><b>Für Agenturen:</b> Nennquote liefert diese Messung bald wöchentlich und unter Ihrem Logo. Auf der Warteliste erhalten Sie zum Start ein Angebot mit dauerhaft 40 % Rabatt. Unverbindlich, es wird nichts verkauft.</p>
<form method="post" action="/api/join" style="margin:0"><input type="hidden" name="t" value="${esc(joinToken || "")}"><button class="btn" type="submit" style="border:0;cursor:pointer;font:inherit;font-weight:600">Auf die Warteliste setzen</button></form></div>`}
<div class="acts"><a class="btn sec" href="/#so">So messen wir</a></div>`);
}

// Nach dem Eintrag in die Warteliste von der Bestätigungsseite aus.
function joinedPage() {
  return layout("Auf der Warteliste", `<div class="ico">${ICONS.check}</div>
<h1>Sie stehen auf der Warteliste</h1>
<p class="lead">Danke! Zum Start erhalten Sie ein Angebot mit dauerhaft 40 % Gründungsrabatt. Ihr Audit kommt wie angekündigt per E-Mail.</p>
<div class="acts"><a class="btn sec" href="/">Zur Startseite</a></div>`);
}

module.exports = { esc, page, sentPage, confirmedPage, joinedPage };
