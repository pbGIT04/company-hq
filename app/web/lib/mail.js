// Versand über Resend (REST). Absender-Domain muss bei Resend verifiziert sein.
async function sendMail({ to, subject, html, attachments }) {
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({ from: process.env.MAIL_FROM || "Nennquote <audit@nennquote.com>", to: [to], subject, html, attachments }),
  });
  if (!r.ok) throw new Error(`resend ${r.status}: ${await r.text()}`);
}
module.exports = { sendMail };
