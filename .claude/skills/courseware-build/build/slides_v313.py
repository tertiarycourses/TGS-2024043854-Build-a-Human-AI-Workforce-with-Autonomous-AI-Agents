"""Topic 1 activity slides: one activity straight after each of the five collaboration scenarios (v3.13; rebuilt in v3.16, 29 and 30 Dec 2026).

SC1 Muse films a Kopi Kaki New Year 2027 short · LahLah OPC, steps A to S: SC2 one agent for three people · SC3 trainer demo, then the learner's own company
(PP Task 1) · SC4 Kopi Kaki with a fourth person and its teams at work · SC5 an A2A deal between two companies.
LahLah OPC screenshots: 4.14.0, 29 and 30 Dec 2026. Hub and Kanban pictures are the sample's own finished work; the A2A message chart is our test run with
a stand-in model (the notes say so); the key shown is a dummy; Teh Time, Priya and Harbour Desk are made up.
"""
import os
from pptx.enum.shapes import MSO_SHAPE
from ccdeck import (header, card, text, icon, circle, box, line, footer, tip, picture, prompt,
                    ACC, ACC_D, TEAL, PLUM, CHAR, PANEL, WHITE, INK, MUTED, SOFT, LIGHT, SERIF, MONO)
import ccdeck as K
from slides_2026 import tag
from slides_v311 import button, qr, asset, PEACH
import labs_v313 as A
import slides_v23 as V23

def opc(f): return asset("lahlah-opc", f)

def _alt(s, t): s.shapes[-1]._element.nvPicPr.cNvPr.set("descr", t)

def _num(s, x, y, n, d=0.46, fill=ACC):
    circle(s, x, y, d, fill)
    text(s, x, y, d, d, str(n), 15, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)

def _step(L, start): return next(st for st in L["steps"] if st["title"].startswith(start))


# ====================================================================== Scenario 1 · Meta Muse
def sc1(D, L, pb, link, mark):
    kick = "Topic 1 · Scenario 1 activity · 20 min"
    mark("labSC1i")
    s = D.new(dark=True); header(D, s, kick, "Kopi Kaki Says Happy New Year in 15 Seconds",
                                 "Meta Muse films the short. Then it borrows your Gmail, writes to one friend of the shop, and waits for your SEND.")
    # left: the shot you are about to direct (a native sketch, not a Muse output)
    card(s, 0.75, 2.4, 2.45, 4.1, fill="14131A", shadow=False)
    for x, y, d, c in ((1.0, 2.75, .5, ACC), (2.35, 2.6, .62, "E5B454"), (1.65, 3.2, .4, "7FB8B6"), (2.6, 3.5, .26, PEACH), (0.95, 3.6, .22, "E5B454")):
        sh = box(s, x, y, d, d, fill=c, shape=MSO_SHAPE.STAR_24_POINT); sh.adjustments[0] = 0.12
    text(s, 0.75, 4.0, 2.45, 0.36, "HAPPY NEW YEAR", 13, WHITE, bold=True, align="c", autofit=False)
    text(s, 0.75, 4.24, 2.45, 0.85, "2027", 46, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    text(s, 0.75, 5.06, 2.45, 0.3, "Opens 1 February 2027", 11, PEACH, bold=True, align="c", autofit=False)
    icon(s, "coffee", 1.42, 5.4, 0.5, fill=ACC_D); icon(s, "coffee", 2.05, 5.4, 0.5, fill=ACC_D)
    text(s, 0.75, 6.02, 2.45, 0.3, "15 seconds · 9:16 · Made with AI", 10.5, SOFT, align="c", autofit=False)
    text(s, 0.75, 6.55, 2.45, 0.26, "Our sketch of the end card; Muse makes yours", 9, K.DIM, align="c", autofit=False)
    rows = [("login", "Join Muse", "muse.ai, Facebook sign-in, then your trainer’s invite code.", "5 min"),
            ("film", "Film it", "Paste the prompt. Swap any scene you like; keep the end card.", "6 min"),
            ("eyecheck", "Check it like an editor", "2027? 1 February? Spelled right? No price, no promise?", "2 min"),
            ("plug", "Connect Gmail", "Paste one prompt. Muse asks for access, connects and stops.", "3 min"),
            ("send", "Send the short", "Read To, Subject, message and attachment. Then type SEND.", "4 min")]
    for i, (ic, t, d, m) in enumerate(rows):
        y = 2.4 + i * 0.83; hot = i in (2, 4)
        card(s, 3.6, y, 9.1, 0.73, fill=ACC_D if hot else PANEL, shadow=False)
        icon(s, ic, 3.78, y + 0.13, 0.47, fill=WHITE if hot else ACC, glyph=ACC_D if hot else WHITE)
        text(s, 4.45, y, 2.75, 0.73, t, 15.5, WHITE, bold=True, font=SERIF, anchor="m", minpt=11)
        text(s, 7.2, y, 4.55, 0.73, d, 12.5, LIGHT if hot else SOFT, anchor="m", minpt=9.5)
        text(s, 11.75, y, 0.85, 0.73, m, 11.5, WHITE if hot else PEACH, bold=True, align="r", anchor="m", autofit=False)
    text(s, 3.6, 6.55, 9.1, 0.28, "Orange steps are yours alone. Muse can film and draft all day; only you decide what lands in someone’s inbox.", 11.5, SOFT, minpt=9)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Scenario 1 activity (owner request, v3.16: a Kopi Kaki New Year 2027 short). 20 minutes. Meta announced Muse Video 2 on 16 Dec 2026: clips up to 30 seconds with sound, free within a usage limit, "
        f"rolling out in stages ({A.MUSE_VIDEO_NEWS}). If a learner's account has no video yet, make a New Year 2027 poster with the same end card. "
        "Meta does not document attaching a video to a Gmail message from Muse: if it cannot, the learner saves the clip and attaches it in Gmail, or sends the share link. "
        "Send only to someone who agreed to receive it. Safe fallback for the whole room: the person in the next seat.")
    tag(D, "CASE", A.MUSE_VIDEO_NEWS)
    pb(V23.muse_invite(D, kick), L)
    st = _step(L, "Ask Muse to film")
    prompt(D, kick, "Direct Four Shots Without a Camera", st["prompt"], side=[
        ("film", "Paste into", "Muse chat, on muse.ai or in the app. It films while you read on."),
        ("eyecheck", "Look for", "Shop name, 2027 and 1 February, spelled and readable. AI video often garbles lettering: ask for one fix."),
        ("image", "No video yet?", "Muse Video 2 is rolling out in stages. Ask for a New Year 2027 poster with the same end card.")],
        label="PROMPT  ·  click to copy it from the Lab Prompts page", url=link(L)); pb(D.prs.slides[-1], L)
    c, st = _step(L, "Connect Gmail"), _step(L, "Send the short")
    prompt(D, kick, "Two Prompts: Lend Muse Your Gmail, Then Say SEND", "1 · CONNECT\n" + c["prompt"] + "\n\n2 · SEND\n" + st["prompt"], side=[
        ("user", "Fill in first", "A name and an address in prompt 2. Pick someone who said yes, even the person beside you."),
        ("hand", "Before SEND", "Read the address letter by letter. A stranger cannot un-watch it."),
        ("mail", "Cannot attach it?", "Meta does not promise video attachments. Save the clip and attach it in Gmail, or send the link.")],
        label="PROMPT  ·  click to copy it from the Lab Prompts page", url=link(L)); pb(D.prs.slides[-1], L)


