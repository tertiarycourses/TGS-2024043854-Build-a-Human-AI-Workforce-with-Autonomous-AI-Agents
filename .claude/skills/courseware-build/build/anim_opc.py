"""Animated visuals of Topics 2 and 3 (v5.0, owner request of 2 Jan 2027). Drawn with the helpers of anim_future.py.

chain1  Company -> CEO -> Human & Agent -> LLM Models -> Teams
chain2  Projects -> Tasks -> Connectors & Skills -> Scheduled Jobs -> Agentic Workflows
signin  one ChatGPT sign-in powers all 16 agents
solo    Topic 2: one agent, Mia, makes the website and the PPT
hub     Topic 3: the social media team works as Hub & Spoke
kanban  Topic 3: the video team works on a Kanban board, with one card sent back

Run by hand when a drawing changes:  python3 anim_opc.py [name ...]
"""
import base64, math, sys
import anim_future as A
from anim_future import W, H, IVORY, CHAR, PANEL, WHITE, ACC, ACC_D, TEAL, PLUM, PEACH, INK, MUTED, SOFT, LIGHT, AQUA, GOLD, bot, T, R, L, C, tick, pr, mix
GREEN, EDGE = "#2F7D4F", "#4A473E"
_IC = {}
def I(name, x, y, d, c=WHITE, op=1):
    """an icon of the deck, d units wide"""
    if op <= .01: return ""
    k = (name, c)
    if k not in _IC:
        from ccdeck import icon_png
        _IC[k] = base64.b64encode(open(icon_png(name, c.lstrip("#")), "rb").read()).decode()
    return f'<image x="{x:.1f}" y="{y:.1f}" width="{d}" height="{d}" opacity="{op:.3f}" href="data:image/png;base64,{_IC[k]}"/>'
def P(d, c, w=2.5, op=1, dash="", off=0):
    return "" if op <= .01 else f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{op:.3f}"' + (f' stroke-dasharray="{dash}" stroke-dashoffset="{off:.1f}"' if dash else "") + "/>"
def chip(x, y, w, t, fill, c=WHITE, op=1, s=17, h=34):
    return R(x, y, w, h, fill, 8, op=op) + T(x + w / 2, y + h / 2 + s * .34, t, s, c, b=True, a="middle", op=op)
def arrow(x, y, c, op=1): return "" if op <= .01 else f'<path d="M{x} {y-9} l12 9 l-12 9 Z" fill="{c}" opacity="{op:.3f}"/>'

# ---------------------------------------------------------------- the two chains
CW, GAP = 222, 25
def _chain(t, dark, titles, lines, draw):
    bg, cardc, ink, sub = (CHAR, PANEL, WHITE, SOFT) if dark else (IVORY, WHITE, INK, MUTED)
    o = [R(0, 0, W, H, bg, 0)]
    for i, (ti, ln) in enumerate(zip(titles, lines)):
        x = i * (CW + GAP); s0 = .5 + i * 2.1; k = pr(t, s0, .5); now = k * (1 - pr(t, s0 + 2.1, .5)) if i < 4 else k * (1 - pr(t, 12.2, .5))
        o += [R(x + 1, 22, CW - 2, 366, cardc, 14, ACC if now > .3 else (EDGE if dark else LIGHT), 1.5 + 2 * now), C(x + CW / 2, 24, 21, ACC if k > .5 else ("#57534A" if dark else "#CFC9BC")),
              T(x + CW / 2, 31, str(i + 1), 21, WHITE, "Cambria", True, "middle")]
        size = 24 if len(ti) < 15 else 20
        o += [T(x + CW / 2, 80, ti, size, ink, "Cambria", True, "middle", .35 + .65 * k), "".join(draw(i, x, t - s0, k, dark)),
              T(x + CW / 2, 352, ln[0], 17.5, PEACH if dark else ACC_D, b=True, a="middle", op=k), T(x + CW / 2, 374, ln[1], 15.5, sub, a="middle", op=k)]
        if i < 4: o.append(arrow(x + CW + 7, 205, PEACH if dark else ACC, .25 + .75 * pr(t, s0 + 1.8, .3)))
    return "".join(o)

