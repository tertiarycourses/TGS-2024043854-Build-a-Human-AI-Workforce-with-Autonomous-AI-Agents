"""v3.11 slides (10 Dec 2026, owner request).

Topic 3  After the multi-agent concepts: four ways a multi-agent team fails, a trainer demo of the social media simulator,
         a group activity on the three simulators (social media, customer support, animation), then a live poll.
Bonus    A 4 to 7 episode micro-drama with Meta Muse replaces the Paperclip one-person company: hook / build-up / twist,
         a storyboard prompt, a character set (body without the head, the back, a face close-up) and one video prompt per
         episode. Demo story: an old man's biggest dream turns out to be Kopi Kaki's Gula Melaka Cold Brew.
The simulators live in this repo's simulators/ folder, served by GitHub Pages (C.SIM_URL); the poll runs on alfredang.github.io/livepoll.
"""
import io, os
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from ccdeck import (header, card, text, icon, circle, box, line, footer, tip, picture, section,
                    ACC, ACC_D, TEAL, PLUM, CHAR, PANEL, WHITE, INK, MUTED, SOFT, LIGHT, SERIF)
import ccdeck as K
from slides_2026 import tag
import labs_v34_steps as ST

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
def asset(*p): return os.path.join(REPO, "courseware", "assets", *p)
PEACH = "F2B49B"

MAST = "https://arxiv.org/abs/2503.13657"
TEAMS = [   # (group, page, title, coordinator, specialists, screenshot, icon, slide title, what you see, watch tip)
    (1, "social-media.html", "Social Media Marketing Team", "Mia · coordinator",
     ["Rafi · researcher", "Lin · LinkedIn writer", "Farah · Facebook writer", "Ivy · Instagram writer", "Pixel · image creator"],
     "social-working.png", "megaphone", "Six Robots Turn One Topic into Three Launch Posts",
     "Rafi researches, three writers draft in parallel, Pixel designs the visuals, and three platform mock-ups wait for you.",
     "Ask for one change, such as a shorter Instagram caption: only Ivy reruns."),
    (2, "customer-support.html", "Customer Support Team", "Tara · triage coordinator",
     ["Kai · knowledge base", "Omar · orders and billing", "Dex · technical support", "Joy · tone and QA reviewer"],
     "support-working.png", "chat", "The Ticket Routes Itself; the Refund Waits for You",
     "A double-charged pre-order comes in. Tara routes it, Kai cites the refund policy, Joy checks the tone, and the refund comes to you.",
     "Read the reply against the ticket: charged twice, yet Demo mode apologises for damage. Which of the four failures is that?"),
    (3, "animation.html", "Animation Studio Team", "Remy · director, coordinator",
     ["Quill · scriptwriter", "Coco · character designer", "Sketch · storyboard artist", "Echo · sound and voice", "Flip · animator", "Splice · editor"],
     "animation-working.png", "film", "Seven Robots Make a Short Film You Can Press Play On",
     "Quill writes the script, Sketch and Coco draw the panels and the cast, then Flip's scene list plays as a short film in the page.",
     "Press Replay: the film is the animator's scene list, played frame by frame in your browser."),
]


def button(s, x, y, w, h, label, url, fill=ACC, color=WHITE, size=13):
    """A rounded button whose whole area is the link."""
    sh = K.box(s, x, y, w, h, fill=fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.3)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08); tf.margin_top = tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label; r.font.size = Pt(size); r.font.bold = True; r.font.name = K.SANS
    r.font.color.rgb = RGBColor.from_string(color)
    sh.click_action.hyperlink.address = url
    return sh


def qr(s, url, x, y, d, dark=False):
    import qrcode
    img = qrcode.make(url, border=1); bio = io.BytesIO(); img.save(bio, format="PNG"); bio.seek(0)
    card(s, x - 0.08, y - 0.08, d + 0.16, d + 0.16, fill=WHITE, shadow=not dark)
    pic = s.shapes.add_picture(bio, Inches(x), Inches(y), Inches(d), Inches(d))
    pic.click_action.hyperlink.address = url
    pic._element.nvPicPr.cNvPr.set("descr", f"QR code: {url}")
    return pic


def _shot(s, path, x, y, maxw, maxh, url, alt):
    picture(s, path, x, y, maxw=maxw, maxh=maxh)
    pic = s.shapes[-1]
    pic.click_action.hyperlink.address = url
    pic._element.nvPicPr.cNvPr.set("descr", alt)