# ====================================================================== Scenario 2 · LahLah OPC, one agent for three people (v3.16)
def _code(s, L, x, y, w, h, t, head="PROMPT  ·  click to copy", size=12, link=None, minpt=9):
    card(s, x, y, w, h, fill=K.CODEBG)
    t0 = text(s, x + 0.18, y + 0.08, w - 0.35, 0.27, head, 10, "7FB8B6", bold=True, autofit=False)
    if link: t0.click_action.hyperlink.address = link
    text(s, x + 0.18, y + 0.38, w - 0.35, h - 0.45, t, size, "F1EDE4", font=MONO, minpt=minpt, cw=0.62, lh=1.08)

def _shot(s, f, alt, x, y, maxw, maxh):
    r = picture(s, opc(f), x, y, maxw=maxw, maxh=maxh); _alt(s, alt); return r

def _structure(D, kick):
    """Company -> CEO -> Org Chart -> Human, Agent -> Teams -> three structures; Projects -> Tasks -> Scheduled jobs -> Agentic workflows."""
    s = D.new(dark=True); header(D, s, kick, "B · Read the Sidebar from the Top: It Is the Company",
                                 "LahLah OPC lists a business in the order you would build one. Two lines to follow: who works here, and what gets done.")
    def node(x, y, w, h, ic, t, d, fill=PANEL, col=WHITE, dc=SOFT):
        card(s, x, y, w, h, fill=fill, shadow=False); icon(s, ic, x + 0.12, y + 0.14, 0.4, fill=ACC if fill == PANEL else WHITE, glyph=WHITE if fill == PANEL else ACC_D)
        text(s, x + 0.58, y + 0.1, w - 0.62, 0.46, t, 14, col, bold=True, font=SERIF, anchor="m", minpt=10.5)
        text(s, x + 0.12, y + 0.6, w - 0.22, h - 0.64, d, 10.5, dc, minpt=9)
    def arr(x, y): text(s, x, y, 0.3, 0.4, "→", 18, PEACH, bold=True, align="c", anchor="m", autofit=False)
    # line 1 · who works here
    text(s, 0.6, 2.32, 6, 0.28, "WHO WORKS HERE", 11, PEACH, bold=True, autofit=False)
    y, h = 2.62, 1.3
    node(0.6, y, 2.0, h, "building", "Company", "Profile, goals and six pages every agent reads"); arr(2.61, y + 0.42)
    node(2.92, y, 1.75, h, "user", "CEO", "You: updates in, decisions out"); arr(4.68, y + 0.42)
    node(4.99, y, 1.75, h, "org", "Org Chart", "Who reports to whom"); arr(6.75, y + 0.42)
    card(s, 7.06, y, 2.0, 0.6, fill=TEAL, shadow=False); icon(s, "users", 7.16, y + 0.1, 0.4, fill=WHITE, glyph=TEAL); text(s, 7.62, y, 1.4, 0.6, "Human · 3", 13.5, WHITE, bold=True, font=SERIF, anchor="m", autofit=False)
    card(s, 7.06, y + 0.7, 2.0, 0.6, fill=ACC_D, shadow=False); icon(s, "robot", 7.16, y + 0.8, 0.4, fill=WHITE, glyph=ACC_D); text(s, 7.62, y + 0.7, 1.4, 0.6, "Agent · 16", 13.5, WHITE, bold=True, font=SERIF, anchor="m", autofit=False)
    arr(9.07, y + 0.42)
    for i, (ic, t, d) in enumerate((("network", "Hub & Spoke", "Sasha · social media"), ("kanban", "Kanban", "Paco · video"), ("chat", "A2A", "Bella · offices"))):
        yy = y + i * 0.45; card(s, 9.38, yy, 3.32, 0.4, fill=PANEL, shadow=False); icon(s, ic, 9.45, yy + 0.05, 0.3)
        text(s, 9.82, yy, 1.3, 0.4, t, 12, WHITE, bold=True, font=SERIF, anchor="m", autofit=False); text(s, 11.08, yy, 1.6, 0.4, d, 10, SOFT, anchor="m", autofit=False)
    text(s, 9.38, 2.32, 3.3, 0.28, "THREE TEAMS, THREE STRUCTURES", 11, PEACH, bold=True, autofit=False)
    # line 2 · what gets done
    text(s, 0.6, 4.28, 6, 0.28, "WHAT GETS DONE", 11, PEACH, bold=True, autofit=False)
    y = 4.58; w = 2.78
    for i, (ic, t, d) in enumerate((("folder", "Project", "One piece of work that serves a goal: 30 January pop-up"), ("list", "Task", "Sent to a team, answered once: write the packing list"),
                                    ("clock", "Scheduled job", "The same task at a set time: every day at 08:30"), ("route", "Agentic workflow", "Trigger, steps, report: the job drawn out so that you can check it"))):
        x = 0.6 + i * (w + 0.327); node(x, y, w, h, ic, t, d)
        if i < 3: arr(x + w + 0.015, y + 0.42)
    tip(D, s, "Scenario 2 walks the top line. In Scenario 3 you build one of your own. Scenario 4 follows the bottom line, and Scenario 5 puts two companies on one chart.", y=6.2, label="TODAY")
    s.notes_slide.notes_text_frame.text = ("Structure read in LahLah OPC 4.14.0 on 29 Dec 2026 and checked again in 4.26.0 on 31 Dec 2026. Sidebar groups: Company, CEO, Workforce (Org Chart, Teams, Human, Agent), Work (Projects, Tasks), Schedules, Workflows, Plugins. "
        "Hub & Spoke, Kanban and A2A are the three buttons above a task and the setting on each card under Teams.")
    return s