def _mini_net(x, y, kind, op):
    """three team shapes, 54 x 40"""
    if kind == "hub":
        pts = [(x + 27 + 22 * math.cos(a), y + 20 + 17 * math.sin(a)) for a in (i * math.tau / 5 - 1.57 for i in range(5))]
        return "".join(L(x + 27, y + 20, a, b, SOFT, 2, op) + C(a, b, 4.5, AQUA, op) for a, b in pts) + C(x + 27, y + 20, 7.5, ACC, op)
    if kind == "kan": return "".join(R(x + j * 19, y + 2, 15, 36, "#57534A", 3, op=op) + "".join(R(x + 2 + j * 19, y + 5 + m * 10, 11, 7, [ACC, GOLD, AQUA][j], 2, op=op) for m in range(3 - j)) for j in range(3))
    return C(x + 10, y + 20, 9, ACC, op) + C(x + 44, y + 20, 9, AQUA, op) + P(f"M{x+21} {y+15} h12", SOFT, 2.5, op) + P(f"M{x+33} {y+25} h-12", SOFT, 2.5, op)

def _c1(i, x, u, k, dark):
    a = [pr(u, .25 + j * .3, .35) for j in range(6)]; cx = x + CW / 2
    if i == 0:
        yield I("building", cx - 32, 100, 64, PEACH, k)
        for j, (ic, n) in enumerate((("flag", "Profile"), ("book", "Ontology"), ("memory", "Memory"))):
            y = 182 + j * 46; dx = 24 * (1 - a[j]); yield R(x + 26 - dx, y, CW - 52, 38, TEAL, 8, op=a[j]) + I(ic, x + 40 - dx, y + 9, 20, WHITE, a[j]) + T(x + 72 - dx, y + 25, n, 18, WHITE, b=True, op=a[j])
    if i == 1:
        yield bot("you", cx - 47, 98, 94, k)
        yield R(x + 20, 214, CW - 40, 92, ACC_D, 10, op=a[1]) + I("target", x + 32, 228, 26, WHITE, a[1]) + T(x + 68, 248, "2,500", 27, WHITE, "Cambria", True, op=a[1]) + T(x + 32, 276, "app pre-orders", 17, WHITE, op=a[1]) + T(x + 32, 297, "by 31 January 2027", 15.5, "#FBE3D8", op=a[2])
    if i == 2:
        yield bot("you", cx - 92, 100, 56, k) + bot("you", cx - 28, 100, 56, k) + bot("you", cx + 36, 100, 56, k)
        for j in range(16):
            r, c = divmod(j, 6); n = 6 if r < 2 else 4; q = pr(u, .3 + j * .06, .3)
            yield bot("abc"[j % 3], cx - n * 16 + c * 32, 172 + r * 46 + 8 * (1 - q), 42, q)
    if i == 3:
        yield I("brain", cx - 32, 100, 64, PEACH, k)
        for j, (n, f) in enumerate((("ChatGPT plan", ACC), ("Claude plan", "#57534A"), ("API key", "#57534A"))):
            y = 182 + j * 46; yield R(x + 26, y, CW - 52, 38, f, 8, op=a[j]) + T(cx - (14 if j == 0 else 0), y + 25, n, 18, WHITE, b=True, a="middle", op=a[j])
        if a[3] > .5: yield C(x + CW - 48, 201, 12, WHITE) + tick(x + CW - 49, 201, ACC_D)
    if i == 4:
        for j, (kd, n, w) in enumerate((("hub", "Hub & Spoke", "social posts"), ("kan", "Kanban", "the video"), ("a2a", "A2A", "a deal"))):
            y = 104 + j * 74; yield R(x + 14, y, CW - 28, 64, CHAR, 9, EDGE, 1.2, a[j]) + _mini_net(x + 24, y + 12, kd, a[j]) + T(x + 92, y + 28, n, 18, WHITE, "Cambria", True, op=a[j]) + T(x + 92, y + 49, w, 15.5, SOFT, op=a[j])
def chain1(t): return _chain(t, True, ["Company", "CEO", "Human & Agent", "LLM Models", "Teams"],
    [("Who we are", "three pages all agents read"), ("Who decides", "you set the goal"), ("Who works here", "3 people, 16 agents"), ("What they think with", "one choice powers all"), ("How they team up", "three ways to organise")], _c1)