# ====================================================================== Topic 3 · failure modes
def failure_modes(D):
    s = D.new(); header(D, s, "Topic 3 · When the team gets it wrong", "Four Ways an AI Team Fails, and All Four Start at the Hub",
                        "UC Berkeley traced 1,600+ runs of 7 multi-agent frameworks and found 14 failure modes. These four will bite you first.")
    modes = [
        ("1", "The coordinator splits the job wrong", "Wrong task decomposition",
         "Mia cuts the launch video into research, script and render, and drops the reviewer card. The MP4 reaches you with a health claim in scene 3.",
         "Read the plan before anyone starts: one card for each subtask, a reviewer, a step that is yours."),
        ("2", "The coordinator misreads what you meant", "Misunderstood human intent",
         "You ask for a teaser for office workers. Mia hears “launch ad”, and the team pushes SHIOK20 two weeks before the 1 Feb opening.",
         "Make the hub restate the goal and the “done when” before it splits the work."),
        ("3", "The right task lands on the wrong agent", "Wrong task assignment",
         "The Instagram brief goes to Lin, the LinkedIn writer: 150 formal words and three hashtags under a photo.",
         "One soul and system prompt for each agent, and a named owner on every task."),
        ("4", "Specialists work blind on the wrong context", "Isolated agents, wrong information",
         "A subagent starts with a blank memory. Mia forwards last month's brief, so the script says “from 1 Dec”. The launch is 1 Feb 2027.",
         "Hand over the source files, not a summary; the reviewer checks against the same files."),
    ]
    for i, (n, claim, label, ex, guard) in enumerate(modes):
        r, c = divmod(i, 2); x = 0.6 + c * 6.15; y = 2.3 + r * 2.05
        dk = i in (1, 2)
        card(s, x, y, 5.95, 1.92, fill=CHAR if dk else K.WHITE)
        circle(s, x + 0.22, y + 0.2, 0.52, ACC)
        text(s, x + 0.22, y + 0.2, 0.52, 0.52, n, 17, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x + 0.9, y + 0.12, 4.9, 0.26, label.upper(), 10, PEACH if dk else ACC, bold=True, autofit=False)
        text(s, x + 0.9, y + 0.37, 4.9, 0.42, claim, 15.5, WHITE if dk else INK, bold=True, font=SERIF, minpt=11)
        text(s, x + 0.25, y + 0.86, 5.5, 0.62, ex, 11.5, SOFT if dk else MUTED, minpt=9, lh=1.08)
        text(s, x + 0.25, y + 1.5, 5.5, 0.36, "▸ " + guard, 11.5, PEACH if dk else TEAL, bold=True, minpt=9)
    tip(D, s, "Next, in the simulators: every group names one of these four in its team, and the guard that would catch it.", y=6.5, label="SPOT IT")
    s.notes_slide.notes_text_frame.text = (
        "Owner's four failure modes (v3.11), each with a Kopi Kaki example and its guard. Source for the lead line: Cemri et al., "
        "'Why Do Multi-Agent LLM Systems Fail?', UC Berkeley, arXiv 2503.13657 (Mar 2025; NeurIPS 2025): 1,600+ annotated traces across "
        "7 frameworks, 14 failure modes in 3 categories (system design, inter-agent misalignment, task verification). "
        "Map: 1 and 3 are system-design failures, 2 and 4 are inter-agent misalignment (failing to ask for clarification, information withheld). "
        "Ask the room: which of these does a human approval gate catch, and which must be caught before the work starts?")
    tag(D, "CONCEPT", MAST)
    return s


# ====================================================================== Topic 3 · simulators
def _team_slide(D, C, t, kicker):
    g, page, title, coord, spec, shot, ic, head, what, watch = t
    url = C.SIM_URL + page
    s = D.new(); header(D, s, kicker, head, what)
    _shot(s, asset("simulators", shot), 0.6, 2.45, 7.7, 4.0, url, f"{title} simulator, robots working")
    text(s, 8.7, 2.4, 4.0, 0.32, "THE PERMANENT TEAM", 11.5, ACC, bold=True, autofit=False)
    text(s, 8.7, 2.78, 4.0, 0.36, coord, 15, INK, bold=True, font=SERIF, autofit=False)
    text(s, 8.7, 3.18, 4.0, 2.3, "\n".join("•  " + p for p in spec), 12.5, MUTED, minpt=9.5, lh=1.15)
    button(s, 8.7, 5.5, 2.75, 0.5, "▶  Run it now", url, size=13)
    qr(s, url, 11.75, 5.2, 0.95)
    tip(D, s, watch, y=6.55, label="WATCH")
    s.notes_slide.notes_text_frame.text = f"{title}: {url}. Coordinator: {coord}. Specialists: " + "; ".join(spec) + ". " + what
    return s


def sim_demo(D, C):
    """Trainer demo: the social media simulator, with the request typed in front of the class."""
    s = _team_slide(D, C, TEAMS[0], "Topic 3 · Trainer demo · Social media simulator")
    s.notes_slide.notes_text_frame.text += (
        "\nTRAINER DEMO (5 min). Open the link, keep Demo mode, type: " + ST.SIM_SOCIAL +
        " Narrate: Mia plans (failure point 1 and 2 live here), hands to Rafi, the three writers run in parallel, Pixel draws, the result waits for you. "
        "Then Request changes: 'shorter Instagram caption' and show that only Ivy reruns.")
    return s


