// support.js: the multi-agent customer support team for Kopi Kaki Co.'s online shop.
// Flow: Tara triages (category, sentiment, priority, who is needed, escalate?) -> Kai searches the policy KB (RAG),
// Omar checks the order database, Dex handles app problems (only the ones needed, in parallel) -> Joy drafts and
// QA-checks the reply -> you approve, edit or escalate. Refunds above S$30 and angry customers always reach a human.
import { esc } from "../engine.js";

export const KB = [
  { id: "P1", title: "Delivery times", text: "Island-wide delivery in 2 working days; orders after 2 pm ship the next working day. Late by more than 2 working days: apologise and offer free delivery on the next order." },
  { id: "P2", title: "Refunds and replacements", text: "Damaged, leaking or wrong items: replace or refund. The AI team may approve refunds up to S$30. Anything above S$30 needs a human supervisor's approval." },
  { id: "P3", title: "Subscriptions", text: "Cold brew subscriptions can be paused for up to 8 weeks or cancelled any time before the next billing date in the app (Account → Subscription)." },
  { id: "P4", title: "App login and password", text: "Reset the password from the login screen (Forgot password). If the code does not arrive in 5 minutes, check spam, then update the app to the latest version." },
  { id: "P5", title: "Damaged items", text: "Ask for one photo of the damaged item and the order number. No need to return leaking bottles; dispose of them safely." },
  { id: "P6", title: "Ingredients and allergens", text: "Gula Melaka Cold Brew contains milk and palm sugar; the oat version is dairy-free. All drinks are made in a kitchen that also handles nuts." },
];
export const ORDERS = [
  { id: "KK-1042", customer: "Mei Ling Tan", items: "6 × Gula Melaka Cold Brew", total: 33.6, status: "Delivered 2 days ago", date: "7 Dec" },
  { id: "KK-1057", customer: "Ravi Kumar", items: "12 × Kopi-O Kosong cans", total: 48.0, status: "Delivered yesterday", date: "8 Dec" },
  { id: "KK-1063", customer: "Siti Rahman", items: "Monthly cold brew subscription", total: 29.9, status: "Billing on 15 Dec", date: "15 Nov" },
  { id: "KK-1071", customer: "Daniel Lim", items: "4 × Oat Cold Brew", total: 22.4, status: "In transit, 3 days late", date: "4 Dec" },
  { id: "KK-1080", customer: "Aisha Noor", items: "Starter pack + tumbler", total: 54.0, status: "Packed, ships today", date: "9 Dec" },
];
const LIMIT = 30;

const coordinator = { id: "tara", name: "Tara", role: "Triage Coordinator", color: "#C9603A",
  look: { head: "round", antenna: "ball", eyes: "big", acc: ["headset"] },
  desc: "Reads every ticket first: what it is about, how the customer feels, how urgent it is, and which specialists to call." };

