// animation.js: the multi-agent animation studio team.
// Flow: Remy (director) plans -> Quill writes the script -> Coco (characters), Sketch (storyboard) and Echo (sound + voice)
// work in parallel -> Flip animates from the storyboard and character sheet -> Splice edits picture + sound -> you approve.
// Flip's JSON scene list is played as a real animated short (SVG, requestAnimationFrame, optional speechSynthesis voice-over).
import { esc } from "../engine.js";

const coordinator = { id: "remy", name: "Remy", role: "Director", color: "#C9603A",
  look: { head: "round", antenna: "ball", eyes: "big", acc: ["beret", "clapper"] },
  desc: "Turns your idea into a production plan, briefs each artist, reviews every hand-off and screens the final cut for you." };

const agents = [
  { id: "quill", name: "Quill", role: "Scriptwriter", tab: "Script", color: "#2F6F6D", deps: [], always: true, icon: "📝", deliverable: "script.md",
    look: { head: "tall", antenna: "spring", eyes: "dots", acc: ["pen"] },
    desc: "Writes a four-scene script with a title, logline, settings, action and one spoken line per scene.",
    brief: "You write a very short animated film script: 4 scenes, about 20 seconds in total, suitable for all ages. Each scene: setting, action, one spoken line (max 12 words). Use exactly two characters.",
    schema: `{"title":"film title","logline":"one sentence","characters":["Name1","Name2"],"scenes":[{"n":1,"setting":"where","action":"what happens","speaker":"Name1","line":"max 12 words"}]}`,
    idleLines: ["fade in…", "rewriting act two ✍️"] },
  { id: "coco", name: "Coco", role: "Character Designer", tab: "Characters", color: "#C13584", deps: ["quill"], always: true, icon: "🎨", deliverable: "character sheet",
    look: { head: "dome", antenna: "double", eyes: "big", acc: ["palette"] },
    desc: "Designs the two characters: shape, colour, accessory and personality, so every scene looks consistent.",
    brief: "You design the script's two characters for a simple 2D style. For each: name (as in the script), shape (person, robot or cat), main colour (hex), accessory (one of: backpack, apron, hat, scarf, glasses, bow, headset, none), and a one-line personality.",
    schema: `{"characters":[{"name":"Name1","shape":"person|robot|cat","color":"#hex","accessory":"backpack|apron|hat|scarf|glasses|bow|headset|none","personality":"one line"}]}`,
    idleLines: ["mixing a new palette", "drawing hands is hard ✋"] },
  { id: "sketch", name: "Sketch", role: "Storyboard Artist", tab: "Storyboard", color: "#5B5BD6", deps: ["quill"], always: true, icon: "🖼️", deliverable: "storyboard",
    look: { head: "square", antenna: "ball", eyes: "visor", acc: ["pencil"] },
    desc: "Breaks each scene into a shot: framing, camera move and what the audience must notice.",
    brief: "You storyboard the script: one panel per scene with shot size, camera move and the key moment the audience must notice.",
    schema: `{"panels":[{"n":1,"shot":"wide|medium|close","camera":"static|zoom-in|zoom-out|pan-left|pan-right","moment":"what we must notice"}]}`,
    idleLines: ["thumbnails, thumbnails", "rule of thirds 📐"] },
  { id: "echo", name: "Echo", role: "Sound & Voice Designer", tab: "Sound", color: "#0E8A6A", deps: ["quill"], always: true, icon: "🎧", deliverable: "sound plan",
    look: { head: "wide", antenna: "dish", eyes: "led", acc: ["headphones"] },
    desc: "Plans the music mood, sound effects and the voice for each spoken line.",
    brief: "You plan the sound: a music mood, 3–5 sound effects with the scene they belong to, and a voice direction for each spoken line.",
    schema: `{"music":"mood and instruments","sfx":[{"scene":1,"sound":"what"}],"voices":[{"character":"Name","direction":"how it sounds"}]}`,
    idleLines: ["♪ humming the theme", "foley: footsteps"] },
  { id: "flip", name: "Flip", role: "Animator", tab: "Animation", color: "#A06A12", deps: ["sketch", "coco"], always: true, icon: "🎞️", deliverable: "scenes.json", duration: 6200,
    look: { head: "hex", antenna: "bolt", eyes: "mono", acc: ["paintbrush"] }, workLabel: "Animating",
    desc: "Turns the storyboard and character sheet into timed scenes: backgrounds, moves, actions and captions.",
    brief: "You animate the film as a scene list the app plays. Use the storyboard's camera moves and the character names. Backgrounds must be one of: city, cafe, classroom, park, space, office, beach, night. Actor x positions run from 0 (left) to 1 (right). Actions: walk, jump, wave, talk, dance, idle. Each scene 3–6 seconds.",
    schema: `{"scenes":[{"n":1,"bg":"city|cafe|classroom|park|space|office|beach|night","duration":4,"camera":"static|zoom-in|zoom-out|pan-left|pan-right","actors":[{"char":"Name1","from":0.1,"to":0.4,"action":"walk"}],"props":["☕"],"speaker":"Name1","line":"spoken line","caption":"short on-screen caption"}]}`,
    maxTokens: 4500, idleLines: ["12 frames per second…", "squash and stretch"] },
  { id: "splice", name: "Splice", role: "Editor", tab: "Edit", color: "#3A3631", deps: ["flip", "echo"], always: true, icon: "✂️", deliverable: "final cut",
    look: { head: "square", antenna: "double", eyes: "visor", acc: ["reel"] },
    desc: "Assembles picture and sound: scene order, transitions, title card, credits and the final runtime.",
    brief: "You edit the film: confirm scene order, pick a transition into each scene, write a title card and short credits naming the AI team and the human director (the learner), and give the runtime in seconds.",
    schema: `{"title_card":"title shown at the start","transitions":["cut|fade|wipe"],"runtime":20,"credits":["Directed by You (human)","Script: Quill (AI)"],"notes":"one line of edit notes"}`,
    idleLines: ["trimming 3 frames ✂️", "colour grading"] },
];