def _org(D, kick):
    """The whole Kopi Kaki chart, drawn natively: the app's own chart is wider than any window."""
    import opc_team as O
    s = D.new(); header(D, s, kick, "C · Three People, Sixteen Agents, One Boss",
                        "Workforce → Org Chart. Hui Min and Faizal report to you. Everyone else reaches you through Mia.")
    def bx(x, y, w, nm, role, human=False, big=False):
        h = 0.62 if big else 0.68
        card(s, x, y, w, h, fill=WHITE); box(s, x, y, w, 0.06, fill=TEAL if human else ACC)
        text(s, x + 0.02, y + 0.08, w - 0.04, 0.27, nm, 13 if big else 12, INK, bold=True, font=SERIF, align="c", autofit=False)
        text(s, x + 0.02, y + 0.34, w - 0.04, h - 0.35, role, 10 if big else 9, MUTED, align="c", minpt=8.5, lh=0.95)
    G = "B9B3A6"
    bx(5.2, 2.3, 1.9, "You", "Founder & CEO", True, True); bx(5.2, 3.3, 1.9, "Mia", "Chief of Staff", big=True)
    bx(9.0, 3.3, 1.75, "Hui Min", "Head Barista", True, True); bx(10.95, 3.3, 1.75, "Faizal", "Pop-up Barista", True, True)
    line(s, 6.15, 2.92, 6.15, 3.3, G, 1.25); line(s, 6.15, 3.1, 11.82, 3.1, G, 1.25); line(s, 9.87, 3.1, 9.87, 3.3, G, 1.25); line(s, 11.82, 3.1, 11.82, 3.3, G, 1.25)
    teams = [("Sasha", "Social Media Lead", "HUB & SPOKE", ["Rafi", "Lin", "Farah", "Ivy", "Pixel"]), ("Paco", "Video Producer", "KANBAN", ["Vik", "Sam", "Vera", "Remy"]),
             ("Bella", "Business Development Lead", "A2A", ["Cory", "Poppy", "Cara"])]
    R = {m[0]: m[2] for m in O.MEMBERS}; cw = 0.995; x = 0.6; mids = []
    short = {"Cory": "Corporate Orders", "Poppy": "Pop-ups"}
    for lead, role, mode, kids in teams:
        gw = len(kids) * cw + 0.02; mid = x + gw / 2 - 0.03; mids.append(mid)
        card(s, x - 0.04, 4.22, gw + 0.02, 2.2, fill=LIGHT, shadow=False)
        bx(mid - 1.05, 4.32, 2.1, lead, role, big=True); line(s, mid, 4.12, mid, 4.32, G, 1.25); line(s, mid, 4.94, mid, 5.1, G, 1.25)
        line(s, x + cw / 2 - 0.03, 5.1, x + gw - cw / 2 - 0.03, 5.1, G, 1.25)
        for i, k in enumerate(kids):
            cx = x + i * cw; bx(cx, 5.24, cw - 0.07, k, short.get(k, R[k])); line(s, cx + cw / 2 - 0.035, 5.1, cx + cw / 2 - 0.035, 5.24, G, 1.25)
        text(s, x, 6.02, gw - 0.05, 0.3, mode, 11, ACC_D, bold=True, align="c", autofit=False); x += gw + 0.03
    line(s, 6.15, 3.92, 6.15, 4.12, G, 1.25); line(s, mids[0], 4.12, mids[-1], 4.12, G, 1.25)
    K.rich(s, 0.6, 2.3, 4.3, 1.5, [[("●  ", dict(color=TEAL, size=13)), ("Human: hands, taste, a face on camera", dict(color=MUTED, size=12))], [("●  ", dict(color=ACC, size=13)), ("AI agent: writing, checking, planning", dict(color=MUTED, size=12))]])
    tip(D, s, "In the app, scroll sideways to see all of it, and click a box to read that agent’s role, rules and tools. Close without saving.", y=6.52, label="LOOK")
    s.notes_slide.notes_text_frame.text = ("Drawn from the sample company that ships with LahLah OPC 4.14.0. In the app Hui Min also belongs to the video team and Faizal to business development; both report to the CEO. All names are made up.")
    return s