const agents = [
  { id: "kai", name: "Kai", role: "Knowledge Base Agent", tab: "Policy search", color: "#2F6F6D", deps: [], always: true, icon: "📚", deliverable: "policy matches",
    look: { head: "square", antenna: "dish", eyes: "visor", acc: ["book"] }, workLabel: "Searching",
    desc: "Searches the policy knowledge base (RAG) and quotes the exact rules that apply. Never invents a policy.",
    brief: "You search the company's policy knowledge base given below and return only the policies that apply to the ticket, quoting their exact words, plus a one-sentence answer grounded in them. If no policy applies, say so.",
    schema: `{"matches":[{"id":"P2","title":"policy title","quote":"exact sentence from the policy"}],"answer":"one sentence grounded only in the quotes"}`,
    idleLines: ["indexing 6 policies 📚", "embeddings warm"] },
  { id: "omar", name: "Omar", role: "Orders & Billing Agent", tab: "Order check", color: "#A06A12", deps: [], icon: "🧾", deliverable: "order check",
    look: { head: "wide", antenna: "bolt", eyes: "led", acc: ["receipt"] }, workLabel: "Checking",
    desc: "Looks up the order in the order database, checks status and amounts, and proposes the refund or replacement.",
    brief: "You look up the customer's order in the order table given below (match the order id; if none is given, say which detail is missing). Propose the action: replace, refund (with amount), free delivery voucher, or none. Flag whether a refund is within the AI limit of S$30.",
    schema: `{"order_id":"KK-1234 or null","found":true,"status":"order status","finding":"what you found","action":"replace|refund|voucher|none","refund_amount":0,"within_limit":true}`,
    idleLines: ["reconciling payments 🧾", "5 orders today"] },
  { id: "dex", name: "Dex", role: "Technical Support Agent", tab: "Tech fix", color: "#5B5BD6", deps: [], icon: "🛠️", deliverable: "fix steps",
    look: { head: "hex", antenna: "spring", eyes: "dots", acc: ["wrench"] }, workLabel: "Diagnosing",
    desc: "Diagnoses app and login problems and writes numbered fix steps a customer can follow.",
    brief: "You diagnose app, login or website problems from the ticket and the policy notes, and write up to 4 numbered steps a non-technical customer can follow.",
    schema: `{"diagnosis":"likely cause","steps":["step 1","step 2"]}`,
    idleLines: ["app v4.2 stable ✅", "watching error logs"] },
  { id: "joy", name: "Joy", role: "Tone & QA Reviewer", tab: "Reply + QA", color: "#C13584", deps: ["kai", "omar", "dex"], always: true, icon: "💌", deliverable: "draft reply", duration: 4800,
    look: { head: "dome", antenna: "double", eyes: "big", acc: ["heart", "pen"] }, workLabel: "Drafting",
    desc: "Writes the reply in the brand voice from the specialists' work, then checks it: facts match policy, empathy, no promises beyond the rules.",
    brief: "You write the customer reply (70–130 words, warm, plain English, Singapore context, sign off as 'Kopi Kaki Care Team') using ONLY your teammates' findings and the quoted policies. Then QA it: every promise must match a quoted policy; refunds above S$30 must be described as 'pending a supervisor's approval'. Write a short internal note for the human.",
    schema: `{"reply":"the reply to the customer","tone_score":8,"checks":[{"label":"Facts match policy","ok":true},{"label":"Empathy first","ok":true},{"label":"No promise beyond the S$30 limit","ok":true},{"label":"Clear next step","ok":true}],"internal_note":"one or two lines for the human agent"}`,
    idleLines: ["warm tone, ready 💌", "spell-checking"] },
];

/* ---------- triage heuristics (demo mode) ---------- */
function triage(t) {
  const s = t.toLowerCase();
  const cat = /refund|damag|broken|leak|wrong item|spoil|missing/.test(s) ? "refund"
    : /late|where is|not arrived|delivery|haven't received|havent received|not received/.test(s) ? "delivery"
    : /app|login|log in|password|crash|code|website|error/.test(s) ? "technical"
    : /cancel|pause|subscription|billing/.test(s) ? "subscription"
    : /allerg|milk|dairy|nut|sugar|ingredient|vegan/.test(s) ? "product" : "general";
  const angry = /angry|terrible|worst|unacceptable|ridiculous|disgust|furious|!!|never again|scam/.test(s);
  const m = t.match(/KK-?\s?(\d{4})/i);
  const order_id = m ? "KK-" + m[1] : (cat === "refund" ? "KK-1057" : cat === "delivery" ? "KK-1071" : cat === "subscription" ? "KK-1063" : null);
  const order = ORDERS.find(o => o.id === order_id);
  const needs = cat === "technical" ? ["kai", "dex", "joy"] : cat === "product" || cat === "general" ? ["kai", "joy"] : ["kai", "omar", "joy"];
  const refund = cat === "refund" && order ? order.total : 0;
  const escalate = angry || refund > LIMIT;
  const reason = [angry ? "customer is very upset" : "", refund > LIMIT ? `refund S$${refund.toFixed(2)} is above the S$${LIMIT} AI limit` : ""].filter(Boolean).join("; ");
  return { category: cat, sentiment: angry ? "angry" : /please|thanks|thank you/.test(s) ? "calm" : "concerned", priority: angry || cat === "refund" ? "high" : cat === "delivery" ? "medium" : "normal", order_id, needs, escalate, reason };
}
const POL = { refund: ["P2", "P5"], delivery: ["P1"], technical: ["P4"], subscription: ["P3"], product: ["P6"], general: ["P1", "P3"] };

