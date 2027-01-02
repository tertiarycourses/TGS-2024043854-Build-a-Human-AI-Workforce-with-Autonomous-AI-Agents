#!/usr/bin/env python3
"""Generate the labs/ folder, the lab PDFs and the local Lab Prompts page from data_labs.py.

For every lab  -> labs/labNN-slug/README.md, COPY-PROMPTS.txt, LAB-NN-Instructions.pdf, data/
Index          -> labs/README.md
Prompts page   -> prompts/index.html  (self-contained; works offline from file://)

PDFs are printed from generated HTML with headless Google Chrome.
"""
import html, os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from urllib.parse import quote
import course_data as C
MIN = lambda L: L.get('mins_label', f"{L['minutes']} min")
import mock_data as M
from data_labs import LABS, SOULS, TASKS, DESIGN_MD
import pack_2026, pack_v34, opc_team
from labs_v313 import SHEET, OPC_CODES

import re as _re
def NUM(i, title):
    """A title that already starts with its own number (\"1 · Attach…\") is not numbered twice."""
    return title if _re.match(r"\d+ · ", title) else f"{i}. {title}"

def _find_repo(start):
    env = os.environ.get("COURSE_REPO")
    if env and os.path.isdir(env): return env
    d = start
    for _ in range(8):
        d = os.path.dirname(d)
        if os.path.isdir(os.path.join(d, "courseware")) and os.path.isdir(os.path.join(d, "labs")): return d
    raise SystemExit("course repo not found")
REPO = _find_repo(HERE)
LABS_DIR = os.path.join(REPO, "labs")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
def TOPIC(L): return 'Bonus topic' if L['topic'] == 4 else f"Topic {L['topic']}"
FOOT = f"Part of the WSQ course <b>{C.TITLE}</b> ({C.COURSE_CODE}) · © 2027 {C.ORG} · www.tertiarycourses.com.sg"
PAGES = "https://tertiarycourses.github.io/" + C.REPO_URL.rstrip("/").split("/")[-1] + "/"
SHOTS = os.path.join(REPO, "courseware", "assets")
SYNTH = "All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training."