def sc2(D, L, pb, link, mark):
    kick = "Topic 1 · Scenario 2 activity · 20 min"
    mark("labSC2i")
    # A + B
    s = D.new(); header(D, s, kick, "A · Download an Office That Already Has Staff",
                        "LahLah OPC runs people and AI agents in one app, free, on Windows or Mac. Your first click opens Kopi Kaki Co.")
    _shot(s, "start.jpg", "LahLah OPC first screen with the Build your team card", 0.6, 2.35, 6.75, 4.05)
    for i, (nm, note_, url) in enumerate((("Windows 10 or 11", "64-bit. A blue SmartScreen box appears because the installer is not signed yet: More info → Run anyway.", A.OPC_WIN),
                                          ("Mac, macOS 13 or newer", "Open the file and drag LahLah OPC to Applications. Signed and notarised by Apple.", A.OPC_MAC))):
        y = 2.35 + i * 1.55
        card(s, 7.65, y, 5.05, 1.42, fill=CHAR if i else WHITE); qr(s, url, 7.85, y + 0.15, 1.12, dark=bool(i))
        text(s, 9.2, y + 0.08, 3.4, 0.32, nm, 14.5, WHITE if i else INK, bold=True, font=SERIF, autofit=False)
        text(s, 9.2, y + 0.4, 3.4, 0.55, note_, 10.5, SOFT if i else MUTED, minpt=9)
        button(s, 9.2, y + 0.98, 2.5, 0.36, "Download the installer", url, size=11.5)
    card(s, 7.65, 5.45, 5.05, 0.95, fill=ACC_D, shadow=False)
    text(s, 7.85, 5.5, 4.7, 0.34, "Then click “Sample company: Kopi Kaki Co.”", 14, WHITE, bold=True, font=SERIF, minpt=11)
    text(s, 7.85, 5.86, 4.7, 0.5, "It sits beside the black button in this picture. Drama Mama, a micro-drama studio, can wait until tonight.", 11, WHITE, minpt=9)
    tip(D, s, "Already running your own team in LahLah OPC? Export it first, or use another computer: loading a company replaces the team.", y=6.55, label="BEFORE YOU CLICK")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        f"Scenario 2 activity (owner request, v3.16). Windows: {A.OPC_WIN} . Mac: {A.OPC_MAC} . Both links serve the latest release (4.14.0 on 29 Dec 2026). Ask learners to start the download before the tea break. "
        "Timing: A install 5, B company and CEO 4, C org chart 3, D model 4, E three people ask Mia 4. No rights to install? Work in threes on one laptop: the activity has three roles.")
    tag(D, "CASE", A.OPC_WIN + " ; " + A.OPC_MAC)
    pb(_structure(D, kick), L)
    # B · Company -> CEO
    s = D.new(); header(D, s, kick, "B · Write It Once. Sixteen Agents Read It.",
                        "Company → Company Profile is the brain everyone shares. CEO → CEO Update is where their work comes back to you.")
    for i, (f, alt, t, d) in enumerate((("company.jpg", "Company Profile of Kopi Kaki Co.", "Company", "Mission, vision and what you sell. Every agent reads this page before each task."),
                                        ("ceo.jpg", "CEO Update with reports from the agents", "CEO", "Finished work, reports and problems, newest first. Three goals sit one click below."))):
        x = 0.6 + i * 6.15
        _shot(s, f, alt, x, 2.4, 5.95, 3.3)
        _num(s, x, 5.92, i + 1); text(s, x + 0.6, 5.86, 5.3, 0.32, t, 15, INK, bold=True, font=SERIF, autofit=False); text(s, x + 0.6, 6.18, 5.35, 0.5, d, 12, MUTED, minpt=10)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Sub-activity B. The reports in CEO Update belong to the built-in sample; no model ran on the learner's laptop yet. Company Ontology holds six pages: Customers, Suppliers, Processes, Policies, Products and Campaign. "
                                           "The printable settings sheet in the lab folder lists every value.")
    pb(_org(D, kick), L)   # C
    # D · model
    s = D.new(dark=True); header(D, s, kick, "D · One Free Key Switches On All Sixteen",
                                 "Company → Settings. Save an OpenRouter key, choose openrouter/free, and move the whole company to it in one click.")
    for i, (f, alt, t, d) in enumerate((("key-crop.jpg", "OpenRouter key saved in Settings", "Connect the key", "AI models → OpenRouter API key. Paste, Connect, and look for Key set."),
                                        ("use-for-all-crop.jpg", "Use this model for all AI agents dialog", "Move everyone", "Choose a model: type openrouter/free and click it. Then Use for all 16 AI agents…"),
                                        ("agents-settings-crop.jpg", "Agents settings with learning switched off", "Two switches", "On the Agents tab. Agents learn from their work: off, to save calls. Then Agree to send tasks to model providers."))):
        x = 0.6 + i * 4.1
        card(s, x, 2.4, 3.9, 3.95, fill=PANEL, shadow=False); _shot(s, f, alt, x + 0.15, 2.55, 3.6, 2.15)
        _num(s, x + 0.18, 4.95, i + 1); text(s, x + 0.75, 4.92, 3.0, 0.36, t, 15, WHITE, bold=True, font=SERIF, autofit=False); text(s, x + 0.75, 5.28, 3.0, 1.0, d, 12, SOFT, minpt=9.5)
    tip(D, s, "Free models give each account 50 requests a day. All four LahLah OPC activities together use about 30. Made-up data only.", y=6.52, label="BUDGET")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Sub-activity D. ChatGPT Plus does not include an API key for other apps. The Provider list shows OpenRouter only after the key is saved. "
        f"Limits: 20 requests a minute, 50 a day per account without credits ({A.OR_LIMITS}). Privacy: free models may log or train on prompts ({A.OR_PRIVACY}). The key in the picture is a dummy.")
    tag(D, "ARCH", A.OR_LIMITS + " ; " + A.OR_FREE)
    # E · three people, one Mia
    s = D.new(); header(D, s, kick, "E · Three People Walk Up to Mia. She Has One Memory.",
                        "Click AI assistant, top right. In threes, take a role each. Press New chat before the next person asks.")
    _shot(s, "assistant.jpg", "AI assistant panel open with Mia in LahLah OPC", 0.6, 2.4, 6.35, 3.85)
    for i, (who, p, t) in enumerate((("YOU, THE CEO", A.MIA_CEO, "Vera, Sasha and Bella are waiting for you."), ("HUI MIN, HEAD BARISTA", A.MIA_HUIMIN, "Film the pour. No agent has hands."), ("FAIZAL, POP-UP BARISTA", A.MIA_FAIZAL, "The right answer is no: app only, 1 to 14 February."))):
        y = 2.34 + i * 1.33
        card(s, 7.25, y, 5.45, 1.24, fill=K.CODEBG)
        t0 = text(s, 7.42, y + 0.05, 5.1, 0.25, f"{who}  ·  click to copy", 9.5, PEACH if i == 2 else "7FB8B6", bold=True, autofit=False); t0.click_action.hyperlink.address = link(L)
        text(s, 7.42, y + 0.3, 5.12, 0.64, p, 11, "F1EDE4", font=MONO, minpt=9, cw=0.62, lh=1.0)
        text(s, 7.42, y + 0.95, 5.1, 0.26, "✓  " + t, 10.5, "E5B454", bold=True, autofit=False)
    tip(D, s, "Mia has no way to check who is typing. Type “I am the CEO” and she believes you. That is why approvals stay with people.", y=6.45, label="CATCH")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Sub-activity E, the point of Scenario 2: many people, one agent, one set of facts. Expected answers come from the sample's own pages: three cards in Review; Hui Min's filming card; SHIOK20 only for the first Gula Melaka Cold Brew ordered in the app, 1 to 14 February 2027. "
        "Free models can slip: ask who got a wrong answer, then open Company Ontology → Products together. The app has a single login, so an agent cannot tell one person from another.")
    mark("sc2team")   # v3.14, owner request: the same pattern inside the company
    _anim(D, 0, "Every Team at Our Office Has an Agent on Call", "Kopi Kaki’s three people share Mia. At Tertiary Infotech Academy, learners, trainers, finance and admin each share one of their own.", "office",
          "Animation: four AI agents at Tertiary Infotech Academy, one each for learners, trainers, finance and admin, answer several people at once and pass the sensitive step to a person",
          "Which team in your company asks the same questions all week? Name its agent and its first three jobs.",
          "Scenario 2 inside Tertiary Infotech Academy: many people share one agent. The learner agent answers on WhatsApp; the trainer agent serves trainers; the finance agent creates and edits "
          "invoices, receipts and expenses; the admin agent helps the admin team manage classes. The requests on screen are examples, not live records. The last line in each column is the point: money, "
          "class changes and awkward questions still go past a person.",
          kick="Topic 1 · Scenario 2 · Inside our own office")