function demo(ticket) {
  const tr = triage(ticket), order = ORDERS.find(o => o.id === tr.order_id), pol = POL[tr.category].map(id => KB.find(k => k.id === id));
  const action = tr.category === "refund" ? "refund" : tr.category === "delivery" ? "voucher" : "none";
  const amount = action === "refund" && order ? order.total : 0;
  const omar = { order_id: tr.order_id, found: !!order, status: order?.status || "no order number given", finding: order ? `${order.items}, S$${order.total.toFixed(2)}, ${order.status}.` : "No order number in the ticket; ask the customer for it.", action, refund_amount: amount, within_limit: amount <= LIMIT };
  const dex = { diagnosis: "The one-time login code is not arriving, most likely filtered as spam or an outdated app version.", steps: ["Check your spam or junk folder for the code from Kopi Kaki.", "Update the Kopi Kaki app to the latest version from the app store.", "On the login screen tap “Forgot password” to get a new code.", "Still stuck after 5 minutes? Reply here and we'll reset it for you."] };
  const name = order ? order.customer.split(" ")[0] : "there";
  const body = {
    refund: amount > LIMIT
      ? `I'm really sorry your order ${tr.order_id} arrived damaged. That's not the experience we want for you. We have logged a full refund of S$${amount.toFixed(2)}, which is now pending a supervisor's approval; you'll hear from us within one working day. No need to return the leaking items, just dispose of them safely. Could you send us one photo of the damage for our records?`
      : `I'm really sorry your order ${tr.order_id || ""} arrived damaged. We've approved a refund of S$${amount.toFixed(2)} to your original payment method (3–5 working days). No need to return the items; one photo of the damage would help us fix the problem at the source.`,
    delivery: `I'm sorry your order ${tr.order_id} is running late. It's on its way and should reach you within the next working day. As an apology, your next delivery is on us: we've added a free-delivery voucher to your account.`,
    technical: `Sorry you're having trouble logging in. Here's the quickest fix: check your spam folder for the code, update the app, then tap “Forgot password” on the login screen. If the code still doesn't arrive within 5 minutes, just reply and we'll reset it for you.`,
    subscription: `No problem at all. You can pause your subscription for up to 8 weeks or cancel any time before your next billing date (15 Dec) in the app under Account → Subscription. Would you like us to pause it for you instead?`,
    product: `Great question. Our Gula Melaka Cold Brew contains milk and palm sugar; the Oat Cold Brew is dairy-free. Please note all our drinks are made in a kitchen that also handles nuts, so if you have a nut allergy we'd recommend caution.`,
    general: `Thanks for reaching out. We've noted your message and a member of our team will follow up with the details you need within one working day.`,
  }[tr.category];
  const reply = `Hi ${name},\n\n${body}\n\nThank you for your patience.\nKopi Kaki Care Team`;
  const outputs = {
    kai: { matches: pol.map(p => ({ id: p.id, title: p.title, quote: p.text.split(". ")[0].replace(/\.$/, "") + "." })), answer: pol.map(p => p.text.split(". ")[0]).join(". ") + "." },
    omar, dex,
    joy: { reply, tone_score: tr.sentiment === "angry" ? 9 : 8,
      checks: [{ label: "Facts match policy " + pol.map(p => p.id).join(", "), ok: true }, { label: "Empathy first", ok: true }, { label: `No promise beyond the S$${LIMIT} limit`, ok: true }, { label: "Clear next step", ok: true }],
      internal_note: tr.escalate ? `Needs you: ${tr.reason}. Approve the refund or take over the conversation.` : `Within policy. Safe to send after a quick read.` },
  };
  const plan = {
    summary: `Ticket triaged: ${tr.category}, customer ${tr.sentiment}, priority ${tr.priority}. I'm calling ${tr.needs.filter(n => n !== "joy").map(n => ({ kai: "Kai", omar: "Omar", dex: "Dex" }[n])).join(" and ")}, then Joy drafts the reply.${tr.escalate ? " ⚠️ This one will need you: " + tr.reason + "." : ""}`,
    triage: tr,
    steps: [
      { agent: "kai", task: `Find the policies on ${tr.category} that apply to this ticket` },
      ...(tr.needs.includes("omar") ? [{ agent: "omar", task: `Look up ${tr.order_id || "the order"} and propose the action` }] : []),
      ...(tr.needs.includes("dex") ? [{ agent: "dex", task: "Diagnose the app problem and write fix steps" }] : []),
      { agent: "joy", task: "Draft the reply from the findings and QA it against policy" }],
  };
  const steps = {
    kai: ["embedding the ticket", "searching 6 policies", `top match: ${pol[0].id} ${pol[0].title}`, "quoting the exact rule"],
    omar: [`querying orders for ${tr.order_id || "an order id"}`, "checking status and amount", amount > LIMIT ? `S$${amount.toFixed(2)} > S$${LIMIT} limit ⚠️` : "within the AI limit", "proposing the action"],
    dex: ["reading the error", "checking app version notes", "writing 4 fix steps"],
    joy: ["reading 3 findings", "drafting in brand voice", "QA: facts vs policy", "QA: tone and promises"],
  };
  return { plan, outputs, steps };
}

