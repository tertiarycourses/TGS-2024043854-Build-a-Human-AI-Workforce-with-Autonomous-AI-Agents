"""v3.13 slides (26 Dec 2026, owner request): one activity straight after collaboration scenarios 1 to 4.

SC1 Muse New Year 2027 video by Gmail · SC2 WhatsApp QR (slides_v23.whatsapp_try) · SC3 multi-agent simulators · SC4 LahLah OPC.
LahLah OPC screenshots: Windows edition 4.1.0 (26 Dec 2026), and 4.2.0 for the key screen, running the course team file.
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
    s = D.new(dark=True); header(D, s, kick, "Your Turn: One Prompt Films It, One Prompt Mails It",
                                 "Meta Muse makes a Happy New Year 2027 video. Then it writes to a friend from your Gmail, and waits for your SEND.")
    # left: the shot you are about to direct (a native sketch, not a Muse output)
    card(s, 0.75, 2.4, 2.45, 4.1, fill="14131A", shadow=False)
    for x, y, d, c in ((1.0, 2.75, .5, ACC), (2.35, 2.6, .62, "E5B454"), (1.65, 3.2, .4, "7FB8B6"), (2.6, 3.5, .26, PEACH), (0.95, 3.6, .22, "E5B454")):
        sh = box(s, x, y, d, d, fill=c, shape=MSO_SHAPE.STAR_24_POINT); sh.adjustments[0] = 0.12
    text(s, 0.75, 4.0, 2.45, 0.36, "HAPPY NEW YEAR", 13, WHITE, bold=True, align="c", autofit=False)
    text(s, 0.75, 4.3, 2.45, 0.95, "2027", 50, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    icon(s, "coffee", 1.42, 5.4, 0.5, fill=ACC_D); icon(s, "coffee", 2.05, 5.4, 0.5, fill=ACC_D)
    text(s, 0.75, 6.02, 2.45, 0.3, "10 seconds · 9:16", 10.5, SOFT, align="c", autofit=False)
    text(s, 0.75, 6.55, 2.45, 0.26, "Our sketch of the shot; Muse makes yours", 9, K.DIM, align="c", autofit=False)
    rows = [("login", "Join Muse", "muse.ai, Facebook sign-in, then your trainer’s invite code.", "5 min"),
            ("film", "Film it", "Paste the prompt. Swap the kopitiam for any scene you like.", "6 min"),
            ("eyecheck", "Check it like an editor", "Does it say 2027? Spelled right? No face that looks real?", "2 min"),
            ("plug", "Connect Gmail", "Settings → Connectors → Connect beside Gmail.", "3 min"),
            ("send", "Send it to a friend", "Read To, Subject, message and attachment. Then type SEND.", "4 min")]
    for i, (ic, t, d, m) in enumerate(rows):
        y = 2.4 + i * 0.83; hot = i in (2, 4)
        card(s, 3.6, y, 9.1, 0.73, fill=ACC_D if hot else PANEL, shadow=False)
        icon(s, ic, 3.78, y + 0.13, 0.47, fill=WHITE if hot else ACC, glyph=ACC_D if hot else WHITE)
        text(s, 4.45, y, 2.75, 0.73, t, 15.5, WHITE, bold=True, font=SERIF, anchor="m", minpt=11)
        text(s, 7.2, y, 4.55, 0.73, d, 12.5, LIGHT if hot else SOFT, anchor="m", minpt=9.5)
        text(s, 11.75, y, 0.85, 0.73, m, 11.5, WHITE if hot else PEACH, bold=True, align="r", anchor="m", autofit=False)
    text(s, 3.6, 6.55, 9.1, 0.28, "Orange steps are yours alone. Muse can film and draft all day; only you decide what your friend receives.", 11.5, SOFT, minpt=9)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Scenario 1 activity (owner request, v3.13). 20 minutes. Meta announced Muse Video 2 on 16 Dec 2026: clips up to 30 seconds with sound, free within a usage limit, "
        f"rolling out in stages ({A.MUSE_VIDEO_NEWS}). If a learner's account has no video yet, make a New Year 2027 picture. "
        "Meta does not document attaching a video to a Gmail message from Muse: if it cannot, the learner saves the clip and attaches it in Gmail, or sends the share link. "
        "Send only to someone who agreed to receive it. Safe fallback for the whole room: the person in the next seat.")
    tag(D, "CASE", A.MUSE_VIDEO_NEWS)
    pb(V23.muse_invite(D, kick), L)
    st = _step(L, "Ask Muse to film")
    prompt(D, kick, "Direct a 10-Second Film in Six Lines", st["prompt"], side=[
        ("film", "Paste into", "Muse chat, on muse.ai or in the app. It films while you read on."),
        ("eyecheck", "Look for", "The year 2027, spelled and readable. AI video often garbles lettering: ask for one fix."),
        ("image", "No video yet?", "Muse Video 2 is rolling out in stages. Ask for a New Year 2027 picture instead.")],
        label="PROMPT  ·  click to copy it from the Lab Prompts page", url=link(L)); pb(D.prs.slides[-1], L)
    st = _step(L, "Send it to your friend")
    prompt(D, kick, "Muse Writes the Email. You Say SEND.", st["prompt"], side=[
        ("user", "Fill in first", "Your friend’s name and address. Pick someone who said yes, even the person beside you."),
        ("hand", "Before SEND", "Read the address letter by letter. A wrong friend cannot un-watch it."),
        ("mail", "Cannot attach it?", "Meta does not promise video attachments. Save the clip and attach it in Gmail, or send the link.")],
        label="PROMPT  ·  click to copy it from the Lab Prompts page", url=link(L)); pb(D.prs.slides[-1], L)


# ====================================================================== Scenario 2 · WhatsApp
def sc2(D, L, pb, link, mark):
    mark("labSC2i")
    s = V23.whatsapp_try(D); pb(s, L)
    mark("sc2team")   # v3.14, owner request: the same pattern inside the company
    _anim(D, 0, "Every Team at Our Office Has an Agent on Call", "You just met the one that serves learners. Trainers, finance and admin each share one of their own.", "office",
          "Animation: four AI agents at Tertiary Infotech Academy, one each for learners, trainers, finance and admin, answer several people at once and pass the sensitive step to a person",
          "Which team in your company asks the same questions all week? Name its agent and its first three jobs.",
          "Scenario 2 inside Tertiary Infotech Academy: many people share one agent. The learner agent is the WhatsApp account the class has just messaged; the trainer agent serves trainers; the finance agent creates and edits "
          "invoices, receipts and expenses; the admin agent helps the admin team manage classes. The requests on screen are examples, not live records. The last line in each column is the point: money, "
          "class changes and awkward questions still go past a person.",
          kick="Topic 1 · Scenario 2 · Inside our own office")


# ====================================================================== Scenario 3 · simulators
def sc3(D, L, pb, link, mark, C):
    mark("labSC3i")
    K.flow(D, "Topic 1 · Scenario 3 activity · 10 min", "One Request In, a Whole Team at Work, One Decision Back", [   # from the ITE edition
        ("chat", "You ask", "Type one request in the chat, as you would message a colleague."),
        ("network", "Coordinator plans", "Splits the job and names who does what, and in what order."),
        ("users", "Team works", "Each robot lights up as it works; independent jobs run side by side."),
        ("layers", "Coordinator collects", "Gathers every hand-off into one answer for you."),
        ("hand", "You decide", "Approve it, ask for a change, or reject it.")],
        sub="Every team in the simulator runs this way. Learn the five moves, then watch the robots make them.",
        tipt="The team is permanent: same names, same roles, same rules each time, so you learn whom to trust with what.")
    pb(D.prs.slides[-1], L)
    s = D.new(); header(D, s, "Topic 1 · Scenario 3 activity · 10 min", "Brief One Robot, Watch Five Get to Work",
                        "Pick a team in the simulator, send one request, change one thing, approve. No key and nothing to install.")
    picture(s, asset("simulators", "hub.png"), 0.6, 2.4, maxw=6.6, maxh=3.72)
    s.shapes[-1].click_action.hyperlink.address = C.SIM_URL; _alt(s, "Multi-agent simulator page with three AI teams")
    for i, (lab_, page) in enumerate((("Social media", "social-media.html"), ("Customer support", "customer-support.html"), ("Animation", "animation.html"))):
        button(s, 0.6 + i * 2.23, 6.22, 2.13, 0.42, "▶  " + lab_, C.SIM_URL + page, size=12)
    qs = [("Who talks to you?", "Only the coordinator. The specialists report to it, not to you."),
          ("Who works at the same time?", "Watch the status chips. Writers can overlap; the artist waits for the words."),
          ("Who reruns when you change your mind?", "Ask for a shorter caption and count how many robots wake up.")]
    for i, (q, a) in enumerate(qs):
        y = 2.4 + i * 1.02
        text(s, 7.6, y, 5.1, 0.36, q, 16, INK, bold=True, font=SERIF, minpt=12)
        text(s, 7.6, y + 0.38, 5.1, 0.55, a, 12.5, MUTED, minpt=10)
    card(s, 7.6, 5.42, 5.1, 1.22, fill=CHAR)
    qr(s, C.SIM_URL, 7.78, 5.53, 1.0, dark=True)
    text(s, 9.05, 5.5, 3.5, 1.06, "On your phone? Scan it. Tomorrow your group comes back to break one of these teams on purpose.", 12.5, SOFT, anchor="m", minpt=10)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("Scenario 3 activity (v3.13), individual, 10 minutes, Demo mode. " + C.SIM_URL + " Sample requests for all three teams are on the Lab Prompts page. "
        "Day 2 returns to the same simulators as a group activity on failure points, so keep this run about who does what, not what goes wrong.")


# ====================================================================== Scenario 4 · LahLah OPC
def sc4(D, L, pb, link, mark):
    kick = "Topic 1 · Scenario 4 activity · 30 min"
    mark("labSC4i")
    # 1 · the promise + downloads
    s = D.new(); header(D, s, kick, "Open an Office with Four People and Six AI Agents",
                        "LahLah OPC puts your colleagues and your agents on one org chart. Install it, import Kopi Kaki, and add the person beside you.")
    picture(s, opc("org-chart.jpg"), 0.6, 2.35, maxw=12.1, maxh=2.75); _alt(s, "LahLah OPC org chart: four people and six AI agents at Kopi Kaki")
    for i, (nm, note_, url) in enumerate((("Windows 10 or 11", "64-bit. SmartScreen appears because the installer is not signed yet: More info → Run anyway.", A.OPC_WIN),
                                          ("Mac, macOS 14 or later", "Open the file and drag LahLah OPC to Applications. Signed and notarised by Apple.", A.OPC_MAC))):
        x = 0.6 + i * 6.15
        card(s, x, 5.3, 5.95, 1.42, fill=CHAR if i else WHITE)
        qr(s, url, x + 0.2, 5.45, 1.12, dark=bool(i))
        text(s, x + 1.6, 5.4, 4.2, 0.34, nm, 15, WHITE if i else INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 1.6, 5.74, 4.2, 0.46, note_, 10.5, SOFT if i else MUTED, minpt=9)
        button(s, x + 1.6, 6.24, 2.6, 0.38, "Download the installer", url, size=11.5)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        f"Scenario 4 activity (owner request, v3.13). Windows: {A.OPC_WIN} . Mac: {A.OPC_MAC} . Both links always serve the latest release (4.2 on 27 Dec 2026). "
        "Ask learners to download before the tea break. Timing: install 5, import 3, key 4, people 4, hub 5, board 5, agent to agent 4. "
        "Learners who already use LahLah OPC must export their own team file first: importing replaces the team on that device. "
        "No laptop rights to install? Pair up.")
    tag(D, "CASE", A.OPC_WIN + " ; " + A.OPC_MAC)
    # 2 · import + key
    s = D.new(); header(D, s, kick, "Two Settings Turn an Empty App into Kopi Kaki",
                        "One file brings the staff. One free key brings the brain. Both live in Settings.")
    for i, (n, t, d, f, alt) in enumerate((
            ("1", "Import the team file", "Settings → Team file → Import team file… → kopi-kaki-workforce.json → Replace team. You get 8 members and 2 cards.", "import.jpg", "Import team file, Replace team"),
            ("2", "Save a free OpenRouter key", "Sign up at openrouter.ai, create a key, then Settings → AI models → More providers → OpenRouter → paste → Save.", "key.jpg", "OpenRouter key saved in LahLah OPC"))):
        x = 0.6 + i * 6.15
        _num(s, x, 2.35, n); text(s, x + 0.62, 2.3, 5.2, 0.36, t, 16, INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 0.62, 2.67, 5.25, 0.55, d, 11.5, MUTED, minpt=9.5)
        picture(s, opc(f), x, 3.4, maxw=5.95, maxh=2.88); _alt(s, alt)
    tip(D, s, "“It works” under Load models only means OpenRouter answered. Your first task is the real test. Free accounts get 50 free-model requests a day.", y=6.45, label="KEY CHECK")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "On a Mac: Workforce → Settings. ChatGPT Plus does not include an API key for other apps. The team file is set to openrouter/free, which picks a free model for each call. "
        f"Limits: 20 requests a minute, 50 a day per account without credits ({A.OR_LIMITS}); this lab uses about a dozen. Privacy: free models may log or train on prompts ({A.OR_PRIVACY}), so fictional data only. "
        "We tested a wrong key on 26 Dec 2026: Load models still lists models because OpenRouter's list is public, and the first run then fails with 401.")
    tag(D, "ARCH", A.OR_LIMITS + " ; " + A.OR_FREE)
    # 3 · humans and agents side by side
    s = D.new(dark=True); header(D, s, kick, "Hire Your Neighbour. Then Hire a Bookkeeper.",
                                 "Two hires, one minute each: a real person from the next seat and an AI agent from a template. Same form, same org chart.")
    for i, (hd, body, f, alt, col) in enumerate((
            ("A PERSON", "Team → Add human (Mac: Add person). Name, role, Reports to: You. No model, no key: people bring their own brain.", "add-human.jpg", "Add human form", TEAL),
            ("AN AGENT", "Team → Add from a template… → Finance. Open Ledger, set Provider to OpenRouter and Model to openrouter/free. Save.", "model.jpg", "Agent form with OpenRouter and openrouter/free", ACC))):
        x = 0.6 + i * 6.15
        card(s, x, 2.4, 5.95, 3.95, fill=PANEL, shadow=False); box(s, x, 2.4, 5.95, 0.07, fill=col)
        text(s, x + 0.25, 2.56, 2.2, 0.3, hd, 12, PEACH if i else "7FB8B6", bold=True, autofit=False)
        text(s, x + 0.25, 2.9, 2.1, 3.3, body, 13, WHITE, minpt=10, lh=1.2)
        picture(s, opc(f), x + 2.5, 2.65, maxw=3.25, maxh=3.5); _alt(s, alt)
    tip(D, s, "Open Org chart and take ONE screenshot. PP Task 1 asks for it, and for what your OPC does: its business and everyone’s job.", y=6.55, label="KEEP THIS")
    pb(s, L)
    s.notes_slide.notes_text_frame.text = ("The Finance template starts on a paid Claude model; without the change to OpenRouter / openrouter/free, Ledger asks for a Claude key. "
                                           "Priya in the screenshot is a made-up neighbour. Stop here until everyone has saved a screenshot of their own org chart: PP Task 1 needs it (assessment PP v9). Learners who shared a laptop each build and capture their own chart.")
    # 4 · hub and spoke
    st = _step(L, "Hub & Spoke")
    s = D.new(); header(D, s, kick, "One Message to Atlas Puts Three Specialists to Work",
                        "Work → Hub & Spoke → paste → Send. Atlas splits the job, collects the answers and hands you one plan with one decision.")
    picture(s, opc("hub.jpg"), 0.6, 2.4, maxw=6.9, maxh=4.1); _alt(s, "Atlas delegates to Nova, Forge and Mei in LahLah OPC")
    card(s, 7.85, 2.4, 4.85, 2.55, fill=K.CODEBG)
    t = text(s, 8.05, 2.5, 4.5, 0.28, "PROMPT  ·  click to copy", 10, "7FB8B6", bold=True, autofit=False); t.click_action.hyperlink.address = link(L)
    text(s, 8.05, 2.82, 4.45, 2.05, st["prompt"], 12.5, "F1EDE4", font=MONO, minpt=9, cw=0.62, lh=1.12)
    text(s, 7.85, 5.1, 4.85, 0.34, "Now catch the mistake", 16, ACC_D, bold=True, font=SERIF, autofit=False)
    text(s, 7.85, 5.46, 4.85, 1.05, "In our run Mei offered SHIOK20 at the Saturday pop-up. The code works only in the app, from 1 to 14 February. Fluent, cheerful and wrong. What does yours say?", 12.5, MUTED, minpt=10)
    tip(D, s, "Click Agree when the app says agents send your task to a model provider. Answer cut off at the right? Maximise the window or scroll sideways.", y=6.6)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Screenshot: LahLah OPC 4.1.0 for Windows, 26 Dec 2026, running the course team file with a local open model in place of openrouter/free, so wording and speed will differ in class. "
        "Atlas made hand-offs to Nova, Forge and Mei and answered once; six model calls. Version 4.2.0 does not wrap long answers inside the window. "
        "Teaching point: the promo error is real output. A person who knows the offer catches it in five seconds. "
        "The screenshot was taken before the Kopi Kaki launch moved to 1 Feb 2027, so it shows the pop-up on 27 February 2027; the prompt on this slide says 30 January 2027, and your run will use the dates in the team file.")
    # 5 · one board, two kinds of worker
    s = D.new(); header(D, s, kick, "One Board, Two Kinds of Worker",
                        "Give Mei the writing and Wei Ling the tasting. The agent starts at once; the person’s card waits for a person.")
    picture(s, opc("kanban.jpg"), 0.6, 2.4, maxw=7.2, maxh=3.45); _alt(s, "Kanban board in LahLah OPC with agent and human cards")
    picture(s, opc("review-card.jpg"), 8.15, 2.4, maxw=4.55, maxh=3.45); _alt(s, "Mei's finished card waiting in Review")
    for x, w, who, t in ((0.6, 3.9, "ASSIGN TO MEI", A.CARD_AGENT), (4.65, 3.9, "ASSIGN TO WEI LING", A.CARD_HUMAN)):
        card(s, x, 5.98, w, 0.86, fill=K.CODEBG, shadow=False)
        text(s, x + 0.15, 6.02, w - 0.3, 0.24, who, 9, PEACH, bold=True, autofit=False)
        text(s, x + 0.15, 6.26, w - 0.3, 0.55, t, 11, "F1EDE4", font=MONO, minpt=8.5, cw=0.62)
    K.rich(s, 8.75, 5.98, 3.95, 0.86, [[("Review → Done  ", dict(color=ACC, bold=True, size=13)),
                                       ("is your neighbour’s click, not Mei’s. Add a comment that says who approved it.", dict(color=MUTED, size=12))]])
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "Work → Kanban. Paste a card, choose Assign to, click Add card. Always assign a name: on 26 Dec 2026, version 4.1.0 marked unassigned cards Blocked after triage in both of our tries. "
        "The two starting cards, for Wei Ling and Arif, come with the team file. "
        "The Review card screenshot was taken before the launch moved to 1 Feb 2027, so its welcome message says 1 March 2027; yours will say 1 February 2027.")
    # 6 · agent to agent + take it home
    s = D.new(); header(D, s, kick, "Mei Asks Echo Before She Writes a Word",
                        "Work → A2A → Goes to: Mei. No coordinator this time: one agent messages another, reads the reply, then does the job.")
    picture(s, opc("a2a.jpg"), 0.6, 2.4, maxw=7.1, maxh=4.05); _alt(s, "Mei messages Echo in A2A mode")
    st = _step(L, "A2A")
    card(s, 8.0, 2.4, 4.7, 1.75, fill=K.CODEBG)
    t = text(s, 8.2, 2.5, 4.3, 0.28, "PROMPT  ·  click to copy", 10, "7FB8B6", bold=True, autofit=False); t.click_action.hyperlink.address = link(L)
    text(s, 8.2, 2.8, 4.3, 1.3, st["prompt"], 12, "F1EDE4", font=MONO, minpt=9, cw=0.62, lh=1.1)
    text(s, 8.0, 4.32, 4.7, 0.34, "Take the company home", 16, INK, bold=True, font=SERIF, autofit=False)
    text(s, 8.0, 4.68, 4.7, 0.75, "Settings → Team file → Export team file… saves every person, agent and card in one file. Your key stays behind.", 12.5, MUTED, minpt=10)
    text(s, 8.0, 5.5, 4.7, 0.34, "Which way would your team work?", 16, INK, bold=True, font=SERIF, autofit=False)
    text(s, 8.0, 5.86, 4.7, 0.65, "Through a boss, on a board, or straight to each other. Pick one for a job you did last week.", 12.5, MUTED, minpt=10)
    pb(s, L)
    s.notes_slide.notes_text_frame.text = (
        "The screenshot was taken before the Kopi Kaki launch moved to 1 Feb 2027, so it says 1 March 2027 and 1 to 14 March; the prompt on this slide says 1 February 2027, and your run will use the dates in the team file.")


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
    _anim(D, 2, "One Human, 259 Agents: the AI-Native Company", "An OPC, or one-person company, grows by adding agents instead of desks. You opened a small one in LahLah OPC; this is the same chart, scaled up.", "opc",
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
                SC3=lambda: sc3(D, LAB["SC3"], pb, link, mark, C), SC4=lambda: sc4(D, LAB["SC4"], pb, link, mark))
