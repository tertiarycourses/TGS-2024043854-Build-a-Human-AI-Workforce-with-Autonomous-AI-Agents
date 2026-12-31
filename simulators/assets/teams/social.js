// social.js: the multi-agent social media marketing team (same names as the course's Activity 4 bots).
// Flow: Mia plans -> Rafi researches -> Lin, Farah and Ivy write in parallel -> Pixel makes the visuals -> Mia compiles -> you approve.
import { esc } from "../engine.js";

const coordinator = { id: "mia", name: "Mia", role: "Coordinator", color: "#C9603A",
  look: { head: "round", antenna: "ball", eyes: "big", acc: ["headset", "clipboard"] },
  desc: "Plans the campaign, briefs each specialist, checks hand-offs and brings the final package to you." };

const agents = [
  { id: "rafi", name: "Rafi", role: "Topic Researcher", tab: "Research", color: "#2F6F6D", deps: [], always: true, icon: "🔎", deliverable: "research.md",
    look: { head: "square", antenna: "dish", eyes: "visor", acc: ["magnifier"] },
    desc: "Finds the angles, the audience and the facts worth saying, and flags every claim that must be checked.",
    brief: "You research a social media topic: 3 strong angles, the target audience, claims worth making (each marked as a claim to verify, with where to verify it) and 6–8 hashtags.",
    schema: `{"angles":[{"title":"short angle","why":"why it works for this audience"}],"claims":[{"claim":"a fact we would like to say","verify_at":"where a human should check it"}],"audience":"who we are talking to","hashtags":["#Tag"]}`,
    idleLines: ["skimming trend reports…", "bookmarking 3 sources", "always on ☕"] },
  { id: "lin", name: "Lin", role: "LinkedIn Writer", tab: "LinkedIn", color: "#0A66C2", deps: ["rafi"], always: true, icon: "💼", deliverable: "linkedin.md",
    look: { head: "tall", antenna: "double", eyes: "dots", acc: ["pen", "bowtie"] },
    desc: "Writes a professional story post for LinkedIn: a hook, a short story, a clear call to action.",
    brief: "You write one LinkedIn post (110–170 words): a one-line hook, a short story or insight, 2–3 short paragraphs, a call to action, 3–5 hashtags. Professional, warm, no hype words.",
    schema: `{"headline":"the hook line","post":"the full post text with line breaks as \\n","hashtags":["#Tag"],"cta":"the call to action","best_time":"suggested posting time"}`,
    idleLines: ["polishing a hook…", "no buzzwords today"] },
  { id: "farah", name: "Farah", role: "Facebook Writer", tab: "Facebook", color: "#5B5BD6", deps: ["rafi"], always: true, icon: "👍", deliverable: "facebook.md",
    look: { head: "dome", antenna: "spring", eyes: "big", acc: ["heart"] },
    desc: "Writes a friendly community post for Facebook with the details people need: what, when, where, why.",
    brief: "You write one Facebook post (60–110 words) for a local community: friendly, clear details (what, when, where), one question to spark comments, 2–4 hashtags.",
    schema: `{"headline":"first line","post":"the full post text with line breaks as \\n","hashtags":["#Tag"],"cta":"the call to action","best_time":"suggested posting time"}`,
    idleLines: ["checking the comments 💬", "friendly mode on"] },
  { id: "ivy", name: "Ivy", role: "Instagram Writer", tab: "Instagram", color: "#C13584", deps: ["rafi"], always: true, icon: "📸", deliverable: "instagram.md",
    look: { head: "hex", antenna: "bolt", eyes: "led", acc: ["camera"] },
    desc: "Writes a short, scroll-stopping Instagram caption with emojis and a hashtag set.",
    brief: "You write one Instagram caption (25–60 words): a scroll-stopping first line, a few emojis, a call to action, 6–10 hashtags.",
    schema: `{"headline":"first line","post":"the caption with line breaks as \\n","hashtags":["#Tag"],"cta":"the call to action","best_time":"suggested posting time"}`,
    idleLines: ["✨ aesthetic check", "counting hashtags"] },
  { id: "pixel", name: "Pixel", role: "Image Creator", tab: "Visuals", color: "#A06A12", deps: ["lin", "farah", "ivy"], always: true, icon: "🎨", deliverable: "visuals.json", duration: 5200,
    look: { head: "wide", antenna: "ball", eyes: "mono", acc: ["beret", "paintbrush"] },
    desc: "Designs one visual per platform from the writers' headlines: palette, layout, headline and icon.",
    brief: "You design one image per platform (LinkedIn, Facebook, Instagram) to go with the writers' posts. Each is a spec the app renders: a short headline (max 6 words), a sub line (max 8 words), one emoji as the icon, a 4-colour palette (two background colours, an accent, a text colour that contrasts with the background) and a layout.",
    schema: `{"images":[{"platform":"linkedin","headline":"max 6 words","sub":"max 8 words","emoji":"☕","palette":["#hexBg1","#hexBg2","#hexAccent","#hexText"],"layout":"bold|centered|badge"},{"platform":"facebook", "...":"same fields"},{"platform":"instagram","...":"same fields"}]}`,
    idleLines: ["mixing colours 🎨", "sketching a layout"] },
];

