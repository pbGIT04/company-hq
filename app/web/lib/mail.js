// Versand über Resend (REST). Absender-Domain muss bei Resend verifiziert sein.
// Zustellbarkeit: immer HTML + Textversion, echte Reply-To-Adresse, keine Anhänge, schlichtes Layout.
const FROM = () => process.env.MAIL_FROM || "Nennquote <audit@nennquote.com>";
const REPLY_TO = () => process.env.MAIL_REPLY_TO || "kontakt@nennquote.com";

// Schlichtes, vollständiges HTML-Dokument (Spamfilter werten nackte Fragmente schlechter).
function wrapHtml(inner) {
  return `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nennquote</title></head>
<body style="margin:0;padding:24px;font:16px/1.6 Arial,Helvetica,sans-serif;color:#1a1d24;background:#ffffff">
<div style="max-width:560px">${inner}</div></body></html>`;
}

async function sendMail({ to, subject, html, text, attachments }) {
  const payload = { from: FROM(), to: [to], reply_to: REPLY_TO(), subject, html: wrapHtml(html), text };
  if (attachments) payload.attachments = attachments;
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!r.ok) throw new Error(`resend ${r.status}: ${await r.text()}`);
}
module.exports = { sendMail, wrapHtml };
