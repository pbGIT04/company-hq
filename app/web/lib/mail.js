// Versand über Resend (REST). Absender-Domain muss bei Resend verifiziert sein.
// Zustellbarkeit: immer HTML + Textversion, echte Reply-To-Adresse, keine Anhänge, schlichtes Layout.
const FROM = () => process.env.MAIL_FROM || "Nennquote <audit@nennquote.com>";
const REPLY_TO = () => process.env.MAIL_REPLY_TO || "kontakt@nennquote.com";

// Schlichtes, vollständiges HTML-Dokument (Spamfilter werten nackte Fragmente schlechter). Gleicher Rahmen wie app/audit/worker.py.
function wrapHtml(inner) {
  return `<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nennquote</title></head>
<body style="margin:0;padding:0;background:#f6f4ef"><div style="max-width:560px;margin:0 auto;padding:28px 20px;font:16px/1.6 Arial,Helvetica,sans-serif;color:#14202b">
<p style="margin:0 0 18px;font-size:19px;font-weight:bold;letter-spacing:-.3px">Nenn<span style="color:#1f6f5c">quote</span></p>
<div style="background:#ffffff;border:1px solid #e4e1da;border-radius:12px;padding:26px 24px">${inner}</div>
<p style="margin:18px 0 0;font-size:12px;color:#5b6875">Nennquote · KI-Sichtbarkeit für Agenturen · <a href="https://www.nennquote.com" style="color:#5b6875">nennquote.com</a> · kontakt@nennquote.com</p>
</div></body></html>`;
}

// Button als Tabelle (funktioniert auch in Outlook).
function button(href, label) {
  return `<table role="presentation" cellpadding="0" cellspacing="0" style="margin:6px 0 18px"><tr><td style="background:#1f6f5c;border-radius:8px"><a href="${href}" style="display:inline-block;padding:13px 22px;color:#ffffff;text-decoration:none;font-weight:bold">${label}</a></td></tr></table>`;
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
module.exports = { sendMail, wrapHtml, button };
