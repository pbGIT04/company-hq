// GET /api/report?t=…: Audit-Bericht anzeigen (statt HTML-Anhang in der Mail; Anhänge verschlechtern die Zustellbarkeit).
// Der Worker legt den Bericht unter report_view:<token> ab (30 Tage). Token ist zufällig und nicht erratbar.
const { redis } = require("../lib/store");
const { page } = require("../lib/page");

module.exports = async (req, res) => {
  res.setHeader("Content-Type", "text/html; charset=utf-8");
  res.setHeader("X-Robots-Tag", "noindex, nofollow");
  res.setHeader("Referrer-Policy", "no-referrer");
  res.setHeader("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'");
  const t = String((req.query || {}).t || "");
  if (!/^[A-Za-z0-9_-]{20,64}$/.test(t)) return res.status(400).send(page("Ungültiger Link", ""));
  const rep = await redis("GET", `report_view:${t}`);
  if (!rep) return res.status(410).send(page("Bericht nicht mehr verfügbar", "", {
    tone: "warn", icon: "clock", lead: "Berichte sind 30 Tage abrufbar. Fordern Sie einfach ein neues, kostenloses Audit an, dann sehen Sie auch gleich, was sich verändert hat.",
    actions: '<a class="btn" href="/#audit">Neues Audit anfordern</a><a class="btn sec" href="/beispiel-audit">Beispiel-Report</a>',
  }));
  res.setHeader("Cache-Control", "private, no-store");
  return res.status(200).send(rep);
};
