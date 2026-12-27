"""The animated visuals of Topic 1: four on where this is heading (v3.13) and one after Scenario 2 (v3.14), owner requests of 27 Dec 2026.

shift   always-on agents take the routine, the human moves to higher-value work
opc     an AI-native one-person company: one human, 259 agents on one org chart
iam     an enterprise agent with a staff pass, a role and access rules
policy  policies as code: a written rule becomes a gate on every action (the Cedar rule was run in the Cedar engine: 4 results as drawn)

office  one agent for each team at the academy: learners, trainers, finance and admin (Scenario 2)

Run by hand when a drawing changes:  python3 anim_future.py [name ...]
Writes courseware/assets/future/<name>.gif (loops in PowerPoint) and <name>.png (the finished picture, for the Learner Guide).
The GIF's first frame is the finished picture, because a PDF export shows only the first frame.
Needs rsvg-convert, node (robot artwork from simulators/assets/robots.js) and Pillow.
"""
import io, json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, *[".."] * 4))
OUT = os.path.join(REPO, "courseware", "assets", "future")
W, H, PX, FPS = 1210, 400, 1650, 10          # 100 units = 1 inch on the slide
IVORY, CHAR, PANEL, WHITE = "#FAF9F5", "#21201C", "#2E2C26", "#FFFFFF"
ACC, ACC_D, TEAL, PLUM, PEACH = "#D97757", "#C2603F", "#3A7D7B", "#6D2E46", "#F2B49B"
INK, MUTED, SOFT, LIGHT, AQUA, GOLD = "#21201C", "#6B6862", "#C9C4B9", "#E8E5DE", "#7FB8B6", "#E5B454"

# ---------------------------------------------------------------- artwork
def _robots():
    js = ("import {robotSVG,humanSVG} from %s;const L=%s;const o={};for(const [k,[l,c]] of Object.entries(L))o[k]=robotSVG(l,c,{desk:false});"
          "o.you=humanSVG(100);console.log(JSON.stringify(o))")
    looks = {"mei": [{"head": "round", "antenna": "double", "eyes": "big", "acc": ["pen"]}, "#C9603A"],
             "tara": [{"head": "dome", "antenna": "single", "eyes": "round", "acc": ["headset"]}, "#3A7D7B"],
             "a": [{"head": "square", "antenna": "single", "eyes": "led"}, "#3A7D7B"],
             "b": [{"head": "round", "antenna": "double", "eyes": "visor"}, "#C9603A"],
             "c": [{"head": "hex", "antenna": "dish", "eyes": "big"}, "#7A5AA8"],
             "atlas": [{"head": "tall", "antenna": "single", "eyes": "round", "acc": ["bowtie"]}, "#D97757"],
             "chat": [{"head": "dome", "antenna": "single", "eyes": "round", "acc": ["headset"]}, "#3F6FA3"],
             "coach": [{"head": "round", "antenna": "double", "eyes": "big"}, "#3A7D7B"],
             "fin": [{"head": "square", "antenna": "single", "eyes": "led", "acc": ["bowtie"]}, "#D97757"],
             "adm": [{"head": "tall", "antenna": "dish", "eyes": "round"}, "#7A5AA8"]}
    with tempfile.TemporaryDirectory() as td:
        src = open(os.path.join(REPO, "simulators", "assets", "robots.js"), encoding="utf-8").read()
        open(os.path.join(td, "robots.mjs"), "w").write(src)
        open(os.path.join(td, "x.mjs"), "w").write(js % (json.dumps("./robots.mjs"), json.dumps(looks)))
        d = json.loads(subprocess.run(["node", os.path.join(td, "x.mjs")], capture_output=True, text=True, check=True).stdout)
    out = {}
    for k, s in d.items():
        s = re.sub(r'<g class="gear".*?</g>', "", s, flags=re.S); s = re.sub(r'<g class="eyes-happy".*?</g>', "", s, flags=re.S)
        out[k] = re.sub(r"^\s*<svg[^>]*>|</svg>\s*$", "", s.strip())
    return out