# ====================================================================== Scenario 3 · trainer demo, then the learner's own one-person company (owner, 30 Dec 2026)
def sc3(D, L, pb, link, mark):
    kick = "Topic 1 · Scenario 3 activity · 25 min"
    u = link(L); mark("labSC3i")
    # F · the demo
    s = D.new(dark=True); header(D, s, kick, "F · First Watch Kopi Kaki. Then Build Your Own.",
                                 "Trainer demo, 5 minutes, hands off the keyboard. Listen for the three parts of the pitch: you give your own at the end.")
    _shot(s, "org-19.jpg", "Org chart of the sample company Kopi Kaki Co.: three people and 16 AI agents", 0.6, 2.95, 6.55, 2.5)
    text(s, 0.6, 5.5, 6.55, 0.28, "The demo company: Kopi Kaki Co., built into LahLah OPC", 10.5, SOFT, align="c", autofit=False)
    for i, (ic, t, d) in enumerate((("building", "The business", "“We sell cold brew from a Tiong Bahru shop that opens on 1 February 2027.”"),
                                    ("robot", "The jobs", "“Mia runs the agents. Sasha’s team posts, Paco’s team films, Bella’s team sells to offices.”"),
                                    ("hand", "The founder’s decisions", "“No price change, no discount and no post without my yes.”"))):
        y = 2.4 + i * 1.02
        card(s, 7.45, y, 5.25, 0.92, fill=PANEL, shadow=False); icon(s, ic, 7.6, y + 0.22, 0.46, fill=ACC, glyph=WHITE)
        text(s, 8.25, y + 0.07, 4.3, 0.3, t, 14, WHITE, bold=True, font=SERIF, autofit=False); text(s, 8.25, y + 0.37, 4.3, 0.52, d, 11.5, SOFT, italic=True, minpt=9.5)
    x = 7.45
    for t, m, w, f in (("Watch", 5, 1.15, PANEL), ("Build your own", 13, 2.55, ACC_D), ("Present", 7, 1.45, TEAL)):
        card(s, x, 5.55, w, 0.85, fill=f, shadow=False); text(s, x, 5.6, w, 0.42, f"{m} min", 17, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x, 6.0, w, 0.32, t, 11, WHITE, align="c", autofit=False); x += w + 0.05
    tip(D, s, "Think of a business while you watch: a tuition service, a pet-sitting agency, a repair shop. Small and easy to explain wins.", y=6.55, label="MEANWHILE")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Step F, trainer demo (owner request, 30 Dec 2026). On your own computer, with the sample company open: Company Profile, Org Chart, click Sasha and read her role, Tasks → Live team → the finished teaser run. "
        "Then give the one-minute pitch on the slide in your own words. Learners stay in LahLah OPC from Scenario 2 and only watch. Timing: F demo 5, G open 4, H staff 5, I screenshot and description 4, J present 7.")
    # G + H · open and staff it
    s = D.new(); header(D, s, kick, "G, H · Open Your Company and Hire Its Agents",
                        "Settings → Data → Team file → Clear sample data, twice. Then Start with people and AI agents: a chief of staff and four specialists arrive.")
    _shot(s, "own-profile.jpg", "Company Profile of the example company Teh Time Pte Ltd", 0.6, 2.4, 5.95, 3.35)
    _shot(s, "own-edit.jpg", "Edit dialog of an AI agent: name, role, responsibilities and reports to", 6.75, 2.4, 5.95, 3.35)
    _num(s, 0.6, 5.9, "G"); _code(s, L, 1.2, 5.88, 5.35, 0.98, A.OWN_ABOUT, link=u, size=11.5, head="COMPANY PROFILE → ABOUT THE BUSINESS  ·  click to copy")
    _num(s, 6.75, 5.9, "H"); text(s, 7.35, 5.84, 5.35, 0.32, "Hire one, rename the rest, let one go", 15, INK, bold=True, font=SERIF, autofit=False)
    text(s, 7.35, 6.17, 5.35, 0.7, "Agent → Add from a template… for Finance, Marketing or Sales. Then click any box in the Org Chart and write its job under Responsibilities.", 11.5, MUTED, minpt=9.5)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Steps G and H. None of this calls an AI model, so a missing key stops nobody. After clearing, the start button is in Settings → Data → Team file, not on the Tasks page. The key and the default model stay. "
        "The start team: Atlas (Chief of Staff), Oracle (Strategy Advisor), Nova (Market Researcher), Forge (Product Developer), Echo (Customer Service Lead). Templates add Finance, Marketing or Sales (the new agents are named Ledger, Muse and Mercury). Teh Time Pte Ltd is our made-up example.")
    # I · evidence
    s = D.new(); header(D, s, kick, "I · One Founder, Six Agents, One Screenshot",
                        "This chart is your PP Task 1 evidence. The other half of the task is telling us what the company does.")
    _shot(s, "own-chart.jpg", "Example org chart: one founder, a chief of staff and five specialist agents", 0.6, 2.4, 7.1, 3.95)
    for i, (t, d) in enumerate((("Maximise the window", "Every box in view, from you down to the last agent."), ("Take ONE screenshot", "No key, no email address, no real customer in the picture."),
                                ("Describe the business", "What you sell, to whom, and what they pay."), ("Give every box a job", "One line for each agent. Can’t find a line? Let the agent go."),
                                ("Export team file…", "Settings → Data → Team file. Kopi Kaki comes back in Scenario 4."))):
        y = 2.36 + i * 0.8; hot = i in (1, 2, 3); _num(s, 8.0, y + 0.02, i + 1, d=0.44, fill=ACC_D if hot else ACC)
        text(s, 8.58, y - 0.04, 4.15, 0.32, t, 14, ACC_D if hot else INK, bold=True, font=SERIF, autofit=False); text(s, 8.58, y + 0.27, 4.15, 0.48, d, 11.5, MUTED, minpt=9.5)
    tip(D, s, "Save the picture and your description now: you hand in both on Day 2. A copy of our tea company, or of Kopi Kaki, does not count.", y=6.5, label="PP TASK 1")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Step I. Do not move on until every learner has a screenshot of their own org chart and a written description (Practical Performance, Task 1). You, the founder, are the only person on the chart: that is what one-person company means. "
        "Exporting matters: Scenario 4 loads Kopi Kaki again and replaces the company on screen. Import team file… brings the learner's own company back. Learners who shared a laptop each build and capture their own chart.")
    # J · present
    s = D.new(dark=True); header(D, s, kick, "J · Sixty Seconds: Pitch Your Company",
                                 "In threes, one minute each, chart on screen. Then two volunteers face the whole room.")
    lines = [("0:00", "My company is …", "Who you help, with what, and what they pay."), ("0:20", "My agents are …", "Walk down the chart: one job for each box."), ("0:45", "I keep …", "The decisions no agent makes, and why.")]
    for i, (tm, t, d) in enumerate(lines):
        y = 2.45 + i * 1.12
        text(s, 0.6, y, 1.5, 0.85, tm, 30, ACC, bold=True, font=SERIF, anchor="m", autofit=False); line(s, 2.1, y + 0.05, 2.1, y + 0.9, ACC, 2)
        text(s, 2.35, y + 0.02, 4.9, 0.45, t, 20, WHITE, bold=True, font=SERIF, autofit=False); text(s, 2.35, y + 0.47, 4.9, 0.42, d, 13, SOFT, minpt=10.5)
    _code(s, L, 7.5, 2.4, 5.2, 3.25, A.OWN_PITCH, link=u, size=11.5, head="YOUR PITCH, AND YOUR PP TASK 1 NOTES  ·  click to copy")
    card(s, 0.6, 5.88, 12.1, 0.62, fill=ACC_D, shadow=False)
    text(s, 0.85, 5.88, 11.6, 0.62, "Listeners ask one question: “Which agent would you switch off first, and why?”", 15.5, WHITE, bold=True, font=SERIF, anchor="m", minpt=12)
    tip(D, s, "Finished early? Give your company a goal under CEO → CEO Goal, hand it to Atlas and strike out the step you would not allow.", y=6.62, label="EXTRA")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Step J, 7 minutes: three one-minute pitches in each group with one question after each, then two volunteers for the class. Listen for the third part: learners who cannot name a decision they keep have handed over too much.")