# ------------------------------------------------------------------ brand images
def brand_images(dst):
    from PIL import Image, ImageDraw, ImageFont
    os.makedirs(dst, exist_ok=True)
    def font(sz, bold=True):
        for f in (["/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf"] if bold else ["/System/Library/Fonts/Supplemental/Arial.ttf"]) + ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",   # Arial Rounded has no middle dot: it draws a box (v5.0)
                  "/Library/Fonts/Arial Bold.ttf", "DejaVuSans-Bold.ttf"]:
            try: return ImageFont.truetype(f, sz)
            except Exception: pass
        return ImageFont.load_default()
    BROWN, GREEN, CREAM, AMBER = (91, 58, 41), (78, 138, 62), (246, 235, 217), (199, 120, 42)
    # logo
    im = Image.new("RGBA", (800, 800), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((20, 20, 780, 780), fill=BROWN)
    d.rounded_rectangle((250, 300, 520, 560), 40, fill=CREAM)            # cup
    d.arc((480, 350, 600, 480), -90, 90, fill=CREAM, width=26)           # handle
    d.rectangle((230, 560, 540, 590), fill=CREAM)                        # saucer
    for x in (310, 385, 460):
        d.arc((x - 25, 190, x + 25, 290), 100, 260, fill=AMBER, width=14)  # steam
    f = font(70); t = "KOPI KAKI"; w = d.textlength(t, font=f); d.text(((800 - w) / 2, 625), t, font=f, fill=CREAM)
    im.save(os.path.join(dst, "kopi-kaki-logo.png"))
    # palette
    im = Image.new("RGB", (1200, 360), CREAM); d = ImageDraw.Draw(im)
    for i, (c, n, h) in enumerate([(BROWN, "Kopi Brown", "#5B3A29"), (GREEN, "Pandan Green", "#4E8A3E"),
                                   ((246, 235, 217), "Condensed-Milk Cream", "#F6EBD9"), (AMBER, "Gula Melaka Amber", "#C7782A")]):
        x = 30 + i * 292; d.rounded_rectangle((x, 30, x + 270, 230), 24, fill=c, outline=(91, 58, 41), width=3)
        d.text((x, 250), n, font=font(26), fill=BROWN); d.text((x, 292), h, font=font(26, False), fill=BROWN)
    im.save(os.path.join(dst, "brand-palette.png"))
    # product card (placeholder visual — no people, no claims)
    im = Image.new("RGB", (1080, 1080), CREAM); d = ImageDraw.Draw(im)
    for r in range(0, 1080, 90):
        for c in range(0, 1080, 90):
            if (r // 90 + c // 90) % 2 == 0: d.rectangle((c, r + 760, c + 90, r + 850), fill=(232, 240, 230))
    d.polygon([(390, 260), (690, 260), (650, 760), (430, 760)], fill=(255, 255, 255), outline=BROWN)
    d.polygon([(400, 330), (680, 330), (648, 740), (432, 740)], fill=(120, 72, 40))
    d.polygon([(405, 330), (675, 330), (670, 400), (410, 400)], fill=(236, 222, 200))
    for y in (450, 520, 590): d.line((440, y, 640, y + 30), fill=AMBER, width=10)
    d.text((80, 840), "Gula Melaka Cold Brew", font=font(60), fill=BROWN)
    d.text((80, 920), "SGD 6.80 · from 1 Feb 2027 · #ShiokColdBrew", font=font(36, False), fill=BROWN)
    im.save(os.path.join(dst, "cold-brew-product-card.png"))

# ------------------------------------------------------------------ data packs
def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.basename(path) == "AGENTS.md" and os.path.exists(path):
        # AGENTS.md is write-once (a trainer may have edited it). A change to the shared facts (a launch date, a name)
        # therefore never reaches it by itself: say so loudly, and refresh with REFRESH_AGENTS=1 (v3.15, 29 Dec 2026).
        if open(path, encoding="utf-8").read() != content:
            if os.environ.get("REFRESH_AGENTS") == "1": print("refreshed", path)
            else:
                print("STALE AGENTS.md kept (differs from the source; rerun with REFRESH_AGENTS=1 if the difference is a source change):", path); return
        else: return
    with open(path, "w", encoding="utf-8") as f: f.write(content)

def data_pack(L, ddir, assets_src):
    files = []
    if L["code"] in ("SC1", "SC3", "SC5"): return files      # these use live apps, no data pack
    for key in L["data"]:
        rel, fn = M.FILES[key]; write(os.path.join(ddir, rel), fn()); files.append(rel)
    if L["code"] != "01" and not L["code"].startswith("SC"):
        shutil.copytree(assets_src, os.path.join(ddir, "assets"), dirs_exist_ok=True)
        files += [f"assets/{f}" for f in sorted(os.listdir(assets_src))]
    files += pack_v34.assets(L, ddir)
    return files

DESCR = {
    "assistant-check-template.txt": "A blank form for your evidence: what the assistant returned and what you corrected",
 "AGENTS.md": "Company rulebook: attach this folder with + → Folder… and ask the agent to read it first", "brand-guide.md": "Brand voice, colours, platform formats",
 "campaign-brief.md": "Gula Melaka Cold Brew campaign brief (offer, KPIs, timeline)", "compliance-rules.md": "C1–C10 brand-safety and escalation rules",
 "product-catalogue.csv": "12 products and prices", "competitors.csv": "6 fictional competitors", "customer-reviews.csv": "60 synthetic customer reviews",
 "social-comments.csv": "20 social comments incl. complaints, legal, PII, spam", "campaign-week1-metrics.csv": "Week-1 post metrics (12 posts)",
 "sales-by-outlet.csv": "Weekly sales for 12 outlets", "video-qa-checklist.md": "V1–V9 video QA checks", "scene-template.html": "One video scene as a page of 1080 by 1920 pixels, to copy", "soul.md": "Mia's character, values and voice: Import soul.md… in her editor", "system-prompt.md": "Mia's orders: paste into Instructions (System prompt)", "memory.md": "A sample memory file: Import memory.md… in her editor",
 "paperclip-company-setup.md": "Values for the Paperclip company set-up", "paperclip-org-plan.md": "Reference hiring plan",
 "paperclip-backlog.csv": "7 launch issues with dependencies", "paperclip-routine-weekly-kopi-short.md": "Routine spec", "agent-scorecard.csv": "Month-1 agent scorecard (mock)",
 "kopi-kaki-workforce.json": "Backup of the Kopi Kaki company for LahLah OPC: 3 people, 16 AI agents, 8 cards. No key inside",
 "simulators.md": "The three simulator teams, links and the four failure points", "micro-drama-prompts.md": "Demo storyboard and the storyboard, character set and episode prompts", "website-brief.md": "One-page website brief",
 "approved-test-send.md": "Procedure for the one approved test email", "make_post_image.py": "Offline on-brand image tool (Pillow)",
}
def describe(rel):
    b = os.path.basename(rel)
    if rel.startswith("skills/"): return "A skill folder: Plugins → Skills → Import a skill folder…"
    if rel.startswith("outputs/"): return "The trainer's own run, made in LahLah OPC"
    if rel.startswith("souls/"): return "A soul.md for one agent: Import soul.md… in its editor"
    if rel.startswith("tasks/"): return "Task brief for one Kanban card"
    if rel.startswith("tools/"): return DESCR.get(b, "Small local tool")
    if rel.startswith("templates/"): return "Template"
    if rel.startswith("assets/"): return "Brand image asset"
    if b not in DESCR: raise SystemExit(f"build_labs: no description for data/{rel}; add it to DESCR (it would print an empty table cell)")
    return DESCR[b]

# ------------------------------------------------------------------ README.md
def readme(L, files):
    o = [f"# {L['label']} — {L['title']}", "",
         f"**Day {L['day']} · {TOPIC(L)} · {MIN(L)} · {L['paradigm']} · {L['lo']}**", "",
         f"> {L['hook']}", "", "## Goal", L["objective"], "", "## The business scenario", L["scenario"], "",
         "## You will deliver"] + [f"- {d}" for d in L["deliverables"]] + ["",
         "## Who does what", f"- **Agents:** {L['agents']}", f"- **You (the human):** {L['human']}", "",
         "## Before you start"] + [f"- {x}" for x in L.get("prereq", [])] + ["",
         "## Concepts in action"] + [f"- {c}" for c in L["concepts"]] + [""] + \
        ((["## Lab files (`data/`)", "", "| File | What it is |", "|---|---|"] +
          [f"| [`{f}`](data/{f}) | {describe(f)} |" for f in files] + ["", f"_{SYNTH}_", ""]) if files else []) + [
         "Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). "
         f"Printable instructions: [`LAB-{L['code']}-Instructions.pdf`](LAB-{L['code']}-Instructions.pdf).", "", "## Steps", ""]
    for i, st in enumerate(L["steps"], 1):
        o.append(f"### {NUM(i, st['title'])}")
        if st.get("body"): o += [st["body"], ""]
        if st.get("link"): o += [f"[{st['link'][0]}]({st['link'][1]})", ""]
        if st.get("cmd"): o += ["```bash", st["cmd"], "```", ""]
        if st.get("prompt"):
            o += [f"**Prompt** — paste into *{st.get('where', 'the LahLah OPC chat')}*:", "", "```text", st["prompt"], "```", ""]
        if st.get("expect"): o += [f"✓ **Expected:** {st['expect']}", ""]
        if st.get("img"): o += [f"![{st['img'][1]}](images/{os.path.basename(st['img'][0])})", f"*{st['img'][1]}*", ""]
    o += ["## Verification / checkpoint"] + [f"- [ ] {v}" for v in L["verify"]] + ["", f"**Checkpoint:** {L['check']}", "",
          "## Troubleshooting", "", "| Symptom | Fix |", "|---|---|"] + [f"| {a} | {b} |" for a, b in L["trouble"]] + ["",
          "## Stretch challenge", L["challenge"], "", f"<sub>{FOOT.replace('<b>', '**').replace('</b>', '**')}</sub>", ""]
    return "\n".join(o)

def copy_prompts(L):
    o = [f"{L['label'].upper()} — {L['title']}", f"{C.TITLE} ({C.COURSE_CODE})", "=" * 72, ""]
    n = 0
    for st in L["steps"]:
        if st.get("prompt") or st.get("cmd"):
            if st.get("cmd"):
                n += 1; o += [f"[{n}] TERMINAL — {st['title']}", "-" * 72, st["cmd"], ""]
            if st.get("prompt"):
                n += 1; o += [f"[{n}] PROMPT — {st['title']}  (paste into: {st.get('where', 'the LahLah OPC chat')})", "-" * 72, st["prompt"], ""]
    return "\n".join(o)

# ------------------------------------------------------------------ HTML (shared by PDF + prompts page)
CSS = """
:root{--bg:#FAF9F5;--panel:#fff;--ink:#21201C;--muted:#6B6862;--acc:#D97757;--accd:#C2603F;--rule:#E3DFD6;--code:#2B2924;--codefg:#F1EDE4;--teal:#3A7D7B}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#21201C;--panel:#2E2C26;--ink:#F1EDE4;--muted:#C9C4B9;--rule:#45423B}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Calibri,Carlito,Arial,-apple-system,"Segoe UI",sans-serif}
h1,h2,h3{font-family:Cambria,Caladea,Georgia,serif;line-height:1.2}h1{font-size:30px;margin:6px 0 10px}h2{font-size:22px;margin:26px 0 10px}h3{font-size:17px;margin:20px 0 6px}
.k{color:var(--acc);font-weight:700;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin:0}
.meta{color:var(--muted)}.hook{border-left:4px solid var(--acc);padding:8px 14px;background:var(--panel);border-radius:8px}
.card{background:var(--panel);border:1px solid var(--rule);border-radius:12px;padding:14px 18px;margin:12px 0}
.dark{background:#21201C;color:#E8E5DE;border:0}.dark h3{color:#fff}
pre{background:var(--code);color:var(--codefg);padding:12px 14px;border-radius:10px;white-space:pre-wrap;overflow-wrap:anywhere;font:13.5px/1.5 ui-monospace,Menlo,Consolas,monospace;margin:8px 0}
table{border-collapse:collapse;width:100%;font-size:14px;margin:8px 0}th{background:#21201C;color:#fff;text-align:left}th,td{border:1px solid var(--rule);padding:6px 8px;vertical-align:top}
.exp{color:var(--teal);font-weight:600}.foot{color:var(--muted);font-size:12px;border-top:1px solid var(--rule);margin-top:30px;padding-top:10px}
a{color:var(--accd);overflow-wrap:anywhere}figure{margin:10px 0 18px}figure img{max-width:100%;max-height:520px;border:1px solid var(--rule);border-radius:10px;display:block}figcaption{color:var(--muted);font-size:13px;margin-top:5px}
"""
PRINT_CSS = """@page{size:A4;margin:16mm 15mm 18mm}body{background:#fff;font-size:12.5px}.wrap{max-width:none}pre{font-size:11px;break-inside:avoid}
h2{break-after:avoid}.step{break-inside:avoid}.exp{break-inside:avoid}p.k{break-after:avoid}.flow .step{break-inside:auto}.flow .step h3,.flow .step .k{break-after:avoid}.flow .exp{break-before:avoid}.flow figure{break-inside:avoid;break-before:avoid}figure img{max-height:66mm;max-width:100%}figure img[src*='muse-invite']{max-height:42mm}tr,.keep{break-inside:avoid}figcaption{font-size:11px}.cover{background:#21201C;color:#fff;padding:22px 26px;border-radius:14px;margin-bottom:14px}
.cover h1{color:#fff}.cover .meta{color:#C9C4B9}"""

def e(t): return html.escape(str(t))
def ln(t):
    """Escape, then make web addresses clickable (trailing punctuation stays outside the link)."""
    return re.sub(r"https?://[^\s<]*[^\s<.,;:)]", lambda m: f"<a href='{m.group(0)}'>{m.group(0)}</a>", e(t))
def fig(st, src):
    return f"<figure><img loading='lazy' src='{src}' alt='{e(st['img'][1])}'><figcaption>{e(st['img'][1])}</figcaption></figure>" if st.get("img") else ""

def lab_html(L, files):
    p = [f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{L['label']} — {e(L['title'])}</title>",
         f"<style>{CSS}{PRINT_CSS}</style></head><body{' class=flow' if L['code'] in OPC_CODES else ''}><div class='wrap'>",   # long picture steps may cross a page
         f"<div class='cover'><p class='k'>{C.COURSE_CODE} · Day {L['day']} · {L['label']} · {MIN(L)}</p>",
         f"<h1>{e(L['title'])}</h1><p class='meta'>{e(C.TITLE)} · {e(L['paradigm'])} · {L['lo']}</p></div>",
         f"<p class='hook'>{e(L['hook'])}</p>",
         f"<h2>The business scenario</h2><p>{e(L['scenario'])}</p>",
         "<h2>You will deliver</h2><ul>" + "".join(f"<li>{e(d)}</li>" for d in L["deliverables"]) + "</ul>",
         f"<div class='card'><b>Agents:</b> {e(L['agents'])}<br><b>You (the human):</b> {e(L['human'])}<br><b>Goal:</b> {e(L['objective'])}</div>",
         "<h2>Before you start</h2><ul>" + "".join(f"<li>{ln(x)}</li>" for x in L.get("prereq", [])) + "</ul>",
         ("<div class='keep'><h2>Lab files (data/)</h2><table><tr><th>File</th><th>What it is</th></tr>" +
          "".join(f"<tr><td><code>{e(f)}</code></td><td>{e(describe(f))}</td></tr>" for f in files) + "</table>"
          f"<p class='meta'><i>{e(SYNTH)}</i></p></div>") if files else "",
         f"<p class='meta'>Copy every prompt from <a href='{PAGES}prompts/#lab-{L['code']}'>{PAGES}prompts/#lab-{L['code']}</a></p>" if L["code"].startswith("SC") else "",
         "<h2>Steps</h2>"]
    for i, st in enumerate(L["steps"], 1):
        p.append(f"<div class='step'><h3>{e(NUM(i, st['title']))}</h3>")
        if st.get("body"): p.append(f"<p>{ln(st['body'])}</p>")
        if st.get("link"): p.append(f"<p><b>{e(st['link'][0])}:</b> <a href='{PAGES}labs/{L['slug']}/{st['link'][1]}'>{PAGES}labs/{L['slug']}/{st['link'][1]}</a></p>")
        if st.get("cmd"): p.append(f"<p class='k'>Terminal</p><pre>{e(st['cmd'])}</pre>")
        if st.get("prompt"): p.append(f"<p class='k'>Prompt — paste into {e(st.get('where', 'the LahLah OPC chat'))}</p><pre>{e(st['prompt'])}</pre>")
        if st.get("expect"): p.append(f"<p class='exp'>✓ Expected: {e(st['expect'])}</p>")
        if st.get("img"): p.append(fig(st, "file://" + quote(os.path.join(SHOTS, st["img"][0]))))
        p.append("</div>")
    p += ["<h2>Verification / checkpoint</h2><ul>" + "".join(f"<li>☐ {e(v)}</li>" for v in L["verify"]) + "</ul>",
          f"<div class='card dark'><b>Checkpoint:</b> {e(L['check'])}</div>",
          "<div class='keep'><h2>Troubleshooting</h2><table><tr><th>Symptom</th><th>Fix</th></tr>" +
          "".join(f"<tr><td>{e(a)}</td><td>{ln(b)}</td></tr>" for a, b in L["trouble"]) + "</table></div>",
          f"<h2>Stretch challenge</h2><p>{e(L['challenge'])}</p><p class='foot'>{FOOT}</p></div></body></html>"]
    return "".join(p)

def to_pdf(html_text, out_pdf):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "page.html")
        for zoom in (1, .97, .94, .91):   # shrink slightly when the last page would hold only a line or two
            open(src, "w", encoding="utf-8").write(html_text.replace("</style>", f".wrap{{zoom:{zoom}}}</style>", 1) if zoom != 1 else html_text)
            for _try in range(4):   # own profile per run: two headless Chromes sharing one profile make the second exit 2 (2 Jan 2027)
                r = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={os.path.join(td, 'chrome')}",
                                    f"--print-to-pdf={out_pdf}", "file://" + src], capture_output=True)
                if r.returncode == 0: break
            r.check_returncode()
            pages = subprocess.run(["pdftotext", str(out_pdf), "-"], check=True, capture_output=True, text=True).stdout.rstrip("\f").split("\f")
            if len(pages) == 1 or len(pages[-1].split()) >= 60: break
        subprocess.run(["python3", str(__import__("pathlib").Path.home() / ".claude/skills/wsq-courseware/scripts/pdf_compat.py"), "--fix", str(out_pdf)], check=True, capture_output=True)   # Chrome prints PDF 1.4, unlinearised; learners get linearised 1.5 (TGS-2024042309 QA, 1 Dec 2026)

