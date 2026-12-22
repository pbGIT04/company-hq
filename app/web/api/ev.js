// POST /api/ev?e=<ereignis>&s=<herkunft>: zählt anonyme Trichter-Ereignisse (keine Cookies, keine IP, keine Personendaten).
const { redis } = require("../lib/store");

const EVENTS = ["form_seen", "form_start", "form_submit"];

module.exports = async (req, res) => {
  const q = req.query || {};
  const e = String(q.e || "");
  if (req.method !== "POST" || !EVENTS.includes(e)) return res.status(204).end();
  const s = String(q.s || "direkt").slice(0, 80).replace(/[^\w.:/-]/g, "") || "direkt";
  try {
    await redis("HINCRBY", `stats:ev:${e}`, s, 1);
    await redis("HINCRBY", `stats:ev:${e}:tag`, new Date().toISOString().slice(0, 10), 1);
  } catch (err) { /* Zählen ist nie wichtiger als die Seite */ }
  res.status(204).end();
};