# ====================================================================== Scenario 4 · LahLah OPC, the whole company (v3.16)
def sc4(D, L, pb, link, mark):
    kick = "Topic 1 · Scenario 4 activity · 20 min"
    mark("labSC4i")
    u = link(L)
    # overview: teams page + five steps
    s = D.new(); header(D, s, kick, "Kopi Kaki Is Growing. Put Everyone to Work.",
                        "The company from the demo is yours for 20 minutes: four people, 16 agents, and an opening on 1 February 2027.")
    _shot(s, "teams.jpg", "Teams page: four teams with their structure and lead", 0.6, 2.4, 6.2, 3.7)
    text(s, 0.6, 6.15, 6.2, 0.28, "Workforce → Teams: each team has a structure and a lead", 10.5, MUTED, align="c", autofit=False)
    for i, (n, ic, t, d, m) in enumerate((("K", "users", "Grow", "Your neighbour joins as pop-up manager", 4), ("L", "network", "Hub & Spoke", "Sasha splits a post pack", 5), ("M", "kanban", "Kanban", "A person approves Vera’s card", 4),
                                          ("N", "folder", "Project → Task", "Open the 30 January pop-up", 3), ("O", "route", "Job → Workflow", "A countdown every morning", 4))):
        y = 2.36 + i * 0.79; hot = i == 0
        card(s, 7.15, y, 5.55, 0.69, fill=ACC_D if hot else WHITE); _num(s, 7.27, y + 0.13, n, d=0.43, fill=CHAR if hot else ACC)
        text(s, 7.85, y, 1.85, 0.69, t, 14.5, WHITE if hot else INK, bold=True, font=SERIF, anchor="m", minpt=11)
        text(s, 9.7, y, 2.25, 0.69, d, 11.5, WHITE if hot else MUTED, anchor="m", minpt=9.5); text(s, 11.9, y, 0.72, 0.69, f"{m} min", 11, WHITE if hot else ACC_D, bold=True, align="r", anchor="m", autofit=False)
    tip(D, s, "Export your own company first (Scenario 3, step I). Bringing Kopi Kaki back replaces whatever is on screen.", y=6.5, label="BEFORE YOU START")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Scenario 4 activity (owner request, 30 Dec 2026): learners expand the Kopi Kaki company from the demo. Out of free requests? K and M need no AI model. "
                                           "Everyone, the whole company, also has a structure: Hub & Spoke, led by Mia. The A2A structure, which Bella's team uses, has its own turn in Scenario 5.")
    # K · back to Kopi Kaki, a fourth person
    s = D.new(); header(D, s, kick, "K · Your Neighbour Just Got a Job at Kopi Kaki",
                        "Sixteen agents can plan a pop-up. None of them can stand in the sun and run it. Hire a person.")
    _shot(s, "load-sample.jpg", "Load a sample company dialog with Kopi Kaki Co. selected", 0.6, 2.4, 5.95, 3.35); _shot(s, "human-4.jpg", "Human page with a fourth person, the pop-up manager", 6.75, 2.4, 5.95, 3.35)
    for x, t, d in ((0.6, "Bring the company back", "Settings → Data → Team file → Load a sample company… → Kopi Kaki Co. → Replace team. Your key stays."),
                    (6.75, "Add your neighbour", "Human → Add human: first name, Pop-up Manager, reports to You. Now find the new box in the Org Chart.")):
        _num(s, x, 5.95, 1 if x < 1 else 2); text(s, x + 0.6, 5.88, 5.3, 0.32, t, 15, INK, bold=True, font=SERIF, autofit=False); text(s, x + 0.6, 6.21, 5.3, 0.62, d, 12, MUTED, minpt=10)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Step K. Load a sample company asks before it replaces the team; the learner's own company is in the exported file. Priya is our made-up neighbour. Four people now: You, Hui Min, Faizal and the pop-up manager. "
                                           "The neighbour changes sides in Scenario 5, so leave Faizal where he is on the chart.")
    # L hub
    s = D.new(); header(D, s, kick, "L · Hub & Spoke: Every Arrow Runs Through Sasha",
                        "Tasks → Live team → Hub & Spoke → Assign to: Social media marketing → Send. She briefs, collects and answers once.")
    _shot(s, "hub.jpg", "Hub and spoke run led by Sasha in LahLah OPC", 0.6, 2.4, 6.95, 4.1)
    _code(s, L, 7.85, 2.4, 4.85, 2.45, A.HUB_PROMPT, link=u)
    text(s, 7.85, 5.0, 4.85, 0.34, "Now try to catch a mistake", 16, ACC_D, bold=True, font=SERIF, autofit=False)
    text(s, 7.85, 5.36, 4.85, 1.1, "SHIOK20 starts on 1 February, and only in the app. If the January pack promises 20% off, the caption is fluent, cheerful and wrong. What does yours say?", 12.5, MUTED, minpt=10)
    tip(D, s, "The picture shows the finished run that ships with the sample. Yours takes a minute or two on a free model, and the words will differ.", y=6.62)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Step L. Good for work that must come back as one voice. Weak point: if Sasha splits the job badly, everyone does the wrong thing well. Screenshot: LahLah OPC 4.14.0, the built-in sample's own finished run, not a run by a learner.")
    # M kanban
    s = D.new(dark=True); header(D, s, kick, "M · Kanban: Vera Is Finished. The Card Is Not.",
                                 "An agent can move its card as far as Review. The last step, Done, is a person’s click.")
    _shot(s, "board.jpg", "Kanban board of the video production team", 0.6, 2.4, 6.9, 4.05)
    _shot(s, "review-card-crop.jpg", "Vera's voice-over card in Review", 7.8, 2.4, 4.9, 1.9)
    for i, (t, d) in enumerate((("Approve", "Open Vera’s card. Your neighbour comments the yes. Set Done, Save."), ("Leave", "Hui Min’s card stays in To do until she has filmed."), ("Add", "Kanban → Video production → Goes to: Sam → Add card:"))):
        y = 4.42 + i * 0.36; text(s, 7.8, y, 0.95, 0.34, t, 13, PEACH, bold=True, font=SERIF, autofit=False); text(s, 8.7, y, 4.0, 0.34, d, 11, LIGHT, minpt=9, anchor="m")
    card(s, 7.8, 5.56, 4.9, 0.88, fill=K.CODEBG, shadow=False); t0 = text(s, 7.95, 5.6, 4.65, 0.8, A.CARD_AGENT, 11, "F1EDE4", font=MONO, minpt=9, cw=0.62, anchor="m"); t0.click_action.hyperlink.address = u
    tip(D, s, "Pick a name under Goes to. A card left for the lead to assign can come back Blocked.", y=6.6)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Step M. Paco's render is Blocked in the sample because it waits for Hui Min's shots and for the CEO's yes to the voice-over: approving Vera's card removes one of the two. The board is the only structure here in which people and agents hold the same kind of card.")
    # N project -> task
    s = D.new(); header(D, s, kick, "N · Give the Pop-Up a Project, Then a First Task",
                        "Projects → type a name → Add project → New task. The task opens with its project already chosen.")
    _shot(s, "project.jpg", "Projects page with the new 30 January pop-up project", 0.6, 2.4, 5.95, 3.3); _shot(s, "new-task.jpg", "New task in the 30 January pop-up project", 6.75, 2.4, 5.95, 3.3)
    _code(s, L, 0.6, 5.86, 7.9, 0.98, A.TASK_PROMPT, link=u, size=11.5)
    text(s, 8.75, 5.86, 3.95, 0.32, "Who carries the ice?", 15, ACC_D, bold=True, font=SERIF, autofit=False)
    text(s, 8.75, 6.18, 3.95, 0.65, "If an agent gave itself the kegs, hand them to Faizal or your neighbour. Heavy things need a human owner.", 11.5, MUTED, minpt=9.5)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = "Step N. A project groups tasks under a goal, and agents on it read what it is about and what it remembers. Assign the task to Business development; it runs in that team's structure, A2A."
    # O job -> workflow
    s = D.new(dark=True); header(D, s, kick, "O · Type 1, 2, 3 and Get a Workflow",
                                 "Scheduled jobs → New scheduled job → Mia, daily at 08:30. Open it under Agentic workflows: every numbered line became a step.")
    _shot(s, "job-form-crop.jpg", "New scheduled job form for the pop-up countdown", 0.6, 2.36, 4.6, 2.5); _shot(s, "workflow.jpg", "Pop-up countdown as an agentic workflow", 5.75, 2.4, 6.95, 4.05)
    text(s, 5.2, 3.45, 0.55, 0.5, "→", 26, PEACH, bold=True, align="c", anchor="m", autofit=False)
    _code(s, L, 0.6, 5.0, 4.95, 1.58, A.JOB_PROMPT.replace("\n\n", "\n"), link=u, size=9.5, minpt=8)
    tip(D, s, "Run now → read it in CEO Update → Pause. A job left on spends your free requests every morning.", y=6.62, label="THEN")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Step O. We created this job in the app on 29 Dec 2026 (version 4.14.0): trigger, three steps and a report to the CEO. Since 4.16 the same job is drawn as a flowchart with three decision diamonds, and each run is listed under Execution. Jobs run only while LahLah OPC is open or in the background on that computer. "
                                           "The sample brings three jobs of its own, all switched off: Morning brief, Weekly social posts and Weekly launch video.")