# ------------------------------------------------------------------ prompts page
SECTIONS = [(1, "Topic 1 · Five ways to team up, then your always-on CEO assistant"), (2, "Topic 2 · Your first AI employee: Mia, set up part by part in LahLah OPC"),
            (3, "Topic 3 · Your AI teams in LahLah OPC: social media and video"), (4, "Bonus topic (optional) · Micro-drama with Meta Muse: an old man's biggest dream")]
def section_html(L, heading=True):
    """One lab as a section with Copy buttons; shared by the course page and the stand-alone LahLah OPC page."""
    rel = f"../labs/{L['slug']}"; blocks = []; n = 0
    for step_number, st in enumerate(L["steps"], 1):
        blocks.append(f"<h3>{e(NUM(step_number, st['title']))}</h3>")
        if st.get("body"): blocks.append(f"<p class='step-explanation'>{ln(st['body'])}</p>")
        if st.get("link"): blocks.append(f"<p><a class='btn' href='{rel}/{st['link'][1]}' download>{e(st['link'][0])}</a></p>")
        for kind in ("cmd", "prompt"):
            if not st.get(kind): continue
            n += 1; label = "Terminal" if kind == "cmd" else "Prompt"
            where = "your terminal" if kind == "cmd" else st.get("where", "the LahLah OPC chat")
            blocks.append(f"<div class='prompt'><header><div><b>{e(NUM(n, st['title']))}</b><span class='ptool'>{label} · paste into {e(where)}</span></div>"
                          f"<button class='copy' type='button'>Copy</button></header><pre>{e(st[kind])}</pre>"
                          + (f"<p class='exp'>✓ {e(st['expect'])}</p>" if st.get("expect") and kind == ("prompt" if st.get("prompt") else "cmd") else "") + "</div>")
        if st.get("expect") and not (st.get("cmd") or st.get("prompt")): blocks.append(f"<p class='exp'>✓ {e(st['expect'])}</p>")
        if st.get("img"): blocks.append(fig(st, f"{rel}/images/{os.path.basename(st['img'][0])}"))
    data = f" · <a href='{rel}/data/'>Data folder</a>" if os.path.isdir(os.path.join(LABS_DIR, L["slug"], "data")) else ""
    own = (f" · <a href='{rel}/{SHEET}'>Settings sheet (PDF)</a>" if L["code"] in ("SC2", "SC4") else "") + (ONE_PAGE if heading and L["code"] in OPC_CODES else "")
    head = (f"<p class='k'>{e(L['label'])} · Day {L['day']} · {TOPIC(L)} · {MIN(L)} · {e(L['paradigm'])}</p>"
            f"<h2>{e(L['title'])}</h2><p class='hook'>{e(L['hook'])}</p>") if heading else ""
    trouble = ("<details><summary>If something goes wrong</summary><table><tr><th>Symptom</th><th>Fix</th></tr>" +
               "".join(f"<tr><td>{e(a)}</td><td>{ln(b)}</td></tr>" for a, b in L["trouble"]) + "</table></details>") if L["code"].startswith("SC") else ""
    return (f"<section class='lab' id='lab-{L['code']}'>{head}"
            f"<p class='files'><a href='{rel}/LAB-{L['code']}-Instructions.pdf'>Instructions PDF</a> · <a href='{rel}/README.md'>README</a> · "
            f"<a href='{rel}/COPY-PROMPTS.txt'>All prompts (.txt)</a>{data}{own}</p>"
            f"<details><summary>Scenario & deliverables</summary><p>{e(L['scenario'])}</p><ul>" +
            "".join(f"<li>{e(d)}</li>" for d in L["deliverables"]) + f"</ul><p><b>You:</b> {e(L['human'])}</p></details>" +
            (("<details><summary>Before you start</summary><ul>" + "".join(f"<li>{ln(x)}</li>" for x in L["prereq"]) + "</ul></details>") if L.get("prereq") else "") +
            "".join(blocks) + trouble + f"<p class='check'><b>Checkpoint:</b> {e(L['check'])}</p>" +
            ("<p><a href='#top'>↑ Back to labs</a></p>" if heading else "") + "</section>")