/* ---------- renderers ---------- */
const nl = s => esc(s).replace(/\\n|\n/g, "<br>");
const pill = (t, k) => `<span class="tag ${k || ""}">${esc(t)}</span>`;
function kbTable(hits = []) {
  return `<table><tr><th>ID</th><th>Policy (knowledge base)</th></tr>${KB.map(k => `<tr class="${hits.includes(k.id) ? "hit" : ""}"><td><b>${k.id}</b>${hits.includes(k.id) ? "<br>" + pill("match", "ok") : ""}</td><td><b>${esc(k.title)}</b><br><span class="meta">${esc(k.text)}</span></td></tr>`).join("")}</table>`;
}
function orderTable(hit) {
  return `<table><tr><th>Order</th><th>Customer</th><th>Items</th><th>Total</th><th>Status</th></tr>${ORDERS.map(o => `<tr class="${o.id === hit ? "hit" : ""}"><td><b>${o.id}</b></td><td>${esc(o.customer)}</td><td>${esc(o.items)}</td><td>S$${o.total.toFixed(2)}</td><td>${esc(o.status)}</td></tr>`).join("")}</table>`;
}
function render(id, o, ctx) {
  if (id === "kai") return `<h4>Retrieved policies (RAG)</h4>${(o.matches || []).map(m => `<div class="card"><b>${esc(m.id)} · ${esc(m.title)}</b><br>“${esc(m.quote)}”</div>`).join("")}<p><b>Grounded answer:</b> ${esc(o.answer)}</p><h4>The knowledge base Kai searched</h4>${kbTable((o.matches || []).map(m => m.id))}`;
  if (id === "omar") return `<h4>Order check</h4><p>${o.found ? pill("found", "ok") : pill("not found", "amb")} ${esc(o.finding)}</p><p><b>Proposed action:</b> ${esc(o.action)}${o.refund_amount ? ` · S$${Number(o.refund_amount).toFixed(2)} ${o.within_limit ? pill("within AI limit", "ok") : pill(`above S$${LIMIT}: needs a human`, "no")}` : ""}</p><h4>Order database</h4>${orderTable(o.order_id)}`;
  if (id === "dex") return `<h4>Diagnosis</h4><p>${esc(o.diagnosis)}</p><ol>${(o.steps || []).map(s => `<li>${esc(s)}</li>`).join("")}</ol>`;
  return `<h4>Draft reply</h4><div class="card">${nl(o.reply)}</div><p>${(o.checks || []).map(c => pill((c.ok ? "✓ " : "✗ ") + c.label, c.ok ? "ok" : "no")).join("")} ${pill("tone " + o.tone_score + "/10")}</p><p class="meta"><b>Internal note:</b> ${esc(o.internal_note)}</p>`;
}
function renderPlanExtra(ctx) {
  const t = ctx.plan?.triage; if (!t) return "";
  return `<p>${pill("category: " + t.category)} ${pill("sentiment: " + t.sentiment, t.sentiment === "angry" ? "no" : "")} ${pill("priority: " + t.priority, t.priority === "high" ? "amb" : "")} ${pill("order: " + (t.order_id || "none"))} ${t.escalate ? pill("escalate: " + t.reason, "no") : pill("no escalation needed", "ok")}</p>`;
}
function renderFinal(ctx) {
  const o = ctx.outputs, t = ctx.plan?.triage || {}, j = o.joy || {}, om = o.omar;
  const esc8 = t.escalate || (om && om.refund_amount > LIMIT);
  return `<div class="grid2">
    <div><div class="card" style="border-color:${esc8 ? "#f0cf96" : "#bfe0cb"};background:${esc8 ? "#FFF8EC" : "#F3FAF5"}">
      <b>${esc8 ? "⚠️ Human decision needed" : "✓ Within policy"}</b><div class="meta">${esc(esc8 ? (t.reason || "refund above the AI limit") : "The team stayed inside the rules. Read it, then send.")}</div></div>
      <h4>Reply to the customer <span class="meta">(drafted by Joy · ${ctx.edited ? "edited by you" : "not sent yet"})</span></h4>
      <div class="card reply" data-reply style="font-size:1.02em;line-height:1.55">${nl(j.reply)}</div>
      <p>${(j.checks || []).map(c => pill((c.ok ? "✓ " : "✗ ") + c.label, c.ok ? "ok" : "no")).join("")}</p></div>
    <div><h4>Customer ticket</h4><div class="card" style="background:var(--side)">“${esc(ctx.topic)}”</div>
      <h4>Routing</h4><p>${pill("category: " + (t.category || "?"))} ${pill("sentiment: " + (t.sentiment || "?"), t.sentiment === "angry" ? "no" : "")} ${pill("priority: " + (t.priority || "?"), t.priority === "high" ? "amb" : "")}</p>
      <p class="meta">Handled by: ${ctx.included.map(i => `<b>${esc(({ kai: "Kai", omar: "Omar", dex: "Dex", joy: "Joy" })[i])}</b>`).join(" → ")} · Not needed: ${agents.filter(a => !ctx.included.includes(a.id)).map(a => a.name).join(", ") || "none"}</p>
      <h4>Policy citations</h4>${(o.kai?.matches || []).map(m => `<div class="meta"><b>${esc(m.id)}</b> ${esc(m.title)}: “${esc(m.quote)}”</div>`).join("")}
      ${om ? `<h4>Order</h4><p class="meta">${esc(om.order_id || "none")} · ${esc(om.finding)}${om.refund_amount ? ` · refund S$${Number(om.refund_amount).toFixed(2)}` : ""}</p>` : ""}
      <h4>Internal note for you</h4><div class="card">${esc(j.internal_note)}</div></div></div>`;
}

