// robots.js: parameterised SVG robot avatars (and the human) for the simulators.
// robotSVG(look, color) returns an <svg> string. CSS in sim.css animates the parts by class:
//   .body (bob), .eyes (blink), .eyes-happy (done), .arm-l/.arm-r (typing), .antenna-tip (pulse),
//   .desk + .screen (laptop when working), .gear (spins when working), .chest-led.

const shade = (hex, amt) => {
  const n = parseInt(hex.slice(1), 16);
  let r = (n >> 16) + amt, g = ((n >> 8) & 255) + amt, b = (n & 255) + amt;
  r = Math.max(0, Math.min(255, r)); g = Math.max(0, Math.min(255, g)); b = Math.max(0, Math.min(255, b));
  return "#" + ((r << 16) | (g << 8) | b).toString(16).padStart(6, "0");
};

function head(shape, c, d) {
  switch (shape) {
    case "square": return `<rect x="36" y="18" width="68" height="56" rx="14" fill="${c}" stroke="${d}" stroke-width="2"/>`;
    case "tall":   return `<rect x="42" y="12" width="56" height="62" rx="24" fill="${c}" stroke="${d}" stroke-width="2"/>`;
    case "hex":    return `<polygon points="70,14 102,30 102,62 70,78 38,62 38,30" fill="${c}" stroke="${d}" stroke-width="2" stroke-linejoin="round"/>`;
    case "dome":   return `<path d="M34 72 V46 a36 34 0 0 1 72 0 V72 Z" fill="${c}" stroke="${d}" stroke-width="2" stroke-linejoin="round"/>`;
    case "wide":   return `<rect x="28" y="24" width="84" height="48" rx="20" fill="${c}" stroke="${d}" stroke-width="2"/>`;
    default:       return `<ellipse cx="70" cy="46" rx="35" ry="30" fill="${c}" stroke="${d}" stroke-width="2"/>`;
  }
}

function antenna(kind, c, d) {
  const tip = (x, y) => `<circle class="antenna-tip" cx="${x}" cy="${y}" r="5" fill="${c}" stroke="${d}" stroke-width="2"/>`;
  switch (kind) {
    case "double": return `<g class="antenna"><line x1="58" y1="20" x2="50" y2="4" stroke="${d}" stroke-width="3" stroke-linecap="round"/><line x1="82" y1="20" x2="90" y2="4" stroke="${d}" stroke-width="3" stroke-linecap="round"/>${tip(50, 4)}${tip(90, 4)}</g>`;
    case "spring": return `<g class="antenna"><path d="M70 18 l-5 -3 l10 -3 l-10 -3 l10 -3 l-5 -2" fill="none" stroke="${d}" stroke-width="2.5" stroke-linejoin="round"/>${tip(70, 2)}</g>`;
    case "dish":   return `<g class="antenna"><line x1="70" y1="18" x2="70" y2="8" stroke="${d}" stroke-width="3"/><path d="M58 8 a12 8 0 0 0 24 0 Z" fill="${c}" stroke="${d}" stroke-width="2"/><circle class="antenna-tip" cx="70" cy="2" r="3.5" fill="${c}" stroke="${d}" stroke-width="1.5"/></g>`;
    case "bolt":   return `<g class="antenna"><path d="M72 18 L64 9 L72 9 L66 0" fill="none" stroke="${d}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/><circle class="antenna-tip" cx="66" cy="1" r="3.5" fill="${c}" stroke="${d}" stroke-width="1.5"/></g>`;
    default:       return `<g class="antenna"><line x1="70" y1="18" x2="70" y2="6" stroke="${d}" stroke-width="3" stroke-linecap="round"/>${tip(70, 5)}</g>`;
  }
}