def _c2(i, x, u, k, dark):
    a = [pr(u, .25 + j * .3, .35) for j in range(6)]; cx = x + CW / 2
    if i == 0:
        yield I("folder", cx - 32, 98, 64, ACC, k)
        yield T(cx, 192, "Launch video", 21, INK, "Cambria", True, "middle", a[0]) + T(cx, 218, "serves one goal:", 16, MUTED, a="middle", op=a[1]) + T(cx, 250, "40,000 views", 24, ACC_D, "Cambria", True, "middle", a[1])
        yield R(x + 26, 272, CW - 52, 16, LIGHT, 8, op=a[2]) + R(x + 26, 272, max(16, (CW - 52) * .42 * a[3]), 16, TEAL, 8, op=a[2]) + T(cx, 312, "by 14 February 2027", 15.5, MUTED, a="middle", op=a[2])
    if i == 1:
        for j, (n, w, cl) in enumerate((("Claims table", "Vik", TEAL), ("Script", "Sam", ACC_D), ("Voice-over", "Vera", PLUM), ("Book the pop-up", "Faizal", "#5F5C56"))):
            y = 102 + j * 54; d = a[min(5, j + 2)] if j < 2 else 0
            yield R(x + 14, y, CW - 28, 46, "#F4F1EA", 8, LIGHT, 1.2, a[j]) + R(x + 14, y, 6, 46, cl, 3, op=a[j]) + T(x + 30, y + 20, n, 16.5, INK, b=True, op=a[j]) + T(x + 30, y + 38, w, 14.5, MUTED, op=a[j])
            yield (C(x + CW - 34, y + 23, 11, GREEN, d) + (tick(x + CW - 35, y + 23, s=.9) if d > .5 else "")) if d > .02 else C(x + CW - 34, y + 23, 11, "#DDD8CC", a[j])
    if i == 2:
        q, z = pr(u, .3, .6), pr(u, .9, .6)
        yield bot("mei", cx - 62, 168, 132, k)
        yield R(mix(x + 12, x + 12, q), mix(70, 104, q), 94, 62, TEAL, 10, op=q) + I("plug", x + 48, 110, 24, WHITE, q) + T(x + 59, 156, "Connector", 15.5, WHITE, b=True, a="middle", op=q)
        yield R(x + CW - 106, mix(70, 104, z), 94, 62, ACC_D, 10, op=z) + I("puzzle", x + CW - 71, 110, 24, WHITE, z) + T(x + CW - 59, 156, "Skill", 15.5, WHITE, b=True, a="middle", op=z)
        yield T(x + 14, 322, "a hand", 16, TEAL, b=True, op=q) + T(x + CW - 14, 322, "know-how", 16, ACC_D, b=True, a="end", op=z)
    if i == 3:
        cy = 172; yield C(cx, cy, 62, ACC, k) + C(cx, cy, 55, WHITE, k) + "".join(L(cx + 46 * math.sin(h * math.tau / 12), cy - 46 * math.cos(h * math.tau / 12), cx + 51 * math.sin(h * math.tau / 12), cy - 51 * math.cos(h * math.tau / 12), MUTED, 2.5, k) for h in range(12))
        m = 360 * (1 - pr(u, .2, 1.5)) ; yield f'<g transform="rotate({-m:.1f} {cx} {cy})" opacity="{k:.2f}">{L(cx, cy, cx, cy - 42, ACC, 3.5)}</g><g transform="rotate({270 - m / 12:.1f} {cx} {cy})" opacity="{k:.2f}">{L(cx, cy, cx, cy - 28, INK, 5)}</g>' + C(cx, cy, 5, INK, k)
        yield T(cx, 268, "Monday, 09:00", 20, INK, "Cambria", True, "middle", a[2]) + T(cx, 294, "Sasha drafts next", 16, MUTED, a="middle", op=a[3]) + T(cx, 314, "week’s three posts", 16, MUTED, a="middle", op=a[3])
    if i == 4:
        for j, (n, f) in enumerate((("Trigger", TEAL), ("Read the handbook", TEAL), ("Draft three posts", TEAL), ("Your yes", ACC_D))):
            y = 102 + j * 55; on = pr(u, .3 + j * .45, .3)
            if j < 3: yield L(cx, y + 38, cx, y + 55, SOFT, 2.5)
            yield R(x + 20, y, CW - 40, 38, "#F4F1EA", 8 if j < 3 else 19, LIGHT, 1.2) + R(x + 20, y, CW - 40, 38, f, 8 if j < 3 else 19, op=on) + T(cx, y + 25, n, 17, WHITE if on > .5 else MUTED, b=True, a="middle")