function normalize(id, o, ctx) {
  const d = ctx.demo.outputs[id];
  if (!o || typeof o !== "object") return d;
  if (id === "kai") return { matches: Array.isArray(o.matches) ? o.matches : d.matches, answer: o.answer || d.answer };
  if (id === "omar") return { ...d, ...o, refund_amount: Number(o.refund_amount) || 0, within_limit: (Number(o.refund_amount) || 0) <= LIMIT };
  if (id === "dex") return { diagnosis: o.diagnosis || d.diagnosis, steps: Array.isArray(o.steps) ? o.steps : d.steps };
  return { reply: o.reply || d.reply, tone_score: o.tone_score ?? d.tone_score, checks: Array.isArray(o.checks) ? o.checks : d.checks, internal_note: o.internal_note || d.internal_note };
}

function afterPlan(ctx) {
  // Live plans may skip the triage block: fill it from the demo heuristics.
  const d = ctx.demo.plan.triage;
  ctx.plan.triage = { ...d, ...(ctx.plan.triage || {}) };
  const amt = ctx.demo.outputs.omar.refund_amount;
  if (amt > LIMIT && ctx.included.includes("omar")) ctx.plan.triage.escalate = true;
}
function afterRun(ctx) {
  const om = ctx.outputs.omar;
  if (om && om.refund_amount > LIMIT) { ctx.plan.triage.escalate = true; ctx.plan.triage.reason = ctx.plan.triage.reason || `refund S$${Number(om.refund_amount).toFixed(2)} is above the S$${LIMIT} AI limit`; }
}