ART = None
def bot(k, x, y, h, op=1):    # robots are drawn on 140 x 150, the person on 100 x 100
    sc = h / (100 if k == "you" else 150)
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({sc:.4f})" opacity="{op:.3f}">{ART[k]}</g>'

def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def T(x, y, t, s=15, c=INK, f="Calibri", b=False, a="start", op=1, extra=""):
    if op <= 0.01: return ""
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="{f}" font-size="{s}" fill="{c}" text-anchor="{a}" opacity="{op:.3f}"{" font-weight=" + chr(34) + "bold" + chr(34) if b else ""} xml:space="preserve" {extra}>{esc(t)}</text>'
def R(x, y, w, h, fill, r=8, st="none", sw=1.5, op=1, extra=""):
    if op <= 0.01: return ""
    return f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}" opacity="{op:.3f}" {extra}/>'
def L(x1, y1, x2, y2, c, w=1.5, op=1):
    return "" if op <= 0.01 else f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}" opacity="{op:.3f}"/>'
def C(x, y, r, c, op=1): return "" if op <= 0.01 else f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{c}" opacity="{op:.3f}"/>'
def tick(x, y, c=WHITE, s=1): return f'<path d="M{x-5*s} {y} l{4*s} {4*s} l{7*s} {-8*s}" fill="none" stroke="{c}" stroke-width="{2.6*s}" stroke-linecap="round" stroke-linejoin="round"/>'
def pr(t, a, d=0.5):          # eased progress 0..1 from second a over d seconds
    k = max(0, min(1, (t - a) / d)); return k * k * (3 - 2 * k)
def mix(a, b, k): return a + (b - a) * k

# ---------------------------------------------------------------- 1 · routine goes to the agents, the human moves up
SHIFT = [("Sort the inbox", "Set the direction"), ("Book the meetings", "Win a client’s trust"), ("Chase the invoices", "Negotiate the deal"),
         ("Answer the usual questions", "Handle the hard cases"), ("Type up the report", "Decide what it means"), ("Update the records", "Coach the team")]
