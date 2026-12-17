// POST /api/audit: Anfrage speichern (pending, 48 h) und Bestätigungsmail senden (Double-Opt-in).
const crypto = require("crypto");
const { redis } = require("../lib/store");
const { sendMail } = require("../lib/mail");
const { esc, page } = require("../lib/page");

const LANGS = ["Deutsch", "Englisch", "Niederländisch", "Französisch", "Italienisch", "Spanisch", "Polnisch"];
const clip = (v, n) => String(v || "").trim().slice(0, n);

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  if (req.method !== "POST") return res.status(405).send(page("Nicht erlaubt", ""));
  const b = req.body || {};
  if (b.website2) return res.status(200).send(page("Danke", "<p>Bitte prüfen Sie Ihr Postfach.</p>")); // Honeypot
  const d = {
    brand: clip(b.brand, 120), url: clip(b.url, 300), category: clip(b.category, 160),
    lang: LANGS.includes(b.lang) ? b.lang : "Deutsch", email: clip(b.email, 200).toLowerCase(),
    marketing: !!b.marketing, waitlist: !!b.warteliste, consent: !!b.consent,
  };
  if (!d.brand || !d.category || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(d.email) || !/^https?:\/\//.test(d.url) || !d.consent)
    return res.status(400).send(page("Angaben unvollständig", "<p>Bitte füllen Sie alle Pflichtfelder aus und bestätigen Sie die Einwilligung.</p>"));

  const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "x";
  const ipHash = crypto.createHash("sha256").update(ip + (process.env.HASH_SALT || "")).digest("hex").slice(0, 16);
  const n = await redis("INCR", `rl:${ipHash}`); if (n === 1) await redis("EXPIRE", `rl:${ipHash}`, 86400);
  const m = await redis("INCR", `rlm:${d.email}`); if (m === 1) await redis("EXPIRE", `rlm:${d.email}`, 86400);
  if (n > 3 || m > 2) return res.status(429).send(page("Zu viele Anfragen", "<p>Bitte versuchen Sie es morgen erneut.</p>"));

  const token = crypto.randomBytes(24).toString("base64url");
  d.requested_at = new Date().toISOString();
  await redis("SET", `pending:${token}`, JSON.stringify(d), "EX", 172800);

  const link = `${process.env.SITE_URL || "https://nennquote.com"}/api/confirm?t=${token}`;
  await sendMail({
    to: d.email, subject: "Bitte bestätigen Sie Ihre Audit-Anfrage",
    html: `<p>Guten Tag,</p>
<p>Sie haben auf nennquote.com ein kostenloses Audit für <b>${esc(d.brand)}</b> angefordert. Bitte bestätigen Sie Ihre E-Mail-Adresse mit diesem Link:</p>
<p><a href="${link}">${link}</a></p>
<p>Der Link gilt 48 Stunden. Wenn Sie nichts angefordert haben, ignorieren Sie diese E-Mail; Ihre Angaben werden dann automatisch gelöscht.</p>
<p>Viele Grüße<br>Nennquote</p>`,
    text: `Guten Tag,

Sie haben auf nennquote.com ein kostenloses Audit für ${d.brand} angefordert. Bitte bestätigen Sie Ihre E-Mail-Adresse mit diesem Link:

${link}

Der Link gilt 48 Stunden. Wenn Sie nichts angefordert haben, ignorieren Sie diese E-Mail; Ihre Angaben werden dann automatisch gelöscht.

Viele Grüße
Nennquote
`,
  });
  return res.status(200).send(page("Fast geschafft", "<p>Wir haben Ihnen eine E-Mail geschickt. Bitte klicken Sie auf den Bestätigungslink. Danach erhalten Sie Ihr Audit in der Regel innerhalb von 24 Stunden.</p>"));
};
