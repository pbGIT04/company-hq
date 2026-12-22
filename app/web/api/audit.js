// POST /api/audit: Anfrage speichern (pending, 48 h) und Bestätigungsmail senden (Double-Opt-in).
const crypto = require("crypto");
const { redis } = require("../lib/store");
const { sendMail, button } = require("../lib/mail");
const { esc, page, ICONS } = require("../lib/page");

const LANGS = ["Deutsch", "Englisch", "Niederländisch", "Französisch", "Italienisch", "Spanisch", "Polnisch"];
const clip = (v, n) => String(v || "").trim().slice(0, n);

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  if (req.method !== "POST") return res.status(405).send(page("Nicht erlaubt", ""));
  const b = req.body || {};
  if (b.website2) return res.status(200).send(page("Danke", "<p>Bitte prüfen Sie Ihr Postfach.</p>", { icon: "mail" })); // Honeypot
  const d = {
    brand: clip(b.brand, 120), url: clip(b.url, 300), category: clip(b.category, 160),
    lang: LANGS.includes(b.lang) ? b.lang : "Deutsch", email: clip(b.email, 200).toLowerCase(),
    marketing: !!b.marketing, waitlist: !!b.warteliste, consent: !!b.consent,
    src: clip(b.src, 80).replace(/[^\w.:/-]/g, "") || "direkt",
  };
  if (d.url && !/^https?:\/\//i.test(d.url)) d.url = "https://" + d.url;
  // Eintrag ins GEO-Agenturverzeichnis (Formular auf /geo-agenturen): Audit der eigenen Agentur + Antrag
  if (b.listing === "1") {
    const SERV = ["GEO / KI-Sichtbarkeit", "SEO", "SEA", "Social Media", "Webdesign", "Content"];
    const sv = [].concat(b.services || []).map(String).filter((x) => SERV.includes(x));
    d.listing = { city: clip(b.city, 80), services: sv, publish: !!b.publish };
    if (!d.category && d.listing.city) d.category = `Online-Marketing-Agentur, ${d.listing.city}`;
    if (!d.listing.city || !d.listing.publish) d.category = "";
  }
  if (!d.brand || !d.category || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || !/^https?:\/\//.test(d.url) || !d.consent)
    return res.status(400).send(page("Angaben unvollständig", "", {
      tone: "warn", lead: "Bitte füllen Sie alle Pflichtfelder aus, geben Sie die Website an und bestätigen Sie die Einwilligung.",
      actions: '<a class="btn" href="/#audit">Zurück zum Formular</a>',
    }));

  const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "x";
  const ipHash = crypto.createHash("sha256").update(ip + (process.env.HASH_SALT || "")).digest("hex").slice(0, 16);
  const n = await redis("INCR", `rl:${ipHash}`); if (n === 1) await redis("EXPIRE", `rl:${ipHash}`, 86400);
  const m = await redis("INCR", `rlm:${d.email}`); if (m === 1) await redis("EXPIRE", `rlm:${d.email}`, 86400);
  if (n > 3 || m > 2) return res.status(429).send(page("Zu viele Anfragen", "", {
      tone: "warn", icon: "clock", lead: "Für diese E-Mail-Adresse oder diesen Anschluss kamen heute schon mehrere Anfragen. Bitte versuchen Sie es morgen erneut.",
    }));

  await redis("HINCRBY", "stats:requests", d.src, 1);
  const token = crypto.randomBytes(24).toString("base64url");
  d.requested_at = new Date().toISOString();
  await redis("SET", `pending:${token}`, JSON.stringify(d), "EX", 172800);

  const link = `${process.env.SITE_URL || "https://nennquote.com"}/api/confirm?t=${token}`;
  await sendMail({
    to: d.email, subject: "Bitte bestätigen: Ihr Nennquote-Audit",
    html: `<p style="margin:0 0 14px">Guten Tag,</p>
<p style="margin:0 0 14px">Sie haben auf nennquote.com ein kostenloses KI-Sichtbarkeits-Audit für <b>${esc(d.brand)}</b> angefordert. Bitte bestätigen Sie Ihre E-Mail-Adresse, dann startet die Messung:</p>
${button(link, "Audit bestätigen")}
<p style="margin:0 0 14px;font-size:14.5px;color:#36424e">Danach stellen wir 10 typische Kundenfragen mehrfach an ChatGPT, Perplexity und Claude. Den Bericht erhalten Sie meist innerhalb weniger Stunden, in der Regel innerhalb von 24 Stunden.</p>
<p style="margin:0 0 14px;font-size:13px;color:#5b6875">Der Link gilt 48 Stunden: <a href="${link}" style="color:#5b6875">${link}</a><br>Wenn Sie nichts angefordert haben, ignorieren Sie diese E-Mail; Ihre Angaben werden dann automatisch gelöscht.</p>
<p style="margin:0">Viele Grüße<br>Nennquote</p>`,
    text: `Guten Tag,

Sie haben auf nennquote.com ein kostenloses KI-Sichtbarkeits-Audit für ${d.brand} angefordert. Bitte bestätigen Sie Ihre E-Mail-Adresse, dann startet die Messung:

${link}

Danach stellen wir 10 typische Kundenfragen mehrfach an ChatGPT, Perplexity und Claude. Den Bericht erhalten Sie meist innerhalb weniger Stunden, in der Regel innerhalb von 24 Stunden.

Der Link gilt 48 Stunden. Wenn Sie nichts angefordert haben, ignorieren Sie diese E-Mail; Ihre Angaben werden dann automatisch gelöscht.

Viele Grüße
Nennquote
`,
  });
  return res.status(200).send(page("Fast geschafft: Bitte E-Mail bestätigen", `
<div class="box"><h2>So geht es weiter</h2><ul>
<li><span>Öffnen Sie die E-Mail <strong>„Bitte bestätigen: Ihr Nennquote-Audit“</strong> und klicken Sie auf <strong>Audit bestätigen</strong>.</span></li>
<li><span>Keine E-Mail da? Sehen Sie bitte im <strong>Spam- oder Werbung-Ordner</strong> nach. Absender ist „Nennquote“.</span></li>
<li><span>Der Link gilt 48 Stunden. Ohne Bestätigung löschen wir Ihre Angaben automatisch.</span></li>
</ul></div>
<div class="time">${ICONS.clock}<span><strong>Danach dauert es meist nur wenige Stunden.</strong> Für <strong>${esc(d.brand)}</strong> stellen wir 10 Kundenfragen mehrfach an ChatGPT, Perplexity und Claude. Den Bericht schicken wir in der Regel innerhalb von 24 Stunden.</span></div>`, {
    icon: "mail", pulse: true, step: 1,
    lead: `Wir haben eine Bestätigungs-E-Mail an <strong>${esc(d.email)}</strong> geschickt. Ein Klick darauf, und Ihr Audit startet.`,
    actions: '<a class="btn sec" href="/">Zur Startseite</a>',
  }));
};