def sim_groups(D, C):
    s = D.new(); header(D, s, "Topic 3 · Group activity · 30 min", "Three Groups, Three AI Teams, One Question: Where Could It Fail?",
                        "Split into three groups. Run your team to the approval step, name one failure point and its guard, then report back in one minute.")
    for i, (g, page, title, coord, spec, shot, ic, *_ ) in enumerate(TEAMS):
        x = 0.6 + i * 3.2; dk = i == 1
        card(s, x, 2.35, 3.0, 4.25, fill=CHAR if dk else WHITE)
        text(s, x + 0.25, 2.5, 2.6, 0.3, f"GROUP {g}", 11, PEACH if dk else ACC, bold=True, autofit=False)
        icon(s, ic, x + 0.25, 2.85, 0.5, fill=ACC if dk else TEAL)
        text(s, x + 0.88, 2.82, 2.0, 0.6, title, 13.5, WHITE if dk else INK, bold=True, font=SERIF, minpt=10.5, lh=1.0)
        text(s, x + 0.25, 3.5, 2.6, 0.3, coord.upper(), 10, PEACH if dk else ACC, bold=True, autofit=False)
        text(s, x + 0.25, 3.82, 2.6, 2.0, "\n".join("•  " + p for p in spec), 11, SOFT if dk else MUTED, minpt=8.5, lh=1.12)
        button(s, x + 0.25, 5.98, 2.5, 0.45, "▶  Open Group " + str(g), C.SIM_URL + page, size=12)
    card(s, 10.25, 2.35, 2.45, 4.25, fill=CHAR)
    text(s, 10.25, 2.5, 2.45, 0.3, "ALL THREE TEAMS", 11, ACC, bold=True, align="c", autofit=False)
    qr(s, C.SIM_URL, 10.62, 2.95, 1.7, dark=True)
    text(s, 10.35, 4.8, 2.25, 0.95, "Scan or click to open the simulators on your phone or laptop.", 11.5, SOFT, align="c", minpt=9)
    t = text(s, 10.3, 5.98, 2.35, 0.45, "simulators/", 12, PEACH, bold=True, font=K.MONO, align="c", anchor="m", autofit=False)
    t.click_action.hyperlink.address = C.SIM_URL
    tip(D, s, "5 min demo  ·  2 min open + 10 min run  ·  5 min spot the failure (split, intent, agent, context)  ·  3 min report-back  ·  5 min live poll = 30 min.", y=6.72, label="TIMING")
    s.notes_slide.notes_text_frame.text = ("Simulators hub: " + C.SIM_URL + "\n" + "\n".join(f"Group {g} · {t}: {C.SIM_URL}{p}" for g, p, t, *_ in TEAMS) +
        "\nDemo mode needs no key and runs offline. Live mode makes one Claude call per agent with the learner's own Anthropic API key, kept in that browser only.")
    return s


def sim_team_details(D, C):
    for t in TEAMS[1:]:
        _team_slide(D, C, t, f"Topic 3 · Group activity · Group {t[0]}")