function eyes(kind, glow) {
  let normal;
  switch (kind) {
    case "visor": normal = `<rect x="51" y="41" width="38" height="9" rx="4.5" fill="${glow}"/><rect class="scan" x="51" y="41" width="10" height="9" rx="4.5" fill="#fff" opacity=".7"/>`; break;
    case "led":   normal = `<rect x="55" y="40" width="9" height="9" rx="2" fill="${glow}"/><rect x="76" y="40" width="9" height="9" rx="2" fill="${glow}"/>`; break;
    case "big":   normal = `<circle cx="59" cy="45" r="7" fill="${glow}"/><circle cx="81" cy="45" r="7" fill="${glow}"/><circle cx="61" cy="43" r="2.2" fill="#fff"/><circle cx="83" cy="43" r="2.2" fill="#fff"/>`; break;
    case "mono":  normal = `<circle cx="70" cy="45" r="9" fill="${glow}"/><circle cx="72" cy="43" r="3" fill="#fff"/>`; break;
    default:      normal = `<circle cx="60" cy="45" r="5" fill="${glow}"/><circle cx="80" cy="45" r="5" fill="${glow}"/>`;
  }
  return `<g class="eyes">${normal}</g>
    <g class="eyes-happy" fill="none" stroke="${glow}" stroke-width="3" stroke-linecap="round"><path d="M54 47 q6 -8 12 0"/><path d="M74 47 q6 -8 12 0"/></g>`;
}

// Accessories. "hand" items sit inside the right-arm group so they move with typing.
function accessory(kind, c, d) {
  const A = {
    headset: { top: `<path d="M38 44 a32 32 0 0 1 64 0" fill="none" stroke="#21201C" stroke-width="4"/><rect x="31" y="38" width="9" height="16" rx="4" fill="#21201C"/><rect x="100" y="38" width="9" height="16" rx="4" fill="#21201C"/><path d="M36 54 q2 10 18 10" fill="none" stroke="#21201C" stroke-width="2.5"/><circle cx="55" cy="64" r="3" fill="#C9603A"/>` },
    headphones: { top: `<path d="M34 46 a36 36 0 0 1 72 0" fill="none" stroke="#21201C" stroke-width="5"/><rect x="26" y="38" width="13" height="22" rx="6" fill="#21201C"/><rect x="101" y="38" width="13" height="22" rx="6" fill="#21201C"/><circle cx="32" cy="49" r="3" fill="${c}"/><circle cx="108" cy="49" r="3" fill="${c}"/>`, float: `<text x="112" y="20" font-size="16" fill="#21201C">♪</text>` },
    beret: { top: `<path d="M40 24 q30 -22 62 -2 q-4 6 -10 6 q-22 -6 -48 2 Z" fill="#C9603A" stroke="#7a3a22" stroke-width="1.5"/><circle cx="72" cy="10" r="3" fill="#7a3a22"/>` },
    magnifier: { hand: `<g transform="translate(108 112)"><line x1="0" y1="0" x2="-8" y2="-10" stroke="#21201C" stroke-width="4" stroke-linecap="round"/><circle cx="6" cy="8" r="9" fill="#E3F1F0" fill-opacity=".8" stroke="#21201C" stroke-width="3"/></g>` },
    pen: { hand: `<g transform="translate(104 108) rotate(-30)"><rect x="0" y="0" width="5" height="24" rx="2" fill="#21201C"/><path d="M0 24 l2.5 6 l2.5 -6 Z" fill="${c}"/></g>` },
    paintbrush: { hand: `<g transform="translate(103 104) rotate(-25)"><rect x="0" y="0" width="4" height="22" rx="2" fill="#7a5a3a"/><path d="M-2 22 h8 l-2 10 h-4 Z" fill="#C13584"/></g>` },
    pencil: { hand: `<g transform="translate(103 104) rotate(-35)"><rect x="0" y="0" width="6" height="22" fill="#F2C14E" stroke="#21201C" stroke-width="1"/><path d="M0 22 l3 7 l3 -7 Z" fill="#E8C9A0" stroke="#21201C" stroke-width="1"/></g>` },
    wrench: { hand: `<g transform="translate(106 104) rotate(-20)"><rect x="0" y="6" width="5" height="22" rx="2" fill="#5F5C56"/><path d="M-4 0 a7 7 0 1 0 13 0 l-3 4 h-7 Z" fill="#5F5C56"/></g>` },
    clapper: { hand: `<g transform="translate(100 104)"><rect x="0" y="6" width="22" height="16" rx="2" fill="#21201C"/><path d="M0 0 l22 -3 l1 6 l-22 3 Z" fill="#fff" stroke="#21201C" stroke-width="1.5"/><path d="M5 0 l3 5 M11 -1 l3 5 M17 -2 l3 5" stroke="#21201C" stroke-width="2"/></g>` },
    reel: { hand: `<g transform="translate(112 116)"><circle r="11" fill="#21201C"/><circle r="3" fill="#FAF9F5"/><circle cx="0" cy="-6" r="2.5" fill="#FAF9F5"/><circle cx="5.5" cy="3" r="2.5" fill="#FAF9F5"/><circle cx="-5.5" cy="3" r="2.5" fill="#FAF9F5"/></g>` },
    book: { hand: `<g transform="translate(100 106)"><rect x="0" y="0" width="20" height="16" rx="2" fill="#2F6F6D"/><rect x="3" y="2" width="14" height="12" fill="#FAF9F5"/><line x1="10" y1="2" x2="10" y2="14" stroke="#2F6F6D" stroke-width="1.5"/></g>` },
    receipt: { hand: `<g transform="translate(102 102)"><path d="M0 0 h18 v24 l-3 -2 l-3 2 l-3 -2 l-3 2 l-3 -2 l-3 2 Z" fill="#fff" stroke="#21201C" stroke-width="1.5"/><line x1="4" y1="7" x2="14" y2="7" stroke="#A06A12" stroke-width="2"/><line x1="4" y1="12" x2="12" y2="12" stroke="#A06A12" stroke-width="2"/><text x="4" y="21" font-size="7" font-weight="700" fill="#21201C">$</text></g>` },
    heart: { chest: `<path d="M70 108 l-7 -7 a4.5 4.5 0 0 1 7 -5 a4.5 4.5 0 0 1 7 5 Z" fill="#C9603A"/>` },
    palette: { hand: `<g transform="translate(100 106)"><ellipse cx="11" cy="8" rx="13" ry="10" fill="#F6EEDD" stroke="#21201C" stroke-width="1.5"/><circle cx="5" cy="5" r="2.5" fill="#C9603A"/><circle cx="12" cy="3" r="2.5" fill="#2F6F6D"/><circle cx="18" cy="7" r="2.5" fill="#A06A12"/><circle cx="8" cy="12" r="2.5" fill="#C13584"/></g>` },
    clipboard: { hand: `<g transform="translate(100 100)"><rect x="0" y="2" width="20" height="26" rx="3" fill="#A06A12"/><rect x="3" y="6" width="14" height="19" fill="#fff"/><rect x="6" y="0" width="8" height="5" rx="2" fill="#21201C"/><path d="M5 11 l2 2 l4 -4 M5 18 l2 2 l4 -4" stroke="#2F6F6D" stroke-width="1.6" fill="none"/></g>` },
    camera: { hand: `<g transform="translate(98 106)"><rect x="0" y="3" width="24" height="16" rx="3" fill="#21201C"/><circle cx="12" cy="11" r="5" fill="#5F5C56" stroke="#fff" stroke-width="1.5"/><rect x="4" y="0" width="7" height="4" rx="1" fill="#21201C"/></g>` },
    bowtie: { chest: `<path d="M60 84 l10 5 l10 -5 v10 l-10 -5 l-10 5 Z" fill="#C9603A"/>` },
  };
  return A[kind] || {};
}

