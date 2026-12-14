// Upstash Redis über REST (Vercel Marketplace, Free-Tier). Keine Abhängigkeiten.
// Akzeptiert UPSTASH_REDIS_REST_* sowie KV_REST_API_* (auch mit beliebigem Präfix aus der Vercel-Integration).
function pick(suffixes) {
  for (const s of suffixes) if (process.env[s]) return process.env[s];
  const k = Object.keys(process.env).find((k) => suffixes.some((s) => k.endsWith("_" + s)) && !k.includes("READ_ONLY"));
  return k ? process.env[k] : undefined;
}
const URL_ = pick(["UPSTASH_REDIS_REST_URL", "KV_REST_API_URL"]);
const TOKEN = pick(["UPSTASH_REDIS_REST_TOKEN", "KV_REST_API_TOKEN"]);

async function redis(...cmd) {
  if (!URL_ || !TOKEN) throw new Error("Redis-Umgebungsvariablen fehlen");
  const r = await fetch(URL_, {
    method: "POST",
    headers: { Authorization: `Bearer ${TOKEN}`, "Content-Type": "application/json" },
    body: JSON.stringify(cmd),
  });
  if (!r.ok) throw new Error(`redis ${r.status}`);
  return (await r.json()).result;
}
module.exports = { redis };