def live_poll(D, C):
    s = D.new(dark=True); header(D, s, "Topic 3 · Live poll · 5 min", "Will Humans and AI Agents Work as One Team in Your Workplace by the End of 2027?",
                                 "You have just watched three AI teams work. Vote on your phone; the results build live on the screen.")
    opts = ["Very likely", "Likely", "Not sure", "Unlikely", "Very unlikely"]
    for i, o in enumerate(opts):
        y = 2.45 + i * 0.74
        card(s, 0.6, y, 7.3, 0.6, fill=K.PANEL, shadow=False)
        box(s, 0.6, y, 0.09, 0.6, fill=ACC if i < 2 else (TEAL if i == 2 else PLUM))
        text(s, 0.95, y, 6.8, 0.6, o, 17, WHITE, bold=True, font=SERIF, anchor="m", autofit=False)
    card(s, 8.3, 2.35, 4.4, 4.1, fill=K.PANEL, shadow=False)   # bottom 6.45 clears the TRAINER strip at 6.55
    text(s, 8.3, 2.48, 4.4, 0.3, "SCAN TO VOTE", 11.5, ACC, bold=True, align="c", autofit=False)
    qr(s, C.POLL_JOIN, 9.45, 2.92, 2.1, dark=True)
    text(s, 8.3, 5.12, 4.4, 0.45, " ".join(C.POLL_CODE), 24, ACC, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    button(s, 8.55, 5.72, 1.95, 0.5, "Vote now", C.POLL_JOIN, size=12.5)
    button(s, 10.55, 5.72, 1.95, 0.5, "Live results", C.POLL_RESULTS, fill=TEAL, size=12.5)
    t = text(s, 0.6, 6.42, 7.3, 0.3, "Or open alfredang.github.io/livepoll and enter room code " + C.POLL_CODE, 11.5, SOFT, autofit=False)
    t.click_action.hyperlink.address = C.POLL_JOIN
    s.notes_slide.notes_text_frame.text = (
        "Live poll (owner request, v3.11). Click 'Live results' to open " + C.POLL_RESULTS + " on the projector: it shows the live bar chart "
        "with its own join QR in the right-hand panel. Learners vote at " + C.POLL_JOIN + " (room " + C.POLL_CODE + "). "
        "Use the results page's Reset poll button before the next class. Debrief: what would have to be true in your workplace for 'Very likely'? "
        "Link back to the four failure modes and the human approval gate.")
    footer(D, s)
    return s


# ====================================================================== Bonus · micro-drama with Meta Muse
PLAYLIST = "https://www.youtube.com/playlist?list=PLPdI2fYP86Pg"
EPISODES = [("The Programmer Who Stopped Writing Code", "zRjSqhBaucw"), ("Promoted to Manager of AI Agents!", "q3kciLYX7bk")]
def short_url(vid): return f"https://www.youtube.com/shorts/{vid}"


def bonus_open(D, C, mark):
    mark("bonus")
    section(D, "Bonus · optional", "Make a Micro-Drama with Meta Muse", C.BONUS["items"],
            sub="4 to 7 episodes, about 10 seconds each. A hook, a build-up and a twist in every one.")


def watch_series(D):
    """A series made the same way (character sheets + one prompt per episode): two Shorts playable in PowerPoint."""
    from pptx_online_video import add_online_video
    s = D.new(); header(D, s, "Bonus · Micro-drama · Watch one first", "Seven Shorts, One Cast: A Micro-Drama Made This Way",
                        "Our own series: a programmer stops writing code and ends up managing ten AI agents. Same faces in every clip, one prompt per episode.")
    picture(s, asset("microdrama", "job-redesign-playlist.jpg"), 0.6, 2.4, maxw=6.2, maxh=3.72)
    pic = s.shapes[-1]
    pic.click_action.hyperlink.address = PLAYLIST
    pic._element.nvPicPr.cNvPr.set("descr", "YouTube playlist From Programmer to Manager of 10 AI Agents, seven episodes, by Tertiary Courses")
    button(s, 0.6, 6.32, 2.65, 0.44, "▶  Play all seven", PLAYLIST, size=13)
    text(s, 3.4, 6.32, 3.4, 0.44, "Watch for the hook in the first two seconds of each.", 11.5, MUTED, anchor="m", minpt=9.5)
    for j, (n, (title, vid)) in enumerate(zip((1, 4), EPISODES)):
        x = 7.2 + j * 2.85
        text(s, x - 0.25, 2.3, 2.5, 0.6, f"Ep {n} · {title.rstrip('!')}", 12, INK, bold=True, font=SERIF, align="c", anchor="b", minpt=9.5)
        add_online_video(s, short_url(vid), x, 2.98, 2.0, 3.55, poster=asset("microdrama", f"programmer-ep{n}-poster-play.jpg"),
                         name=f"Ep {n}: {title} (YouTube Short)")
    footer(D, s)
    s.notes_slide.notes_text_frame.text = (
        "Click Enable Content on PowerPoint's yellow bar if the videos show only a poster. Play Episode 1 and Episode 4 (about a minute). "
        f"Playlist: {PLAYLIST} (Tertiary Courses, 7 Shorts). Ask: what is the hook in the first two seconds, and what twist makes you want the next one? "
        "The story is fiction made for the course; the people are not real employees.")
    return s


EXAMPLE_SHORT = ("The $500 Dinner Date", "HY3TKF94IW8", "Cortexa Films")   # owner request, 10 Dec 2026


def example_short(D):
    """A third-party micro-drama to illustrate the format before learners make their own (owner request)."""
    from pptx_online_video import add_online_video
    title, vid, channel = EXAMPLE_SHORT
    s = D.new(); header(D, s, "Bonus · Micro-drama · What one looks like", "The $500 Dinner Date: Spot the Hook, the Build-Up and the Twist",
                        "Watch one micro-drama once for fun, then again as a director. Every beat you spot is a beat you will write for Uncle Tan.")
    add_online_video(s, short_url(vid), 0.9, 2.3, 2.36, 4.2, poster=asset("microdrama", "dinner-date-poster-play.jpg"),
                     name=f"{title} | Microdrama ({channel}, YouTube Short)")
    t = text(s, 0.6, 6.55, 3.0, 0.3, f"▶ Open in YouTube · {channel}", 10.5, TEAL, bold=True, align="c", autofit=False)
    t.text_frame.paragraphs[0].runs[0].hyperlink.address = short_url(vid)   # fallback when PowerPoint blocks online media
    beats_ = [(ACC, "HOOK · the first two seconds", "What stops your thumb? A price on screen, a face, a line of dialogue?"),
              (TEAL, "BUILD-UP · the middle", "Who wants what, and how does the tension rise with every cut?"),
              (PLUM, "TWIST · the last beat", "What turns the story around, and would you tap for Episode 2?")]
    for i, (col, lab, q) in enumerate(beats_):
        y = 2.3 + i * 1.3
        card(s, 3.9, y, 8.8, 1.15, shadow=False); box(s, 3.9, y, 0.09, 1.15, fill=col)
        text(s, 4.2, y + 0.12, 8.3, 0.32, lab.upper(), 11.5, col, bold=True, autofit=False)
        text(s, 4.2, y + 0.46, 8.3, 0.6, q, 15, INK, font=SERIF, minpt=11)
    K.rich(s, 3.9, 6.2, 8.8, 0.45, [[("TIP  ", dict(color=ACC, bold=True, size=13)),
                                     ("Steal the shape, not the story: your series sells Kopi Kaki, not a dinner date.", dict(color=MUTED, size=13))]])
    footer(D, s)
    s.notes_slide.notes_text_frame.text = (
        "Owner-supplied illustration of the micro-drama format (10 Dec 2026). Click Enable Content if PowerPoint shows only the poster. "
        f"Video: {short_url(vid)} ({title} | Microdrama, {channel}, YouTube). Play it once, then ask the class to call out the hook, "
        "the build-up and the twist. Third-party content: show it from YouTube, do not download or re-upload it.")
    return s


def beats(D):
    s = D.new(dark=True); header(D, s, "Bonus · Micro-drama · The shape", "Hook, Build-Up, Twist: in Every Episode and Across the Series",
                                 "Ten seconds is enough if every second has a job. The same three beats shape one episode and the whole series.")
    text(s, 0.6, 2.38, 12.1, 0.3, "ONE EPISODE · ABOUT 10 SECONDS", 11.5, ACC, bold=True, autofit=False)
    parts = [(ACC, "HOOK", "0–2 s", "Stop the scroll: a strange line, a face, a question."),
             (TEAL, "BUILD-UP", "2–7 s", "Raise the stakes: an offer, a choice, a crowd."),
             (PLUM, "TWIST", "7–10 s", "Turn it: a refusal, a reveal, a cliff-hanger.")]
    w = 4.0
    for i, (col, lab, t, d) in enumerate(parts):
        x = 0.6 + i * (w + 0.05)
        box(s, x, 2.75, w, 0.85, fill=col, shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
        text(s, x + 0.45, 2.75, 1.9, 0.85, lab, 19, WHITE, bold=True, font=SERIF, anchor="m", autofit=False)
        text(s, x + 2.3, 2.75, 1.2, 0.85, t, 13, WHITE, bold=True, anchor="m", autofit=False)
        text(s, x + 0.25, 3.7, w - 0.5, 0.62, d, 12.5, SOFT, minpt=10)
    text(s, 0.6, 4.55, 12.1, 0.3, "THE SERIES · UNCLE TAN'S BIGGEST DREAM", 11.5, ACC, bold=True, autofit=False)
    arc = [("Ep 1", "Hook", "“I came to find the biggest dream of my life.”", ACC),
           ("Ep 2–4", "Build-up", "A million dollars? NO. A big house? NO. A sports car? NO.", TEAL),
           ("Ep 5", "Twist", "One sip of Gula Melaka Cold Brew: YES.", PLUM)]
    xs = [(0.6, 3.2), (3.95, 5.4), (9.5, 3.2)]
    for (lab, beat, d, col), (x, ww) in zip(arc, xs):
        card(s, x, 4.95, ww, 1.45, fill=K.PANEL, shadow=False); box(s, x, 4.95, ww, 0.07, fill=col)
        text(s, x + 0.22, 5.08, ww - 0.4, 0.32, f"{lab} · {beat}".upper(), 11, col if col != PLUM else PEACH, bold=True, autofit=False)
        text(s, x + 0.22, 5.42, ww - 0.4, 0.9, d, 14, WHITE, font=SERIF, minpt=10.5)
    s.notes_slide.notes_text_frame.text = (
        "Micro-drama shape (owner request, v3.11): every episode has a hook, a build-up and a twist; the series has the same arc. "
        "Uncle Tan is a fictional character made up for the course demo.")
    return s


def demo_storyboard(D):
    s = D.new(); header(D, s, "Bonus · Micro-drama · Trainer demo", "Uncle Tan's Biggest Dream: Five Episodes, Three Noes and One Yes",
                        "An old man flies into Singapore to find the biggest dream of his life. Run the storyboard prompt live, then compare Muse's table with this one.")
    w, gap = 2.36, 0.07
    for i, (title, hk, bu, tw) in enumerate(ST.DEMO_EPISODES):
        x = 0.6 + i * (w + gap); last = i == len(ST.DEMO_EPISODES) - 1
        card(s, x, 2.3, w, 4.15, fill=CHAR if last else WHITE)
        text(s, x + 0.18, 2.42, w - 0.3, 0.28, f"EPISODE {i + 1}", 10.5, PEACH if last else ACC, bold=True, autofit=False)
        text(s, x + 0.18, 2.7, w - 0.3, 0.55, title, 14.5, WHITE if last else INK, bold=True, font=SERIF, minpt=11, lh=1.0)
        for j, (lab, body, col) in enumerate([("HOOK", hk, ACC), ("BUILD-UP", bu, TEAL), ("TWIST", tw, PLUM)]):
            y = 3.35 + j * 1.0
            text(s, x + 0.18, y, w - 0.3, 0.24, lab, 9.5, col if not (last and col == PLUM) else PEACH, bold=True, autofit=False)
            text(s, x + 0.18, y + 0.23, w - 0.3, 0.75, body, 10.5 if j < 2 else 11.5, (SOFT if j < 2 else WHITE) if last else (MUTED if j < 2 else INK),
                 bold=j == 2, minpt=8.5, lh=1.05)
    tip(D, s, "Facts on screen come only from campaign-brief.md: Gula Melaka Cold Brew, SGD 6.80, Tiong Bahru, from 1 Feb 2027. Uncle Tan is fictional.", y=6.55, label="CHECK")
    s.notes_slide.notes_text_frame.text = (
        "Trainer demo (owner's story, v3.11): run the storyboard prompt live in Meta Muse with this premise, then compare its table with this slide. "
        "Episode list: " + " | ".join(f"Ep {i + 1} {t}: {h} / {b} / {w}" for i, (t, h, b, w) in enumerate(ST.DEMO_EPISODES)))
    return s


def character_set(D):
    s = D.new(); header(D, s, "Bonus · Micro-drama · Character set", "Lock the Look Once: Three Panels Keep Uncle Tan the Same in Every Clip",
                        "AI video redraws a person in every clip. Attach one character set to every episode prompt and the face, clothes and suitcase stay put.")
    text(s, 0.6, 2.35, 6.3, 0.3, "THE TEMPLATE · ONE IMAGE, THREE PANELS", 11.5, ACC, bold=True, autofit=False)
    panels = [("1", "Body, no head", "Front view from the neck down: clothes, hands, props.", "user"),
              ("2", "The back", "Full body from behind: hair, shirt, bag.", "users"),
              ("3", "Face close-up", "Front view: the face every clip must match.", "eyecheck")]
    for i, (n, t, d, ic) in enumerate(panels):
        x = 0.6 + i * 2.12
        card(s, x, 2.75, 1.98, 2.55, fill=LIGHT, shadow=False)
        icon(s, ic, x + 0.62, 3.0, 0.74, fill=TEAL if i != 2 else ACC)
        text(s, x + 0.1, 3.9, 1.78, 0.36, f"{n} · {t}", 13, INK, bold=True, font=SERIF, align="c", minpt=10)
        text(s, x + 0.12, 4.3, 1.74, 0.95, d, 10.5, MUTED, align="c", minpt=8.5)
    text(s, 0.6, 5.48, 6.3, 0.9, "Make one set per recurring character: Uncle Tan, and the barista if she speaks. Save the image; attach it to every episode.",
         12.5, INK, minpt=10)
    picture(s, asset("microdrama", "programmer-sheet.jpg"), 7.3, 2.75, maxw=5.4, maxh=2.4)
    s.shapes[-1]._element.nvPicPr.cNvPr.set("descr", "Example character set: the programmer from our series, three panels")
    text(s, 7.3, 2.35, 5.4, 0.3, "A FINISHED SET · FROM OUR PROGRAMMER SERIES", 11.5, ACC, bold=True, autofit=False)
    card(s, 7.3, 5.35, 5.4, 1.05, fill=CHAR)
    text(s, 7.5, 5.42, 5.0, 0.92, "Uncle Tan: 78, from Melaka, short white hair, blue checked shirt over a white singlet, grey slacks, brown sandals, an old leather suitcase.",
         11.5, WHITE, minpt=9, lh=1.08)
    tip(D, s, "Fictional people only: never upload a real colleague's or customer's face to build a character.", y=6.55, label="SAFE")
    s.notes_slide.notes_text_frame.text = "Character set prompt (also on the prompt slide and the Lab Prompts page):\n" + ST.CHARSET_PROMPT.replace("\\n", "\n")
    return s


SETS = [("programmer-sheet.jpg", "THE PERSON WHOSE JOB CHANGES", "The programmer: early 30s, short black hair, black rectangular glasses, navy polo and jeans."),
        ("hr-manager-sheet.jpg", "THE MANAGER WHO BRINGS THE NEWS", "The HR manager: mid-40s, shoulder-length black hair, navy blazer and white blouse.")]


def job_redesign(D):
    """v3.13 (owner, 27 Dec 2026): Story B, the job-redesign micro-drama from the ITE edition: brief, two character sets, prompts."""
    kick = "Bonus · Micro-drama · Story B"
    s = D.new(); header(D, s, kick, "Or Film a Job Changing Hands",
                        "Pick a job you know. In five episodes, one person goes from doing the routine to running the agent that does it.")
    steps = [("Pick a job", "A receptionist, an accounts clerk, a recruiter. Invent the person: name, age, clothes."),
             ("Make two character sets", "One for your person, one for their manager."),
             ("Film five episodes", "Both sets attached, about 10 seconds each, one prompt per episode."),
             ("Play it at the premiere", "Story B teams compete with the Kopi Kaki teams. Same screen, same vote.")]
    for i, (t_, d) in enumerate(steps):
        y = 2.4 + i * 0.98
        circle(s, 0.6, y + 0.08, 0.54, ACC); text(s, 0.6, y + 0.08, 0.54, 0.54, str(i + 1), 17, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, 1.35, y, 4.9, 0.36, t_, 17, INK, bold=True, font=SERIF, minpt=13)
        text(s, 1.35, y + 0.37, 4.9, 0.52, d, 12.5, MUTED, minpt=10)
    card(s, 6.6, 2.3, 6.1, 4.05, fill=CHAR)
    text(s, 6.9, 2.44, 5.5, 0.3, "EXAMPLE · THE RECEPTIONIST WHO RUNS THE FRONT DESK", 11.5, PEACH, bold=True, autofit=False)
    arc = [("Ep 1", "Forty calls before lunch, and three patients at the counter."), ("Ep 2", "“An AI agent will take the bookings.” Her smile drops."),
           ("Ep 3", "She writes the rules: which cases the agent books, which come to her."), ("Ep 4", "It gives a patient with chest pain a slot next Tuesday. She catches it."),
           ("Ep 5", "No queue. She shows the team how, and signs off the rules.")]
    for i, (e, d) in enumerate(arc):
        y = 2.86 + i * 0.68
        text(s, 6.9, y, 0.75, 0.6, e, 14, ACC, bold=True, font=SERIF, anchor="m", autofit=False)
        text(s, 7.7, y, 4.75, 0.6, d, 14, WHITE, font=SERIF, anchor="m", minpt=11)
    tip(D, s, "Fictional people only: no colleague's face or name, no company data.", y=6.5, label="SAFE")
    s.notes_slide.notes_text_frame.text = (
        "Story B: teams that prefer a workplace story film a job redesign. The receptionist is a made-up example. "
        "Episode 4 matters most: the agent slips and the person catches it, which shows why the job still needs a person. "
        "Ask each team: which task moved to the agent, and which decision did your character keep?")

    s = D.new(); header(D, s, kick + " · Two character sets", "Two Characters, Two Sets: Attach Both Every Time",
                        "This pair carried our programmer series across seven episodes. Your story needs the same two roles.")
    for i, (img, lab, d) in enumerate(SETS):
        y = 2.35 + i * 2.15
        picture(s, asset("microdrama", img), 0.6, y, maxw=6.3, maxh=1.98)
        s.shapes[-1]._element.nvPicPr.cNvPr.set("descr", "Character set, three panels. " + d)
        text(s, 7.25, y + 0.3, 5.4, 0.32, lab, 12.5, ACC, bold=True, autofit=False)
        text(s, 7.25, y + 0.68, 5.4, 1.1, d, 16, INK, font=SERIF, minpt=12)
    tip(D, s, "Give the two clearly different hair and clothes, or the video tool will mix them up.", y=6.6, label="TIP")
    s.notes_slide.notes_text_frame.text = "Character set prompt, run once per person:\n" + ST.JOB_SET_PROMPT + "\nThe characters are fictional."

    s = D.new(); header(D, s, kick + " · The prompts", "Two Prompts Take One Job from Routine to Sign-Off",
                        "Run the left prompt twice, once per character. Then run the right one five times, changing only the episode number.")
    for x, w, lab, body, dk in ((0.6, 4.6, "1 · CHARACTER SET, TWICE", ST.JOB_SET_PROMPT, True), (5.4, 7.3, "2 · ONE EPISODE AT A TIME", ST.JOB_EPISODES_PROMPT, False)):
        card(s, x, 2.35, w, 4.05, fill=CHAR if dk else WHITE)
        text(s, x + 0.28, 2.5, w - 0.55, 0.32, lab, 12, PEACH if dk else ACC, bold=True, autofit=False)
        text(s, x + 0.28, 2.88, w - 0.55, 3.42, body, 13.5, WHITE if dk else INK, minpt=10, lh=1.08)
    tip(D, s, "Copy both from the Lab Prompts page, bonus lab, Story B.", y=6.55, label="COPY")
    s.notes_slide.notes_text_frame.text = ("Both prompts are on the Lab Prompts page and in micro-drama-prompts.md. If the video tool runs out of credits, "
        "teams share the two character sets and one line per episode instead.")


def premiere_vote(D, C):
    """v3.12 (owner request): the bonus ends with a premiere; the class votes for the best series in a live poll."""
    s = D.new(dark=True); header(D, s, "Bonus · Micro-drama · Premiere vote · 5 min", "Premiere Night: Two Votes, Best Story and Best Video",
                                 "Each team plays its episodes on the big screen. Then the room votes twice on their phones; the bars race live.")
    teams = [("TEAM A", "Plays first", ACC), ("TEAM B", "Plays second", TEAL)]
    for i, (lab, sub, col) in enumerate(teams):
        x = 0.6 + i * 2.48
        card(s, x, 2.4, 2.32, 2.0, fill=K.PANEL, shadow=False); box(s, x, 2.4, 2.32, 0.08, fill=col)
        icon(s, "film", x + 0.82, 2.65, 0.68, fill=col)
        text(s, x, 3.42, 2.32, 0.45, lab, 20, WHITE, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
        text(s, x, 3.86, 2.32, 0.35, sub + " · ~1 min", 11.5, SOFT, align="c", autofit=False)
    # a dashed "add a team" card: the trainer adds Team C and more live
    from pptx.enum.dml import MSO_LINE_DASH_STYLE
    sh = K.box(s, 5.56, 2.4, 2.32, 2.0, fill=None, line=SOFT, lw=1.5, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
    sh.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    text(s, 5.56, 2.75, 2.32, 0.6, "+", 34, SOFT, bold=True, align="c", anchor="m", autofit=False)
    text(s, 5.66, 3.42, 2.12, 0.45, "TEAM C, D …", 17, SOFT, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    text(s, 5.66, 3.86, 2.12, 0.45, "Trainer adds them live", 11.5, SOFT, align="c", autofit=False)
    steps = [("1", "Play", "Each team plays its 4 to 7 episodes in order, no commentary.", ACC),
             ("Q1", "Story", "Better story: hooks, escalation and twists?", TEAL),
             ("Q2", "Video", "Better video: consistent characters and voice-over?", TEAL),
             ("4", "Debrief", "Winners name their hook. Everyone names one twist to steal.", ACC)]
    for i, (n, t, d, col) in enumerate(steps):
        y = 4.55 + i * 0.47
        circle(s, 0.6, y + 0.04, 0.4, col); text(s, 0.6, y + 0.04, 0.4, 0.4, n, 11.5 if len(n) > 1 else 13, WHITE, bold=True, align="c", anchor="m", autofit=False)
        text(s, 1.15, y, 1.2, 0.48, t, 14, WHITE, bold=True, font=SERIF, anchor="m", autofit=False)
        text(s, 2.3, y, 5.6, 0.48, d, 12.5, SOFT, anchor="m", minpt=10)
    card(s, 8.3, 2.35, 4.4, 4.1, fill=K.PANEL, shadow=False)   # bottom 6.45 clears the TRAINER strip at 6.55
    text(s, 8.3, 2.48, 4.4, 0.3, "SCAN TO VOTE", 11.5, ACC, bold=True, align="c", autofit=False)
    qr(s, C.VOTE_JOIN, 9.45, 2.92, 2.1, dark=True)
    text(s, 8.3, 5.12, 4.4, 0.45, " ".join(C.VOTE_CODE), 24, ACC, bold=True, font=SERIF, align="c", anchor="m", autofit=False)
    button(s, 8.55, 5.72, 1.95, 0.5, "Vote now", C.VOTE_JOIN, size=12.5)
    button(s, 10.55, 5.72, 1.95, 0.5, "Trainer link", C.VOTE_RESULTS, fill=TEAL, size=12.5)
    tip(D, s, "Trainer link: Next question → moves every phone to Q2 · + Add option adds Team C, D … to both questions · ↺ Reset poll starts over at Q1.",
        y=6.55, label="TRAINER")
    s.notes_slide.notes_text_frame.text = (
        "Premiere vote (owner request, v3.12): two questions. Q1: " + C.VOTE_Q1 + " Q2: " + C.VOTE_Q2 + " Trainer link = '" + C.VOTE_RESULTS + "': Next question → moves every phone from Q1 to Q2; + Add option and Reset poll live there too. The vote page (" + C.VOTE_JOIN + ") can also go on the projector: at full width it shows a Scan-to-join QR on the right. Before the class: open the trainer link on the projector and click Reset poll "
        "to clear the last class's votes. The poll starts with Team A and Team B. For a third or fourth team, click + Add option on the results "
        "screen and accept the suggested name (Team C, then Team D), then say yes to add it to the other question too; learners' phones show it at once and votes already cast are kept. "
        "Learners vote at " + C.VOTE_JOIN + " (room " + C.VOTE_CODE + "). Debrief: ask the winners which hook stopped the scroll, then ask "
        "everyone for one twist they would steal.")
    footer(D, s)
    return s


def topic3_summary(D):
    """v3.12 (QA, 10 Dec 2026): Topic 3 closes on a recap, as Topics 1 and 2 close on their labs."""
    K.cards(D, "Topic 3 · Summary", "Your AI Department Now Runs on a Clock, Under Your Approval", [
        ("Split the work", "The lead is the hub: it breaks one goal into jobs and hands each to the agent with the right tools, model and context.", "users"),
        ("Name the failure", "Wrong split, misread intent, wrong assignment, wrong context: your group traced each one in a simulated team.", "alert"),
        ("Brief a lead", "Hub & Spoke: Sasha briefed five agents and answered once. Kanban: Paco's four cards each waited for your yes.", "robot"),
        ("Put it on a clock", "A scheduled job drafts the posts every Monday. Nothing goes out until you approve it.", "clock"),
        ("Guard and ground", "Five security controls limit what agents see and do; RAG answers from Kopi Kaki's own files.", "shield"),
        ("Measure, then change", "Cycle time, first-pass acceptance, cost per accepted item and defect rate, before and after every change.", "check")],
        sub="Topic 3 in six moves: what you built, where it breaks, and the numbers that tell you it got better.", cols=3, desc_pt=13)
