// engine.js: the shared multi-agent simulator engine.
// A team module (assets/teams/*.js) describes the coordinator, the permanent specialists, the demo script,
// the live prompts and the renderers. boot(team) builds the page: chat (human <-> coordinator), the studio
// floor with robot avatars, hand-off packets, the live timeline, deliverable tabs and the result drawer.
import { robotSVG, humanSVG, miniBot } from "./robots.js";

/* ============================== API key + Claude call ============================== */
export const KEY = "haiw_anthropic_key";          // one key for all three simulators (this browser only)
const MODEL_KEY = "haiw_model";
export const MODELS = [
  ["claude-haiku-5-5", "Claude Haiku 5.5 · fast, low cost (default)"],
  ["claude-sonnet-5-5", "Claude Sonnet 5.5 · stronger writing"],
];
const API = "https://api.anthropic.com/v1/messages";
export const getKey = () => localStorage.getItem(KEY) || "";
export const getModel = () => localStorage.getItem(MODEL_KEY) || MODELS[0][0];
export const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export const usage = { calls: 0, inTok: 0, outTok: 0, on: null };
export class ApiError extends Error { constructor(kind, msg) { super(msg); this.kind = kind; } }

/**
 * One call to the Claude Messages API, straight from the browser with the learner's own key.
 * - x-api-key: the key saved in this browser (localStorage), sent only to api.anthropic.com
 * - anthropic-dangerous-direct-browser-access: lets a web page call the API directly (fine for a
 *   training tool with your own key; a production app would call Claude from its own server instead)
 * - output_config.effort "low": short, fast answers for each agent's small job
 */
export async function callClaude({ system, user, maxTokens = 3000 }) {
  const key = getKey();
  if (!key) throw new ApiError("nokey", "No API key saved yet. Click “Live · Claude” and paste your Anthropic API key.");
  const body = {
    model: getModel(),
    max_tokens: maxTokens,
    system,
    messages: [{ role: "user", content: user }],
    output_config: { effort: "low" },
  };
  let res;
  try {
    res = await fetch(API, {
      method: "POST",
      headers: {
        "x-api-key": key,
        "anthropic-version": "2026-10-21",
        "content-type": "application/json",
        "anthropic-dangerous-direct-browser-access": "true",
      },
      body: JSON.stringify(body),
    });
  } catch (e) {
    throw new ApiError("network", "Could not reach api.anthropic.com (no internet, a firewall, or the browser blocked the request).");
  }
  let data = null;
  try { data = await res.json(); } catch { /* non-JSON error page */ }
  if (!res.ok) {
    const m = data?.error?.message || res.statusText || "unknown error";
    const kind = { 400: "bad", 401: "auth", 403: "auth", 404: "model", 429: "rate", 529: "busy" }[res.status] || "http";
    const friendly = {
      auth: "Anthropic rejected the API key. Check it starts with sk-ant- and is still active in the Claude Console.",
      rate: "Rate limit reached for this key. Wait a minute, or switch to Demo mode.",
      busy: "Claude is overloaded right now. Try again in a moment, or switch to Demo mode.",
      model: `The model ${getModel()} is not available to this key. Pick the other model in the key panel.`,
      bad: "The request was refused: " + m,
    }[kind] || `API error ${res.status}: ${m}`;
    throw new ApiError(kind, friendly);
  }
  usage.calls++; usage.inTok += data?.usage?.input_tokens || 0; usage.outTok += data?.usage?.output_tokens || 0;
  usage.on?.();
  if (data.stop_reason === "refusal") throw new ApiError("refusal", "Claude declined this request. Try a different topic.");
  const text = (data.content || []).filter(b => b.type === "text").map(b => b.text).join("\n").trim();
  return { text, data };
}