function revise(id, prev, fb) {
  const o = JSON.parse(JSON.stringify(prev || {})); const t = fb.toLowerCase();
  if (id === "joy") {
    let r = o.reply || "";
    if (/short|brief|concise/.test(t)) r = r.split("\n\n").filter((p, i, a) => i === 0 || i === 1 || i === a.length - 1).join("\n\n");
    if (/warm|empath|sorry|apolog/.test(t)) r = r.replace(/\n\n/, "\n\nFirst, I'm truly sorry for the trouble this has caused you. ");
    if (/formal/.test(t)) r = r.replace(/^Hi /, "Dear ").replace("No problem at all.", "Certainly.");
    if (/voucher|discount|goodwill/.test(t)) r = r.replace("\n\nThank you", "\n\nAs a small thank-you for your patience, we've added a S$5 voucher to your account.\n\nThank you");
    o.reply = r; o.internal_note = (o.internal_note || "") + " Revised: " + fb;
  } else if (id === "omar" && /voucher|goodwill/.test(t)) { o.action = o.action + " + S$5 voucher"; }
  return o;
}
function affected(fb) {
  const t = fb.toLowerCase();
  if (/order|refund amount|amount|status/.test(t)) return ["omar", "joy"];
  if (/policy|rule|cite|source/.test(t)) return ["kai", "joy"];
  if (/step|fix|app|login/.test(t)) return ["dex", "joy"];
  return ["joy"];
}

/* custom actions: edit the reply, escalate to a human */
function onAction(act, api, enable) {
  const ctx = api.ctx;
  if (act === "edit") {
    api.toggleDrawer(true);
    const box = document.querySelector(".drawer [data-reply]");
    box.innerHTML = `<textarea style="width:100%;min-height:190px;font:inherit;border:1px solid var(--line);border-radius:8px;padding:8px">${esc(ctx.outputs.joy.reply)}</textarea><button class="btn teal" style="margin-top:6px">Save my edit</button>`;
    box.querySelector("button").onclick = () => {
      ctx.outputs.joy.reply = box.querySelector("textarea").value; ctx.edited = true;
      api.renderResult(); api.chat("human", "I edited the reply myself ✏️"); api.log("✏️", "<b>You</b> edited Joy's draft");
      api.chat("coord", "Noted: your edit is the version on file. Approve &amp; send when you are happy with it.");
      enable();
    };
    return;
  }
  if (act === "escalate") {
    api.chat("human", "Escalate this to a human supervisor ⬆️");
    api.log("⬆️", `<b>You</b> escalated to a human supervisor with Joy's internal note`);
    api.nodes.tara.set("done", "Escalated");
    api.chat("coord", `Escalated to the duty supervisor with the full case: ticket, ${ctx.outputs.kai?.matches?.length || 0} policy citations, the order check and Joy's draft. The customer gets a holding message: “A senior member of our team is looking at this personally and will reply within 2 hours.”`);
    api.setStatus("Escalated to a human supervisor");
    api.confetti && null;
  }
}