/** look = {head, antenna, eyes, acc:[...], glow} ; color = body colour */
export function robotSVG(look = {}, color = "#C9603A", { desk = true } = {}) {
  const c = color, d = shade(color, -55), arm = shade(color, -25);
  const glow = look.glow || "#7FF3E5";
  const accs = (look.acc || []).map(a => accessory(a, c, d));
  const top = accs.map(a => a.top || "").join(""), hand = accs.map(a => a.hand || "").join(""),
        chest = accs.map(a => a.chest || "").join(""), float = accs.map(a => a.float || "").join("");
  return `<svg class="robot" viewBox="0 0 140 150" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <ellipse class="shadow" cx="70" cy="143" rx="36" ry="6" fill="#21201C" opacity=".14"/>
  <g class="body">
    <rect x="58" y="122" width="9" height="16" rx="4" fill="${d}"/><rect x="73" y="122" width="9" height="16" rx="4" fill="${d}"/>
    <rect x="40" y="78" width="60" height="48" rx="15" fill="${c}" stroke="${d}" stroke-width="2"/>
    <rect x="53" y="90" width="34" height="22" rx="6" fill="#FAF9F5" opacity=".9"/>
    <circle class="chest-led" cx="62" cy="101" r="3.5" fill="#2F6F6D"/><rect x="68" y="98" width="13" height="2.5" rx="1" fill="#D9D4C8"/><rect x="68" y="103" width="9" height="2.5" rx="1" fill="#D9D4C8"/>
    ${chest}
    <g class="arm-l"><rect x="24" y="82" width="15" height="32" rx="7.5" fill="${arm}" stroke="${d}" stroke-width="1.5"/><circle cx="31.5" cy="116" r="6" fill="${d}"/></g>
    <g class="arm-r"><rect x="101" y="82" width="15" height="32" rx="7.5" fill="${arm}" stroke="${d}" stroke-width="1.5"/><circle cx="108.5" cy="116" r="6" fill="${d}"/>${hand}</g>
    <rect x="62" y="70" width="16" height="10" rx="3" fill="${d}"/>
    ${antenna(look.antenna, c, d)}
    <g class="head">
      <rect x="29" y="38" width="8" height="16" rx="3" fill="${d}"/><rect x="103" y="38" width="8" height="16" rx="3" fill="${d}"/>
      ${head(look.head, c, d)}
      <rect x="45" y="31" width="50" height="30" rx="13" fill="#21201C"/>
      ${eyes(look.eyes, glow)}
      <path class="mouth" d="M64 55 q6 4 12 0" fill="none" stroke="${glow}" stroke-width="2.4" stroke-linecap="round"/>
      ${top}
    </g>
    ${float}
  </g>
  ${desk ? `<g class="desk">
    <path d="M30 130 h80 l6 10 h-92 Z" fill="#5F5C56"/>
    <rect x="42" y="104" width="56" height="27" rx="3" fill="#2b2a26" stroke="#21201C" stroke-width="1.5"/>
    <rect class="screen" x="45" y="107" width="50" height="21" rx="2" fill="${glow}"/>
    <g class="code"><rect x="49" y="111" width="22" height="2.5" rx="1" fill="#21201C" opacity=".55"/><rect x="49" y="116" width="34" height="2.5" rx="1" fill="#21201C" opacity=".55"/><rect x="49" y="121" width="16" height="2.5" rx="1" fill="#21201C" opacity=".55"/></g>
  </g>` : ""}
  <g class="gear" transform="translate(118 20)"><path d="M0 -11 l3 0 l1 4 l4 -2 l2 2 l-2 4 l4 1 l0 3 l-4 1 l2 4 l-2 2 l-4 -2 l-1 4 l-3 0 l-1 -4 l-4 2 l-2 -2 l2 -4 l-4 -1 l0 -3 l4 -1 l-2 -4 l2 -2 l4 2 Z" fill="#A06A12"/><circle r="3" fill="#FAF9F5"/></g>
</svg>`;
}

/** The human in the loop: a person at a laptop. */
export function humanSVG(size = 64) {
  return `<svg class="human" width="${size}" height="${size}" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <circle cx="50" cy="50" r="48" fill="#F6EEDD" stroke="#D9D4C8" stroke-width="2"/>
  <path d="M18 92 q4 -26 32 -26 q28 0 32 26 Z" fill="#2F6F6D"/>
  <path d="M42 66 l8 10 l8 -10" fill="#FAF9F5"/>
  <circle cx="50" cy="42" r="17" fill="#E8B98F"/>
  <path d="M33 40 q2 -20 18 -19 q16 0 17 17 q-6 -8 -16 -9 q-10 6 -19 11 Z" fill="#21201C"/>
  <g class="h-eyes"><circle cx="44" cy="44" r="2" fill="#21201C"/><circle cx="56" cy="44" r="2" fill="#21201C"/></g>
  <path d="M45 51 q5 4 10 0" fill="none" stroke="#7a3a22" stroke-width="2" stroke-linecap="round"/>
</svg>`;
}

/** Small robot head for chat bubbles. */
export function miniBot(look, color, size = 34) {
  return `<span class="mini" style="width:${size}px;height:${size}px">${robotSVG(look, color, { desk: false })}</span>`;
}