def shift(t):
    o = [R(0, 0, W, H, IVORY, 0)]
    done = [pr(t, 1.4 + i * 1.5, 0.9) for i in range(6)]; share = sum(done) / 6
    o += [R(6, 6, 560, 388, WHITE, 14, LIGHT), R(644, 6, 560, 388, CHAR, 14)]
    o += [bot("you", 24, 18 + 8 * (1 - share), 74), T(112, 48, "YOU", 14, ACC, b=True), T(112, 76, "Busy with the basics", 23, INK, "Cambria", True, op=1 - pr(share, .4, .2)),
          T(112, 76, "Free for the work that needs you", 23, INK, "Cambria", True, op=pr(share, .6, .25))]
    o += [T(664, 48, "ALWAYS-ON AI AGENTS", 14, PEACH, b=True), T(664, 76, "On duty day and night", 23, WHITE, "Cambria", True)]
    for k, n in enumerate("abc"): o.append(bot(n, 1000 + k * 62, 14 + (3 if (int(t * 3) + k) % 2 else 0) * (share < 1), 78))
    slot = lambda side, i: ((24 if side == 0 else 662) + (i % 2) * 266, 108 + (i // 2) * 72)
    for i, (a, b) in enumerate(SHIFT):          # empty places first, then what fills them, then the card in flight on top
        x, y = slot(1, i); o.append(R(x, y, 256, 60, PANEL, 9, "#4A473E"))
        x, y = slot(0, i); o.append(R(x, y, 256, 60, "#F4F1EA", 9, LIGHT))
        k = pr(t, 2.1 + i * 1.5, 0.5)
        o += [R(x, y + 10 * (1 - k), 256, 60, ACC_D, 9, op=k), T(x + 16, y + 37 + 10 * (1 - k), b, 19, WHITE, "Cambria", True, op=k)]
    ang = t * 150; day = (int(t / 1.5) % 2 == 0)                       # the clock never stops
    o += [C(605, 200, 32, WHITE if day else CHAR), f'<circle cx="605" cy="200" r="32" fill="none" stroke="{ACC}" stroke-width="3"/>',
          f'<g transform="rotate({ang:.1f} 605 200)">{L(605, 200, 605, 178, ACC, 3.2)}</g>', f'<g transform="rotate({ang / 12:.1f} 605 200)">{L(605, 200, 605, 186, INK if day else WHITE, 3.8)}</g>', C(605, 200, 3.5, ACC)]
    o += [T(605, 256, "24 / 7", 15, MUTED, b=True, a="middle")]
    for i in sorted(range(6), key=lambda i: 0 < done[i] < 1):            # the card in flight is drawn last, on top
        a = SHIFT[i][0]; k = done[i]; (x0, y0), (x1, y1) = slot(0, i), slot(1, i); x, y = mix(x0, x1, k), mix(y0, y1, k) - 34 * (k * (1 - k) * 4)
        fill = TEAL if k > .5 else "#DDD8CC"
        o += [R(x, y, 256, 60, fill, 9), T(x + 16, y + 36, a, 17.5, WHITE if k > .5 else INK, b=k > .5)]
        if k > .97: o += [C(x + 236, y + 30, 11, "#2A5F5D"), tick(x + 235, y + 30, s=.9)]
    w = 522; r = w * (1 - share * .82)                                  # your day, before and after: an illustration, no figures
    o += [R(24, 338, w, 26, ACC_D, 6), R(24, 338, max(r, 12), 26, "#DDD8CC", 6), T(24, 384, "Routine", 14, MUTED, b=True), T(546, 384, "Higher-value work", 14, ACC_D, b=True, a="end")]
    o += [T(285, 330, "YOUR DAY", 12.5, MUTED, b=True, a="middle"), T(664, 352, "They work overnight and bring back what is finished.", 16, SOFT), T(664, 376, "You check it, decide, and carry the responsibility.", 16, WHITE, b=True)]
    return "".join(o)

# ---------------------------------------------------------------- 2 · the AI-native one-person company
DEPTS = ["Marketing", "Sales", "Support", "Finance", "Operations", "Product"]
def opc(t):
    o = [R(0, 0, W, H, CHAR, 0)]
    a1, a2, a3, a4 = pr(t, .8, .5), [pr(t, 1.6 + i * .18, .4) for i in range(6)], [pr(t, 3.1 + i * .05, .3) for i in range(36)], [pr(t, 5.2 + i * .012, .25) for i in range(216)]
    yo, ya, yd, ys, yb = 58, 142, 226, 292, 334
    up, dn = (t - 8.3) / 1.6, (t - 10.7) / 1.6                           # decisions climb, the approval goes down
    lx = lambda i: 105 + i * 200
    sx = lambda i, j: lx(i) - 80 + j * 32
    o.append(L(605, yo + 34, 605, ya - 30, SOFT, 2, a1))
    for i in range(6):
        k = a2[i]; o += [L(605, ya + 26, 605, 184, SOFT, 2, k), L(605, 184, lx(i), 184, SOFT, 2, k), L(lx(i), 184, lx(i), yd - 19, SOFT, 2, k)]
        for j in range(6):
            s = a3[i * 6 + j]; o += [L(lx(i), yd + 19, sx(i, j), ys - 9, "#6F6B60", 1.2, s)]
            for m in range(6):
                q = a4[(i * 6 + j) * 6 + m]; bx, by = sx(i, j) - 6 + (m % 2) * 12, yb + (m // 2) * 13
                o += [L(sx(i, j), ys + 9, sx(i, j), yb - 7, "#57534A", 1, q), C(bx, by, 4.6, AQUA if (m + j) % 3 else TEAL, q)]
            o.append(C(sx(i, j), ys, 9, PEACH, s))
    for i, d in enumerate(DEPTS):
        k = a2[i]; o += [R(lx(i) - 66, yd - 19, 132, 38, ACC_D, 9, op=k), T(lx(i), yd + 6, d, 17, WHITE, "Cambria", True, "middle", k)]
    if 0 < up < 1:                                                      # three exceptions climb the chart
        for n, i in enumerate((1, 3, 4)):
            path = [(sx(i, 2), yb), (sx(i, 2), ys), (lx(i), yd), (lx(i), 184), (605, 184), (605, yo + 30)]; u = max(0, min(.999, up * 1.25 - n * .1)) * 5; g = int(u); f = u - g
            x, y = mix(path[g][0], path[g + 1][0], f), mix(path[g][1], path[g + 1][1], f); o += [C(x, y, 13, GOLD, .35), C(x, y, 7.5, GOLD)]
    o += [R(520, ya - 30, 170, 56, TEAL, 10, op=a1), bot("atlas", 524, ya - 32, 56, a1), T(582, ya - 6, "Chief of Staff", 15.5, WHITE, "Cambria", True, op=a1), T(582, ya + 13, "AI agent", 13, "#D8EBEA", op=a1)]
    glow = pr(t, 9.6, .3) * (1 - pr(t, 10.6, .3))
    if 0 < dn < 1:
        y = mix(yo + 30, 372, dn); o += [R(6, y - 9, W - 12, 18, "#7FD6A0", 9, op=.28), L(6, y, W - 6, y, "#7FD6A0", 2.5, .8)]
    o += [C(605, yo, 47, GOLD, .55 * glow), bot("you", 568, yo - 38, 74)]
    o += [T(548, yo - 8, "YOU", 20, WHITE, "Cambria", True, "end"), T(548, yo + 13, "Founder. The only human.", 15, SOFT, a="end")]
    ok = pr(t, 10.2, .3)
    o += [R(664, yo - 25, 214, 46, PANEL, 9, "#4A473E", op=pr(t, 9.4, .4) * (1 - ok)), T(771, yo + 4, "3 decisions need you", 17, GOLD, b=True, a="middle", op=pr(t, 9.4, .4) * (1 - ok)),
          R(664, yo - 25, 214, 46, "#2F7D4F", 9, op=ok), tick(690, yo - 2, s=1.2) if ok > .5 else "", T(786, yo + 4, "3 decisions made", 17, WHITE, b=True, a="middle", op=ok)]
    n = round(a1 + sum(a2) + sum(a3) + sum(a4))
    o += [T(18, 34, "HUMANS", 13, PEACH, b=True), T(18, 76, "1", 42, WHITE, "Cambria", True), T(1192, 34, "AI AGENTS", 13, AQUA, b=True, a="end"), T(1192, 76, str(n), 42, WHITE, "Cambria", True, "end")]
    o.append(T(605, 390, "1 chief of staff  ·  6 department leads  ·  36 specialists  ·  216 helpers, hired for one task and released", 15, SOFT, a="middle", op=pr(t, 7.9, .4)))
    return "".join(o)

# ---------------------------------------------------------------- 3 · a staff pass, a role, access rules
ASKS = [("Read the brand guide", "ALLOWED", TEAL, "Covered by the role"), ("Write a post draft", "ALLOWED", TEAL, "Covered by the role"), ("Publish the post", "ASK A PERSON", "#A9781B", "You approve it first"),
        ("Open customer records", "NO ACCESS", PLUM, "Not needed for the job"), ("Open payroll", "NO ACCESS", PLUM, "Not needed for the job")]
def iam(t):
    o = [R(0, 0, W, H, IVORY, 0)]
    k = pr(t, .2, .6); y0 = 8 - 60 * (1 - k)                             # the pass drops in
    o += [f'<g opacity="{k:.3f}">', L(150, -20, 150, y0 + 14, ACC_D, 9), R(8, y0, 284, 312, WHITE, 16, LIGHT, 2), R(8, y0, 284, 58, ACC_D, 16), R(8, y0 + 36, 284, 22, ACC_D, 0), R(122, y0 + 9, 56, 9, IVORY, 4.5),
          T(150, y0 + 44, "KOPI KAKI CO. · STAFF PASS", 15, WHITE, b=True, a="middle"), bot("mei", 20, y0 + 72, 108), T(134, y0 + 106, "Mei", 31, INK, "Cambria", True), T(134, y0 + 130, "AI employee", 16, MUTED), "</g>"]
    for i, (a, b) in enumerate((("Agent ID", "KK-AI-0007"), ("Role", "Content writer"), ("Human owner", "You, the CEO"), ("Pass ends", "31 Mar 2027"))):
        q = pr(t, .9 + i * .35, .3); o += [T(28, y0 + 208 + i * 26, a, 15.5, MUTED, op=q), T(276, y0 + 208 + i * 26, b, 16.5, INK, b=True, a="end", op=q)]
    o += [R(362, 8, 176, 312, CHAR, 16), T(450, 38, "IAM CHECK", 15, PEACH, b=True, a="middle"), T(450, 57, "on every request", 14, SOFT, a="middle")]
    cur = max(0, min(4, int((t - 3) / 1.7))); u = (t - 3) - cur * 1.7
    for j, (q1, q2) in enumerate((("Who is it?", "Identity"), ("What is the job?", "Role"), ("Is this allowed?", "Access rule"))):
        y = 74 + j * 80; lit = pr(u, .35 + j * .2, .15) if t >= 3 else 0
        o += [R(376, y, 148, 70, PANEL, 10, AQUA if lit > .5 else "#4A473E", 2), T(390, y + 30, q1, 17, WHITE, "Cambria", True), T(390, y + 52, q2, 14, SOFT)]
        v = ASKS[cur][1] if j == 2 else "ALLOWED"                       # the last check shows the real answer, not always a tick
        if lit > .5: o += [C(506, y + 50, 10, ASKS[cur][2] if j == 2 else TEAL), tick(505, y + 50, s=.8) if v == "ALLOWED" else
                           T(506, y + 55.5, "?" , 16, WHITE, b=True, a="middle") if v == "ASK A PERSON" else L(502, y + 46, 510, y + 54, WHITE, 2.4) + L(510, y + 46, 502, y + 54, WHITE, 2.4)]
    o += [L(292, 164, 362, 164, SOFT, 3), L(538, 164, 604, 164, SOFT, 3)]
    if 3 <= t < 11.5:
        if u < .5: o.append(C(mix(296, 362, pr(u, 0, .4)), 164, 8, ACC))
        elif .85 < u < 1.3: o.append(C(mix(538, 602, pr(u, .9, .35)), 164, 8, ASKS[cur][2]))
    o += [T(612, 26, "MEI ASKS TO", 13.5, ACC_D, b=True), T(1198, 26, "THE ANSWER", 13.5, ACC_D, b=True, a="end")]
    for i, (a, v, c, why) in enumerate(ASKS):
        y = 38 + i * 57; q = pr(t, 3 + i * 1.7, .3); z = pr(t, 3 + i * 1.7 + 1.15, .25)
        o += [R(604, y, 600, 48, WHITE, 9, c if z > .5 else LIGHT, 2 if z > .5 else 1.5, op=.35 + .65 * q), T(622, y + 31, a, 19, INK, "Cambria", True, op=.25 + .75 * q),
              T(1040, y + 30, why, 15, MUTED, a="end", op=z), R(1052, y + 9, 142, 30, c, 15, op=z), T(1123, y + 29.5, v, 14.5, WHITE, b=True, a="middle", op=z)]
    for i, (a, b) in enumerate((("JOINS", "gets a pass, a role and a human owner"), ("CHANGES JOB", "the role changes, and so does the access"), ("LEAVES", "one switch turns every door off"))):
        x = 8 + i * 402; q = pr(t, 11.7 + i * .5, .4)
        o += [R(x, 336, 392, 56, LIGHT, 10, op=.35 + .65 * q), T(x + 16, 358, a, 13.5, ACC_D, b=True, op=.3 + .7 * q), T(x + 16, 380, b, 16.5, INK, op=.3 + .7 * q)]
    return "".join(o)

# ---------------------------------------------------------------- 4 · policies as code (Cedar; tested 27 Dec 2026)
CODE = [('permit (', AQUA), ('  principal in Role::"SupportAgent",', WHITE), ('  action == Action::"refund", resource', WHITE), (');', AQUA), ('', WHITE),
        ('forbid (principal,', PEACH), ('  action == Action::"refund", resource)', WHITE), ('when   { context.amount > 30 }', GOLD), ('unless { context.managerApproved };', GOLD)]
RUNS = [("Refund S$12", "ALLOWED", "#2F7D4F", "S$30 or less"), ("Refund S$80", "STOPPED", "#A3364A", "No manager approval yet"),
        ("Refund S$80, manager approved", "ALLOWED", "#2F7D4F", "The exception in the rule"), ("Change a price", "STOPPED", "#A3364A", "No rule permits it")]
def policy(t):
    o = [R(0, 0, W, H, CHAR, 0)]
    o += [T(8, 22, "1 · THE RULE PEOPLE WROTE", 13.5, PEACH, b=True), T(330, 22, "2 · THE SAME RULE, WRITTEN AS CODE", 13.5, PEACH, b=True), T(790, 22, "3 · THE GATE ON EVERY ACTION", 13.5, PEACH, b=True)]
    o += [R(8, 36, 286, 282, "#FBF7EC", 6), R(8, 36, 286, 40, "#EADFC6", 6), T(24, 62, "Refund policy · section 4", 17, INK, "Cambria", True)]
    h1, h2 = pr(t, .7, .4), pr(t, 2.6, .4)
    o += [R(20, 92, 262, 56, "#BFE0DE", 4, op=h1), T(28, 115, "Support agents may refund", 18.5, INK, "Cambria"), T(28, 138, "a customer’s order.", 18.5, INK, "Cambria"),
          R(20, 164, 262, 80, "#F7D9A0", 4, op=h2), T(28, 188, "Any refund above S$30", 18.5, INK, "Cambria"), T(28, 211, "needs a manager’s", 18.5, INK, "Cambria"), T(28, 234, "approval first.", 18.5, INK, "Cambria"),
          T(28, 284, "In a PDF, someone has to", 15.5, MUTED), T(28, 303, "remember to follow it.", 15.5, MUTED)]
    o += [R(330, 36, 424, 282, "#17161A", 8, "#4A473E"), R(330, 36, 424, 32, PANEL, 8), T(346, 57, "refunds.cedar", 14, SOFT, "Consolas"), T(738, 57, "version 1.0", 13, SOFT, "Consolas", a="end")]
    n = 0; full = sum(len(c) for c, _ in CODE[:5])
    typed = int(pr(t, 1.0, 1.4) * full + pr(t, 2.9, 1.8) * sum(len(c) for c, _ in CODE[5:]))
    for i, (c, col) in enumerate(CODE):
        show = c[:max(0, typed - n)]; n += len(c); o.append(T(346, 94 + i * 23.5, show, 16.3, col, "Consolas"))
    q = pr(t, 5.0, .4); o += [C(356, 301, 9, "#2F7D4F", q), tick(355, 301, s=.75) if q > .5 else "", T(372, 306, "Tested before it goes live: 4 of 4 as expected", 14.5, "#9FD8B4", b=True, op=q)]
    o += [L(294, 178, 330, 178, SOFT, 3), L(754, 178, 790, 178, SOFT, 3)]
    o += [bot("tara", 780, 34, 84), T(866, 66, "Tara, support agent", 20, WHITE, "Cambria", True), T(866, 90, "asks before each action", 15.5, SOFT)]
    for i, (a, v, c, why) in enumerate(RUNS):
        y = 126 + i * 49; k = pr(t, 5.8 + i * 1.5, .3); z = pr(t, 6.5 + i * 1.5, .25)
        o += [R(mix(770, 790, k), y, 414, 43, PANEL, 8, c if z > .5 else "#4A473E", 2, op=k), T(804, y + 19, a, 16.5, WHITE, b=True, op=k), T(804, y + 36, why, 13.5, SOFT, op=z),
              R(1092, y + 8, 102, 27, c, 13.5, op=z), T(1143, y + 27, v, 14, WHITE, b=True, a="middle", op=z)]
    for i, (a, b) in enumerate((("CHANGE IT ONCE", "Every agent follows the new version"), ("TEST IT FIRST", "Try the rule on past cases before it goes live"), ("PROVE IT", "The log shows each request and each answer"))):
        x = 8 + i * 402; k = pr(t, 12.0 + i * .4, .4)
        o += [R(x, 336, 392, 56, PANEL, 10, op=.4 + .6 * k), T(x + 16, 358, a, 13.5, PEACH, b=True, op=.3 + .7 * k), T(x + 16, 380, b, 16.5, WHITE, op=.3 + .7 * k)]
    return "".join(o)

# ---------------------------------------------------------------- Scenario 2 · one agent for each team
OFFICE = [("chat", "Learner agent", "for our learners", "#3F6FA3", ("When is the next class?", "Send me the brochure", "Is there parking?"), "Not sure? A person replies."),
          ("coach", "Trainer agent", "for our trainers", TEAL, ("Which class is mine next?", "Find the latest slides", "I can’t teach on Friday"), "A person confirms the swap."),
          ("fin", "Finance agent", "for our finance team", ACC_D, ("Create an invoice", "Edit this receipt", "Record my expenses"), "A person approves the money."),
          ("adm", "Admin agent", "for our admin team", "#7A5AA8", ("Open a new class", "Update the class list", "Remind the learners"), "A person confirms the change.")]
SKIN = ["#E9B58F", "#C98A62", "#8D5B3E"]; HAIR = ["#2B2320", "#4A2F22", "#17130F"]; TOP = ["#D9A441", "#5F87A6", "#B65C4A"]
def person(x, y, k, op=1):
    return (f'<g opacity="{op:.3f}"><path d="M{x-17} {y+25} a17 17 0 0 1 34 0 z" fill="{TOP[k]}"/><circle cx="{x}" cy="{y-3}" r="10.5" fill="{SKIN[k]}"/>'
            f'<path d="M{x-11} {y-4} a11 11 0 0 1 22 0 q-5 -5 -11 -5 t-11 5 z" fill="{HAIR[k]}"/></g>')
def office(t):
    o = [R(0, 0, W, H, IVORY, 0)]
    cw, gap = 294, 11.3
    for c, (art, name, who, col, asks, gate) in enumerate(OFFICE):
        x = c * (cw + gap); a = pr(t, .1 + c * .2, .4)
        ask = [1.2 + r * 2.5 + c * .45 for r in range(3)]                # each person asks in turn, columns slightly apart
        busy = any(s + .7 < t < s + 1.5 for s in ask)
        o += [R(x, 4, cw, 392, WHITE, 14, LIGHT), R(x, 4, cw, 118, CHAR, 14), R(x, 100, cw, 22, CHAR, 0), R(x, 118, cw, 5, col, 0)]
        if busy: o.append(C(x + 56, 64, 47, col, .55))
        o += [bot(art, x + 12, 14 + (3 if busy and int(t * 5) % 2 else 0), 96, a), T(x + 112, 58, name, 23, WHITE, "Cambria", True, op=a), T(x + 112, 84, who, 14.5, SOFT, op=a)]
        for r, q in enumerate(asks):
            y = 134 + r * 66; s = ask[r]; k = pr(t, s, .3); d = pr(t, s + 1.75, .25)
            o += [person(x + 28, y + 25, (r + c) % 3), R(x + 54, y, 230, 54, "#F4F1EA", 10, op=1 - k), R(x + 54, y, 230, 54, WHITE, 10, col, 2, op=k),
                  T(x + 68, y + 33, q, 16.5, INK, b=True, op=k)]
            up, dn = (t - s - .3) / .45, (t - s - 1.35) / .45             # request up to the agent, answer back down
            if 0 < up < 1: o.append(C(mix(x + 240, x + 62, up), mix(y + 26, 78, up), 8, col))
            if 0 < dn < 1: o.append(C(mix(x + 62, x + 266, dn), mix(78, y + 27, dn), 8, "#2F7D4F"))
            if d > .02: o += [C(x + 266, y + 27, 11.5, "#2F7D4F", d), tick(x + 265, y + 27, s=.95) if d > .5 else ""]
        g = pr(t, 9.3 + c * .25, .4)
        o += [R(x + 10, 338, cw - 20, 46, "#FBE9E1", 9, op=g), person(x + 36, 358, (c + 1) % 3, g), T(x + 62, 367, gate, 16.5, ACC_D, b=True, op=g)]
    return "".join(o)

SCENES = {"office": (office, 11.0), "shift": (shift, 11.6), "opc": (opc, 12.8), "iam": (iam, 13.4), "policy": (policy, 13.6)}

# ---------------------------------------------------------------- render
def _fontconf(td):
    d = "/Applications/Microsoft PowerPoint.app/Contents/Resources/DFonts"
    if not os.path.isdir(d): raise SystemExit("Cambria/Calibri not found: install Microsoft PowerPoint, or the drawing falls back to other fonts")
    p = os.path.join(td, "fonts.conf")
    open(p, "w").write(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>{d}</dir><dir>/System/Library/Fonts</dir><cachedir>{td}/fc</cachedir></fontconfig>')
    return dict(os.environ, FONTCONFIG_FILE=p, PANGOCAIRO_BACKEND="fc")

def png(fn, t, env):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{fn(t)}</svg>'
    r = subprocess.run(["rsvg-convert", "-w", str(PX)], input=svg.encode(), capture_output=True, env=env)
    if r.returncode: raise SystemExit(r.stderr.decode()[:600])
    return Image.open(io.BytesIO(r.stdout)).convert("RGB")

def main(names):
    global ART
    ART = _robots(); os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        env = _fontconf(td)
        for n in names:
            fn, dur = SCENES[n]; ts = [i / FPS for i in range(int(dur * FPS))]
            last = png(fn, dur, env); last.save(os.path.join(OUT, n + ".png"), optimize=True)
            with ThreadPoolExecutor(8) as ex: fr = list(ex.map(lambda t: png(fn, t, env), ts))
            strip = Image.new("RGB", (PX, last.height * 4))              # one shared palette, so colours never flicker
            for i, im in enumerate((fr[len(fr) // 4], fr[len(fr) // 2], fr[len(fr) * 3 // 4], last)): strip.paste(im, (0, i * last.height))
            pal = strip.quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
            q = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im in [last] + fr + [last]]
            out = os.path.join(OUT, n + ".gif")
            q[0].save(out, save_all=True, append_images=q[1:], duration=[50] + [1000 // FPS] * len(fr) + [5000], loop=0, optimize=False, disposal=1)
            print(f"{n}: {len(q)} frames, {os.path.getsize(out) / 1e6:.1f} MB")

if __name__ == "__main__": main(sys.argv[1:] or list(SCENES))