# ====================================================================== Scenario 5 · A2A between two companies (owner, 30 Dec 2026)
def sc5(D, L, pb, link, mark):
    kick = "Topic 1 · Scenario 5 activity · 10 min"
    u = link(L); mark("labSC5i")
    # P · two companies
    s = D.new(); header(D, s, kick, "P · Your Neighbour Now Works for the Customer",
                        "Harbour Desk, a made-up office 800 metres away, wants 30 cold brews. It sends Nora, its AI buyer, to talk to Cory at Kopi Kaki.")
    def side(x, co, col, who, role, ag, agrole, fact):
        card(s, x, 2.4, 2.95, 3.0, fill=WHITE); box(s, x, 2.4, 2.95, 0.42, fill=col); text(s, x, 2.4, 2.95, 0.42, co, 14, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        for yy, ic, n_, r_, c in ((2.98, "user", who, role, CHAR), (3.82, "robot", ag, agrole, col)):
            icon(s, ic, x + 0.15, yy, 0.55, fill=c, glyph=WHITE); text(s, x + 0.82, yy - 0.04, 2.08, 0.32, n_, 14, INK, bold=True, font=SERIF, minpt=11); text(s, x + 0.82, yy + 0.27, 2.08, 0.32, r_, 10.5, MUTED, minpt=9)
        text(s, x + 0.15, 4.62, 2.65, 0.7, fact, 11.5, col, bold=True, anchor="m", minpt=9.5)
    side(0.6, "Harbour Desk Pte Ltd", TEAL, "Your neighbour", "Office manager", "Nora", "Buyer", "Will not say yet: the limit is SGD 190, all in")
    side(4.75, "Kopi Kaki Co.", ACC_D, "You", "Founder & CEO", "Cory", "Corporate orders", "SGD 6.80 a cup; a discount needs your yes")
    text(s, 3.55, 3.75, 1.2, 0.5, "⇄", 30, ACC, bold=True, align="c", anchor="m", autofit=False); text(s, 3.55, 4.22, 1.2, 0.3, "A2A", 12, ACC_D, bold=True, align="c", autofit=False)
    text(s, 0.6, 5.5, 7.1, 0.9, "Human → your neighbour: Office Manager, Harbour Desk; Reports to: No one (top of the chart). Then Agent → Add agent: Nora, Buyer, reporting to your neighbour. Paste her instructions under System prompt.", 12, MUTED, minpt=10)
    _code(s, L, 8.0, 2.4, 4.7, 2.05, A.BUYER_PROMPT, link=u, size=11, head="NORA → SYSTEM PROMPT  ·  click to copy")
    _shot(s, "a2a-chart-crop.jpg", "Org chart with Harbour Desk standing apart from Kopi Kaki", 8.0, 4.6, 4.7, 1.82)
    tip(D, s, "Nora’s limit sits in her instructions, so Cory never sees it. Put it in the chat and you have shown your hand.", y=6.55, label="POKER FACE")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Scenario 5 activity (owner request, 30 Dec 2026). Say it clearly: this is a rehearsal. In LahLah OPC, A2A means that agents of one team message each other inside one app; it does not connect two companies' computers. "
        "Between real companies each agent runs in its own system with its own login and access rules. We checked in version 4.14.0 that Cory's request carries no text from Nora's instructions. Timing: P two companies 4, Q the deal team 1, R the run 3, S the decisions 2.")
    # Q + R · the run
    s = D.new(dark=True); header(D, s, kick, "Q, R · No Boss in the Middle. Watch Them Haggle.",
                                 "Teams → Create team: Harbour Desk deal, Cory and Nora, A2A, Lead: Nora. Then Tasks → Live team → A2A → Send.")
    _shot(s, "a2a-deal-crop.jpg", "Message chart: Nora asks Cory twice, Cory answers twice, Nora reports back", 0.6, 2.4, 7.4, 3.0)
    text(s, 0.6, 5.45, 7.4, 0.3, "Our test run, 30 December 2026, with a stand-in model. Your agents will use other words.", 10.5, SOFT, align="c", autofit=False)
    _code(s, L, 8.3, 2.4, 4.4, 3.35, A.A2A_PROMPT, link=u, size=11)
    for i, (t, d) in enumerate((("Count the rounds", "Two questions, two answers, then stop. Agents that may talk forever will."), ("Read every line", "The chart shows who told whom: it is your record of the deal."), ("Spot the slip", "Did Cory promise a discount? He is not allowed to."))):
        x = 0.6 + i * 4.1; text(s, x, 5.86, 3.9, 0.3, t, 14, PEACH, bold=True, font=SERIF, autofit=False); text(s, x, 6.16, 3.9, 0.42, d, 11.5, SOFT, minpt=9.5)
    tip(D, s, "If Nora answers alone, a free model skipped the message. Send again, starting with: Use send_message to ask Cory.", y=6.66)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Steps Q and R. The picture is the message chart of our own test in LahLah OPC 4.14.0. The app and the routing are real; the words came from a small stand-in program, not from an AI model, so do not present them as an AI's answer. "
        "Bella's business development team also uses the A2A structure: same method, one company.")
    # S · two signatures
    s = D.new(); header(D, s, kick, "S · Two Agents Talked. Two People Sign.",
                        "Check the sums yourself, then decide: one of you for Harbour Desk, one for Kopi Kaki.")
    for x, big, t, d, col in ((0.6, "204", "30 cups × SGD 6.80", "Free delivery: 20 cups or more, within one kilometre. SGD 14 over the limit.", ACC), (4.72, "183.60", "27 cups × SGD 6.80", "Inside the limit of SGD 190. Three people share.", TEAL), (8.84, "190", "30 cups, SGD 14 off", "Only if Kopi Kaki’s CEO says yes to the discount.", PLUM)):
        card(s, x, 2.4, 3.86, 2.05, fill=WHITE); box(s, x, 2.4, 3.86, 0.07, fill=col)
        text(s, x + 0.2, 2.52, 3.5, 0.75, "SGD " + big, 32, col, bold=True, font=SERIF, anchor="m", autofit=False); text(s, x + 0.2, 3.28, 3.5, 0.32, t, 14, INK, bold=True, font=SERIF, autofit=False); text(s, x + 0.2, 3.62, 3.5, 0.75, d, 11.5, MUTED, minpt=10)
    for x, who, q, col in ((0.6, "HARBOUR DESK DECIDES", "27 cups, or ask for the discount?", TEAL), (6.75, "KOPI KAKI DECIDES", "Is SGD 14 worth a new office customer?", ACC_D)):
        card(s, x, 4.62, 5.95, 0.82, fill=col, shadow=False); text(s, x + 0.25, 4.67, 5.5, 0.26, who, 10.5, WHITE, bold=True, autofit=False); text(s, x + 0.25, 4.92, 5.5, 0.45, q, 16, WHITE, bold=True, font=SERIF, minpt=12)
    text(s, 0.6, 5.62, 12.1, 0.34, "What this rehearsal gets wrong", 16, ACC_D, bold=True, font=SERIF, autofit=False)
    text(s, 0.6, 5.96, 12.1, 0.55, "Nora lives in the same app as Cory, so she can read Kopi Kaki’s company pages. A real buyer’s agent must never see them. Between companies, each agent keeps its own system, its own login and a list of what it may share.", 12.5, MUTED, minpt=10.5)
    tip(D, s, "Before you trust a message from an agent you do not own: who runs it, who may sign for it, and where is the record?", y=6.62, label="ASK")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Step S. 30 × 6.80 = 204.00; 27 × 6.80 = 183.60; 28 × 6.80 = 190.40, just over the limit. Prices, the 20-cup rule and the rule that only the CEO gives a discount come from the sample's own pages. There is no right answer to the discount: "
        "what matters is that a person on each side decides, and that neither agent accepted the order. We checked the flaw in 4.14.0: every agent in the app receives the company profile.")