/* ---------- topic helpers ---------- */
const EMOJI = [[/kopi|coffee|brew|cafe|latte/i, "☕"], [/open house|college|school|student|course|graduat/i, "🎓"], [/\bai\b|robot|agent|automation|digital/i, "🤖"],
  [/green|recycl|bottle|eco|sustain|climate/i, "♻️"], [/food|hawker|cook|recipe|eat/i, "🍜"], [/run|sport|fitness|health|walk/i, "🏃"],
  [/workshop|training|learn|class|skill/i, "💡"], [/launch|new|release/i, "🚀"], [/music|concert|band/i, "🎵"], [/sale|deal|discount|offer/i, "🏷️"]];
const pickEmoji = t => (EMOJI.find(([r]) => r.test(t)) || [0, "✨"])[1];
const tagify = w => "#" + w.replace(/[^A-Za-z0-9 ]/g, "").split(/\s+/).filter(Boolean).map(x => x[0].toUpperCase() + x.slice(1)).join("");
const STOP = new Set("a an the of for and to in on at with our your my is are be this that from by new free about".split(" "));
function keyWords(t) { return t.replace(/[^A-Za-z0-9 ]/g, " ").split(/\s+/).filter(w => w.length > 2 && !STOP.has(w.toLowerCase())); }
const brandOf = t => /kopi|coffee|brew/i.test(t) ? "Kopi Kaki Co." : /school|college/i.test(t) ? "Your School" : "Your Organisation";
const handleOf = t => brandOf(t).toLowerCase().replace(/[^a-z]/g, "") || "yourbrand";