ONE_PAGE = " · <a href='lahlah-opc.html'>All four LahLah OPC activities on one page</a>"

def settings_html():
    """The Kopi Kaki settings sheet (v3.16): every value of the sample company, from the same file as the backup team, for both LahLah OPC lab folders."""
    O = opc_team
    def table(head, rows): return "<table><tr>" + "".join(f"<th>{e(h)}</th>" for h in head) + "</tr>" + "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table>"
    def pagetext(t):
        """The page as the app shows it: its Markdown headings, bullets, numbered steps and tables, not the raw marks."""
        out, kind, buf = [], None, []
        def flush():
            nonlocal buf, kind
            if kind == "t": out.append(table([c.strip() for c in buf[0].strip("| ").split("|")], [[c.strip() for c in r.strip("| ").split("|")] for r in buf[1:] if not re.fullmatch(r"[|\s:-]+", r)]))
            elif kind in ("ul", "ol"): out.append(f"<{kind}>" + "".join(f"<li>{e(x)}</li>" for x in buf) + f"</{kind}>")
            buf, kind = [], None
        for x in (y.strip() for y in O.page(t).split("\n")):
            k = "t" if x.startswith("|") else "ul" if x.startswith("- ") else "ol" if re.match(r"\d+\. ", x) else None
            if k != kind: flush()
            kind = k
            if k: buf.append(x if k == "t" else x[2:] if k == "ul" else re.sub(r"^\d+\. ", "", x))
            elif x.startswith("#"): out.append(f"<p class='k' style='margin-top:10px'>{e(x.lstrip('# '))}</p>")
            elif x: out.append(f"<p>{e(x)}</p>")
        flush(); return "".join(out)
    pages = "".join(f"<div class='step'><h3>{t}</h3>{pagetext(t)}</div>" for t in ("Products", "Campaign", "Policies", "Processes", "Customers", "Suppliers")).replace("class='step'", "")
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>LahLah OPC settings for Kopi Kaki Co.</title><style>{CSS}{PRINT_CSS}table{{font-size:11.5px}}</style></head><body><div class='wrap'>"
            f"<div class='cover'><p class='k'>{C.COURSE_CODE} · Day 1 · for the LahLah OPC activities (Scenarios 2, 4 and 5)</p><h1>Kopi Kaki Co. in LahLah OPC: every setting on paper</h1>"
            f"<p class='meta'>Read from LahLah OPC 4.14.0 on 29 December 2026. The sample company fills all of this in for you, except the key.</p></div>"
            "<p class='hook'>Something changed by accident? Find the row, open the page named above it and type the value back in.</p>"
            f"<div class='keep'><h2>Company → AI Providers and Company Setting</h2>{table(('Where', 'Set it to', 'Good to know'), O.SETTINGS)}</div>"
            f"<div class='keep'><h2>Company → Company Profile</h2>{table(('Field', 'Value'), O.COMPANY)}</div>"
            f"<div class='keep'><h2>CEO → CEO Goals</h2><ul>{''.join(f'<li>{e(g)}</li>' for g in O.GOALS)}</ul></div>"
            f"<h2>Workforce → Org Chart, Human and Agent</h2>{table(('Name', 'Kind', 'Role', 'Reports to', 'Team', 'Responsibilities'), O.MEMBERS)}"
            f"<div class='keep'><h2>Workforce → Teams</h2>{table(('Team', 'Structure', 'Lead', 'Members'), O.TEAMS)}</div>"
            f"<div class='keep'><h2>Work → Projects</h2>{table(('Project', 'Goal', 'About'), O.PROJECTS)}</div>"
            f"<div class='keep'><h2>Work → Tasks → Kanban board</h2>{table(('Card', 'Column', 'Assigned to'), O.CARDS)}</div>"
            f"<div class='keep'><h2>Routines → Scheduled Jobs</h2>{table(('Job', 'Agent', 'Runs at', 'Status'), [(j, a_, O._JOB_AT[j], st) for j, a_, st in O.JOBS])}"
            "<p>All three stay off in class. A job that is on spends free requests whenever LahLah OPC is open or running in the background.</p></div>"
            f"<h2>Company → Company Ontology</h2><p>Six pages that every agent reads. These lines are what you check an answer against.</p>{pages}"
            f"<p class='foot'>{e(SYNTH)}<br>{FOOT}</p></div></body></html>")