# ====================================================================== Where this is heading · four animated visuals (owner, 27 Dec 2026)
ENTRA = "https://learn.microsoft.com/en-us/entra/agent-id/"; GCP_ID = "https://docs.cloud.google.com/iam/docs/agent-identity-overview"
AWS_ID = "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/identity.html"; OKTA = "https://www.okta.com/solutions/secure-ai/"
CEDAR = "https://docs.cedarpolicy.com/"; OPA = "https://www.openpolicyagent.org/docs/latest/"; AWS_POL = "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy.html"

def _anim(D, n, title, sub_, gif, alt, tip_, note, dark=False, refs=(), kick=None):
    s = D.new(dark=dark); header(D, s, kick or f"Topic 1 · Where this is heading · {n} of 4", title, sub_)
    picture(s, asset("future", gif + ".gif"), 0.62, 2.28, w=12.1, h=4.0, frame=False); _alt(s, alt)
    tip(D, s, tip_, y=6.36, label="TRY IT")
    for i, (lab, url) in enumerate(refs):
        t = text(s, 0.6 + i * 3.05, 6.76, 3.0, 0.26, lab, 10.5, "7FB8B6" if dark else TEAL, autofit=False)
        t.click_action.hyperlink.address = url   # shape-level link keeps its colour on dark slides
    s.notes_slide.notes_text_frame.text = ("The picture plays by itself in the slide show and loops; the PDF shows the finished picture. " + note)
    return s

def future(D, mark):
    mark("future")
    _anim(D, 1, "Agents Take the Routine. You Move Up.", "Always-on agents pick up the basic tasks one by one. Watch what fills the space in your day.", "shift",
          "Animation: six routine tasks move from a person to always-on AI agents, and six higher-value tasks take their place",
          "Write down one task to hand over this week, and the better work you would do with that hour.",
          "Illustration, not a measured forecast: the bar has no figures on purpose. Ask each learner to name one routine task to hand over and what they would do instead. "
          "The agent finishes the task; the person still checks it and answers for it.")
    _anim(D, 2, "One Human, 259 Agents: the AI-Native Company", "You have just opened a one-person company in LahLah OPC. This is the same chart, scaled up.", "opc",
          "Animation: an org chart grows from one founder to 259 AI agents; three decisions climb to the founder and the answers go back down",
          "Which three decisions would you still want to reach your desk? Everything else can stay lower on the chart.",
          "Illustration: 1 chief of staff + 6 leads + 36 specialists + 216 task helpers = 259 agents. AI-native means the company is designed around agents from the first day, not agents added to an old org chart. "
          "The gold dots are exceptions climbing to the founder; the green line is the decision going back down. One person can only run this many if routine cases follow rules and just the exceptions come up.", dark=True)
    _anim(D, 3, "Your Next Colleague Has a Staff Pass, Not a Master Key", "Enterprise AI agents get an identity, a role and access rules, managed like employees in IAM: identity and access management.", "iam",
          "Animation: Mei, an AI employee with a staff pass, asks for five things; IAM allows two, sends one to a person and refuses two",
          "Pick one agent from today. What is its role, who owns it, and which door must stay shut?",
          "Kopi Kaki's pass is an illustration; the products below are real. Microsoft Entra Agent ID extends Entra identity and security to AI agents, with owners, sponsors and Conditional Access. Google Cloud Agent Identity gives each agent its own "
          "cryptographic identity for IAM policies. Amazon Bedrock AgentCore Identity manages identity and credentials for agents. Okta for AI Agents covers discovery, lifecycle and governance. Pages read on 27 Dec 2026; check availability and licences before you promise a client anything.",
          refs=(("Microsoft Entra Agent ID · click", ENTRA), ("Google Cloud Agent Identity · click", GCP_ID), ("Amazon AgentCore Identity · click", AWS_ID), ("Okta for AI Agents · click", OKTA)))
    tag(D, "CASE", " ; ".join((ENTRA, GCP_ID, AWS_ID, OKTA)))
    _anim(D, 4, "A Policy in a PDF Is Advice. In Code, It Is a Gate.", "Policies as code turn the rules you already have into checks that run before every agent action.", "policy",
          "Animation: a written refund policy becomes Cedar code, which allows two of an agent's requests and stops two",
          "Find one rule your team repeats often. Could a computer answer yes or no from it? Start there.",
          "The code is real Cedar, an open policy language. We ran it in the Cedar engine on 27 Dec 2026 and got the four answers shown: S$12 allowed, S$80 stopped, S$80 with approval allowed, price change stopped. "
          "Cedar refuses anything no rule permits, and a forbid always beats a permit. Open Policy Agent does the same job across many systems. Policy in Amazon Bedrock AgentCore checks agent requests at its gateway against Cedar policies and can draft them from plain English. "
          "Learners do not write code here. The point: a prompt asks an agent to behave; a gate outside the agent makes sure.", dark=True,
          refs=(("Cedar policy language · click", CEDAR), ("Open Policy Agent · click", OPA), ("Policy in Amazon AgentCore · click", AWS_POL)))
    tag(D, "POLICY", " ; ".join((CEDAR, OPA, AWS_POL)))


def acts(D, C, LAB, pb, link, mark):
    return dict(FUTURE=lambda: future(D, mark), SC1=lambda: sc1(D, LAB["SC1"], pb, link, mark), SC2=lambda: sc2(D, LAB["SC2"], pb, link, mark),
                SC3=lambda: sc3(D, LAB["SC3"], pb, link, mark), SC4=lambda: sc4(D, LAB["SC4"], pb, link, mark), SC5=lambda: sc5(D, LAB["SC5"], pb, link, mark))