/* ---------- demo script from the topic ---------- */
const BG = ["city", "cafe", "classroom", "park", "space", "office", "beach", "night"];
function bgFor(t) {
  return /kopi|coffee|cafe|brew|food|cook|hawker|kitchen/i.test(t) ? "cafe" : /school|class|learn|student|teach|exam/i.test(t) ? "classroom"
    : /space|rocket|moon|star|planet/i.test(t) ? "space" : /beach|sea|ocean|fish/i.test(t) ? "beach" : /office|work|meeting|job/i.test(t) ? "office"
    : /park|tree|green|recycl|garden|nature/i.test(t) ? "park" : "city";
}
function cast(t) {
  if (/\bcat\b|kitten/i.test(t)) return [{ name: "Miso", shape: "cat", color: "#E0913A", accessory: "bow", personality: "Curious, brave and a little clumsy." }, { name: "Bolt", shape: "robot", color: "#2F6F6D", accessory: "headset", personality: "A calm helper robot who loves a plan." }];
  if (/robot|ai\b|agent/i.test(t)) return [{ name: "Bolt", shape: "robot", color: "#C9603A", accessory: "headset", personality: "An eager AI agent who wants to help." }, { name: "Mei", shape: "person", color: "#2F6F6D", accessory: "glasses", personality: "A thoughtful human who makes the final call." }];
  if (/kopi|coffee|cafe|brew/i.test(t)) return [{ name: "Uncle Lim", shape: "person", color: "#A06A12", accessory: "apron", personality: "A proud kopi maker with 30 years of stories." }, { name: "Bolt", shape: "robot", color: "#2F6F6D", accessory: "headset", personality: "A new AI barista who is still learning." }];
  return [{ name: "Mei", shape: "person", color: "#2F6F6D", accessory: "backpack", personality: "Curious and determined." }, { name: "Bolt", shape: "robot", color: "#C9603A", accessory: "headset", personality: "A cheerful AI helper." }];
}
const shortT = (s, n) => { s = String(s || ""); return s.length > n ? s.slice(0, n - 1) + "…" : s; };
function demo(topic) {
  const T = topic.replace(/[.!?]+$/, ""), bg = bgFor(T), [h, s] = cast(T);
  const prop = /kopi|coffee|brew|cafe/i.test(T) ? "☕" : /school|class|learn/i.test(T) ? "📚" : /space|rocket/i.test(T) ? "🚀" : /green|recycl|park/i.test(T) ? "♻️" : "💡";
  const title = /kopi|coffee/i.test(T) ? "The Perfect Cup" : /robot|ai\b|agent/i.test(T) ? "Bolt's First Day" : "A Little Help";
  const lines = [`${h.name === "Uncle Lim" ? "Thirty years, and today feels new." : "Today is the day. Let's do this!"}`, `Need a hand? I'm ${s.name}!`, "Together it's twice as fast!", "Same time tomorrow?"];
  const script = { title, logline: `A 20-second short about “${T.replace(/[.!?]+$/, "")}”: ${h.name} and ${s.name} hit a snag, team up and find they are better together.`, characters: [h.name, s.name],
    scenes: [
      { n: 1, setting: bg, action: `${h.name} walks in, ready to start.`, speaker: h.name, line: lines[0] },
      { n: 2, setting: bg, action: `Things go wrong; ${s.name} jumps in to help.`, speaker: s.name, line: lines[1] },
      { n: 3, setting: bg, action: `They work side by side and it clicks.`, speaker: h.name, line: lines[2] },
      { n: 4, setting: "sunset " + bg, action: `They wave goodbye as the day ends.`, speaker: s.name, line: lines[3] }] };
  const panels = [{ n: 1, shot: "wide", camera: "zoom-in", moment: `${h.name}'s entrance and the setting` }, { n: 2, shot: "medium", camera: "pan-right", moment: `${s.name}'s surprise jump` },
    { n: 3, shot: "close", camera: "zoom-in", moment: "Both faces light up" }, { n: 4, shot: "wide", camera: "zoom-out", moment: "Warm light, two friends waving" }];
  const scenes = [
    { n: 1, bg, duration: 4.5, camera: "zoom-in", actors: [{ char: h.name, from: .08, to: .42, action: "walk" }], props: [prop], speaker: h.name, line: lines[0], caption: `Meet ${h.name}.` },
    { n: 2, bg, duration: 4.5, camera: "pan-right", actors: [{ char: h.name, from: .38, to: .38, action: "idle" }, { char: s.name, from: .95, to: .62, action: "jump" }], props: ["❗"], speaker: s.name, line: lines[1], caption: `Enter ${s.name}.` },
    { n: 3, bg, duration: 4.5, camera: "zoom-in", actors: [{ char: h.name, from: .4, to: .4, action: "dance" }, { char: s.name, from: .6, to: .6, action: "dance" }], props: [prop, "✨", prop], speaker: h.name, line: lines[2], caption: "Better together." },
    { n: 4, bg: bg === "space" ? "space" : "night", duration: 5, camera: "zoom-out", actors: [{ char: h.name, from: .42, to: .42, action: "wave" }, { char: s.name, from: .58, to: .58, action: "wave" }], props: ["🌙"], speaker: s.name, line: lines[3], caption: "The end." }];
  const outputs = {
    quill: script,
    coco: { characters: [h, s] },
    sketch: { panels },
    echo: { music: "Light ukulele and soft marimba, 100 bpm, building to a warm finish.", sfx: [{ scene: 1, sound: "footsteps, ambience" }, { scene: 2, sound: "boing! cartoon jump" }, { scene: 3, sound: "sparkle chime" }, { scene: 4, sound: "evening crickets" }],
      voices: [{ character: h.name, direction: h.shape === "cat" ? "small, bright, curious" : "warm, natural" }, { character: s.name, direction: s.shape === "robot" ? "friendly, slightly robotic, upbeat" : "calm and kind" }] },
    flip: { scenes },
    splice: { title_card: title, transitions: ["fade", "cut", "wipe", "fade"], runtime: Math.round(scenes.reduce((a, b) => a + b.duration, 0) + 5.5),
      credits: ["Directed by You (human)", "Production plan: Remy (AI)", "Script: Quill (AI)", "Characters: Coco (AI)", "Storyboard: Sketch (AI)", "Animation: Flip (AI)", "Sound: Echo (AI)", "Edit: Splice (AI)"],
      notes: "Fade in, hard cut on the jump for comedy, wipe into the teamwork beat, slow fade on the goodbye." },
  };
  const plan = { summary: `Love it. Quill writes the script first; then Coco, Sketch and Echo work in parallel on characters, storyboard and sound; Flip animates; Splice cuts it together. You screen it before it is released.`,
    steps: [
      { agent: "quill", task: `Write a 4-scene, ~20-second script about “${shortT(T, 48)}”` },
      { agent: "coco", task: "Design the two characters for a consistent look" },
      { agent: "sketch", task: "Storyboard one panel per scene with camera moves" },
      { agent: "echo", task: "Plan music, sound effects and voices" },
      { agent: "flip", task: "Animate the scenes from the storyboard and character sheet" },
      { agent: "splice", task: "Edit picture and sound, add title card and credits" }] };
  const steps = {
    quill: ["finding the story in the idea", "writing scene 1–2", "punching up the dialogue", "formatting the script"],
    coco: ["reading the script", `sketching ${h.name}`, `sketching ${s.name}`, "locking colours"],
    sketch: ["reading the script", "thumbnail panels 1–4", "planning camera moves", "cleaning up panels"],
    echo: ["picking a music mood", "sourcing sound effects", "casting the voices", "timing the cues"],
    flip: ["loading the character sheet", "blocking scene 1", "in-betweening walk cycles", "timing scenes 3–4", "rendering preview"],
    splice: ["syncing picture and sound", "choosing transitions", "adding title and credits", "exporting the final cut"],
  };
  return { plan, outputs, steps };
}