def opc_page(course_page):
    """prompts/lahlah-opc.html: the four LahLah OPC activities (A to S) on one page, for learners who open one link. Styles and script come from the course page."""
    from labs_v313 import OPC_WIN, OPC_MAC, OR_KEYS
    two = [next(x for x in LABS if x["code"] == c) for c in OPC_CODES]; rel = f"../labs/{two[0]['slug']}"
    style = course_page[course_page.index("<style>"):course_page.index("</style>") + 8]
    script = course_page[course_page.index("<script>"):course_page.index("</script>") + 9]
    pdfs = " ".join(f"<a class='btn' href='../labs/{L['slug']}/LAB-{L['code']}-Instructions.pdf'>{e(L['label'])} (PDF)</a>" for L in two)
    return (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>"
            f"<title>Kopi Kaki Co. in LahLah OPC | {e(C.SHORT_TITLE)}</title>{style}</head><body><main class='wrap' id='top'>"
            f"<p class='k'>{C.COURSE_CODE} · Day 1 · Scenarios 2 to 5 · {sum(L['minutes'] for L in two)} min · {C.VERSION}</p><h1>Run Kopi Kaki Co., open your own company, then make a deal</h1>"
            f"<p class='hook'>Nineteen short steps, A to S. A to E: one agent serves three people. F to J: your own one-person company (PP Task 1). K to O: Kopi Kaki grows and its teams go to work. P to S: two companies, two agents, one deal.</p>"
            f"<div class='pick'><b>Get these first</b><p><a class='btn' href='{OPC_WIN}'>Windows installer</a> <a class='btn' href='{OPC_MAC}'>Mac app</a> <a class='btn' href='{OR_KEYS}'>Free OpenRouter key</a></p>"
            f"<p><b>Print or keep:</b> <a class='btn' href='{rel}/{SHEET}'>Kopi Kaki settings sheet (PDF)</a> {pdfs} <a class='btn' href='{rel}/data/kopi-kaki-workforce.json' download>Backup team file</a></p>"
            f"<p>Jump to <a href='#lab-SC2'>A to E</a> · <a href='#lab-SC3'>F to J</a> · <a href='#lab-SC4'>K to O</a> · <a href='#lab-SC5'>P to S</a></p></div>"
            f"{''.join(section_html(L) for L in two).replace(ONE_PAGE, '')}<p><a href='index.html#lab-SC2'>All course labs and prompts</a></p>"
            f"<p class='foot'>{FOOT}<br>{e(SYNTH)}</p></main><div id='status' role='status' aria-live='polite'></div>{script}</body></html>")