def chain2(t): return _chain(t, False, ["Projects", "Tasks", "Connectors & Skills", "Scheduled Jobs", "Agentic Workflows"],
    [("Why we do it", "one goal each"), ("What gets done", "by agents or people"), ("What they can use", "given agent by agent"), ("What repeats", "starts without you"), ("How it runs", "every step on record")], _c2)

# ---------------------------------------------------------------- one sign-in, sixteen agents
TEAM16 = ["Mia", "Sasha", "Rafi", "Lin", "Farah", "Ivy", "Pixel", "Paco", "Vik", "Sam", "Vera", "Remy", "Bella", "Cory", "Poppy", "Cara"]
def signin(t):
    a, b, c, d = pr(t, .5), pr(t, 2.3), pr(t, 4.0), pr(t, 5.4); flow = -t * 60
    o = [R(0, 0, W, H, CHAR, 0)]
    o += [R(6, 60, 262, 250, PANEL, 14, ACC if a > .5 and b < .5 else EDGE, 2.5), I("user", 30, 82, 34, PEACH), T(76, 106, "You", 24, WHITE, "Cambria", True),
          R(28, 136, 218, 52, ACC, 10, op=.35 + .65 * a), T(137, 168, "Sign in with ChatGPT", 19, WHITE, b=True, a="middle"), T(28, 220, "One code, once, on", 17, SOFT, op=a), T(28, 242, "OpenAI’s own page.", 17, SOFT, op=a), T(28, 284, "No key to copy.", 18, PEACH, b=True, op=a)]
    o += [P("M270 185 H 352", ACC, 5, b, "10 12", flow), R(354, 60, 250, 250, PANEL, 14, ACC if .3 < b and c < .5 else EDGE, 2.5), I("code", 376, 82, 34, PEACH, .35 + .65 * b), T(422, 106, "Codex", 24, WHITE, "Cambria", True, op=.35 + .65 * b),
          T(376, 148, "OpenAI’s free program", 17, SOFT, op=b), T(376, 170, "on your laptop. It keeps", 17, SOFT, op=b), T(376, 192, "the sign-in; LahLah OPC", 17, SOFT, op=b), T(376, 214, "never sees it.", 17, SOFT, op=b),
          chip(376, 244, 206, "GPT-6.2 Sol", TEAL, op=b, s=18, h=42)]
    o += [P("M606 185 H 688", AQUA, 5, c, "10 12", flow), R(690, 8, 514, 384, PANEL, 14, AQUA if c > .3 else EDGE, 2.5), T(712, 42, "LahLah OPC · Use for all 16 AI agents…", 18, WHITE, b=True, op=.4 + .6 * c)]
    for i, n in enumerate(TEAM16):
        r, q = divmod(i, 6); k = pr(t, 5.0 + i * .16, .35); x = 708 + q * 81; y = 56 + r * 112; hop = -5 * abs(math.sin((t - 5 - i * .16) * 4)) * (1 - pr(t, 9.4, .5)) * (k > .9)
        o += [bot("abc"[i % 3], x, y + hop, 78, .22 + .78 * k), C(x + 62, y + 12, 8, "#57534A" if k < .5 else "#5FD08A"), T(x + 36, y + 96, n, 16, WHITE if k > .5 else MUTED, b=True, a="middle")]
    o += [T(6, 356, "Work is counted against your ChatGPT plan’s limits.", 18, WHITE, b=True, op=d), T(6, 381, "At the limit, the agents stop until your plan’s allowance resets.", 17, SOFT, op=d)]
    return "".join(o)

