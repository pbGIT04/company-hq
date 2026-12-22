// GET /api/confirm?t=…: Anfrage bestätigen und in die Audit-Warteschlange stellen.
const crypto = require("crypto");
const { redis } = require("../lib/store");
const { esc, page, ICONS } = require("../lib/page");
const { sendMail } = require("../lib/mail");

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  const t = String((req.query || {}).t || "");
  if (!/^[A-Za-z0-9_-]{20,64}$/.test(t)) return res.status(400).send(page("Ungültiger Link", "", {
    tone: "warn", lead: "Dieser Bestätigungslink ist unvollständig. Bitte öffnen Sie den Link direkt aus der E-Mail oder fordern Sie das Audit neu an.",
    actions: '<a class="btn" href="/#audit">Audit neu anfordern</a>',
  }));
  const raw = await redis("GETDEL", `pending:${t}`);
  if (!raw) return res.status(410).send(page("Link abgelaufen oder schon verwendet", "", {
    tone: "warn", icon: "clock",
    lead: "Wenn Sie bereits bestätigt haben, ist alles in Ordnung: Ihr Audit ist unterwegs. Sonst ist der Link nach 48 Stunden abgelaufen, und Sie können das Audit einfach neu anfordern.",
    actions: '<a class="btn" href="/#audit">Audit neu anfordern</a><a class="btn sec" href="/">Zur Startseite</a>',
  }));
  const d = JSON.parse(raw);
  d.confirmed_at = new Date().toISOString();
  await redis("RPUSH", "queue:audit", JSON.stringify(d));
  await redis("HINCRBY", "stats:confirmed", d.src || "direkt", 1);
  if (d.waitlist) await redis("HSET", "waitlist", d.email, JSON.stringify({ brand: d.brand, url: d.url, at: d.confirmed_at, marketing: d.marketing, src: d.src }));
  if (d.listing && d.listing.publish) {
    await redis("HSET", "dir:applications", d.email, JSON.stringify({ name: d.brand, url: d.url, city: d.listing.city, services: d.listing.services, at: d.confirmed_at }));
    try {
      await sendMail({ to: process.env.MAIL_REPLY_TO || "kontakt@nennquote.com", subject: `Neuer Verzeichnis-Antrag: ${d.brand}`,
        html: `<p>${esc(d.brand)} (${esc(d.listing.city)}) möchte ins GEO-Agenturverzeichnis: ${esc(d.url)}</p><p>Wird von Claude geprüft (Redis dir:applications).</p>`,
        text: `${d.brand} (${d.listing.city}) möchte ins GEO-Agenturverzeichnis: ${d.url}` });
    } catch (e) { /* Hinweis-Mail ist optional */ }
  }
  let joinToken = "";
  if (!d.waitlist) {
    joinToken = crypto.randomBytes(24).toString("base64url");
    await redis("SET", `join:${joinToken}`, JSON.stringify({ email: d.email, brand: d.brand, url: d.url, marketing: d.marketing }), "EX", 604800);
  }
  return res.status(200).send(page("Bestätigt: Ihr Audit läuft", `
<div class="time">${ICONS.clock}<span><strong>Meist in wenigen Stunden in Ihrem Postfach</strong>, in der Regel innerhalb von 24 Stunden. Sie müssen nichts weiter tun und können diese Seite schließen.</span></div>
<div class="box"><h2>Das steht in Ihrem Audit</h2><ul>
<li><span><strong>Nennquote</strong>: wie oft ChatGPT, Perplexity und Claude ${esc(d.brand)} bei 10 typischen Kundenfragen nennen</span></li>
<li><span><strong>Wettbewerber</strong>, die die Assistenten stattdessen empfehlen</span></li>
<li><span><strong>Ergebnis je Kundenfrage</strong>: wo die Marke fehlt und wo sie gewinnt</span></li>
<li><span><strong>Zitierte Quellen</strong>: welche Websites die Assistenten heranziehen und ob die eigene dabei ist</span></li>
<li><span><strong>Konkrete nächste Schritte</strong>, abgeleitet aus den Ergebnissen</span></li>
</ul></div>
${d.listing && d.listing.publish ? `<div class="box"><h2>Verzeichniseintrag</h2><ul><li><span>Wir prüfen den Eintrag für ${esc(d.brand)} und veröffentlichen ihn in der Regel innerhalb einer Woche auf <a href="/geo-agenturen">nennquote.com/geo-agenturen</a>. Sie erhalten keine weiteren E-Mails dazu, außer Sie wünschen es.</span></li></ul></div>` : ""}
${d.waitlist ? '<div class="box"><h2>Warteliste</h2><ul><li><span>Sie stehen unverbindlich auf der Warteliste für Gründungsagenturen und erhalten zum Start ein Angebot mit dauerhaft 40 % Rabatt.</span></li></ul></div>' : `
<form class="box join" method="post" action="/api/join"><h2>Für Agenturen: 40 % Gründungsrabatt sichern</h2>
<p>Nennquote startet in Kürze mit wöchentlichen White-label-Reports. Auf der Warteliste erhalten Sie zum Start ein Angebot mit dauerhaft 40 % Rabatt. Kostenlos und unverbindlich.</p>
<input type="hidden" name="t" value="${joinToken}"><button class="btn" type="submit">Auf die Warteliste setzen</button></form>`}
<p class="small" style="font-size:15px">Bis dahin: <a href="/beispiel-audit" style="color:var(--acc);font-weight:600">So sieht ein fertiger Report aus</a></p>
<p class="small">Tipp: Speichern Sie „Nennquote“ als Kontakt, damit der Bericht nicht im Spam landet.</p>`, {
    icon: "check", step: 2,
    lead: `Danke! Wir erstellen jetzt das KI-Sichtbarkeits-Audit für <strong>${esc(d.brand)}</strong> und schicken es an ${esc(d.email)}.`,
  }));
};