export default {
  id: "support", title: "Customer Support Team", kicker: "Multi-agent simulator 2 of 3 · triage → specialists → QA → you decide",
  humanRole: "support supervisor", placeholder: "Paste a customer message, e.g. “My order KK-1057 arrived with 3 cans leaking!”",
  chipsLabel: "Sample tickets", chips: [
    "My order KK-1057 arrived with 3 cans leaking. This is unacceptable!!",
    "Hi, my cold brew order KK-1071 still hasn't arrived. Where is it?",
    "I can't log in to the app, the code never comes. Please help.",
    "Does the Gula Melaka Cold Brew contain milk or nuts? My son has allergies."],
  greeting: `Hi, I'm <b>Tara</b>, triage coordinator for the Kopi Kaki Care Team. Paste a customer message (or pick a sample ticket). I'll triage it and call only the specialists it needs: <b>Kai</b> searches our policy knowledge base, <b>Omar</b> checks the order database, <b>Dex</b> fixes app problems, and <b>Joy</b> drafts and QA-checks the reply.<br><br>Refunds above <b>S$${LIMIT}</b> and angry customers always come to <b>you</b>.`,
  feedbackHint: "e.g. Be warmer and add a S$5 goodwill voucher",
  coordRules: `You are triaging a customer support ticket for Kopi Kaki Co., a Singapore cold brew online shop. Call only the specialists the ticket needs; joy is always last. Escalate (escalate=true) if the customer is angry or a refund may exceed S$${LIMIT}. Known order ids: ${ORDERS.map(o => o.id).join(", ")}.`,
  planExtra: `,"triage":{"category":"refund|delivery|technical|subscription|product|general","sentiment":"calm|concerned|angry","priority":"normal|medium|high","order_id":"KK-1234 or null","escalate":false,"reason":"why it needs a human, or empty"}`,
  contextFor: id => id === "kai" ? `Policy knowledge base (search only this):\n${KB.map(k => `${k.id} ${k.title}: ${k.text}`).join("\n")}`
    : id === "omar" ? `Order table:\n${ORDERS.map(o => `${o.id} | ${o.customer} | ${o.items} | S$${o.total.toFixed(2)} | ${o.status}`).join("\n")}\nAI refund limit: S$${LIMIT}; above it a human must approve.`
    : id === "dex" ? `Policy notes: ${KB.find(k => k.id === "P4").text}` : `Refund limit for the AI team: S$${LIMIT}. Sign off as "Kopi Kaki Care Team".`,
  coordPos: [.47, .46],
  coordinator,
  agents: agents.map((a, i) => ({ ...a, pos: [[.2, .26], [.8, .26], [.82, .74], [.2, .74]][i] })),
  resources: [
    { id: "kb", label: "Policy KB", sub: "6 policies · RAG", icon: "📚", link: "kai", pos: [.06, .55], color: "#2F6F6D" },
    { id: "db", label: "Orders DB", sub: "5 orders", icon: "🧾", link: "omar", pos: [.94, .5], color: "#A06A12" }],
  hitl: [{ id: "approve", label: "Approve & send", kind: "primary" }, { id: "edit", label: "Edit reply" }, { id: "changes", label: "Request changes" }, { id: "escalate", label: "Escalate to a human", kind: "warn" }],
  demo, render, renderFinal, renderPlanExtra, normalize, afterPlan, revise, affected, onAction,
  resultTitle: ctx => { afterRun(ctx); return ctx.plan?.triage?.escalate ? "Needs your decision: reply drafted, escalation flagged" : "Reply ready for your approval"; },
  renderSummary: ctx => `<p>${esc((ctx.outputs.joy?.reply || "").slice(0, 220))}…</p>`,
  doneLine: (id, o) => ({ kai: `found ${o.matches?.length || 0} matching ${o.matches?.length === 1 ? "policy" : "policies"}: ${(o.matches || []).map(m => m.id).join(", ")}`, omar: o.found === false ? "no order number: ask the customer" : `order ${o.order_id}: ${o.action}${o.refund_amount ? ` S$${Number(o.refund_amount).toFixed(2)}${o.refund_amount > LIMIT ? " (above the AI limit ⚠️)" : ""}` : ""}`, dex: `${o.steps?.length || 0} fix steps ready`, joy: `reply drafted, QA ${(o.checks || []).filter(c => c.ok).length}/${(o.checks || []).length} passed` }[id]),
  finalMessage: ctx => { afterRun(ctx); const t = ctx.plan.triage; return t.escalate ? `Draft ready, but this one is <b>yours to decide</b>: ${esc(t.reason || "it needs a human")}. Approve and send, edit the reply, or escalate it to a supervisor.` : `Reply drafted and QA-checked against policy. Read it on the stage, then approve and send, edit it, or ask for changes.`; },
  approvedMessage: ctx => `Sent ✅. Ticket closed${ctx.plan?.triage?.escalate ? " with your approval of the exception" : ""}. Kai logs the policies used${ctx.included?.includes("omar") ? `; Omar ${ctx.outputs.omar?.action === "refund" ? "processes the refund" : "updates the order"}` : ""}${ctx.included?.includes("dex") ? "; Dex adds the fix to the known-issues list" : ""}. The team is back on the queue.`,
};
