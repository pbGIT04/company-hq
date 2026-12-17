// POST /api/join (t=…): bestätigte Audit-Anfrage nachträglich auf die Warteliste setzen (Einmal-Token aus /api/confirm, 7 Tage).
const { redis } = require("../lib/store");
const { page } = require("../lib/page");

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  if (req.method !== "POST") return res.status(405).send(page("Nicht erlaubt", "", { tone: "warn" }));
  const t = String((req.body || {}).t || "");
  if (!/^[A-Za-z0-9_-]{20,64}$/.test(t)) return res.status(400).send(page("Ungültige Anfrage", "", { tone: "warn" }));
  const raw = await redis("GETDEL", `join:${t}`);
  if (!raw) return res.status(410).send(page("Bereits eingetragen oder abgelaufen", "", {
    tone: "warn", icon: "clock",
    lead: "Wenn Sie gerade auf den Button geklickt haben, stehen Sie bereits auf der Warteliste. Sonst können Sie sich über das Formular auf der Startseite eintragen.",
  }));
  const d = JSON.parse(raw);
  await redis("HSET", "waitlist", d.email, JSON.stringify({ brand: d.brand, url: d.url, at: new Date().toISOString(), marketing: d.marketing, via: "confirm-page" }));
  return res.status(200).send(page("Sie stehen auf der Warteliste", "", {
    icon: "check",
    lead: "Danke! Zum Start erhalten Sie ein Angebot mit dauerhaft 40 % Rabatt. Ihr Audit kommt wie angekündigt separat per E-Mail.",
  }));
};