function demo(topic) {
  const T = topic.replace(/[.!?]+$/, ""), e = pickEmoji(T), brand = brandOf(T);
  let core = T.split(":")[0].replace(/^(launch|promote|announce|introducing|celebrate)\s+(of\s+)?/i, "").replace(/^(a|an|the|our)\s+/i, "").replace(/^[A-Z][\w ]*?['’]s\s+/, "").trim();
  const cw = core.split(/\s+/); if (cw.length > 6) core = cw.slice(0, 5).join(" ").replace(/\s+(for|of|and|to|in|on|at|with)$/i, "");
  const main = core ? "the " + core : "this", Main = main[0].toUpperCase() + main.slice(1), kw = keyWords(core || T);
  const hashtags = [tagify(kw.slice(0, 2).join(" ") || "Community"), tagify(kw.slice(2, 4).join(" ") || kw[0] || "News"), "#Singapore", "#SGCommunity", "#HumanAndAI", tagify((kw[0] || "Team") + " Life")].filter((x, i, a) => x.length > 1 && a.indexOf(x) === i);
  const head = core.length > 26 ? core.split(/\s+/).slice(0, 3).join(" ") : (core || T);
  const outputs = {
    rafi: {
      audience: `People in Singapore who care about ${main}: busy working adults, students and families who scroll on the go.`,
      angles: [
        { title: `Why ${main} matters now`, why: "A timely hook earns the first two seconds of attention." },
        { title: `Behind the scenes: the people who make it happen`, why: "Faces and stories get more comments than announcements." },
        { title: `Three quick wins you get from it`, why: "A practical list is easy to save and share." }],
      claims: [
        { claim: `Interest in ${main} has grown this year`, verify_at: "Google Trends (Singapore) or your own sign-up numbers" },
        { claim: `It is suitable for beginners`, verify_at: "The event or product owner" },
        { claim: `Places or stock are limited`, verify_at: "Booking system before posting" },
        { claim: `It is the first of its kind in the area`, verify_at: "Avoid unless proven; a risky claim" }],
      hashtags,
    },
    lin: {
      headline: `${e} What we learned while preparing ${main}`,
      post: `${e} What we learned while preparing ${main}.\n\nThree weeks ago this was an idea on a whiteboard. Today a small team, people and AI agents working side by side, has turned it into something we are proud to share.\n\nThe lesson for us: the best results came when the agents did the first draft and the people made the calls. Faster work, and every decision still had an owner.\n\nIf ${main} matters to your team, let's talk. Drop a comment or send us a message.`,
      hashtags: hashtags.slice(0, 4), cta: "Comment or message us", best_time: "Tue 8:30 am",
    },
    farah: {
      headline: `${e} Neighbours, this one is for you!`,
      post: `${e} Neighbours, this one is for you!\n\n${Main} is coming up soon, and you are invited. Bring a friend, come as you are, and say hi to the team.\n\n📍 Details and sign-up: link in the comments\n\nQuick question: what would you most like to see or try? Tell us below 👇`,
      hashtags: hashtags.slice(0, 3), cta: "Sign up via the link in the comments", best_time: "Sat 10:00 am",
    },
    ivy: {
      headline: `Stop scrolling ${e}`,
      post: `Stop scrolling ${e}\nMeet ${main}. It's better than you think.\nSave this post, tag a friend who needs it, and we'll see you there ✨`,
      hashtags: [...hashtags, "#InstaSG", "#WeekendPlans", "#MadeInSG"].slice(0, 9), cta: "Tag a friend", best_time: "Fri 7:30 pm",
    },
    pixel: {
      images: [
        { platform: "linkedin", headline: head, sub: "People decide. Agents assist.", emoji: e, palette: ["#21201C", "#3A3631", "#C9603A", "#FAF9F5"], layout: "bold" },
        { platform: "facebook", headline: "You're invited!", sub: short(core || T, 40), emoji: e, palette: ["#FFE9D6", "#FBD3B5", "#5B5BD6", "#21201C"], layout: "badge" },
        { platform: "instagram", headline: "Don't miss this", sub: short(core || T, 34), emoji: e, palette: ["#C13584", "#F58529", "#FFD166", "#FFFFFF"], layout: "centered" }],
    },
  };
  const steps = {
    rafi: [`scanning what people say about ${short(main, 18)}`, "checking 3 sources", "sorting angles by audience", "flagging claims to verify"],
    lin: ["reading Rafi's angles", "drafting the hook", "tightening to ~150 words", "adding the call to action"],
    farah: ["reading Rafi's angles", "writing for neighbours", "adding the what, when, where", "ending with a question"],
    ivy: ["reading Rafi's angles", "writing a scroll-stopper", "adding emojis ✨", "picking 9 hashtags"],
    pixel: ["reading 3 headlines", "choosing palettes", "laying out the LinkedIn banner", "rendering the Instagram square"],
  };
  const plan = { summary: `Great topic. Rafi researches first, then Lin, Farah and Ivy write in parallel, and Pixel designs a visual for each post. You approve before anything goes out.`,
    steps: [
      { agent: "rafi", task: `Find 3 angles, the audience and claims to verify for “${short(T, 50)}”` },
      { agent: "lin", task: "Write a LinkedIn story post with a hook and a call to action" },
      { agent: "farah", task: "Write a friendly Facebook community post with the key details" },
      { agent: "ivy", task: "Write a short Instagram caption with emojis and hashtags" },
      { agent: "pixel", task: "Design one visual per platform from the three headlines" }] };
  return { plan, outputs, steps };
}
function short(s, n) { s = String(s || ""); return s.length > n ? s.slice(0, n - 1) + "…" : s; }

/* ---------- Pixel's visual renderer (SVG from a JSON spec) ---------- */
function wrap(text, max) {
  const words = String(text || "").split(/\s+/), lines = []; let cur = "";
  words.forEach(w => { if ((cur + " " + w).trim().length > max && cur) { lines.push(cur); cur = w; } else cur = (cur + " " + w).trim(); });
  if (cur) lines.push(cur); return lines.slice(0, 3);
}
const hex = c => /^#[0-9a-f]{6}$/i.test(c || "") ? c : null;
export function visual(spec, w = 600, h = 314) {
  const [b1, b2, ac, tx] = [hex(spec.palette?.[0]) || "#21201C", hex(spec.palette?.[1]) || "#3A3631", hex(spec.palette?.[2]) || "#C9603A", hex(spec.palette?.[3]) || "#FAF9F5"];
  const id = "g" + Math.random().toString(36).slice(2, 8);
  const sq = Math.abs(w - h) < 10, lay = spec.layout || "bold";
  const hl = wrap(spec.headline, sq ? 14 : 18), fs = sq ? 46 : 40;
  let body = "";
  const deco = `<circle cx="${w * .88}" cy="${h * .15}" r="${h * .32}" fill="${ac}" opacity=".18"/><circle cx="${w * .08}" cy="${h * .95}" r="${h * .25}" fill="${tx}" opacity=".07"/>
    ${Array.from({ length: 18 }, (_, i) => `<circle cx="${w * .62 + (i % 6) * 14}" cy="${h * .78 + Math.floor(i / 6) * 14}" r="2.4" fill="${tx}" opacity=".22"/>`).join("")}`;
  const lines = (x, y, anchor, size) => hl.map((l, i) => `<text x="${x}" y="${y + i * size * 1.12}" text-anchor="${anchor}" font-family="Cambria,Georgia,serif" font-weight="700" font-size="${size}" fill="${tx}">${esc(l)}</text>`).join("");
  if (lay === "centered" || sq) {
    body = `<text x="${w / 2}" y="${h * .34}" text-anchor="middle" font-size="${h * .2}">${esc(spec.emoji || "✨")}</text>
      ${lines(w / 2, h * .55, "middle", fs * (sq ? 1 : .9))}
      <rect x="${w / 2 - 120}" y="${h * .84}" width="240" height="34" rx="17" fill="${ac}"/><text x="${w / 2}" y="${h * .84 + 23}" text-anchor="middle" font-family="Segoe UI,Arial" font-size="15" font-weight="700" fill="${b1}">${esc(short(spec.sub, 30))}</text>`;
  } else if (lay === "badge") {
    body = `<circle cx="${w * .22}" cy="${h * .5}" r="${h * .3}" fill="${ac}"/><circle cx="${w * .22}" cy="${h * .5}" r="${h * .3 - 8}" fill="none" stroke="${b1}" stroke-width="3" stroke-dasharray="6 6"/>
      <text x="${w * .22}" y="${h * .5 + h * .08}" text-anchor="middle" font-size="${h * .24}">${esc(spec.emoji || "✨")}</text>
      ${lines(w * .45, h * .42, "start", fs * .85)}
      <text x="${w * .45}" y="${h * .42 + hl.length * fs * .95 + 6}" font-family="Segoe UI,Arial" font-size="17" fill="${tx}" opacity=".85">${esc(short(spec.sub, 42))}</text>`;
  } else {
    body = `<rect x="0" y="0" width="12" height="${h}" fill="${ac}"/>
      ${lines(44, h * .36, "start", fs)}
      <text x="44" y="${h * .36 + hl.length * fs * 1.12 + 8}" font-family="Segoe UI,Arial" font-size="18" fill="${ac}" font-weight="700">${esc(short(spec.sub, 46))}</text>
      <text x="${w * .82}" y="${h * .62}" text-anchor="middle" font-size="${h * .36}">${esc(spec.emoji || "✨")}</text>`;
  }
  return `<svg class="pixel-visual" viewBox="0 0 ${w} ${h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(spec.headline)}">
    <defs><linearGradient id="${id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="${b1}"/><stop offset="1" stop-color="${b2}"/></linearGradient></defs>
    <rect width="${w}" height="${h}" fill="url(#${id})"/>${deco}${body}</svg>`;
}

/* ---------- renderers ---------- */
const nl = s => esc(s).replace(/\\n|\n/g, "<br>");
const tags = a => (a || []).map(t => `<span style="color:#0A66C2">${esc(t.startsWith("#") ? t : "#" + t)}</span>`).join(" ");
const img = (o, p) => (o.pixel?.images || []).find(i => (i.platform || "").toLowerCase().startsWith(p)) || o.pixel?.images?.[0] || {};

function render(id, out, ctx) {
  if (id === "rafi") return `<h4>Research brief</h4><p class="meta"><b>Audience:</b> ${esc(out.audience)}</p>
    <div class="grid3">${(out.angles || []).map((a, i) => `<div class="card"><b>Angle ${i + 1}: ${esc(a.title)}</b><div class="meta">${esc(a.why)}</div></div>`).join("")}</div>
    <h4>Claims to verify before posting</h4><table><tr><th>Claim</th><th>Check it at</th></tr>${(out.claims || []).map(c => `<tr><td><span class="tag amb">verify</span> ${esc(c.claim)}</td><td>${esc(c.verify_at)}</td></tr>`).join("")}</table>
    <p>${(out.hashtags || []).map(h => `<span class="tag">${esc(h)}</span>`).join("")}</p>`;
  if (id === "pixel") return `<h4>Pixel's visuals (rendered from the JSON spec)</h4><div class="grid3">${(out.images || []).map(i => `<div class="card"><div class="meta"><b>${esc(i.platform)}</b> · layout ${esc(i.layout)}</div>${visual(i, i.platform === "instagram" ? 400 : 600, i.platform === "instagram" ? 400 : 314)}<div class="meta">${(i.palette || []).map(c => `<span class="tag" style="background:${esc(c)};color:#fff;text-shadow:0 0 2px #000">${esc(c)}</span>`).join("")}</div></div>`).join("")}</div>
    <pre>${esc(JSON.stringify(out, null, 2))}</pre>`;
  return `<h4>${esc(out.headline)}</h4><div class="card">${nl(out.post)}<p>${tags(out.hashtags)}</p></div>
    <p class="meta"><b>Call to action:</b> ${esc(out.cta)} · <b>Best time:</b> ${esc(out.best_time)} · ${String(out.post || "").split(/\s+/).length} words${out.revised ? ` · <span class="tag ok">revised</span>` : ""}</p>`;
}

function renderFinal(ctx) {
  const o = ctx.outputs, T = ctx.topic, brand = brandOf(T), h = handleOf(T);
  const av = `<span style="width:38px;height:38px;border-radius:50%;background:#C9603A;color:#fff;display:grid;place-items:center;font-weight:700;flex:none">${esc(brand[0])}</span>`;
  const li = o.lin || {}, fb = o.farah || {}, ig = o.ivy || {};
  return `<style>
    .mock{background:#fff;border:1px solid #d8d8d8;border-radius:10px;overflow:hidden;font-family:-apple-system,Segoe UI,Arial;font-size:13px;color:#1d1d1d;display:flex;flex-direction:column}
    .mock .hd{display:flex;gap:8px;align-items:center;padding:10px}.mock .hd b{display:block;font-size:13.5px}.mock .hd span{font-size:11px;color:#666}
    .mock .tx{padding:0 12px 8px;line-height:1.45;max-height:118px;overflow:hidden;position:relative}.mock .tx.open{max-height:none}
    .mock .more{border:0;background:none;color:#666;font-size:12px;padding:0 12px 8px;text-align:left;cursor:pointer}
    .mock svg{display:block;width:100%;height:auto}.mock .bar{display:flex;justify-content:space-around;border-top:1px solid #e6e6e6;padding:7px 0;color:#555;font-weight:600;font-size:12px}
    .mock .cnt{padding:6px 12px;color:#666;font-size:12px}.plat{font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;margin:0 0 4px}
  </style>
  <p class="meta">Three posts, one research brief, three visuals: all drafted by the team, none published. You decide.${ctx.revisions ? ` <span class="tag ok">revision ${ctx.revisions}</span>` : ""}</p>
  <div class="grid3">
   <div><p class="plat" style="color:#0A66C2">LinkedIn · by Lin</p><div class="mock"><div class="hd">${av}<div><b>${esc(brand)}</b><span>1,284 followers · Promoted</span></div></div>
     <div class="tx">${nl(li.post)}<br>${tags(li.hashtags)}</div><button class="more" data-more>…see more</button>${visual(img(o, "linkedin"))}
     <div class="cnt">👍❤️💡 128 · 14 comments</div><div class="bar"><span>👍 Like</span><span>💬 Comment</span><span>🔁 Repost</span><span>➤ Send</span></div></div></div>
   <div><p class="plat" style="color:#5B5BD6">Facebook · by Farah</p><div class="mock"><div class="hd">${av}<div><b>${esc(brand)}</b><span>Just now · 🌏</span></div></div>
     <div class="tx">${nl(fb.post)}<br>${tags(fb.hashtags)}</div><button class="more" data-more>See more</button>${visual(img(o, "facebook"))}
     <div class="cnt">👍😆 86 · 23 comments · 5 shares</div><div class="bar"><span>👍 Like</span><span>💬 Comment</span><span>↗ Share</span></div></div></div>
   <div><p class="plat" style="color:#C13584">Instagram · by Ivy</p><div class="mock"><div class="hd"><span style="width:34px;height:34px;border-radius:50%;padding:2px;background:linear-gradient(45deg,#F58529,#C13584);display:grid;place-items:center"><span style="width:100%;height:100%;border-radius:50%;background:#C9603A;color:#fff;display:grid;place-items:center;font-weight:700;border:2px solid #fff">${esc(brand[0])}</span></span><div><b>${esc(h)}</b><span>Sponsored</span></div></div>
     ${visual(img(o, "instagram"), 400, 400)}<div class="bar" style="justify-content:flex-start;gap:14px;padding-left:12px;border:0;font-size:18px">♡ 💬 ➤</div>
     <div class="tx"><b>${esc(h)}</b> ${nl(ig.post)}<br>${tags(ig.hashtags)}</div><button class="more" data-more>more</button></div></div>
  </div>
  <div class="card" style="margin-top:12px"><b>Rafi's claims to verify before you approve</b><div>${(o.rafi?.claims || []).map(c => `<span class="tag amb">${esc(c.claim)}</span>`).join("")}</div></div>`;
}

function mountFinal(el) {
  el.querySelectorAll("[data-more]").forEach(b => b.onclick = () => { b.previousElementSibling.classList.toggle("open"); b.textContent = b.previousElementSibling.classList.contains("open") ? "show less" : "…see more"; });
}

function normalize(id, o, ctx) {
  const d = ctx.demo.outputs[id];
  if (!o || typeof o !== "object") return d;
  if (id === "rafi") return { audience: o.audience || d.audience, angles: Array.isArray(o.angles) && o.angles.length ? o.angles : d.angles, claims: Array.isArray(o.claims) ? o.claims : d.claims, hashtags: Array.isArray(o.hashtags) ? o.hashtags : d.hashtags };
  if (id === "pixel") {
    const imgs = Array.isArray(o.images) && o.images.length ? o.images : d.images;
    return { images: ["linkedin", "facebook", "instagram"].map((p, i) => ({ ...d.images[i], ...(imgs.find(x => (x.platform || "").toLowerCase().startsWith(p)) || imgs[i] || {}), platform: p })) };
  }
  return { headline: o.headline || d.headline, post: o.post || d.post, hashtags: Array.isArray(o.hashtags) ? o.hashtags : d.hashtags, cta: o.cta || d.cta, best_time: o.best_time || d.best_time, revised: !!ctx.revisions };
}

function affected(fb) {
  const t = fb.toLowerCase(), ids = new Set();
  if (/linkedin/.test(t)) ids.add("lin");
  if (/facebook|fb\b/.test(t)) ids.add("farah");
  if (/instagram|\big\b|insta/.test(t)) ids.add("ivy");
  if (/image|visual|picture|colou?r|photo|design|banner|dark|bright/.test(t)) ids.add("pixel");
  if (/research|fact|source|angle|claim|audience/.test(t)) ids.add("rafi");
  if (!ids.size || /all posts|every post|posts|shorter|longer|tone|emoji|caption|hashtag|formal|casual|fun/.test(t) && !/linkedin|facebook|instagram/.test(t)) ["lin", "farah", "ivy"].forEach(i => ids.add(i));
  return [...ids];
}

function revise(id, prev, fb) {
  const t = fb.toLowerCase(); const o = JSON.parse(JSON.stringify(prev || {}));
  if (["lin", "farah", "ivy"].includes(id)) {
    let p = o.post || "";
    if (/short|brief|concise|less/.test(t)) p = p.split(/\n\n/).slice(0, 2).join("\n\n");
    if (/longer|more detail/.test(t)) p += "\n\nP.S. Spaces fill up fast, so save the date now.";
    if (/formal|professional/.test(t)) p = p.replace(/[\u{1F300}-\u{1FAFF}✨⭐]/gu, "").replace(/!+/g, ".");
    if (/emoji|fun|casual|playful/.test(t)) p = p.replace(/\.(\s|$)/, " 🎉$1") + " 😄";
    if (/question/.test(t)) p += "\n\nWhat do you think? 👇";
    o.post = p.trim(); o.revised = true; o.feedback = fb;
  } else if (id === "pixel") {
    o.images = (o.images || []).map(i => ({ ...i,
      palette: /dark/.test(t) ? ["#14213D", "#21201C", "#FFD166", "#FFFFFF"] : /bright|colou?r|vibrant/.test(t) ? ["#FFD166", "#F58529", "#2F6F6D", "#21201C"] : [i.palette?.[1], i.palette?.[0], i.palette?.[2], i.palette?.[3]],
      layout: /layout|different|change/.test(t) ? ({ bold: "badge", badge: "centered", centered: "bold" }[i.layout] || "bold") : i.layout }));
  } else if (id === "rafi") {
    o.angles = [...(o.angles || []), { title: "Your feedback: " + fb, why: "Added at your request." }];
  }
  return o;
}

export default {
  id: "social", title: "Social Media Marketing Team", kicker: "Multi-agent simulator 1 of 3 · research → write → design → you approve",
  humanRole: "marketing lead", placeholder: "Give Mia a topic, e.g. “Promote our free AI workshop for SME owners”",
  chips: ["Launch of Kopi Kaki's Gula Melaka Cold Brew", "School open house in January", "A free AI workshop for SME owners", "Campus green week: bring your own bottle"],
  greeting: `Hi, I'm <b>Mia</b>, your marketing coordinator. My permanent team is on the floor: <b>Rafi</b> researches, <b>Lin</b>, <b>Farah</b> and <b>Ivy</b> write for LinkedIn, Facebook and Instagram, and <b>Pixel</b> designs the visuals.<br><br>Give me a topic and I'll plan who does what. Nothing gets posted until <b>you</b> approve it.`,
  feedbackHint: "e.g. Make the Instagram caption shorter and the visuals brighter",
  coordPos: [.5, .46],
  coordinator, agents: agents.map((a, i) => ({ ...a, pos: [[.2, .27], [.8, .25], [.9, .64], [.67, .8], [.2, .74]][i] })), demo, render, renderFinal, mountFinal, normalize, affected, revise,
  resultTitle: ctx => `Ready for your approval: 3 posts on “${short(ctx.topic, 48)}”`,
  renderSummary: ctx => `<p>${["lin", "farah", "ivy"].map(i => `<b>${esc(ctx.outputs[i]?.headline || "")}</b>`).join("<br>")}</p>`,
  doneLine: (id, o) => ({ rafi: `found ${o.angles?.length || 3} angles and ${o.claims?.length || 4} claims to verify`, lin: `LinkedIn post ready (${String(o.post || "").split(/\s+/).length} words)`, farah: `Facebook post ready (${String(o.post || "").split(/\s+/).length} words)`, ivy: `Instagram caption ready with ${o.hashtags?.length || 0} hashtags`, pixel: `${o.images?.length || 3} visuals rendered` }[id]),
  finalMessage: ctx => `All done. Three posts and three matching visuals are ready on the stage. Before you approve, check Rafi's <b>${ctx.outputs.rafi?.claims?.length || 4} claims to verify</b>: nothing is posted until you say so.`,
  approvedMessage: () => `Approved and queued. In real life this is where the posts go to the scheduler (the Activity 6 scheduled job). The team is back on standby. 🎉`,
};