/** Pull the first JSON object out of a reply (tolerates ```json fences and stray prose). */
export function parseJSON(text) {
  if (!text) return null;
  let t = text.replace(/```(?:json)?/gi, "").trim();
  const a = t.indexOf("{"), b = t.lastIndexOf("}");
  if (a < 0 || b <= a) return null;
  t = t.slice(a, b + 1);
  try { return JSON.parse(t); } catch { /* try a light repair */ }
  try { return JSON.parse(t.replace(/,\s*([}\]])/g, "$1").replace(/[“”]/g, '"')); } catch { return null; }
}

/** The key box (used on the hub page and in each simulator's key panel). */
export function keyBox(host, { onChange } = {}) {
  host.classList.add("keybox");
  host.innerHTML = `
    <h4>Live mode: your Anthropic API key</h4>
    <div style="font-size:.84em">Key: <span class="keystate"></span></div>
    <input type="password" placeholder="sk-ant-..." autocomplete="off" spellcheck="false" aria-label="Anthropic API key">
    <label style="font-size:.8em;color:var(--grey)">Model</label>
    <select aria-label="Model">${MODELS.map(([v, l]) => `<option value="${v}">${l}</option>`).join("")}</select>
    <div class="row"><button class="btn primary" data-k="save">Save key</button><button class="btn" data-k="test">Test</button><button class="btn ghost" data-k="clear">Clear</button></div>
    <div class="status"></div>
    <div class="note">For training only. The key is saved in this browser (localStorage) and sent only to api.anthropic.com. Anyone using this browser can read it, so clear it on a shared PC. Each run makes about 6–9 small calls.</div>`;
  const $ = s => host.querySelector(s);
  const inp = $("input"), sel = $("select"), st = $(".status");
  sel.value = getModel();
  const show = () => { const k = getKey(); $(".keystate").textContent = k ? `saved (…${k.slice(-4)})` : "none saved"; $(".keystate").style.color = k ? "var(--green)" : "var(--red)"; };
  const msg = (m, ok) => { st.textContent = m; st.className = "status " + (ok ? "ok" : "no"); };
  sel.onchange = () => { localStorage.setItem(MODEL_KEY, sel.value); msg("Model set to " + sel.value + ".", true); onChange?.(); };
  host.addEventListener("click", async e => {
    const k = e.target.dataset?.k; if (!k) return;
    if (k === "save") {
      const v = inp.value.trim();
      if (!v.startsWith("sk-ant-")) return msg("That does not look like an Anthropic API key. It starts with sk-ant-.", false);
      localStorage.setItem(KEY, v); inp.value = ""; show(); msg("Key saved in this browser. Press Test to check it.", true); onChange?.();
    } else if (k === "clear") {
      localStorage.removeItem(KEY); show(); msg("Key removed from this browser.", true); onChange?.();
    } else if (k === "test") {
      msg("Testing…", true);
      try { await callClaude({ system: "Reply with the single word OK.", user: "Test", maxTokens: 200 }); msg(`Key works with ${getModel()}.`, true); }
      catch (err) { msg(err.message, false); }
    }
  });
  show();
}

/* ============================== helpers ============================== */
const CANCEL = Symbol("cancel");
const sleepRaw = ms => new Promise(r => setTimeout(r, ms));
const rand = (a, b) => a + Math.random() * (b - a);
const STATES = ["idle", "receiving", "thinking", "working", "handoff", "done", "waiting", "skipped", "error"];
const short = (s, n = 60) => { s = String(s || ""); return s.length > n ? s.slice(0, n - 1) + "…" : s; };

/* ============================== boot ============================== */
export function boot(team) {
  const C = team.coordinator, A = team.agents;
  const byId = Object.fromEntries([C, ...A].map(a => [a.id, a]));
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let mode = "demo", speed = 1, runId = 0, busy = false, ctx = null, t0 = performance.now();

  document.title = `${team.title} · Multi-Agent Simulator`;
  document.body.innerHTML = `
  <header class="top">
    <a class="back" href="index.html">← All simulators</a>
    <div class="titles"><div class="kicker">${esc(team.kicker || "Multi-agent simulator · Human–AI collaboration")}</div><h1>${esc(team.title)}</h1></div>
    <div class="controls">
      <div class="seg mode" role="group" aria-label="Mode"><button data-mode="demo" class="on">Demo</button><button data-mode="live">Live · Claude</button></div>
      <div class="seg speed" role="group" aria-label="Speed"><button data-s=".5">0.5×</button><button data-s="1" class="on">1×</button><button data-s="2">2×</button></div>
      <button class="btn" data-act="key" title="API key">🔑 Key</button>
      <button class="btn" data-act="reset">↺ Reset</button>
      <span class="meter">API calls <b class="m-calls">0</b> · tokens <b class="m-tok">0 / 0</b></span>
    </div>
  </header>
  <div class="keypanel" hidden></div>
  <main class="app">
    <section class="chat" aria-label="Chat with the coordinator">
      <div class="chat-head">${humanSVG(46)}<div><b>You · ${esc(team.humanRole || "the human in charge")}</b><span>You brief ${esc(C.name)}; you approve what goes out.</span></div></div>
      <div class="msgs" aria-live="polite"></div>
      <div class="chips"></div>
      <form class="composer"><textarea placeholder="${esc(team.placeholder)}" aria-label="Your request"></textarea><button class="btn primary" type="submit">Send</button></form>
    </section>
    <section class="right">
      <div class="stage">
        <div class="stage-label"><span class="live-dot"></span>Permanent team · always on</div>
        <div class="stage-status">Ready. Send a request.</div>
        <svg class="wires"></svg>
        <div class="nodes"></div>
      </div>
      <div class="lower">
        <div class="panel deliverables"><div class="tabs"></div><div class="tab-body"><div class="empty">Each agent's deliverable appears here as it finishes.</div></div></div>
        <div class="panel timeline"><h3>Live activity</h3><ol></ol></div>
      </div>
        <div class="drawer" aria-hidden="true"><div class="drawer-head"><h3>Result</h3><button class="btn" data-act="hide">Show the team ↓</button></div><div class="drawer-body"></div></div>
    </section>
  </main>
  <div class="packets"></div>
  <footer class="foot">© Tertiary Infotech Academy Pte Ltd · Build a Human–AI Workforce with Autonomous AI Agents · training simulator, not a production system</footer>`;

  const $ = s => document.querySelector(s);
  const stage = $(".stage"), nodesEl = $(".nodes"), wires = $(".wires"), msgs = $(".msgs"), tl = $(".timeline ol"),
        tabs = $(".tabs"), tabBody = $(".tab-body"), drawer = $(".drawer"), drawerBody = $(".drawer-body"),
        packets = $(".packets"), status = $(".stage-status"), humanAv = $(".chat-head .human"), keyPanel = $(".keypanel");

  /* ---------- usage meter + key panel ---------- */
  usage.on = () => { $(".m-calls").textContent = usage.calls; $(".m-tok").textContent = `${usage.inTok.toLocaleString()} / ${usage.outTok.toLocaleString()}`; };
  keyBox(keyPanel, { onChange: () => { if (!getKey() && mode === "live") setMode("demo"); } });
  const setMode = m => {
    if (m === "live" && !getKey()) { keyPanel.hidden = false; sysMsg("Live mode needs your Anthropic API key. Paste it in the key panel, then press Live again."); return; }
    mode = m; document.querySelectorAll(".seg.mode button").forEach(b => b.classList.toggle("on", b.dataset.mode === m));
    sysMsg(m === "live" ? `Live mode: each agent is a real Claude call (${getModel()}).` : "Demo mode: a scripted run, no API key needed.");
  };
  document.querySelector(".controls").addEventListener("click", e => {
    const b = e.target.closest("button"); if (!b) return;
    if (b.dataset.mode) setMode(b.dataset.mode);
    if (b.dataset.s) { speed = +b.dataset.s; document.querySelectorAll(".seg.speed button").forEach(x => x.classList.toggle("on", x === b)); }
    if (b.dataset.act === "key") keyPanel.hidden = !keyPanel.hidden;
    if (b.dataset.act === "reset") reset();
  });
  document.addEventListener("click", e => { if (!keyPanel.hidden && !keyPanel.contains(e.target) && !e.target.closest("[data-act=key],[data-mode=live]")) keyPanel.hidden = true; });
  $("[data-act=hide]").onclick = () => toggleDrawer(false);

  /* ---------- nodes ---------- */
  const nodes = {};
  function makeNode(a, isCoord) {
    const el = document.createElement("div");
    el.className = "node idle" + (isCoord ? " coord" : "");
    el.style.setProperty("--c", a.color);
    el.innerHTML = `<div class="av"><div class="ring"></div>${robotSVG(a.look, a.color)}<div class="think"><i></i><i></i><i></i></div><div class="tick">✓</div><div class="warn">!</div><div class="bubble"></div></div>
      <div class="plate"><div class="nm">${esc(a.name)}</div><div class="rl">${esc(a.role)}</div><span class="chip">Idle</span></div>`;
    el.title = `${a.name} · ${a.role}\n${a.desc || ""}`;
    nodesEl.appendChild(el);
    const av = el.querySelector(".av"), chip = el.querySelector(".chip"), bub = el.querySelector(".bubble");
    let hideT;
    const n = {
      el, av, a,
      set(state, label) {
        STATES.forEach(s => el.classList.remove(s)); el.classList.add(state);
        chip.textContent = label || { idle: "Idle", receiving: "Briefed", thinking: "Thinking…", working: "Working 0%", handoff: "Handing off", done: "Done ✓", waiting: "Waiting for you", skipped: "Not needed", error: "Error" }[state];
      },
      progress(p) { p = Math.max(0, Math.min(100, Math.round(p))); el.style.setProperty("--p", p); if (el.classList.contains("working")) chip.textContent = `${n.workLabel || "Working"} ${p}%`; },
      say(html, ms = 0) { clearTimeout(hideT); bub.innerHTML = `<b>${esc(a.name)}</b> · ${html}`; const top = el.offsetTop - el.offsetHeight / 2, half = (el.offsetParent?.clientWidth || 800) / 2; el.classList.toggle("bub-r", top < 70 && el.offsetLeft < half); el.classList.toggle("bub-l", top < 70 && el.offsetLeft >= half); el.classList.add("talk"); if (ms) hideT = setTimeout(() => el.classList.remove("talk"), ms / speed); },
      quiet() { el.classList.remove("talk"); },
    };
    nodes[a.id] = n;
    return n;
  }
  const coord = makeNode(C, true);
  A.forEach(a => makeNode(a, false));

  /* resources (e.g. knowledge base, order database) */
  const resEls = {};
  (team.resources || []).forEach(r => {
    const el = document.createElement("div"); el.className = "res";
    el.innerHTML = `<div class="cyl"><svg viewBox="0 0 54 58"><ellipse cx="27" cy="9" rx="24" ry="8" fill="${r.color || "#2F6F6D"}"/><path d="M3 9 v38 a24 8 0 0 0 48 0 v-38" fill="${r.color || "#2F6F6D"}" opacity=".85"/><ellipse cx="27" cy="9" rx="24" ry="8" fill="#fff" opacity=".25"/><path d="M3 22 a24 8 0 0 0 48 0 M3 35 a24 8 0 0 0 48 0" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.5"/><text x="27" y="38" text-anchor="middle" font-size="16">${r.icon || "📚"}</text></svg></div><b>${esc(r.label)}</b>${esc(r.sub || "")}`;
    nodesEl.appendChild(el); resEls[r.id] = { el, r };
  });

  /* ---------- layout ---------- */
  const autoPos = (i, n) => {
    const ang = (-90 + 180 / n + i * 360 / n) * Math.PI / 180;
    return [0.5 + 0.39 * Math.cos(ang), 0.52 + 0.36 * Math.sin(ang)];
  };
  function layout() {
    const W = stage.clientWidth, H = stage.clientHeight;
    const place = (el, [fx, fy]) => { const hw = (el.offsetWidth || 96) / 2, hh = (el.offsetHeight || 120) / 2; el.style.left = Math.max(hw, Math.min(W - hw, fx * W)) + "px"; el.style.top = Math.max(hh, Math.min(H - hh, fy * H)) + "px"; };
    place(coord.el, team.coordPos || [0.5, 0.52]);
    A.forEach((a, i) => place(nodes[a.id].el, a.pos || autoPos(i, A.length)));
    Object.values(resEls).forEach(({ el, r }) => place(el, r.pos));
    requestAnimationFrame(drawWires);
  }
  const relCenter = el => { const s = stage.getBoundingClientRect(), r = el.getBoundingClientRect(); return [r.left + r.width / 2 - s.left, r.top + r.height / 2 - s.top]; };
  function drawWires() {
    const [cx, cy] = relCenter(coord.av);
    let svg = "";
    A.forEach(a => { const [x, y] = relCenter(nodes[a.id].av); svg += `<line data-w="${a.id}" x1="${cx}" y1="${cy}" x2="${x}" y2="${y}"/>`; });
    Object.values(resEls).forEach(({ el, r }) => { const [x1, y1] = relCenter(el.querySelector(".cyl")), [x2, y2] = relCenter(nodes[r.link].av); svg += `<line class="res" data-w="res-${r.id}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"/>`; });
    const on = [...wires.querySelectorAll("line.on")].map(l => l.dataset.w);
    wires.innerHTML = svg;
    on.forEach(w => wires.querySelector(`[data-w="${w}"]`)?.classList.add("on"));
  }
  const wire = (id, on) => wires.querySelector(`[data-w="${id}"]`)?.classList.toggle("on", on);
  addEventListener("resize", layout);
  layout(); setTimeout(layout, 300);

  /* ---------- packets ---------- */
  const center = el => { const r = el.getBoundingClientRect(); return { x: r.left + r.width / 2, y: r.top + r.height / 2 }; };
  function fly(from, to, { label = "", icon = "📄", color = "#C9603A" } = {}) {
    const a = center(from), b = center(to);
    const p = document.createElement("div"); p.className = "packet"; p.style.setProperty("--c", color);
    p.innerHTML = `<span class="ico">${icon}</span>${esc(label)}`;
    packets.appendChild(p);
    const w = p.offsetWidth, h = p.offsetHeight, mx = (a.x + b.x) / 2, my = Math.min(a.y, b.y) - 46;
    const dur = reduced ? 60 : Math.max(260, 1000 / speed);
    const at = (x, y, s, o) => ({ transform: `translate(${x - w / 2}px,${y - h / 2}px) scale(${s})`, opacity: o });
    const anim = p.animate([at(a.x, a.y, .4, 0), { ...at(a.x, a.y, 1, 1), offset: .12 }, { ...at(mx, my, 1.06, 1), offset: .55 }, { ...at(b.x, b.y, .85, 1), offset: .9 }, at(b.x, b.y, .4, 0)], { duration: dur, easing: "ease-in-out" });
    return anim.finished.then(() => p.remove(), () => p.remove());
  }

  /* ---------- chat ---------- */
  const scroll = () => { msgs.scrollTop = msgs.scrollHeight; };
  function chat(who, html) {
    const m = document.createElement("div"); m.className = "msg " + who;
    if (who === "human") m.innerHTML = `<div class="bub"><span class="who">You</span>${html}</div>`;
    else if (who === "sys") m.innerHTML = `<div class="bub">${html}</div>`;
    else m.innerHTML = `${miniBot(C.look, C.color)}<div class="bub"><span class="who">${esc(C.name)} · ${esc(C.role)}</span>${html}</div>`;
    msgs.appendChild(m); scroll(); return m;
  }
  const sysMsg = html => chat("sys", html);
  function typing() {
    const m = document.createElement("div"); m.className = "msg coord";
    m.innerHTML = `${miniBot(C.look, C.color)}<div class="bub"><span class="typing-dots"><i></i><i></i><i></i></span></div>`;
    msgs.appendChild(m); scroll(); return () => m.remove();
  }
  const achip = id => { const a = byId[id]; return a ? `<span class="achip" style="background:${a.color}">${esc(a.name)}</span>` : esc(id); };

  /* ---------- timeline ---------- */
  const stamp = () => { const s = Math.floor((performance.now() - t0) / 1000); return `${String(Math.floor(s / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`; };
  function log(icon, html) {
    const li = document.createElement("li"); li.innerHTML = `<span class="t">${stamp()}</span><span class="i">${icon}</span><span>${html}</span>`;
    tl.appendChild(li); tl.scrollTop = tl.scrollHeight;
  }

  /* ---------- tabs ---------- */
  let current = null;
  function buildTabs() {
    tabs.innerHTML = [["plan", "Plan", C.color], ...A.map(a => [a.id, a.name + " · " + (a.tab || a.role), a.color]), ["result", "★ Result", "#21201C"]]
      .map(([id, l, c]) => `<button data-tab="${id}" style="--c:${c}" disabled><span class="dotc"></span>${esc(l)}</button>`).join("");
  }
  tabs.addEventListener("click", e => { const b = e.target.closest("button"); if (b && !b.disabled) showTab(b.dataset.tab); });
  function enableTab(id, flash = true) { const b = tabs.querySelector(`[data-tab="${id}"]`); if (!b) return; b.disabled = false; if (flash) { b.classList.remove("fresh"); void b.offsetWidth; b.classList.add("fresh"); } }
  function showTab(id) {
    current = id;
    tabs.querySelectorAll("button").forEach(b => b.classList.toggle("on", b.dataset.tab === id));
    if (!ctx) return;
    if (id === "plan") tabBody.innerHTML = renderPlan();
    else if (id === "result") {
      tabBody.innerHTML = `<div class="out"><p><button class="btn primary" data-open>Open the result on the stage ▲</button></p>${team.renderSummary ? team.renderSummary(ctx) : ""}</div>`;
      tabBody.querySelector("[data-open]").onclick = () => toggleDrawer(true);
    } else if (ctx.outputs[id]) { tabBody.innerHTML = `<div class="out">${team.render(id, ctx.outputs[id], ctx)}</div>`; team.mountTab?.(id, tabBody, ctx); }
  }
  function renderPlan() {
    const p = ctx.plan; if (!p) return "";
    return `<div class="out"><h4>${esc(C.name)}'s plan</h4><p>${esc(p.summary || "")}</p>
      ${team.renderPlanExtra ? team.renderPlanExtra(ctx) : ""}
      <table><tr><th>#</th><th>Agent</th><th>Task</th><th>Waits for</th></tr>
      ${A.map(a => ctx.included.includes(a.id) ? a : null).filter(Boolean).map((a, i) => `<tr><td>${i + 1}</td><td>${achip(a.id)}</td><td>${esc(taskOf(a.id))}</td><td>${effDeps(a.id).map(achip).join(" ") || "—"}</td></tr>`).join("")}
      ${A.filter(a => !ctx.included.includes(a.id)).map(a => `<tr style="opacity:.5"><td>–</td><td>${achip(a.id)}</td><td colspan="2">Not needed for this request</td></tr>`).join("")}
      </table></div>`;
  }

  /* ---------- drawer ---------- */
  function toggleDrawer(open) {
    drawer.classList.toggle("open", open); drawer.setAttribute("aria-hidden", String(!open));
    if (!open) team.onDrawerClose?.();
  }
  function renderResult() {
    drawer.querySelector("h3").textContent = team.resultTitle ? team.resultTitle(ctx) : "Result";
    drawerBody.innerHTML = `<div class="out">${team.renderFinal(ctx)}</div>`;
    team.mountFinal?.(drawerBody, ctx, api);
  }

  /* ---------- confetti ---------- */
  function confetti() {
    if (reduced) return;
    const c = document.createElement("div"); c.className = "confetti";
    const cols = ["#C9603A", "#2F6F6D", "#A06A12", "#C13584", "#5B5BD6", "#2E8B57"];
    for (let i = 0; i < 70; i++) { const p = document.createElement("i"); p.style.left = Math.random() * 100 + "%"; p.style.background = cols[i % cols.length]; p.style.animationDelay = Math.random() * .6 + "s"; p.style.animationDuration = rand(1.8, 3) + "s"; c.appendChild(p); }
    stage.appendChild(c); setTimeout(() => c.remove(), 3800);
  }

  /* ---------- run machinery ---------- */
  const S = async (ms, my) => { await sleepRaw(reduced ? Math.min(ms, 120) : ms / speed); if (my !== runId) throw CANCEL; };
  const guard = my => { if (my !== runId) throw CANCEL; };
  const taskOf = id => ctx.plan?.steps?.find(s => s.agent === id)?.task || byId[id]?.defaultTask?.(ctx.topic) || byId[id]?.desc || "";
  const effDeps = id => (byId[id].deps || []).filter(d => ctx.included.includes(d));
  const setStatus = t => { status.textContent = t; };

  const api = { chat, sysMsg, log, achip, nodes, esc, get ctx() { return ctx; }, confetti, toggleDrawer, renderResult, showTab, enableTab, setStatus, fly, humanAv, coord, get mode() { return mode; } };

  async function livePlan(topic, my) {
    const sys = `You are ${C.name}, the ${C.role} of a permanent AI team inside a training simulator about human–AI collaboration.
Team members (id: name, role — what they do):
${A.map(a => `- ${a.id}: ${a.name}, ${a.role} — ${a.desc}`).join("\n")}
${team.coordRules || ""}
Plan the work for the human's request. Reply with JSON only, no prose and no markdown, in this shape:
{"summary":"one or two friendly sentences to the human about your plan","steps":[{"agent":"<id>","task":"<one short instruction for that agent>"}]${team.planExtra || ""}}`;
    const { text } = await callClaude({ system: sys, user: `The human's request: ${topic}`, maxTokens: 2500 });
    guard(my);
    const p = parseJSON(text);
    if (!p || !Array.isArray(p.steps) || !p.steps.length) { log("⚠️", "Plan was not valid JSON, so the team's standard plan is used."); return null; }
    p.steps = p.steps.filter(s => byId[s.agent] && s.agent !== C.id);
    return p;
  }

  async function liveAgent(id, my, { feedback, prev } = {}) {
    const a = byId[id];
    const up = {}; effDeps(id).forEach(d => { up[d] = ctx.outputs[d]; });
    const extra = team.contextFor ? team.contextFor(id, ctx) : "";
    const user = `The human's request: ${ctx.topic}
Your task from ${C.name}: ${taskOf(id)}
${Object.keys(up).length ? `\nWork from your teammates (JSON):\n${JSON.stringify(up).slice(0, 9000)}\n` : ""}${extra ? "\n" + extra + "\n" : ""}${feedback ? `\nThe human reviewed the work and asked for changes: "${feedback}"\nYour previous output (JSON): ${JSON.stringify(prev).slice(0, 6000)}\nRevise your output to address the feedback.\n` : ""}
Reply with JSON only.`;
    const system = `You are ${a.name}, the ${a.role} in a permanent AI team led by ${C.name} (${C.role}). ${a.brief || a.desc}
Rules: stay on your own job; be specific to the request; keep it short and practical. You cannot browse the web, so never invent URLs or statistics: label facts as claims to verify and say where to check them.
Reply with JSON only (no markdown fences, no prose) in exactly this shape:
${a.schema}`;
    const { text } = await callClaude({ system, user, maxTokens: a.maxTokens || 3500 });
    guard(my);
    let obj = parseJSON(text);
    if (!obj) { log("⚠️", `${a.name}'s reply was not valid JSON, so the template output is shown.`); obj = ctx.demo.outputs[id]; }
    return team.normalize ? team.normalize(id, obj, ctx) : obj;
  }

  async function runOne(id, my, { feedback, prev } = {}) {
    const a = byId[id], n = nodes[id];
    wire(id, true);
    coord.say(`briefing ${esc(a.name)}`, 1600);
    await fly(coord.av, n.av, { label: `${a.name} · brief`, icon: "📋", color: C.color }); guard(my);
    n.set("receiving"); log("📋", `${achip(C.id)} → ${achip(id)} ${esc(short(feedback ? "Revise: " + feedback : taskOf(id), 80))}`);
    await S(550, my);
    n.set("thinking"); n.say(esc(feedback ? "reading your feedback…" : "reading the brief…"));
    await S(rand(600, 1000), my);
    n.workLabel = a.workLabel || "Working";
    n.set("working"); n.progress(0);
    const steps = (ctx.demo.steps[id] || a.steps || ["working on it"]).slice();
    if (feedback) steps.unshift(`applying: “${short(feedback, 40)}”`);
    const res = (team.resources || []).filter(r => r.link === id);
    res.forEach(r => { resEls[r.id].el.classList.add("on"); wire("res-" + r.id, true); });
    let out;
    if (mode === "demo") {
      const dur = (a.duration || rand(3600, 5600));
      const ticks = 24;
      for (let k = 0; k <= ticks; k++) {
        const si = Math.min(steps.length - 1, Math.floor(k / (ticks + 1) * steps.length));
        if (k === 0 || Math.floor((k - 1) / (ticks + 1) * steps.length) !== si) n.say(esc(steps[si]));
        n.progress(k / ticks * 100);
        await S(dur / ticks, my);
      }
      out = feedback ? (team.revise ? team.revise(id, prev, feedback, ctx) : prev) : ctx.demo.outputs[id];
    } else {
      let p = 0, si = 0; n.say(esc(steps[0]));
      const tick = setInterval(() => { p += (92 - p) * 0.06; n.progress(p); const nsi = Math.min(steps.length - 1, Math.floor(p / 92 * steps.length)); if (nsi !== si) { si = nsi; n.say(esc(steps[si])); } }, 250);
      try { out = await liveAgent(id, my, { feedback, prev }); } finally { clearInterval(tick); }
    }
    res.forEach(r => { resEls[r.id].el.classList.remove("on"); wire("res-" + r.id, false); });
    ctx.outputs[id] = out;
    n.progress(100);
    n.say(esc(team.doneLine ? team.doneLine(id, out, ctx) : "done"), 2600);
    enableTab(id); if (current === id || !current || current === "plan") showTab(id);
    n.set("handoff");
    await fly(n.av, coord.av, { label: a.deliverable || "deliverable", icon: a.icon || "📄", color: a.color }); guard(my);
    n.set("done"); wire(id, false);
    log(a.icon || "📄", `${achip(id)} → ${achip(C.id)} <b>${esc(a.deliverable || "deliverable")}</b>`);
    chat("coord", `✅ ${achip(id)} ${esc(team.doneLine ? team.doneLine(id, out, ctx) : "finished.")}`);
    return out;
  }

  async function runAgents(ids, my, opts = {}) {
    const ps = {};
    const total = ids.length; let doneN = 0;
    coord.set("working", "Coordinating"); coord.workLabel = "Coordinating"; coord.progress(0);
    for (const a of A) {
      if (!ids.includes(a.id)) continue;
      ps[a.id] = (async () => {
        await Promise.all(effDeps(a.id).filter(d => ps[d]).map(d => ps[d]));
        const fb = opts.feedback;
        await runOne(a.id, my, fb ? { feedback: fb, prev: ctx.outputs[a.id] } : {});
        doneN++; coord.progress(doneN / total * 100);
        setStatus(`${doneN} of ${total} agents done`);
      })();
    }
    await Promise.all(Object.values(ps));
  }

  async function compile(my) {
    coord.set("working", "Compiling"); coord.workLabel = "Compiling"; coord.progress(20);
    coord.say("compiling the team's work for you…");
    setStatus(`${C.name} is compiling the final package`);
    let message = team.finalMessage(ctx);
    if (mode === "live") {
      try {
        const { text } = await callClaude({
          system: `You are ${C.name}, the ${C.role}. Write a short, friendly hand-back message to the human (2–4 sentences): what the team produced, one thing to check before approving. Reply with JSON only: {"message":"..."}`,
          user: `Request: ${ctx.topic}\nTeam outputs (JSON): ${JSON.stringify(ctx.outputs).slice(0, 9000)}`, maxTokens: 1500,
        });
        guard(my);
        const j = parseJSON(text); if (j?.message) message = esc(j.message);
      } catch (e) { if (e === CANCEL) throw e; log("⚠️", "Hand-back message fell back to the template: " + esc(e.message)); }
    } else await S(1400, my);
    coord.progress(100);
    renderResult(); enableTab("result");
    coord.say("over to you: please review", 3000);
    await fly(coord.av, humanAv, { label: "For your approval", icon: "★", color: C.color }); guard(my);
    coord.set("waiting");
    ctx.included.forEach(id => nodes[id].set("done"));
    log("★", `${achip(C.id)} → <b>You</b>: final package, waiting for your decision`);
    setStatus("Waiting for you: approve, change or reject");
    toggleDrawer(true); showTab("result");
    hitl(message);
  }

  function hitl(message) {
    const acts = team.hitl || [{ id: "approve", label: "Approve", kind: "primary" }, { id: "changes", label: "Request changes" }, { id: "reject", label: "Reject", kind: "warn" }];
    const m = chat("coord", `${message}<div class="hitl">${acts.map(x => `<button class="btn ${x.kind || ""}" data-h="${x.id}">${esc(x.label)}</button>`).join("")}</div>`);
    const my = runId;
    m.addEventListener("click", async e => {
      const b = e.target.closest("[data-h]"); if (!b || my !== runId) return;
      const act = b.dataset.h;
      if (act === "changes") return askChanges(m);
      m.querySelectorAll("[data-h]").forEach(x => x.disabled = true);
      if (act === "approve") return approve();
      if (act === "reject") return reject();
      team.onAction?.(act, api, () => m.querySelectorAll("[data-h]").forEach(x => x.disabled = false));
    });
  }

  async function approve() {
    const my = runId;
    chat("human", "Approved ✅");
    await fly(humanAv, coord.av, { label: "Approved", icon: "✔", color: "#2E8B57" });
    if (my !== runId) return;
    coord.set("done", "Approved ✓");
    ctx.included.forEach(id => { const n = nodes[id]; n.set("done"); n.el.classList.remove("celebrate"); void n.el.offsetWidth; n.el.classList.add("celebrate"); });
    coord.el.classList.add("celebrate");
    confetti();
    log("✔", "<b>You</b> approved the final package");
    chat("coord", team.approvedMessage ? team.approvedMessage(ctx) : "Thank you. Approved and logged. The team is standing by for the next request.");
    setStatus("Approved by you · team standing by");
    busy = false; composerOn(true);
  }
  function reject() {
    chat("human", "Rejected ❌");
    log("✖", "<b>You</b> rejected the package. Nothing goes out.");
    chat("coord", "Understood. Nothing is published or sent. The team is back on standby; send a new request when you are ready.");
    coord.set("idle"); A.forEach(a => nodes[a.id].set(ctx.included.includes(a.id) ? "idle" : "skipped"));
    toggleDrawer(false); setStatus("Rejected by you · nothing sent");
    busy = false; composerOn(true);
  }
  function askChanges(m) {
    if (m.querySelector(".feedback")) return;
    const f = document.createElement("div"); f.className = "feedback";
    f.innerHTML = `<textarea placeholder="${esc(team.feedbackHint || "e.g. Make the posts shorter and add an emoji")}"></textarea><div class="hitl"><button class="btn teal">Send changes</button></div>`;
    m.querySelector(".bub").appendChild(f); f.querySelector("textarea").focus(); scroll();
    f.querySelector("button").onclick = async () => {
      const fb = f.querySelector("textarea").value.trim(); if (!fb) return;
      m.querySelectorAll("button").forEach(x => x.disabled = true); f.querySelector("textarea").disabled = true;
      await revise(fb);
    };
  }
  async function revise(fb) {
    const my = runId;
    try {
      chat("human", esc(fb));
      log("✏️", `<b>You</b> → ${achip(C.id)} change request: ${esc(short(fb, 70))}`);
      toggleDrawer(false);
      await fly(humanAv, coord.av, { label: "Change request", icon: "✏️", color: "#21201C" }); guard(my);
      coord.set("thinking", "Re-planning");
      const stop = typing(); await S(900, my);
      let ids = null;
      if (mode === "live") {
        const { text } = await callClaude({
          system: `You are ${C.name}, the ${C.role}. Team: ${ctx.included.map(i => `${i} (${byId[i].role})`).join(", ")}. The human asked for a change. Choose ONLY the agents whose work must change. Reply with JSON only: {"agents":["<id>"],"reply":"one sentence to the human"}`,
          user: `Change request: ${fb}`, maxTokens: 1200 });
        guard(my);
        const j = parseJSON(text); ids = (j?.agents || []).filter(i => ctx.included.includes(i) && i !== C.id);
      }
      if (!ids || !ids.length) ids = team.affected(fb, ctx).filter(i => ctx.included.includes(i));
      stop();
      const who = ids.map(achip); chat("coord", `On it. Only ${who.length > 1 ? who.slice(0, -1).join(", ") + " and " + who[who.length - 1] : who[0]} ${who.length > 1 ? "need" : "needs"} to redo ${who.length > 1 ? "their parts" : "their part"}; everyone else's work stays as it is.`);
      ctx.included.forEach(i => nodes[i].set(ids.includes(i) ? "idle" : "done"));
      ctx.revisions = (ctx.revisions || 0) + 1;
      await runAgents(ids, my, { feedback: fb });
      await compile(my);
    } catch (e) { handleErr(e, my); }
  }

  function composerOn(on) { $(".composer button").disabled = !on; $(".composer textarea").disabled = !on; $(".chips").style.opacity = on ? 1 : .45; }

  function handleErr(e, my) {
    if (e === CANCEL || my !== runId) return;
    console.warn(e);
    const msg = e instanceof ApiError ? e.message : "Something went wrong: " + (e?.message || e);
    log("⚠️", esc(msg));
    Object.values(nodes).forEach(n => { if (n.el.classList.contains("working") || n.el.classList.contains("thinking")) n.set("error"); });
    coord.set("error", "Stopped");
    const m = chat("coord", `<span class="err">${esc(msg)}</span><div class="hitl"><button class="btn primary" data-retry>Run it in Demo mode</button><button class="btn" data-key>Open key panel</button></div>`);
    m.querySelector("[data-retry]").onclick = () => { const t = ctx.topic; setMode("demo"); start(t, true); };
    m.querySelector("[data-key]").onclick = () => { keyPanel.hidden = false; };
    setStatus("Stopped: " + short(msg, 60));
    busy = false; composerOn(true);
  }

  async function start(topic, force = false) {
    topic = topic.trim(); if (!topic || (busy && !force)) return;
    const my = ++runId; busy = true; composerOn(false);
    t0 = performance.now(); tl.innerHTML = "";
    toggleDrawer(false); drawerBody.innerHTML = "";
    ctx = { topic, outputs: {}, plan: null, included: [], demo: team.demo(topic), revisions: 0 };
    buildTabs(); tabBody.innerHTML = `<div class="empty">Each agent's deliverable appears here as it finishes.</div>`; current = null;
    coord.set("idle"); A.forEach(a => { nodes[a.id].set("idle"); nodes[a.id].quiet(); nodes[a.id].el.classList.remove("celebrate"); });
    try {
      chat("human", esc(topic));
      $(".chat-head").classList.add("typing"); setTimeout(() => $(".chat-head").classList.remove("typing"), 1600);
      log("💬", `<b>You</b> → ${achip(C.id)} ${esc(short(topic, 70))}`);
      setStatus(`${C.name} received your request`);
      await fly(humanAv, coord.av, { label: "Your request", icon: "💬", color: "#21201C" }); guard(my);
      coord.set("receiving"); await S(500, my);
      coord.set("thinking", "Planning"); coord.say("breaking your request into jobs…");
      setStatus(`${C.name} is planning who does what`);
      const stop = typing();
      let plan = null;
      if (mode === "live") { try { plan = await livePlan(topic, my); } finally { stop(); } }
      else { await S(1600, my); stop(); }
      plan = plan || ctx.demo.plan;
      ctx.plan = plan;
      ctx.included = A.filter(a => a.always || plan.steps.some(s => s.agent === a.id)).map(a => a.id);
      team.afterPlan?.(ctx, api);
      A.forEach(a => { if (!ctx.included.includes(a.id)) nodes[a.id].set("skipped"); });
      enableTab("plan"); showTab("plan");
      const order = A.filter(a => ctx.included.includes(a.id));
      chat("coord", `${esc(plan.summary || "Here is the plan.")}<ol>${order.map(a => `<li>${achip(a.id)} ${esc(short(taskOf(a.id), 90))}${effDeps(a.id).length ? ` <span style="color:var(--grey);font-size:.85em">· after ${effDeps(a.id).map(d => byId[d].name).join(", ")}</span>` : ""}</li>`).join("")}</ol>`);
      log("🗺️", `${achip(C.id)} planned ${order.length} jobs${A.length > order.length ? ` (${A.length - order.length} not needed)` : ""}`);
      coord.quiet();
      await S(700, my);
      await runAgents(ctx.included, my);
      await compile(my);
    } catch (e) { handleErr(e, my); }
  }

  function reset() {
    runId++; busy = false; ctx = null; current = null;
    packets.innerHTML = ""; tl.innerHTML = ""; msgs.innerHTML = ""; tabs.innerHTML = ""; tabBody.innerHTML = `<div class="empty">Each agent's deliverable appears here as it finishes.</div>`;
    toggleDrawer(false); drawerBody.innerHTML = "";
    Object.values(nodes).forEach(n => { n.set("idle"); n.quiet(); n.el.classList.remove("celebrate"); });
    Object.keys(resEls).forEach(r => wire("res-" + r, false)); A.forEach(a => wire(a.id, false));
    team.onReset?.();
    greet(); composerOn(true); setStatus("Ready. Send a request.");
  }

  /* ---------- composer + chips ---------- */
  const ta = $(".composer textarea");
  $(".composer").addEventListener("submit", e => { e.preventDefault(); const v = ta.value; ta.value = ""; start(v); });
  ta.addEventListener("keydown", e => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); $(".composer").requestSubmit(); } });
  $(".chips").innerHTML = `<span class="lab">${esc(team.chipsLabel || "Try one")}</span>` + team.chips.map(c => `<button type="button">${esc(c)}</button>`).join("");
  $(".chips").addEventListener("click", e => { const b = e.target.closest("button"); if (b && !busy) start(b.textContent); });

  function greet() {
    chat("coord", team.greeting);
  }
  greet();
  buildTabs();
  // idle life: random agents glance around (small bubble) while nothing runs
  setInterval(() => {
    if (busy || reduced) return;
    const pool = A.filter(a => nodes[a.id].el.classList.contains("idle"));
    if (!pool.length) return;
    const a = pool[Math.floor(Math.random() * pool.length)];
    if (a.idleLines) nodes[a.id].say(esc(a.idleLines[Math.floor(Math.random() * a.idleLines.length)]), 2600);
  }, 4200);
  return api;
}
