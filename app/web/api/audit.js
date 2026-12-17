// POST /api/audit: Anfrage speichern (pending, 48 h) und Bestätigungsmail senden (Double-Opt-in).
const crypto = require("crypto");
const { redis } = require("../lib/store");
const { sendMail } = require("../lib/mail");
const { esc, page, sentPage } = require("../lib/page");

const LANGS = ["Deutsch", "Englisch", "Niederländisch", "Französisch", "Italienisch", "Spanisch", "Polnisch"];
const clip = (v, n) => String(v || "").trim().slice(0, n);
const d0 = (v) => clip(v, 120);

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  if (req.method !== "POST") return res.status(405).send(page("Nicht erlaubt", ""));
  const b = req.body || {};
  if (b.website2) return res.status(200).send(sentPage({ brand: d0(b.brand), email: d0(b.email) })); // Honeypot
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
    to: d.email, subject: "Bitte bestätigen: Ihr Nennquote-Audit",
    html: `<div style="font:16px/1.55 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#14202b;max-width:520px;margin:0 auto;padding:24px">
<p style="font-weight:700;font-size:18px;margin:0 0 20px">Nenn<span style="color:#1f6f5c">quote</span></p>
<p>Guten Tag,</p><p>Sie haben ein kostenloses KI-Sichtbarkeits-Audit für <b>${esc(d.brand)}</b> angefordert. Bitte bestätigen Sie Ihre E-Mail-Adresse, dann starten wir:</p>
<p style="margin:26px 0"><a href="${link}" style="background:#1f6f5c;color:#fff;padding:13px 22px;border-radius:8px;text-decoration:none;font-weight:600;display:inline-block">Audit bestätigen</a></p>
<p style="color:#5b6875;font-size:14px">Der Link gilt 48 Stunden. Den Bericht erhalten Sie danach meist innerhalb weniger Stunden. Wenn Sie nichts angefordert haben, ignorieren Sie diese E-Mail; Ihre Angaben werden dann automatisch gelöscht.</p>
<p style="color:#5b6875;font-size:14px">Nennquote</p></div>`,
  });
  return res.status(200).send(sentPage(d));
};
