// POST /api/join (t=…): bestätigte Audit-Anfrage nachträglich auf die Warteliste setzen.
const { redis } = require("../lib/store");
const { page, joinedPage } = require("../lib/page");

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  if (req.method !== "POST") return res.status(405).send(page("Nicht erlaubt", ""));
  const t = String((req.body || {}).t || "");
  if (!/^[A-Za-z0-9_-]{20,64}$/.test(t)) return res.status(400).send(page("Ungültige Anfrage", ""));
  const raw = await redis("GETDEL", `join:${t}`);
  if (!raw) return res.status(410).send(page("Link abgelaufen oder bereits verwendet", "<p>Wenn Sie sich gerade eingetragen haben, stehen Sie bereits auf der Warteliste.</p>"));
  const d = JSON.parse(raw);
  await redis("HSET", "waitlist", d.email, JSON.stringify({ brand: d.brand, url: d.url, at: new Date().toISOString(), marketing: d.marketing, via: "confirm-page" }));
  return res.status(200).send(joinedPage());
};