def prompts_page():
    nav = "".join(f"<a href='#lab-{L['code']}'>{e(L['label'])}</a>" for L in LABS)
    picks = ""
    for tp, name in SECTIONS:
        picks += f"<h3>{e(name)}</h3><ul>" + "".join(
            f"<li><a href='#lab-{L['code']}'>{e(L['label'])} · {e(L['title'])}</a> <span class='meta'>· Day {L['day']} · {MIN(L)}</span></li>"
            for L in LABS if L["topic"] == tp) + "</ul>"
    secs = [section_html(L) for L in LABS]
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lab Prompts | {e(C.TITLE)}</title><style>{CSS}
.wrap{{max-width:900px;margin:auto;padding:24px 16px 70px}}nav{{position:sticky;top:0;z-index:2;background:var(--bg);padding:10px 0;border-bottom:1px solid var(--rule);display:flex;gap:6px;flex-wrap:wrap}}
nav a{{padding:7px 12px;border:1.5px solid var(--rule);border-radius:22px;text-decoration:none;font-weight:600;color:var(--ink)}}nav a:hover{{border-color:var(--acc)}}
.pick{{margin:22px 0;padding:16px 20px;border:2px dashed var(--acc);border-radius:12px}}.lab{{padding-top:26px}}.files{{font-size:15px}}
details{{background:var(--panel);border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:12px 0}}summary{{cursor:pointer;font-weight:600}}
.prompt{{background:var(--panel);border:1px solid var(--rule);border-left:4px solid var(--acc);border-radius:10px;margin:0 0 14px;overflow:hidden}}
.prompt header{{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px}}.ptool{{display:block;font-size:13px;color:var(--muted)}}
.prompt pre{{margin:0 14px 12px}}.prompt .exp{{margin:0 14px 12px;font-size:14px}}
.copy{{font:inherit;font-weight:700;padding:8px 18px;min-height:40px;border:0;border-radius:8px;background:var(--acc);color:#fff;cursor:pointer;flex:none}}.copy.done{{background:#3A7D7B}}
.btn{{display:inline-block;margin:4px 6px 4px 0;padding:8px 16px;border-radius:8px;background:#3A7D7B;color:#fff;text-decoration:none;font-weight:700}}
.check{{background:#21201C;color:#E8E5DE;padding:10px 14px;border-radius:10px}}
#status{{position:fixed;bottom:16px;right:16px;background:#21201C;color:#fff;padding:8px 14px;border-radius:8px;opacity:0;transition:opacity .2s}}#status.on{{opacity:1}}
@media(max-width:600px){{nav{{flex-wrap:nowrap;overflow:auto}}nav a{{flex:none}}h1{{font-size:26px}}pre{{font-size:12.5px}}}}
</style></head><body><main class="wrap" id="top">
<p class="k">{C.COURSE_CODE} · {e(C.SHORT_TITLE)} · {C.VERSION}</p><h1>Lab Steps & Copyable Prompts</h1>
<p class="meta">{e(C.TITLE)} — you are the founder of Kopi Kaki Co., a Singapore kopi startup, and AI agents help you start it. First you try five ways people and agents team up; then you hire a CEO assistant, make your first AI employee your own, and run a social media team, a video team and scheduled jobs in LahLah OPC. As a bonus, a micro-drama made with Meta Muse. Every step below has its instructions and a <b>Copy</b> button: copy, paste into the named place, and verify every result.
This page works offline: open <code>prompts/index.html</code> from the downloaded course folder.</p>
<div class="pick"><b>One connected story: start Kopi Kaki Co.</b><p>Day 1: five collaboration scenarios (Meta Muse films the shop's New Year 2027 short and emails it; then <a href="lahlah-opc.html">LahLah OPC</a>: three people share one agent, you open and present a company of your own, Kopi Kaki's teams go to work, and two companies' agents make a deal) → always-on CEO assistant (Meta Muse) → make Mia yours in LahLah OPC (name, avatar, model on your ChatGPT plan, soul.md, system prompt, tools, skills, knowledge base, memory, Telegram) → Mia adds a skill from skills.sh and builds the website → Mia builds the pitch deck.<br>Day 2: multi-agent failure modes → group activity on three agent-team simulators (<a href="https://tertiarycourses.github.io/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents/simulators/">open them</a>) → a Hub & Spoke team of six writes the posts and draws a picture for each → a Kanban team makes the launch video → scheduled jobs draft next week's posts → AI security → bonus: a micro-drama with Meta Muse. Every step is a click or a prompt. Your trainer puts OpenAI's Codex on your laptop before Topic 2, so your ChatGPT plan can run the agents.</p><p><a href="https://www.myskillsfuture.gov.sg/content/portal/en/career-resources/career-resources/education-career-personal-development/redeem-ai-subscription.html">Official SWDA free AI subscription steps</a> · <a href="resources.html">Sources and further reading</a> · <a href="{C.REPO_URL}/archive/refs/heads/main.zip">Download course ZIP</a></p></div>
<nav aria-label="Labs">{nav}</nav>
<div class="pick"><b>How it fits together:</b> Scenarios 2 to 5 are one story in LahLah OPC, steps A to S, so do them in order; Scenario 1 stands alone. Lab 1 uses the trainer-assigned Google account. From the Topic 2 setup on, everything happens in one company folder, <code>kopi-kaki</code> on your Desktop: drag each lab's <code>data/</code> folder into it as you go (Finder or File Explorer), and each lab saves to <code>kopi-kaki/outputs/</code> (website, deck, social, video).{picks}</div>
{''.join(secs)}
<p class="foot">{FOOT}<br>{e(SYNTH)}<br>Powered by <a href="https://www.tertiaryinfotech.com/">Tertiary Infotech Academy Pte Ltd</a></p></main><div id="status" role="status" aria-live="polite"></div>
<script>
function flash(m){{var s=document.getElementById('status');s.textContent=m;s.classList.add('on');setTimeout(function(){{s.classList.remove('on')}},1400)}}
function fallback(t){{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();var ok=false;try{{ok=document.execCommand('copy')}}catch(e){{}}a.remove();return ok}}
document.querySelectorAll('.copy').forEach(function(b){{b.addEventListener('click',function(){{
  var t=b.closest('.prompt').querySelector('pre').innerText;
  var done=function(){{b.textContent='Copied';b.classList.add('done');flash('Copied to clipboard');setTimeout(function(){{b.textContent='Copy';b.classList.remove('done')}},1500)}};
  if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(t).then(done,function(){{if(fallback(t)){{done()}}else{{flash('Copy unavailable: select the text and copy manually')}}}})}}else{{if(fallback(t)){{done()}}else{{flash('Copy unavailable: select the text and copy manually')}}}}
}})}});
</script></body></html>"""
    return page

def labs_index():
    o = [f"# Labs — {C.TITLE}", "",
         "**The story:** you are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup opening its Tiong Bahru flagship on 1 Feb 2027. "
         "AI agents help you start it — three mandatory topics, five short scenario activities, a group activity on three multi-agent simulators and one bonus topic (a micro-drama with Meta Muse), one workspace (a `kopi-kaki` folder on your Desktop).", "",
         "**Copy-ready prompts:** open the [Lab Prompts page](../prompts/index.html) (also online on the course GitHub Page) — pick a lab, click **Copy**. The four LahLah OPC activities also share [one page](../prompts/lahlah-opc.html), with a printable settings sheet.", "",
         "Each folder contains `README.md`, `LAB-<code>-Instructions.pdf` (printable, every step and prompt), `COPY-PROMPTS.txt` and, where the lab needs files, `data/` (mock company files, skills, role files and tools).", ""]
    for tp, name in SECTIONS:
        o += [f"## {name}", "", "| Lab | Title | How agents work | Time | Instructions |", "|---|---|---|---|---|"]
        for L in LABS:
            if L["topic"] == tp:
                o.append(f"| {L['label']} | [{L['title']}]({L['slug']}/README.md) | {L['paradigm']} | {MIN(L)} | [PDF]({L['slug']}/LAB-{L['code']}-Instructions.pdf) |")
        o.append("")
    o += ["## Assessment evidence (Practical Performance)", "- Task 1: ONE screenshot of your own org chart in LahLah OPC, and what your OPC does (Scenario 3 Activity).",
          "- Task 2: TWO screenshots: the website (Activity 2) and the PPT (Activity 3) that your LahLah OPC agent made.",
          "- Task 3: TWO screenshots: the social media post (Activity 4) and the video (Activity 5) that your LahLah OPC teams made.", "",
          "## Conventions", "- Prompts are plain English: paste them into the LahLah OPC chat or the place the step names, never a terminal.",
          "- From the Topic 2 setup on: in the AI assistant press + → Folder… and choose your kopi-kaki folder. An agent opens only what you attach.",
          "- Each of Labs 2 to 5 has an `outputs/` folder with the trainer's own run (website, deck, post, video), made in LahLah OPC. Yours will differ.",
          "- LahLah OPC: use fictional companies only (Kopi Kaki, Harbour Desk and the one you invent), and never put a key in a prompt or a screenshot.",
          "- Nothing public is ever posted or sent without your explicit APPROVE.",
          "- Platforms move fast — if a screen looks different on your version, check the official docs "
          "([LahLah OPC](https://github.com/alfredang/lahlahopc) · [Simulators](https://tertiarycourses.github.io/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents/simulators/) · [Meta AI](https://www.meta.ai/)).", "",
          f"<sub>{FOOT.replace('<b>', '**').replace('</b>', '**')}</sub>", ""]
    return "\n".join(o)

def main():
    tmp_assets = os.path.join(HERE, "brand_assets"); brand_images(tmp_assets)   # cached, overwritten each build
    for L in LABS:
        ld = os.path.join(LABS_DIR, L["slug"])
        os.makedirs(ld, exist_ok=True)
        files = data_pack(L, os.path.join(ld, "data"), tmp_assets)
        shots = [st["img"][0] for st in L["steps"] if st.get("img")]
        if shots:
            os.makedirs(os.path.join(ld, "images"), exist_ok=True)
            for sh in shots: shutil.copy(os.path.join(SHOTS, sh), os.path.join(ld, "images", os.path.basename(sh)))
        data_links = "".join(f"<li><a href=\"{e(f)}\">{e(f)}</a> — {e(describe(f))}</li>" for f in files)
        if files: write(os.path.join(ld,"data","index.html"),f"<!doctype html><html lang=\"en\"><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><title>{L['label']} data files</title><body style=\"font:18px system-ui;max-width:900px;margin:40px auto;padding:20px\"><h1>{L['label']}: Data and tools</h1><p>Download the course ZIP for the full folder structure. These files contain synthetic training data only.</p><ul>{data_links}</ul><a href=\"../../../prompts/index.html#lab-{L['code']}\">Back to lab steps</a></body></html>")
        if L["code"] in ("SC2", "SC4"): to_pdf(settings_html(), os.path.join(ld, SHEET))
        write(os.path.join(ld, "README.md"), readme(L, files))
        write(os.path.join(ld, "COPY-PROMPTS.txt"), copy_prompts(L))
        to_pdf(lab_html(L, files), os.path.join(ld, f"LAB-{L['code']}-Instructions.pdf"))
        print(L["label"], "->", L["slug"], f"({len(files)} data files)")
    write(os.path.join(LABS_DIR, "README.md"), labs_index())
    page = prompts_page()
    write(os.path.join(REPO, "prompts", "index.html"), page)
    write(os.path.join(REPO, "prompts", "lahlah-opc.html"), opc_page(page))
    shutil.copy(os.path.join(tmp_assets, "kopi-kaki-logo.png"), os.path.join(REPO, "courseware", "assets", "logos", "kopi-kaki.png"))
    print("labs/README.md + prompts/index.html written")

if __name__ == "__main__":
    main()
