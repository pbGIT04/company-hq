// GET /api/confirm?t=…: Anfrage bestätigen und in die Audit-Warteschlange stellen.
const crypto = require("crypto");
const { redis } = require("../lib/store");
const { page, confirmedPage } = require("../lib/page");

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  const t = String((req.query || {}).t || "");
  if (!/^[A-Za-z0-9_-]{20,64}$/.test(t)) return res.status(400).send(page("Ungültiger Link", "<p>Der Link ist unvollständig. Bitte kopieren Sie ihn vollständig aus der E-Mail oder fordern Sie das Audit erneut an.</p>"));
  const raw = await redis("GETDEL", `pending:${t}`);
  if (!raw) return res.status(410).send(page("Link abgelaufen oder bereits verwendet", "<p>Falls Sie schon bestätigt haben, ist Ihr Audit bereits in Arbeit und kommt per E-Mail. Andernfalls fordern Sie es auf der Startseite bitte erneut an.</p>"));
  const d = JSON.parse(raw);
  d.confirmed_at = new Date().toISOString();
  await redis("RPUSH", "queue:audit", JSON.stringify(d));
  let joinToken = "";
  if (d.waitlist) {
    await redis("HSET", "waitlist", d.email, JSON.stringify({ brand: d.brand, url: d.url, at: d.confirmed_at, marketing: d.marketing }));
  } else {
    // Einmal-Token, damit man sich direkt von der Bestätigungsseite aus auf die Warteliste setzen kann (7 Tage gültig).
    joinToken = crypto.randomBytes(24).toString("base64url");
    await redis("SET", `join:${joinToken}`, JSON.stringify({ email: d.email, brand: d.brand, url: d.url, marketing: d.marketing }), "EX", 604800);
  }
  return res.status(200).send(confirmedPage({ brand: d.brand, waitlist: d.waitlist, joinToken }));
};