# ---------------------------------------------------------------- Topic 2: one agent, two products
def solo(t):
    o = [R(0, 0, W, H, IVORY, 0)]; flow = -t * 60
    inp = [("file", "The brief", "website-brief.md", TEAL), ("puzzle", "The skill", "frontend-design", ACC_D), ("folder", "The folder", "kopi-kaki, attached", PLUM)]
    for i, (ic, n, s, f) in enumerate(inp):
        k = pr(t, .4 + i * .5); y = 62 + i * 96; x = 6 - 30 * (1 - k)
        o += [R(x, y, 236, 80, WHITE, 12, LIGHT, 1.5, k), R(x + 14, y + 16, 48, 48, f, 10, op=k), I(ic, x + 26, y + 28, 24, WHITE, k), T(x + 76, y + 37, n, 20, INK, "Cambria", True, op=k), T(x + 76, y + 60, s, 15.5, MUTED, op=k), P(f"M244 {y+40} Q 300 {y+40} 352 205", SOFT, 3, k, "7 9", flow)]
    work = pr(t, 2.0) * (1 - pr(t, 9.5)); o += [C(450, 205, 104, "#FBE9E1"), C(450, 205, 104 + 8 * abs(math.sin(t * 3)) * work, ACC, .12), bot("mei", 372, 112 - 5 * abs(math.sin(t * 5)) * work, 168), T(450, 336, "Mia, alone", 24, INK, "Cambria", True, "middle"),
          T(450, 362, "one agent · one voice · one context", 16.5, MUTED, a="middle")]
    w, p = pr(t, 3.0, .6), pr(t, 6.2, .6); g = lambda j, s: pr(t, s + j * .35, .35)
    o += [P("M560 170 Q 606 110 650 104", ACC, 4, w, "9 10", flow), P("M560 240 Q 606 300 650 306", TEAL, 4, p, "9 10", flow)]
    o += [R(652, 10, 322, 186, WHITE, 10, "#CFC9BC", 1.5, w), R(652, 10, 322, 24, "#E8E5DE", 10, op=w), C(668, 22, 4.5, ACC, w), C(682, 22, 4.5, GOLD, w), C(696, 22, 4.5, TEAL, w),
          R(664, 44, 298, 74, "#3B2A20", 6, op=g(0, 3.5)), T(678, 72, "Gula Melaka Cold Brew", 19, WHITE, "Cambria", True, op=g(0, 3.5)), T(678, 97, "SGD 6.80 · 1 February 2027", 15.5, "#F0D9BE", op=g(1, 3.5))]
    o += [R(664 + j * 101, 126, 94, 42, "#F0E6D6", 5, op=g(2 + j, 3.5)) + R(672 + j * 101, 136, 60, 7, "#B98B5E", 3, op=g(2 + j, 3.5)) + R(672 + j * 101, 150, 40, 6, "#D8C3A5", 3, op=g(2 + j, 3.5)) for j in range(3)] + [T(664, 188, "index.html", 15, MUTED, b=True, op=w)]
    o += [R(652, 212, 322, 178, WHITE, 10, "#CFC9BC", 1.5, p), R(662, 222, 62, 158, "#F4F1EA", 5, op=p)] + [R(668, 228 + j * 30, 50, 24, [ACC, "#DDD8CC", "#DDD8CC", "#DDD8CC", "#DDD8CC"][j], 3, op=g(j * .6, 6.6)) for j in range(5)]
    o += [T(740, 250, "60 tasters, one favourite", 17.5, INK, "Cambria", True, op=g(1, 6.8)), R(740, 268, 96, 74, TEAL, 6, op=g(2, 6.8)), I("star", 772, 288, 32, WHITE, g(2, 6.8))] + [R(848, 274 + j * 20, [108, 90, 100][j], 8, "#CFC9BC", 4, op=g(3 + j, 6.8)) for j in range(3)] + [T(740, 376, "kopi-kaki-pitch.pptx", 15, MUTED, b=True, op=p)]
    y = pr(t, 9.6, .5); o += [P("M980 104 Q 1014 130 1034 168", SOFT, 3, y, "7 9", flow), P("M980 300 Q 1014 280 1034 246", SOFT, 3, y, "7 9", flow), bot("you", 1042, 138, 138, .3 + .7 * y), T(1112, 308, "You check", 23, ACC_D, "Cambria", True, "middle", .3 + .7 * y), T(1112, 334, "price, date, sources", 16.5, MUTED, a="middle", op=y),
          C(1164, 156, 19, GREEN, y), tick(1163, 156, s=1.5) if y > .5 else ""]
    return "".join(o)

