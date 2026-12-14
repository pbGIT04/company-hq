// GET /api/confirm?t=…: Anfrage bestätigen und in die Audit-Warteschlange stellen.
const { redis } = require("../lib/store");
const { page } = require("../lib/page");

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  const t = String((req.query || {}).t || "");
  if (!/^[A-Za-z0-9_-]{20,64}$/.test(t)) return res.status(400).send(page("Ungültiger Link", ""));
  const raw = await redis("GETDEL", `pending:${t}`);
  if (!raw) return res.status(410).send(page("Link abgelaufen oder bereits verwendet", "<p>Fordern Sie das Audit bitte erneut an.</p>"));
  const d = JSON.parse(raw);
  d.confirmed_at = new Date().toISOString();
  await redis("RPUSH", "queue:audit", JSON.stringify(d));
  if (d.waitlist) await redis("HSET", "waitlist", d.email, JSON.stringify({ brand: d.brand, url: d.url, at: d.confirmed_at, marketing: d.marketing }));
  return res.status(200).send(page("Danke, bestätigt", "<p>Ihr Audit wird erstellt. Sie erhalten es in der Regel innerhalb von 24 Stunden per E-Mail.</p>" + (d.waitlist ? "<p>Sie stehen außerdem unverbindlich auf der Warteliste für Gründungsagenturen.</p>" : "")));
};