/* ---------- drawing: backgrounds, characters, frames ---------- */
function background(bg, t) {
  const drift = (t * 12) % 900;
  const clouds = (fill) => [0, 1, 2].map(i => { const x = ((i * 320 + drift) % 1000) - 120; return `<g transform="translate(${x} ${50 + i * 26})" fill="${fill}"><ellipse cx="0" cy="0" rx="46" ry="16"/><ellipse cx="30" cy="-10" rx="30" ry="16"/><ellipse cx="-28" cy="-6" rx="24" ry="12"/></g>`; }).join("");
  switch (bg) {
    case "cafe": return `<rect width="800" height="450" fill="#F3E2C7"/><rect y="0" width="800" height="40" fill="#C9603A"/>${Array.from({ length: 10 }, (_, i) => `<path d="M${i * 80} 40 l40 22 l40 -22 Z" fill="${i % 2 ? "#FAF9F5" : "#C9603A"}"/>`).join("")}
      <rect x="520" y="80" width="220" height="140" rx="6" fill="#BFE3F0" stroke="#7a5a3a" stroke-width="8"/><line x1="630" y1="80" x2="630" y2="220" stroke="#7a5a3a" stroke-width="6"/>
      <rect x="60" y="110" width="300" height="10" fill="#7a5a3a"/>${[0, 1, 2, 3, 4].map(i => `<text x="${80 + i * 58}" y="104" font-size="34">${["☕", "🫖", "🥤", "☕", "🍪"][i]}</text>`).join("")}
      <rect x="0" y="330" width="800" height="120" fill="#B98552"/><rect x="0" y="300" width="800" height="36" fill="#7a5a3a"/>`;
    case "classroom": return `<rect width="800" height="450" fill="#E8F0E6"/><rect x="170" y="60" width="460" height="190" rx="8" fill="#2F4F3F" stroke="#A06A12" stroke-width="10"/>
      <text x="200" y="120" font-family="Comic Sans MS,Segoe Print,cursive" font-size="28" fill="#FAF9F5">AI + Human = ✨</text><path d="M200 160 q60 -30 120 0 t120 0" stroke="#FFD166" stroke-width="4" fill="none"/><text x="470" y="215" font-family="cursive" font-size="22" fill="#FAF9F5">Team work!</text>
      <rect x="0" y="340" width="800" height="110" fill="#C9A77C"/>${[60, 650].map(x => `<rect x="${x}" y="300" width="100" height="12" fill="#7a5a3a"/><rect x="${x + 10}" y="312" width="8" height="40" fill="#7a5a3a"/><rect x="${x + 82}" y="312" width="8" height="40" fill="#7a5a3a"/>`).join("")}`;
    case "space": return `<rect width="800" height="450" fill="#0E1330"/>${Array.from({ length: 70 }, (_, i) => `<circle cx="${(i * 97) % 800}" cy="${(i * 53) % 330}" r="${i % 3 ? 1.2 : 2.2}" fill="#fff" opacity="${.4 + .6 * Math.abs(Math.sin(t * 2 + i))}"/>`).join("")}
      <circle cx="640" cy="110" r="60" fill="#C9603A"/><ellipse cx="640" cy="110" rx="95" ry="16" fill="none" stroke="#FFD166" stroke-width="5" transform="rotate(-15 640 110)"/>
      <path d="M0 360 q200 -40 400 0 t400 0 V450 H0 Z" fill="#8A8F9F"/><circle cx="160" cy="400" r="14" fill="#6E7385"/><circle cx="560" cy="395" r="20" fill="#6E7385"/>`;
    case "beach": return `<defs><linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7EC8E3"/><stop offset="1" stop-color="#D6F1FA"/></linearGradient></defs><rect width="800" height="450" fill="url(#bsky)"/>
      <circle cx="680" cy="80" r="40" fill="#FFD166"/>${clouds("#fff")}<rect y="250" width="800" height="80" fill="#2E86AB"/>
      ${[0, 1, 2].map(i => `<path d="M${-40 + ((t * 30 + i * 60) % 80)} ${265 + i * 20} q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" stroke="#fff" stroke-opacity=".6" stroke-width="3" fill="none"/>`).join("")}
      <path d="M0 320 q400 -30 800 0 V450 H0 Z" fill="#F2D49B"/><path d="M90 330 q10 -90 20 -130" stroke="#7a5a3a" stroke-width="9" fill="none"/><path d="M110 200 q-50 -10 -70 20 M110 200 q50 -15 70 15 M110 200 q-20 -40 -60 -40 M110 200 q30 -40 60 -35" stroke="#2E8B57" stroke-width="10" fill="none" stroke-linecap="round"/>`;
    case "office": return `<rect width="800" height="450" fill="#ECE8DF"/><rect x="80" y="60" width="640" height="200" fill="#BFD9EA"/>
      ${Array.from({ length: 12 }, (_, i) => `<rect x="${90 + i * 53}" y="${140 + (i * 37) % 70}" width="40" height="${120 - (i * 37) % 70}" fill="#8FA9BD"/>`).join("")}
      ${[0, 1, 2].map(i => `<line x1="${80 + i * 213}" y1="60" x2="${80 + i * 213}" y2="260" stroke="#ECE8DF" stroke-width="8"/>`).join("")}
      <rect x="0" y="330" width="800" height="120" fill="#8E8A80"/><rect x="560" y="270" width="180" height="12" fill="#5F5C56"/><rect x="600" y="222" width="70" height="46" rx="4" fill="#21201C"/><rect x="606" y="228" width="58" height="34" fill="#7FF3E5"/>`;
    case "park": return `<defs><linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A7D8F0"/><stop offset="1" stop-color="#E8F6FB"/></linearGradient></defs><rect width="800" height="450" fill="url(#psky)"/>
      <circle cx="110" cy="80" r="38" fill="#FFD166"/>${clouds("#fff")}<path d="M0 290 q200 -80 400 -20 t400 -10 V450 H0 Z" fill="#7BC47F"/><path d="M0 330 q300 -40 800 0 V450 H0 Z" fill="#5AAE61"/>
      ${[130, 640, 720].map((x, i) => `<rect x="${x - 7}" y="${220 + i * 8}" width="14" height="80" fill="#7a5a3a"/><circle cx="${x}" cy="${205 + i * 8}" r="${46 - i * 6}" fill="#2E8B57"/><circle cx="${x - 24}" cy="${225 + i * 8}" r="${28 - i * 4}" fill="#3FA266"/>`).join("")}
      <path d="M330 450 q40 -80 120 -120" stroke="#E8D9B5" stroke-width="40" fill="none"/>`;
    case "night": return `<defs><linearGradient id="nsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B1E4A"/><stop offset="1" stop-color="#E7836A"/></linearGradient></defs><rect width="800" height="450" fill="url(#nsky)"/>
      <circle cx="620" cy="90" r="34" fill="#FFF3C4"/><circle cx="634" cy="82" r="30" fill="#4A3566" opacity=".55"/>${Array.from({ length: 25 }, (_, i) => `<circle cx="${(i * 131) % 800}" cy="${(i * 41) % 160}" r="1.4" fill="#fff" opacity="${.3 + .7 * Math.abs(Math.sin(t * 1.5 + i))}"/>`).join("")}
      ${Array.from({ length: 11 }, (_, i) => { const hh = 90 + (i * 47) % 110; return `<rect x="${i * 75}" y="${330 - hh}" width="68" height="${hh}" fill="#251B3A"/>${Array.from({ length: 6 }, (_, k) => `<rect x="${i * 75 + 10 + (k % 3) * 18}" y="${340 - hh + 14 + Math.floor(k / 3) * 26}" width="9" height="12" fill="${(i + k) % 3 ? "#FFD166" : "#3B2E55"}"/>`).join("")}`; }).join("")}
      <rect x="0" y="330" width="800" height="120" fill="#3A3048"/>`;
    default: return `<defs><linearGradient id="csky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD9B8"/><stop offset="1" stop-color="#FFF4E8"/></linearGradient></defs><rect width="800" height="450" fill="url(#csky)"/>
      <circle cx="650" cy="110" r="44" fill="#FFB347"/>${clouds("#fff")}
      ${Array.from({ length: 10 }, (_, i) => { const hh = 110 + (i * 53) % 120; return `<rect x="${i * 82}" y="${330 - hh}" width="74" height="${hh}" fill="${["#C9603A", "#2F6F6D", "#A06A12", "#5B5BD6"][i % 4]}" opacity=".85"/>${Array.from({ length: 6 }, (_, k) => `<rect x="${i * 82 + 10 + (k % 3) * 20}" y="${340 - hh + 12 + Math.floor(k / 3) * 28}" width="11" height="14" fill="#FAF9F5" opacity=".75"/>`).join("")}`; }).join("")}
      <rect x="0" y="330" width="800" height="120" fill="#8E8A80"/><rect x="0" y="380" width="800" height="6" fill="#FAF9F5" opacity=".6"/>`;
  }
}

function character(c, action, t, facing = 1) {
  const col = c.color || "#2F6F6D", skin = "#F1C27D", dark = "#21201C";
  const ph = t * 9;
  let legA = 0, armL = 10, armR = -10, by = 0, rot = 0, mouthOpen = false;
  if (action === "walk") { legA = Math.sin(ph) * 26; armL = -Math.sin(ph) * 28; armR = Math.sin(ph) * 28; by = -Math.abs(Math.sin(ph)) * 5; }
  if (action === "jump") { by = -Math.max(0, Math.sin(t * 5)) * 60; armL = 150; armR = -150; legA = by < -10 ? 18 : 0; }
  if (action === "wave") { armR = -150 + Math.sin(t * 10) * 25; armL = 8; }
  if (action === "talk") { mouthOpen = Math.sin(t * 14) > 0; armR = -30 + Math.sin(t * 4) * 10; }
  if (action === "dance") { rot = Math.sin(t * 6) * 10; armL = 130 + Math.sin(t * 6) * 30; armR = -130 - Math.sin(t * 6) * 30; by = -Math.abs(Math.sin(t * 6)) * 10; legA = Math.sin(t * 6) * 14; }
  if (action === "idle") { by = Math.sin(t * 2) * 1.5; }
  mouthOpen = mouthOpen || (action !== "walk" && c._speaking && Math.sin(t * 14) > 0);
  const acc = c.accessory || "none";
  let headG, bodyG, extra = "";
  if (c.shape === "cat") {
    const tail = Math.sin(t * 4) * 18;
    return `<g transform="translate(0 ${by}) scale(${facing} 1) rotate(${rot})">
      <path d="M-30 -30 q-40 ${-10 + tail} -36 -60" stroke="${col}" stroke-width="9" fill="none" stroke-linecap="round"/>
      <rect x="-24" y="-12" width="10" height="16" rx="4" fill="${col}" transform="rotate(${legA} -19 -12)"/><rect x="14" y="-12" width="10" height="16" rx="4" fill="${col}" transform="rotate(${-legA} 19 -12)"/>
      <ellipse cx="0" cy="-30" rx="36" ry="24" fill="${col}"/><ellipse cx="0" cy="-26" rx="20" ry="14" fill="#FAF9F5" opacity=".7"/>
      <g transform="translate(18 -66)"><path d="M-22 -14 l6 -22 l12 14 Z M22 -14 l-6 -22 l-12 14 Z" fill="${col}"/><circle r="26" fill="${col}"/>
        <circle cx="-9" cy="-3" r="4.5" fill="${dark}"/><circle cx="9" cy="-3" r="4.5" fill="${dark}"/><circle cx="-8" cy="-5" r="1.5" fill="#fff"/><circle cx="10" cy="-5" r="1.5" fill="#fff"/>
        <path d="M-3 6 l3 3 l3 -3" fill="#E87A90"/>${mouthOpen ? `<ellipse cx="0" cy="13" rx="4" ry="4" fill="${dark}"/>` : `<path d="M-6 11 q6 5 12 0" stroke="${dark}" stroke-width="2" fill="none"/>`}
        <path d="M-12 6 h-16 M-12 10 h-14 M12 6 h16 M12 10 h14" stroke="${dark}" stroke-width="1.2"/>${acc === "bow" ? `<path d="M-6 -26 l-12 -8 v16 Z M6 -26 l12 -8 v16 Z" fill="#C13584"/><circle cy="-26" r="4" fill="#C13584"/>` : ""}</g></g>`;
  }
  const robot = c.shape === "robot";
  headG = robot
    ? `<g transform="translate(0 -118)"><line x1="0" y1="-26" x2="0" y2="-40" stroke="${dark}" stroke-width="3"/><circle cy="-42" r="5" fill="${Math.sin(t * 6) > 0 ? "#FFD166" : col}"/><rect x="-26" y="-26" width="52" height="46" rx="12" fill="${col}"/><rect x="-19" y="-17" width="38" height="24" rx="8" fill="${dark}"/>
       <circle cx="-8" cy="-5" r="4.5" fill="#7FF3E5"/><circle cx="8" cy="-5" r="4.5" fill="#7FF3E5"/>${mouthOpen ? `<rect x="-6" y="2" width="12" height="4" rx="2" fill="#7FF3E5"/>` : `<path d="M-6 3 q6 3 12 0" stroke="#7FF3E5" stroke-width="2" fill="none"/>`}</g>`
    : `<g transform="translate(0 -118)"><circle r="25" fill="${skin}"/><path d="M-26 -2 q0 -30 26 -30 q28 0 26 28 q-10 -14 -26 -16 q-14 6 -26 18 Z" fill="${dark}"/>
       <circle cx="-8" cy="2" r="3.2" fill="${dark}"/><circle cx="9" cy="2" r="3.2" fill="${dark}"/><circle cx="-15" cy="10" r="4" fill="#E87A90" opacity=".45"/><circle cx="16" cy="10" r="4" fill="#E87A90" opacity=".45"/>
       ${mouthOpen ? `<ellipse cx="1" cy="13" rx="5" ry="4.5" fill="#7a3a22"/>` : `<path d="M-5 12 q6 5 12 0" stroke="#7a3a22" stroke-width="2.4" fill="none" stroke-linecap="round"/>`}
       ${acc === "glasses" ? `<circle cx="-8" cy="2" r="8" fill="none" stroke="${dark}" stroke-width="2"/><circle cx="9" cy="2" r="8" fill="none" stroke="${dark}" stroke-width="2"/><line x1="0" y1="2" x2="1" y2="2" stroke="${dark}" stroke-width="2"/>` : ""}
       ${acc === "hat" ? `<rect x="-30" y="-24" width="60" height="7" rx="3" fill="${col}"/><rect x="-18" y="-44" width="36" height="22" rx="5" fill="${col}"/>` : ""}
       ${acc === "headset" ? `<path d="M-26 0 a26 26 0 0 1 52 0" stroke="${dark}" stroke-width="4" fill="none"/><rect x="-31" y="-4" width="8" height="14" rx="3" fill="${dark}"/>` : ""}
       ${acc === "bow" ? `<path d="M10 -26 l-10 -8 v14 Z M10 -26 l10 -8 v14 Z" fill="#C13584"/>` : ""}</g>`;
  const limb = (x, ang, len, fill, w = 10) => `<rect x="${x - w / 2}" y="0" width="${w}" height="${len}" rx="${w / 2}" fill="${fill}" transform="translate(0 -84) rotate(${ang} ${x} 0)"/>`;
  bodyG = `${acc === "backpack" ? `<rect x="-30" y="-88" width="18" height="40" rx="6" fill="#A06A12"/>` : ""}
    ${limb(-11, legA, 40, robot ? col : "#3A3631", 12).replace("translate(0 -84)", "translate(0 -44)")}${limb(11, -legA, 40, robot ? col : "#3A3631", 12).replace("translate(0 -84)", "translate(0 -44)")}
    <rect x="-24" y="-94" width="48" height="56" rx="${robot ? 10 : 18}" fill="${col}"/>
    ${acc === "apron" ? `<path d="M-16 -80 h32 v40 h-32 Z" fill="#FAF9F5"/><path d="M-16 -80 l-6 -12 M16 -80 l6 -12" stroke="#FAF9F5" stroke-width="3"/>` : ""}
    ${acc === "scarf" ? `<path d="M-22 -92 h44 v10 h-44 Z M8 -84 h10 v26 h-10 Z" fill="#C13584"/>` : ""}
    ${robot ? `<circle cx="0" cy="-66" r="6" fill="#FAF9F5"/><circle cx="0" cy="-66" r="3" fill="${Math.sin(t * 8) > 0 ? "#7FF3E5" : "#2F6F6D"}"/>` : ""}
    ${limb(-28, armL, 40, robot ? col : skin, 10)}${limb(28, armR, 40, robot ? col : skin, 10)}`;
  return `<g transform="translate(0 ${by}) scale(${facing} 1) rotate(${rot} 0 -60)"><ellipse cx="0" cy="2" rx="30" ry="6" fill="#000" opacity=".15"/>${bodyG}${headG}${extra}</g>`;
}

function camera(cam, u) {
  const e = u * u * (3 - 2 * u);
  switch (cam) {
    case "zoom-in": { const s = 1 + .22 * e; return `translate(${400 - 400 * s} ${260 - 260 * s}) scale(${s})`; }
    case "zoom-out": { const s = 1.24 - .24 * e; return `translate(${400 - 400 * s} ${260 - 260 * s}) scale(${s})`; }
    case "pan-left": return `translate(${-40 + 80 * e} 0) scale(1.1)`;
    case "pan-right": return `translate(${-40 - 0 * e - 40 * e} 0) scale(1.1)`;
    default: return "";
  }
}

/** One frame of one scene as SVG markup. u = 0..1 progress through the scene, t = seconds since scene start. */
function frame(sc, chars, u, t, { caption = true } = {}) {
  const e = u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const acts = (sc.actors || []).map(a => {
    const c = chars.find(x => x.name === a.char) || chars[0];
    const x = (a.from + (a.to - a.from) * (a.action === "walk" || a.action === "jump" ? e : 1)) * 800;
    const facing = a.to < a.from ? -1 : (a.face || 1);
    return `<g transform="translate(${x} 372)">${character({ ...c, _speaking: sc.speaker === c.name && u > .15 && u < .85 }, a.action, t + x / 300, facing)}</g>`;
  }).join("");
  const props = (sc.props || []).map((p, i) => `<text x="${150 + i * 230}" y="${170 + Math.sin(t * 2 + i) * 10}" font-size="44" text-anchor="middle" opacity="${Math.min(1, u * 4)}">${esc(p)}</text>`).join("");
  const cap = caption && sc.line ? `<g opacity="${Math.min(1, u * 6, (1 - u) * 6)}"><rect x="90" y="392" width="620" height="44" rx="10" fill="#21201C" opacity=".78"/><text x="400" y="420" text-anchor="middle" font-family="Segoe UI,Arial" font-size="18" fill="#fff"><tspan font-weight="700" fill="#FFD166">${esc(sc.speaker || "")}${sc.speaker ? ": " : ""}</tspan>${esc(sc.line)}</text></g>` : "";
  return `<g transform="${camera(sc.camera, u)}">${background(sc.bg, t)}${props}${acts}</g>${cap}`;
}

/* ---------- renderers ---------- */
const pill = (t, k) => `<span class="tag ${k || ""}">${esc(t)}</span>`;
function render(id, o, ctx) {
  const chars = ctx.outputs.coco?.characters || ctx.demo.outputs.coco.characters;
  if (id === "quill") return `<h4>“${esc(o.title)}”</h4><p class="meta">${esc(o.logline)}</p><table><tr><th>#</th><th>Setting</th><th>Action</th><th>Line</th></tr>${(o.scenes || []).map(s => `<tr><td>${s.n}</td><td>${esc(s.setting)}</td><td>${esc(s.action)}</td><td><b>${esc(s.speaker)}:</b> “${esc(s.line)}”</td></tr>`).join("")}</table>`;
  if (id === "coco") return `<h4>Character sheet</h4><div class="grid2">${(o.characters || []).map(c => `<div class="card"><b>${esc(c.name)}</b> ${pill(c.shape)} ${pill(c.accessory)} <span class="tag" style="background:${esc(c.color)};color:#fff">${esc(c.color)}</span><div class="meta">${esc(c.personality)}</div>
     <svg viewBox="0 0 420 200" style="width:100%;background:#F6EEDD;border-radius:8px">${["idle", "wave", "walk"].map((a, i) => `<g transform="translate(${80 + i * 130} 185) scale(.95)">${character(c, a, .35 + i * .4, 1)}</g><text x="${80 + i * 130}" y="198" text-anchor="middle" font-size="11" fill="#5F5C56">${a}</text>`).join("")}</svg></div>`).join("")}</div>`;
  if (id === "sketch") { const sc = ctx.demo.outputs.flip.scenes; return `<h4>Storyboard</h4><div class="grid2">${(o.panels || []).map((p, i) => `<div class="card"><svg viewBox="0 0 800 450" style="width:100%;border-radius:6px;filter:grayscale(1) contrast(1.15) sepia(.25)">${frame({ ...(sc[i] || sc[0]), camera: "static", line: "" }, chars, .55, 1.2, { caption: false })}</svg><b>Panel ${p.n}</b> ${pill(p.shot)} ${pill("camera: " + p.camera)}<div class="meta">${esc(p.moment)}</div></div>`).join("")}</div>`; }
  if (id === "echo") return `<h4>Sound plan</h4><p><b>Music:</b> ${esc(o.music)}</p><table><tr><th>Scene</th><th>Sound effect</th></tr>${(o.sfx || []).map(s => `<tr><td>${esc(s.scene)}</td><td>${esc(s.sound)}</td></tr>`).join("")}</table><h4>Voices</h4>${(o.voices || []).map(v => `<div><b>${esc(v.character)}</b>: ${esc(v.direction)}</div>`).join("")}`;
  if (id === "flip") return `<h4>Scene list (the animator's JSON)</h4><table><tr><th>#</th><th>Background</th><th>Camera</th><th>Actors</th><th>Seconds</th></tr>${(o.scenes || []).map(s => `<tr><td>${s.n}</td><td>${esc(s.bg)}</td><td>${esc(s.camera)}</td><td>${(s.actors || []).map(a => `${esc(a.char)} ${esc(a.action)}`).join(", ")}</td><td>${s.duration}</td></tr>`).join("")}</table><pre>${esc(JSON.stringify(o, null, 1).slice(0, 2500))}</pre>`;
  return `<h4>Final cut</h4><p>${pill("runtime " + o.runtime + " s")} ${(o.transitions || []).map(x => pill(x)).join("")}</p><p class="meta">${esc(o.notes)}</p><h4>Credits</h4>${(o.credits || []).map(c => `<div>${esc(c)}</div>`).join("")}`;
}

function renderFinal(ctx) {
  const o = ctx.outputs;
  return `<div class="player" style="max-width:760px;margin:0 auto">
    <div style="position:relative;border-radius:12px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.25);background:#000">
      <svg class="screen" viewBox="0 0 800 450" style="display:block;width:100%;height:auto"></svg></div>
    <div class="pctl" style="display:flex;gap:8px;align-items:center;margin-top:8px">
      <button class="btn primary" data-p="play">❚❚ Pause</button><button class="btn" data-p="replay">↺ Replay</button>
      <div class="bar" style="flex:1;height:10px;border-radius:5px;background:#e6e1d5;cursor:pointer;position:relative"><div class="fill" style="height:100%;width:0;border-radius:5px;background:#C9603A"></div></div>
      <span class="time meta" style="font-family:Consolas,monospace;min-width:84px;text-align:right">0.0 / 0.0 s</span>
      <label class="meta" style="display:flex;gap:4px;align-items:center;white-space:nowrap"><input type="checkbox" data-p="voice"> 🔊 Voice-over</label>
    </div>
    <div class="scenes" style="display:flex;gap:6px;flex-wrap:wrap;margin-top:6px"></div>
    <p class="meta" style="margin-top:6px">“${esc(o.quill?.title || "")}”: ${esc(o.quill?.logline || "")} · Music: ${esc(o.echo?.music || "")}</p>
  </div>`;
}

let stopPlayer = null;
function mountFinal(el, ctx) {
  stopPlayer?.();
  const o = ctx.outputs, chars = o.coco?.characters || ctx.demo.outputs.coco.characters;
  const scenes = (o.flip?.scenes || ctx.demo.outputs.flip.scenes);
  const titleD = 2.5, credD = 3.5;
  const total = titleD + scenes.reduce((a, s) => a + s.duration, 0) + credD;
  const svg = el.querySelector(".screen"), fill = el.querySelector(".fill"), time = el.querySelector(".time"), playB = el.querySelector("[data-p=play]"), voice = el.querySelector("[data-p=voice]");
  el.querySelector(".scenes").innerHTML = scenes.map((s, i) => `<button class="btn" data-sc="${i}" style="padding:3px 9px;font-size:.78em">Scene ${s.n} · ${esc(s.bg)}</button>`).join("");
  let t = 0, playing = true, last = performance.now(), raf, lastScene = -1, lastDraw = 0;
  const title = o.splice?.title_card || o.quill?.title || "Our Film", credits = o.splice?.credits || [];
  function draw(now) {
    let acc = titleD;
    if (t < titleD) {
      const u = t / titleD;
      svg.innerHTML = `<rect width="800" height="450" fill="#21201C"/><g opacity="${Math.min(1, u * 3, (1 - u) * 4)}"><text x="400" y="200" text-anchor="middle" font-family="Cambria,Georgia,serif" font-size="54" font-weight="700" fill="#FAF9F5">${esc(title)}</text><text x="400" y="250" text-anchor="middle" font-family="Segoe UI,Arial" font-size="18" fill="#C9603A" letter-spacing="3">A HUMAN + AI STUDIO PRODUCTION</text></g>`;
      lastScene = -1; return;
    }
    for (let i = 0; i < scenes.length; i++) {
      const s = scenes[i];
      if (t < acc + s.duration) {
        const lt = t - acc, u = lt / s.duration;
        if (i !== lastScene) { lastScene = i; el.querySelectorAll("[data-sc]").forEach(b => b.classList.toggle("primary", +b.dataset.sc === i)); if (voice.checked && playing && "speechSynthesis" in window && s.line) { speechSynthesis.cancel(); const ut = new SpeechSynthesisUtterance(s.line); ut.rate = 1.05; ut.pitch = (chars.find(c => c.name === s.speaker)?.shape === "robot") ? 1.5 : 1; speechSynthesis.speak(ut); } }
        const fade = Math.min(1, lt * 3, (s.duration - lt) * 3);
        svg.innerHTML = frame(s, chars, u, lt) + `<rect width="800" height="450" fill="#000" opacity="${1 - fade}" pointer-events="none"/>`;
        return;
      }
      acc += s.duration;
    }
    const u = (t - acc) / credD;
    svg.innerHTML = `<rect width="800" height="450" fill="#21201C"/><g transform="translate(0 ${80 - u * 120})">${credits.map((c, i) => `<text x="400" y="${170 + i * 30}" text-anchor="middle" font-family="Segoe UI,Arial" font-size="19" fill="${i ? "#FAF9F5" : "#FFD166"}">${esc(c)}</text>`).join("")}</g><text x="400" y="430" text-anchor="middle" font-size="12" fill="#5F5C56" font-family="Segoe UI,Arial">Made in the Multi-Agent Animation Simulator · © Tertiary Infotech Academy</text>`;
    lastScene = scenes.length;
  }
  function loop(now) {
    const dt = Math.min(.1, (now - last) / 1000); last = now;
    if (playing) { t += dt; if (t >= total) { t = total - .001; playing = false; playB.textContent = "▶ Play"; } }
    if (now - lastDraw > 33) { draw(now); lastDraw = now; }
    fill.style.width = (t / total * 100) + "%"; time.textContent = `${t.toFixed(1)} / ${total.toFixed(1)} s`;
    raf = requestAnimationFrame(loop);
  }
  raf = requestAnimationFrame(loop);
  playB.onclick = () => { if (t >= total - .01) t = 0; playing = !playing; playB.textContent = playing ? "❚❚ Pause" : "▶ Play"; if (!playing && "speechSynthesis" in window) speechSynthesis.cancel(); };
  el.querySelector("[data-p=replay]").onclick = () => { t = 0; lastScene = -1; playing = true; playB.textContent = "❚❚ Pause"; };
  el.querySelector(".bar").onclick = e => { const r = e.currentTarget.getBoundingClientRect(); t = (e.clientX - r.left) / r.width * total; lastScene = -1; };
  el.querySelector(".scenes").onclick = e => { const b = e.target.closest("[data-sc]"); if (!b) return; let a = titleD; for (let i = 0; i < +b.dataset.sc; i++) a += scenes[i].duration; t = a + .01; lastScene = -1; playing = true; playB.textContent = "❚❚ Pause"; };
  stopPlayer = () => { cancelAnimationFrame(raf); if ("speechSynthesis" in window) speechSynthesis.cancel(); stopPlayer = null; };
}

/* ---------- live-mode normalisation ---------- */
const ACTIONS = ["walk", "jump", "wave", "talk", "dance", "idle"], CAMS = ["static", "zoom-in", "zoom-out", "pan-left", "pan-right"];
const num = (v, d, lo, hi) => { v = Number(v); return Number.isFinite(v) ? Math.max(lo, Math.min(hi, v)) : d; };
function normalize(id, o, ctx) {
  const d = ctx.demo.outputs[id];
  if (!o || typeof o !== "object") return d;
  if (id === "quill") return { title: o.title || d.title, logline: o.logline || d.logline, characters: o.characters || d.characters, scenes: Array.isArray(o.scenes) && o.scenes.length ? o.scenes.slice(0, 6) : d.scenes };
  if (id === "coco") {
    const cs = (Array.isArray(o.characters) ? o.characters : []).slice(0, 2).map((c, i) => ({ ...d.characters[i], ...c,
      shape: ["person", "robot", "cat"].includes(c.shape) ? c.shape : d.characters[i].shape, color: /^#[0-9a-f]{6}$/i.test(c.color || "") ? c.color : d.characters[i].color }));
    return { characters: cs.length === 2 ? cs : d.characters };
  }
  if (id === "sketch") return { panels: Array.isArray(o.panels) && o.panels.length ? o.panels : d.panels };
  if (id === "echo") return { music: o.music || d.music, sfx: Array.isArray(o.sfx) ? o.sfx : d.sfx, voices: Array.isArray(o.voices) ? o.voices : d.voices };
  if (id === "flip") {
    const chars = (ctx.outputs.coco?.characters || ctx.demo.outputs.coco.characters).map(c => c.name);
    const sc = (Array.isArray(o.scenes) ? o.scenes : []).slice(0, 6).map((s, i) => ({
      n: s.n || i + 1, bg: BG.includes(s.bg) ? s.bg : (d.scenes[i] || d.scenes[0]).bg, duration: num(s.duration, 4, 2.5, 7),
      camera: CAMS.includes(s.camera) ? s.camera : "static", props: Array.isArray(s.props) ? s.props.slice(0, 3) : [],
      speaker: chars.includes(s.speaker) ? s.speaker : chars[i % 2], line: String(s.line || "").slice(0, 70), caption: s.caption || "",
      actors: (Array.isArray(s.actors) && s.actors.length ? s.actors : (d.scenes[i] || d.scenes[0]).actors).slice(0, 2).map((a, k) => ({
        char: chars.includes(a.char) ? a.char : chars[k % 2], from: num(a.from, .3 + k * .3, .05, .95), to: num(a.to ?? a.from, .3 + k * .3, .05, .95), action: ACTIONS.includes(a.action) ? a.action : "idle" })),
    }));
    return { scenes: sc.length >= 2 ? sc : d.scenes };
  }
  return { title_card: o.title_card || ctx?.outputs?.quill?.title || d.title_card, transitions: o.transitions || d.transitions, runtime: o.runtime || d.runtime, credits: Array.isArray(o.credits) && o.credits.length ? o.credits : d.credits, notes: o.notes || d.notes };
}

function revise(id, prev, fb) {
  const o = JSON.parse(JSON.stringify(prev || {})), t = fb.toLowerCase();
  if (id === "flip") {
    o.scenes = (o.scenes || []).map(s => ({ ...s,
      bg: /space/.test(t) ? "space" : /beach/.test(t) ? "beach" : /night|dark/.test(t) ? "night" : /park|outdoor/.test(t) ? "park" : /city/.test(t) ? "city" : s.bg,
      duration: /faster|shorter|quick/.test(t) ? Math.max(2.5, s.duration - 1.2) : /slower|longer/.test(t) ? s.duration + 1.2 : s.duration,
      actors: (s.actors || []).map(a => ({ ...a, action: /dance|fun|energy|happier/.test(t) && a.action === "idle" ? "dance" : a.action })) }));
  } else if (id === "coco") {
    o.characters = (o.characters || []).map((c, i) => ({ ...c, color: /colou?r|bright/.test(t) ? ["#E63946", "#F4A261"][i] : c.color, accessory: /hat/.test(t) ? "hat" : /scarf/.test(t) ? "scarf" : c.accessory }));
  } else if (id === "quill") {
    o.scenes = (o.scenes || []).map(s => ({ ...s, line: /funny|joke|humou?r/.test(t) ? s.line + " (Oops!)" : s.line }));
  } else if (id === "echo") {
    const style = /jazz/.test(t) ? "Jazzy upright bass and brushed drums, 110 bpm" : /rock/.test(t) ? "Bright electric guitar rock, 128 bpm" : /calm|soft|quiet|relax/.test(t) ? "Soft piano and gentle strings, 80 bpm" : /epic|dramatic/.test(t) ? "Big orchestral swell, 95 bpm" : /upbeat|happy|fun|energ/.test(t) ? "Upbeat ukulele and handclaps, 120 bpm" : null;
    if (style) o.music = style + ", reworked after your note.";
    else o.music = (o.music || "Music") + " (adjusted: " + fb + ")";
  } else if (id === "splice") { o.notes = "Re-cut after your notes: " + fb; }
  return o;
}
function affected(fb) {
  const t = fb.toLowerCase(), ids = new Set();
  if (/script|line|dialog|story|funny|joke|title/.test(t)) ids.add("quill");
  if (/charact|colou?r|hat|scarf|costume|look/.test(t)) ids.add("coco");
  if (/shot|camera|angle|storyboard/.test(t)) ids.add("sketch");
  if (/music|sound|voice|audio/.test(t)) ids.add("echo");
  if (/background|space|beach|night|park|city|faster|slower|shorter|longer|dance|move|animat|energy/.test(t) || ids.has("quill") || ids.has("coco")) ids.add("flip");
  ids.add("splice");
  return [...ids];
}

export default {
  id: "animation", title: "Animation Studio Team", kicker: "Multi-agent simulator 3 of 3 · script → design → animate → edit → you approve",
  humanRole: "the film's director", placeholder: "Pitch a short film to Remy, e.g. “A robot barista learns to make kopi”",
  chips: ["A robot barista learns to make the perfect kopi", "A student and an AI agent build a project together", "A cat who wants to fly to space", "Recycling day at the park"],
  greeting: `Hi, I'm <b>Remy</b>, director of your animation studio. My permanent crew: <b>Quill</b> writes, <b>Coco</b> designs characters, <b>Sketch</b> storyboards, <b>Echo</b> does sound and voices, <b>Flip</b> animates and <b>Splice</b> edits.<br><br>Pitch me a short film. We'll make a 20-second animated short, and you screen it before it's released.`,
  feedbackHint: "e.g. Set it in space, make it faster and give them hats",
  coordPos: [.5, .45],
  coordinator,
  agents: agents.map((a, i) => ({ ...a, pos: [[.18, .25], [.82, .25], [.1, .66], [.9, .66], [.34, .8], [.66, .8]][i] })),
  demo, render, renderFinal, mountFinal, normalize, revise, affected,
  onDrawerClose: () => { if ("speechSynthesis" in window) speechSynthesis.cancel(); },
  onReset: () => stopPlayer?.(),
  resultTitle: ctx => `Premiere: “${ctx.outputs.splice?.title_card || ctx.outputs.quill?.title || "Your film"}” · for your approval`,
  renderSummary: ctx => `<p><b>${esc(ctx.outputs.quill?.title || "")}</b>: ${esc(ctx.outputs.quill?.logline || "")}</p>`,
  doneLine: (id, o) => ({ quill: `script “${o.title}” ready: ${o.scenes?.length || 4} scenes`, coco: `${o.characters?.map(c => c.name).join(" and ")} designed`, sketch: `${o.panels?.length || 4} storyboard panels done`, echo: "music, sound effects and voices planned", flip: `${o.scenes?.length || 4} scenes animated (${Math.round((o.scenes || []).reduce((a, s) => a + (s.duration || 0), 0))} s)`, splice: `final cut ready, ${o.runtime} s with credits` }[id]),
  finalMessage: ctx => `That's a wrap! 🎬 “${esc(ctx.outputs.splice?.title_card || ctx.outputs.quill?.title)}” is playing on the stage. Screen it with the voice-over on, then approve it for release, or tell me what to change and only the artists involved will redo their part.`,
  approvedMessage: () => `Approved for release 🎉. Splice exports the master file; Echo archives the stems. The studio is ready for the next pitch.`,
};