# ---------------------------------------------------------------- Topic 3: Hub & Spoke
SPOKES = [("Rafi", "research", "magn", 290, 34), ("Lin", "LinkedIn", "b", 290, 244), ("Farah", "Facebook", "coach", 604, 262), ("Ivy", "Instagram", "c", 918, 244), ("Pixel", "pictures", "fin", 918, 34)]
def hub(t):
    o = [R(0, 0, W, H, CHAR, 0)]; cx, cy = 604, 158; flow = -t * 70
    brief = pr(t, .5, .8); start = [2.0, 4.6, 4.6, 4.6, 7.2]; back = [3.9, 6.5, 6.7, 6.9, 8.8]; final = pr(t, 9.8, .8)
    o += [bot("you", 24, 108, 96), T(72, 230, "You", 22, WHITE, "Cambria", True, "middle"), T(72, 254, "one brief in,", 16, SOFT, a="middle"), T(72, 274, "one answer out", 16, SOFT, a="middle"), P(f"M126 {cy} H {cx-78}", "#57534A", 2.5)]
    for i, (n, job, b, x, y) in enumerate(SPOKES):
        go, bk = pr(t, start[i], .4), pr(t, back[i], .4); act = go * (1 - bk); hop = -5 * abs(math.sin(t * 7)) * act
        bx, by = x, y + 30; dx, dy = bx - cx, by - cy; d = math.hypot(dx, dy); x1, y1, x2, y2 = cx + dx / d * 72, cy + dy / d * 66, bx - dx / d * 62, by - dy / d * 52
        o += [P(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "#57534A", 2.5), P(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", ACC, 5, act, "10 11", flow), P(f"M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}", "#5FD08A", 5, bk)]
        side = 1 if x > 700 else (-1 if x < 500 else 0)
        o += [C(x, y + 30, 48, PANEL), C(x, y + 30, 48, ACC, .22 * act), bot(b, x - 37, y - 10 + hop, 79, .45 + .55 * max(go, final))]
        if side: o += [T(x + side * 58, y + 24, n, 22, WHITE, "Cambria", True, "start" if side > 0 else "end"), T(x + side * 58, y + 46, job, 16.5, SOFT, a="start" if side > 0 else "end")]
        else: o += [T(x + 58, y + 24, n, 22, WHITE, "Cambria", True), T(x + 58, y + 46, job, 16.5, SOFT)]
        o += [C(x + 34, y - 4, 12, GREEN, bk), tick(x + 33, y - 4, s=.95) if bk > .5 else ""]
    lead = brief * (1 - final); o += [C(cx, cy, 63, ACC_D), C(cx, cy, 63 + 7 * abs(math.sin(t * 3)) * lead, ACC, .25), bot("mei", cx - 47, cy - 53, 100), T(cx, 76, "Sasha, the lead", 22, WHITE, "Cambria", True, "middle")]
    if 0 < brief < 1: o.append(R(mix(130, cx - 96, brief) - 18, cy - 13, 36, 26, GOLD, 5))
    if final > 0: o += [P(f"M{cx-78} {cy} H 126", "#5FD08A", 5, final), R(mix(cx - 96, 140, final) - 18, cy - 13, 36, 26, "#5FD08A", 5)]
    msg = ("Your brief goes to one agent: the lead", 0) if t < 2 else ("Rafi goes first: the writers need his facts", 0) if t < 4.5 else ("Three writers work at the same time", 0) if t < 7.1 else ("Pixel draws one picture for each post", 0) if t < 9.7 else ("Sasha puts the parts together and answers you", 1)
    o += [R(0, 346, W, 48, PANEL, 12), T(24, 377, msg[0], 20, "#8FE0AE" if msg[1] else PEACH, b=True), P("M770 370 H 814", ACC, 5, 1, "10 9", flow), T(826, 376, "work goes out", 17, WHITE), P("M966 370 H 1010", "#5FD08A", 5), T(1022, 376, "the answer is back", 17, WHITE)]
    return "".join(o)

# ---------------------------------------------------------------- Topic 3: Kanban, with one card sent back
COLS = ["Triage", "To do", "Running", "Blocked", "Review", "Done"]
def kanban(t):
    o = [R(0, 0, W, H, IVORY, 0)]; cw, g = 196, 6.8; X = lambda c: c * (cw + g)
    who = {"Triage": "Paco sorts", "To do": "waits its turn", "Running": "an agent works", "Blocked": "needs help", "Review": "waits for you", "Done": "only you put it here"}
    for c, n in enumerate(COLS):
        you = c >= 4; o += [R(X(c), 4, cw, 318, "#FBE9E1" if you else "#F1EDE4", 12, "#F0C9B6" if you else LIGHT), T(X(c) + 14, 33, n, 21, ACC_D if you else INK, "Cambria", True), T(X(c) + 14, 54, who[n], 15.5, MUTED)]
    # card: (title, agent, robot, colour, [(time, column, row)])
    CARDS = [("Claims table", "Vik", "magn", TEAL, [(0, 0, 0), (.9, 1, 0), (1.6, 2, 0), (3.2, 4, 0), (4.2, 5, 0)]),
             ("Script", "Sam", "b", PLUM, [(3.9, 0, 0), (4.9, 1, 0), (5.5, 2, 0), (7.0, 4, 0), (9.0, 2, 0), (10.4, 4, 0), (11.4, 5, 1)]),
             ("Voice-over", "Vera", "chat", "#3F6FA3", [(5.2, 0, 1), (11.7, 1, 0), (12.2, 2, 0), (13.3, 4, 0), (14.0, 5, 2)])]
    cap = "Add card: a title, then what you want"
    for lim, tx in ((.9, "Paco, the lead, gives the card to the right agent"), (3.2, "It waits in Review. You read it, then you move it"), (7.0, "Remy reviews: eight words on screen, the rule says seven"), (8.9, "SEND BACK: the card returns to Sam with the reason"), (10.4, "Fixed in one line. Now you say yes"), (13.9, "Every card shows who, where and what is stuck")):
        if t >= lim: cap = tx
    for (n, w, b, f, path) in CARDS:
        if t < path[0][0]: continue
        pc, prw = path[0][1], path[0][2]; x, y = X(pc), 68 + prw * 84; back = False
        for s, c, r in path[1:]:
            k = pr(t, s, .55)
            if k > 0: nx, ny = X(c), 68 + r * 84; back = c < pc; x, y = mix(x, nx, k), mix(y, ny, k) - 26 * math.sin(math.pi * k) * (k < 1); pc = c
        op = pr(t, path[0][0], .3); red = n == "Script" and 8.0 < t < 10.4
        o += [R(x + 8, y, cw - 16, 76, WHITE, 9, "#C0392B" if red else "#DDD8CC", 2.5 if red else 1.5, op), R(x + 8, y, 7, 76, f, 3, op=op), T(x + 26, y + 30, n, 19, INK, "Cambria", True, op=op), T(x + 26, y + 56, w, 16.5, MUTED, op=op),
              bot(b, x + cw - 66, y + 16 - 4 * abs(math.sin(t * 7)) * (pc == 2), 54, op), C(x + cw - 20, y + 12, 9.5, GREEN, 1 if pc == 5 else 0), tick(x + cw - 21, y + 12, s=.75) if pc == 5 else ""]
    r = pr(t, 7.4, .4) * (1 - pr(t, 10.4, .4))
    if r > .01: o += [bot("fin", X(4) + 18, 158, 92, r), R(X(4) + 100, 176, 88, 54, "#C0392B", 9, op=r), T(X(4) + 144, 199, "SEND", 17, WHITE, b=True, a="middle", op=r), T(X(4) + 144, 219, "BACK", 17, WHITE, b=True, a="middle", op=r), T(X(4) + 66, 272, "Remy", 18, INK, "Cambria", True, "middle", r)]
    yo = max(pr(t, 3.9, .3) * (1 - pr(t, 5.0, .3)), pr(t, 11.1, .3)); o += [bot("you", X(4) + 10, 242, 72, yo), T(X(4) + 92, 285, "You", 20, ACC_D, "Cambria", True, op=yo)]
    o += [R(0, 334, W, 60, CHAR, 12), T(24, 371, cap, 21, WHITE, b=True), T(W - 20, 371, "the video team on its board", 17, PEACH, a="end")]
    return "".join(o)

SCENES = {"chain1": (chain1, 13.0), "chain2": (chain2, 13.0), "signin": (signin, 10.5), "solo": (solo, 11.0), "hub": (hub, 11.6), "kanban": (kanban, 15.0)}
def _looks():
    """two more robots than anim_future draws: the researcher with a magnifier"""
    f = A._robots
    def g():
        d = f(); d["magn"] = d["a"]; return d
    A._robots = g
if __name__ == "__main__":
    _looks(); A.SCENES = SCENES
    if sys.argv[1:2] == ["--still"]:            # quick look at one moment: anim_opc.py --still kanban 8.5 out.png
        import tempfile
        A.ART = A._robots()
        with tempfile.TemporaryDirectory() as td: A.png(SCENES[sys.argv[2]][0], float(sys.argv[3]), A._fontconf(td)).save(sys.argv[4])
    else: A.main(sys.argv[1:] or list(SCENES))
