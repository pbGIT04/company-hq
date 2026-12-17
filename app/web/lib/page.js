// Gestaltete Antwortseiten (Bestätigung, Fehler) im Look der Startseite.
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

const ICONS = {
  mail: '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m4 7 8 6 8-6"/></svg>',
  check: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
  alert: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 8v5"/><path d="M12 16.5v.01"/><circle cx="12" cy="12" r="9"/></svg>',
  clock: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
};

const STEPS = ["Anfrage gesendet", "E-Mail bestätigen", "Audit im Postfach"];

// current: Index des aktiven Schritts (0-2); alle davor gelten als erledigt.
function steps(current) {
  const li = STEPS.map((label, i) => {
    const state = i < current ? "done" : i === current ? "now" : "next";
    const dot = state === "done" ? ICONS.check : `<span>${i + 1}</span>`;
    const aria = state === "now" ? ' aria-current="step"' : "";
    return `<li class="${state}"${aria}><i>${dot}</i><b>${label}</b></li>`;
  }).join("");
  return `<ol class="steps">${li}</ol>`;
}

const CSS = `
:root{--ink:#14202b;--mut:#5b6875;--bg:#fbfaf7;--card:#fff;--line:#e4e1da;--acc:#1f6f5c;--acc2:#e9f3ef;--warn:#9a5b13;--warn2:#fbf1e4}
*{box-sizing:border-box}
body{margin:0;font:17px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg);min-height:100vh;display:flex;flex-direction:column}
body:before{content:"";position:fixed;inset:0 0 auto;height:340px;background:radial-gradient(60% 100% at 50% 0,var(--acc2),transparent);z-index:-1}
header{padding:18px 22px;max-width:1040px;width:100%;margin:0 auto}
.logo{font-weight:750;letter-spacing:-.02em;color:var(--ink);text-decoration:none;font-size:18px}.logo span{color:var(--acc)}
main{flex:1;padding:24px 18px 48px}
.card{max-width:580px;margin:0 auto;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:40px 40px 32px;box-shadow:0 1px 2px rgba(20,32,43,.04),0 12px 32px -12px rgba(20,32,43,.12);animation:up .45s ease-out both}
@keyframes up{from{opacity:0;transform:translateY(10px)}}
.badge{width:64px;height:64px;border-radius:50%;display:grid;place-items:center;background:var(--acc2);margin:0 auto 18px;position:relative}
.badge svg{width:30px;height:30px;fill:none;stroke:var(--acc);stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.badge.pulse:after{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid var(--acc);opacity:0;animation:ring 2.4s ease-out infinite}
@keyframes ring{0%{transform:scale(1);opacity:.45}100%{transform:scale(1.5);opacity:0}}
.badge.warn{background:var(--warn2)}.badge.warn svg{stroke:var(--warn)}
h1{font-size:28px;line-height:1.2;letter-spacing:-.015em;margin:0 0 10px;text-align:center}
.lead{text-align:center;color:var(--mut);margin:0 auto 26px;max-width:460px}
.lead strong{color:var(--ink);overflow-wrap:anywhere}
.steps{list-style:none;margin:0 0 28px;padding:0;display:grid;grid-template-columns:repeat(3,1fr);position:relative}
.steps:before{content:"";position:absolute;top:15px;left:16.6%;right:16.6%;height:2px;background:var(--line)}
.steps li{display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;position:relative;font-size:13px;color:var(--mut)}
.steps i{width:32px;height:32px;border-radius:50%;display:grid;place-items:center;background:var(--card);border:2px solid var(--line);font-style:normal;font-weight:700;font-size:14px}
.steps i svg{width:16px;height:16px;fill:none;stroke:#fff;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.steps .done i{background:var(--acc);border-color:var(--acc)}
.steps .now i{border-color:var(--acc);color:var(--acc);box-shadow:0 0 0 5px var(--acc2)}
.steps .now b{color:var(--ink)}.steps b{font-weight:600}
.box{background:var(--bg);border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin:0 0 16px}
.box h2{font-size:15px;margin:0 0 10px;letter-spacing:.01em}
.box ul{margin:0;padding:0;list-style:none;display:grid;gap:10px}
.box li{display:flex;gap:10px;font-size:15px;color:var(--mut);line-height:1.45}
.box li:before{content:"";flex:0 0 6px;height:6px;border-radius:50%;background:var(--acc);margin-top:8px}
.box li strong{color:var(--ink);font-weight:600}
.time{display:flex;gap:12px;align-items:flex-start;background:var(--acc2);border-radius:12px;padding:14px 18px;margin:0 0 16px;font-size:15px}
.time svg{flex:0 0 22px;width:22px;height:22px;fill:none;stroke:var(--acc);stroke-width:1.8;stroke-linecap:round;margin-top:1px}
.card>p{color:var(--mut);font-size:15px;text-align:center}
.actions{text-align:center;margin-top:24px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.btn{display:inline-block;background:var(--acc);color:#fff;padding:12px 20px;border-radius:8px;text-decoration:none;font-weight:600;font-size:15px}
.btn.sec{background:transparent;color:var(--acc);border:1.5px solid var(--acc)}
.join p{font-size:15px;color:var(--mut);margin:0 0 14px}.join .btn{border:0;cursor:pointer;font:inherit;font-weight:600}
.small{font-size:13px;color:var(--mut);text-align:center;margin:18px 0 0}
.small a{color:var(--mut)}
footer{padding:22px;text-align:center;color:var(--mut);font-size:13px}footer a{color:var(--mut)}
@media(max-width:560px){.card{padding:30px 20px 24px;border-radius:14px}h1{font-size:24px}.steps li{font-size:12px}}
@media(prefers-reduced-motion:reduce){.card,.badge.pulse:after{animation:none}}
`;

// opts: { icon: "mail"|"check"|"alert"|"clock", tone: "warn", pulse: bool, step: 0-2, lead: html, actions: html }
function page(title, body, opts = {}) {
  const icon = ICONS[opts.icon || (opts.tone === "warn" ? "alert" : "check")];
  const badgeCls = ["badge", opts.tone === "warn" ? "warn" : "", opts.pulse ? "pulse" : ""].filter(Boolean).join(" ");
  const actions = opts.actions || '<a class="btn sec" href="/">Zur Startseite</a>';
  return `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>${esc(title)} – Nennquote</title>
<style>${CSS}</style></head>
<body><header><a class="logo" href="/">Nenn<span>quote</span></a></header>
<main><div class="card">
<div class="${badgeCls}">${icon}</div>
<h1>${esc(title)}</h1>
${opts.lead ? `<p class="lead">${opts.lead}</p>` : ""}
${typeof opts.step === "number" ? steps(opts.step) : ""}
${body}
<div class="actions">${actions}</div>
</div></main>
<footer>© Nennquote · <a href="/impressum.html">Impressum</a> · <a href="/datenschutz.html">Datenschutz</a></footer>
</body></html>`;
}

module.exports = { esc, page, ICONS };
