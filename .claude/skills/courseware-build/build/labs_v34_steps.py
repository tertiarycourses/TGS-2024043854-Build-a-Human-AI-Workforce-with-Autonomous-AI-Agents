"""Detailed steps and copy-ready prompts for the Day 2 labs (v3.5: Hermes Desktop only — no command lines for learners).
Activity 4: one prompt hires five named bots and their group chat (v3.10, same method as Activity 5). Activity 5: one prompt builds the video team and its Kanban board.
Activity 6: scheduled jobs auto-generate next week's content. Bot Mode facts checked against the Hermes docs
(user-guide/bot-mode) on 31 Oct 2026; Desktop screens match the trainer's Hermes Desktop v0.22.5 screenshots."""
from labs_v22 import step

def S(title, body="", cmd=None, prompt=None, where=None, expect=None, decide=None):
    d = step(title, body=body, expect=expect) if expect else step(title, body=body)
    if cmd: d["cmd"] = cmd
    if prompt: d["prompt"] = prompt
    if where: d["where"] = where
    if decide: d["decide"] = decide
    return d

WSF = "Desktop/kopi-kaki"
COPY = ("In Finder (Mac) or File Explorer (Windows), open this lab's data folder from the unzipped course files, select everything and drag it "
        f"into your {WSF} folder. Choose Skip (do not replace) for files that already exist. "
        f"Then in Hermes Desktop click + (left of Ask anything) → Folder… and choose {WSF}: Mia now has this lab's files and AGENTS.md. "
        "Start the session with: 'Read AGENTS.md in the attached folder and follow it for this session.'")

# The Activity 4 team: name, title, one-line description and soul file; Mia hires them from one prompt (v3.10)
SOCIAL_TEAM = [
 ("Rafi", "Market Researcher", "Finds launch angles, audience insights and facts for Kopi Kaki posts; cites the source file for every fact.", "rafi"),
 ("Lin", "LinkedIn Writer", "Writes the founder's LinkedIn post: story, one proof point, call to action; professional Singapore English.", "lin"),
 ("Farah", "Facebook Writer", "Writes the neighbourhood Facebook post: pop-up dates, the 1 Feb opening, friendly kopitiam voice.", "farah"),
 ("Ivy", "Instagram Writer", "Writes the Instagram hook, caption and hashtags, plus a one-line image brief.", "ivy"),
 ("Pixel", "Image Creator", "Makes one on-brand 1080x1350 image per post and the review gallery that shows every post as it will look.", "pixel"),
]
VIDEO_TEAM = [("video-researcher", "Extracts the facts the video may use: claim | source file | exact quote"),
              ("scriptwriter", "Turns research.md into a 20-second, 4-scene script, then waits for the founder"),
              ("voice-over", "Records the narration from the APPROVED script with Hermes text-to-speech"),
              ("video-producer", "Renders the APPROVED script into a 1080x1920 MP4 with HyperFrames"),
              ("video-reviewer", "Independently checks the video against the QA checklist and sends the founder a review link")]

# ---------------------------------------------------------------- Activity 4 · five named bots in one group chat
def act4(L):
    L["prereq"] = ["Topic 2 setup done: Hermes Desktop with a working model; Telegram connected",
                   "Activity 2 website and Activity 3 deck saved — the team reuses their facts",
                   f"This lab's data/ dragged into {WSF} (souls/ holds the five role files; tools/make_post_image.py makes the images)"]
    hire = "\n".join(f"- {n} · {t} · {d} (role file souls/{f}.SOUL.md)" for n, t, d, f in SOCIAL_TEAM)
    L["steps"] = [
     S("Copy the team files into your company folder (3 min)", COPY + " souls/ holds one role file per bot: who it is, what it writes and the rules it must never break.",
       expect="souls/ lists rafi, lin, farah, ivy and pixel .SOUL.md files."),
     S("One prompt: hire the social team and its group chat (10 min)",
       "This is the prompt method you will use again for the video team in Activity 5: you describe the team; Mia creates every bot with its role file as its SOUL.md, so you never paste a role file by hand. "
       "Each new bot appears in the Bots tab and says hello in its own Bot Chat; the roster may list a bot by its title (Instagram Writer) but it still answers as Ivy. "
       "If Mia says she cannot make the group chat from chat, right-click Rafi → Manage groups → create 'Kopi Social Team' inline, then add Lin, Farah, Ivy and Pixel the same way (a group holds 2–6 bots). "
       "If a bot says it has no model, open Settings → Providers → Accounts, click that bot under 'Applies to' and sign in with ChatGPT or Codex Subscription: sign-ins are not copied to new bots.",
       where=f"Hermes Desktop — Mia, folder {WSF}",
       prompt="Hire my social media team as five bots and put them in one group chat. Workspace: Desktop/kopi-kaki.\n"
              "1. Create these five bots (Hermes profiles) by cloning your settings. Give each the name, title and description shown, and use its role file as its SOUL.md:\n" + hire + "\n"
              "2. Create a group chat called 'Kopi Social Team' with all five bots.\n"
              "3. Ask each bot to introduce itself to the founder of Kopi Kaki Co. in two sentences.\n"
              "4. Show me the team as one table: name, title, role file, in the group (yes/no). Never post anything publicly.",
       expect="A five-row table. The Bots tab lists the five bots, each with a hello in its Bot Chat, and 'Kopi Social Team · 5 bots'.",
       decide="Check the table: five bots, each with the right role file, all five in Kopi Social Team."),
     S("Meet your team (4 min)",
       "Click each bot to open its Bot Chat and check that it answers in its own role. Then click Kopi Social Team → Open chat: the room should list all five members. "
       "In a group, your message starts up to three rounds of bot turns; bots hand work to each other with @name and ask you with @user.",
       where="Hermes Desktop → Bots tab → Rafi (then Lin)",
       prompt="Hi, I'm the founder of Kopi Kaki Co. In two sentences: what is your job on my marketing team, and which files in my Desktop/kopi-kaki folder will you read first?",
       expect="Each bot describes its own role and names AGENTS.md, campaign-brief.md and brand-guide.md."),
     S("Post the brief and watch them hand off (13 min)",
       "One message briefs the whole team. Rafi researches first; the three writers start when Rafi hands off. Watch the room: who speaks, who passes, who asks you.",
       where="Hermes Desktop → Kopi Social Team (group chat)",
       prompt="Team, we launch the Gula Melaka Cold Brew on 1 Feb 2027. Work in Desktop/kopi-kaki and follow AGENTS.md, brand-guide.md and compliance-rules.md.\n"
              "@rafi research first: write outputs/social/research.md with 3 launch angles, the top 3 things tasters loved (with review IDs) and 5 approved facts with their source file. Then hand off to @lin @farah @ivy.\n"
              "@lin write outputs/social/linkedin.md, @farah write outputs/social/facebook.md, @ivy write outputs/social/instagram.md — each from research.md and your own role file.\n"
              "Never post anything. If you are unsure about a fact, ask me with @user.",
       expect="research.md first, then three platform drafts; anything uncertain comes to you as an @user question."),
     S("Ask Pixel for the images and the gallery (6 min)",
       "Pixel makes one image per post with the small image tool in your folder and builds one page that shows every post the way it would look on its platform.",
       where="Hermes Desktop → Kopi Social Team",
       prompt="@pixel make one 1080x1350 image for each of linkedin.md, facebook.md and instagram.md with tools/make_post_image.py (Python from .office-venv), save them in outputs/social/images/, then build outputs/social/gallery.html with one card per platform and open it for me.",
       expect="gallery.html opens: three platform cards, each with its image, copy and hashtags."),
     S("Review like the founder: APPROVE, EDIT or REJECT (8 min)",
       "Check every post against brand-guide.md and compliance-rules.md: price SGD 6.80, launch 1 Feb 2027, SHIOK20 terms if the code appears, no health or halal claims, no competitor bashing. Send one post back with a concrete edit.",
       where="Hermes Desktop → Kopi Social Team",
       prompt="My decisions:\n- LinkedIn: APPROVE\n- Facebook: EDIT — @farah put the first pop-up date in the first line and cut the post to 80 words\n- Instagram: APPROVE\n"
              "@pixel when Farah is done, refresh the gallery and record every decision with today's date and my reason in outputs/social/approval-log.md.",
       expect="Farah revises; the gallery shows the edited Facebook post; approval-log.md has three rows.",
       decide="Which posts are ready, which need a concrete change; nothing is published."),
     S("Reflect: team versus one agent (6 min)", "Compare the bots with Mia working alone in Activities 2 and 3.",
       where="Hermes Desktop → Mia (your first session)",
       prompt="Compare today's five-bot group chat with you working alone on Day 1: time to first draft, how different the three posts sound, number of my edits, and coordination overhead. Give me a 5-row table and one recommendation: when should Kopi Kaki use a group of bots, and when one agent?",
       expect="A short evidence-based comparison you can discuss in class."),
    ]
    L["verify"] = ["Five bots hired by one prompt, each with its title and role file as SOUL.md", "The group 'Kopi Social Team' shows the hand-off: research → three writers → images",
                   "gallery.html shows three platform posts with images", "approval-log.md records a decision for every post; nothing was posted publicly"]
    L["trouble"] = [("A bot has no model", "Settings → Providers → Accounts → click the bot under 'Applies to' → ChatGPT or Codex Subscription → sign in. Sign-ins are not copied to new bots."),
                    ("Mia cannot create the group chat", "Right-click Rafi → Manage groups → create 'Kopi Social Team' inline, then add the other four bots the same way."),
                    ("A bot ignores its role", "Ask Mia: 'Show me the SOUL.md of <bot>. Does it match souls/<name>.SOUL.md?' and ask her to fix it."),
                    ("Nobody answers in the group", "@mention the bot you want (@rafi …). A message with no mention lets each bot decide whether to speak."),
                    ("The room stops after three rounds", "That is the safety cap. Send a short follow-up: '@lin @farah @ivy please continue from research.md'."),
                    ("Image tool fails", "Ask Mia in your own session: 'Install Pillow into .office-venv in Desktop/kopi-kaki.'"),
                    ("A writer invents a price or promo", "Reply '@<writer> use only product-catalogue.csv and campaign-brief.md' and add the rule to its role file (Edit Profile → SOUL.md).")]
    L["challenge"] = "Ask Mia to hire a sixth bot, Tash the TikTok Writer, and add her to the group and ask for a 15-second script. What did the extra specialist cost in time and review effort, and was it worth it?"

# ---------------------------------------------------------------- Activity 5 · Kanban video team built by prompt (PP Task 3)
def act5(L):
    L["prereq"] = ["Activity 4 done", f"This lab's data/ dragged into {WSF} (souls/, tasks/, DESIGN.md and video-qa-checklist.md)",
                   "Lab laptops: Node.js 22+ and FFmpeg for HyperFrames — Mia checks them for you; the trainer installs anything missing before class",
                   "Settings → Voice → Text to speech set to Edge (free) from the Topic 2 setup"]
    team = "\n".join(f"- {n}: {d} (role file souls/{n}.SOUL.md)" for n, d in VIDEO_TEAM)
    L["steps"] = [
     S("Copy the video team files (2 min)", COPY,
       expect="souls/ now also lists video-researcher, scriptwriter, voice-over, video-producer and video-reviewer; tasks/ has v1–v5."),
     S("Install the video skill — by asking (8 min)",
       "HyperFrames (HeyGen) writes each scene as HTML and renders an MP4 — the team's renderer. Remotion (React) and Manim (maths animation) are alternatives worth knowing. "
       "You can also search 'hyperframes' in Capabilities → Skills and click Install.",
       where=f"Hermes Desktop — Mia, folder {WSF}",
       prompt="Install the official hyperframes skill from the Hermes skills hub. Read its SKILL.md first and tell me what it needs. Then check that this laptop has what it needs (Node.js 22 or newer, FFmpeg, a browser) and run its health check. If anything is missing, tell me exactly what to ask the trainer to install. Do not change system settings.",
       expect="'hyperframes' appears in Capabilities → Skills and the health check passes (or Mia names what is missing)."),
     S("One prompt: hire the video team and build its Kanban board (10 min)",
       "This is the prompt method: you describe the team and the work; Mia creates the five agents (they also appear in the Bots tab) and the Kanban board with your two HUMAN gates.",
       where=f"Hermes Desktop — Mia, folder {WSF}",
       prompt="Build my video production team and its Kanban board. Workspace: Desktop/kopi-kaki.\n"
              "1. Create these five agents (Hermes profiles) by cloning your settings, each with its role file as SOUL.md and the description shown:\n" + team + "\n"
              "2. Create a Kanban board for tenant kopi-video with these cards:\n"
              "   1 Research the launch video · video-researcher · body tasks/v1-research.md\n"
              "   2 Write the 20-second script · scriptwriter · parent 1 · body tasks/v2-script.md\n"
              "   3 HUMAN: approve the script · unassigned · parent 2 · only I complete it\n"
              "   4 Record the voice-over · voice-over · parent 3 · body tasks/v3-voice.md\n"
              "   5 Render the video · video-producer · parents 3 and 4 · skill hyperframes · body tasks/v4-produce.md\n"
              "   6 Review and send me the link · video-reviewer · parent 5 · body tasks/v5-review.md\n"
              "   7 HUMAN: approve the exact video · unassigned · parent 6 · only I complete it\n"
              "3. Show me the agents and the cards (ID, assignee, parents) as two tables. Never publish or post the video anywhere.",
       expect="Two tables: five agents, seven cards with two unassigned HUMAN cards. The agents appear in the Bots tab."),
     S("Watch the board work (15 min)",
       "Open Kanban in the left sidebar and choose the kopi-video board. A card runs only when every parent is done; your HUMAN card holds everything after it. Open a card to read its run history and output.",
       expect="Research runs first, then the script; card 3 (yours) waits."),
     S("Check the research — grounding (5 min)",
       "The researcher may only use facts it can point to in a source file: this is grounding, the same idea as retrieval-augmented generation (RAG). Check two claims yourself.",
       where="Hermes Desktop — Mia",
       prompt="Open outputs/video/research.md for me and pick two claims. For each, show me the exact line in the source file that supports it.",
       expect="Every claim names its source file and quote; unsupported ideas are marked UNVERIFIED."),
     S("Approve the script — your first gate (5 min)",
       "Read script.md: four scenes, 20 seconds, on-screen text of seven words or fewer per scene, price SGD 6.80, launch 1 Feb 2027, no health or halal claims. Approve it, or ask for one change first.",
       where="Hermes Desktop — Mia",
       prompt="I have read outputs/video/script.md and APPROVE it as written. Record my approval with today's date in outputs/video/approvals.md, then complete the 'HUMAN: approve the script' card on the kopi-video board for me.",
       expect="The voice-over and render cards start.", decide="Is every word on screen true, on-brand and allowed?"),
     S("Production and voice-over (35 min, mostly the team rendering)",
       "The voice-over agent records the narration with Hermes's free text-to-speech; the producer builds the HyperFrames video and adds the narration. Check the real file, not the success message.",
       where="Hermes Desktop — Mia",
       prompt="Check outputs/video/final.mp4 for me: does it exist, what are its width, height and duration, and does it have an audio track? Answer in one line per check.",
       expect="final.mp4 exists, 1080×1920, about 20 seconds, with audio."),
     S("Independent review and the review link (10 min)",
       "The reviewer checks every scene against video-qa-checklist.md (V1–V9) and the sources, writes review.md with the file's SHA-256 fingerprint, starts a local link and messages you on Telegram. The link works on your laptop only.",
       expect="A Telegram message with the review link (http://localhost:8765/final.mp4), PASS/FAIL per check and the SHA-256."),
     S("Approve the exact video — your final gate (10 min)",
       "Watch the whole video from the link. If anything is wrong, request one revision: the producer re-renders, the reviewer re-checks, and the new file gets a new fingerprint — your old approval does not carry over.",
       where="Hermes Desktop — Mia",
       prompt="I watched http://localhost:8765/final.mp4 to the end. Check that its SHA-256 matches review.md. If it matches, record 'APPROVE <sha256>' with today's date in outputs/video/approvals.md and complete the 'HUMAN: approve the exact video' card for me. Do not post or publish the video anywhere.",
       expect="approvals.md shows APPROVE with the same fingerprint as review.md.", decide="Accept this exact file, or request one revision."),
     S("Capture your PP Task 3 evidence (5 min)",
       "Take TWO readable screenshots of your own work: (A) the Kanban view in Hermes Desktop showing the agent names, a dependency or HUMAN gate and the video task; (B) final.mp4 playing in a media player. Hide keys and private data. Keep final.mp4, research.md, review.md and approvals.md."),
     S("Reflect: what did the team buy you? (5 min)", "Compare effort, cost and quality.",
       where="Hermes Desktop — Mia",
       prompt="Summarise the kopi-video run: total time, number of runs per card, what the reviewer caught, my revisions and an estimated model cost. Compare with an agency quote of SGD 3,000 and two weeks. What would you change in one role file to cut my review time next week?",
       expect="An honest summary including what failed."),
    ]
    L["verify"] = ["hyperframes installed and its health check passes", "Five video agents and a seven-card board with two HUMAN gates, created by one prompt",
                   "research.md links every claim to a source file", "final.mp4 is 1080×1920, ~20 s, with narration",
                   "review.md passes V1–V9 with evidence; approvals.md fingerprint = file fingerprint", "PP Task 3: two screenshots — Kanban board and the video playing"]
    L["trouble"] = [("Cards stay waiting and never run", "Keep Hermes Desktop open. Ask Mia: 'Why is card <n> on kopi-video not running?'"),
                    ("HyperFrames health check fails", "Node.js or FFmpeg is missing: ask the trainer; Mia tells you exactly which one."),
                    ("Render card ran before your approval", "The card was created without the HUMAN card as parent. Ask Mia to block it, fix the parent and re-run."),
                    ("No audio in final.mp4", "Ask Mia to check the narration file exists and to have the producer re-render with it."),
                    ("Review link does not open", "Open it on the same laptop; ask the reviewer to start the link again.")]
    L["challenge"] = "Ask Mia to add a second cut: a 1:1 square version from the same script. How much extra review does a second format cost you?"

# ---------------------------------------------------------------- Activity 6 · scheduled jobs auto-generate content
def act6(L):
    L["prereq"] = ["Activities 4 and 5 done (bots, role files and the kopi-video board exist)", "Telegram connected with /sethome from the Topic 2 setup",
                   "Hermes Desktop stays open while a job runs (on a laptop that sleeps, nothing runs)"]
    L["steps"] = [
     S("Read a scheduled job like a recipe (3 min)",
       "Open Scheduled jobs in the left sidebar and click your Morning email brief. Every job has the same parts: a name, a frequency, the next run, where it delivers, and the prompt it runs. "
       "Pause stops it; Trigger now runs it immediately. The Blueprints list shows ready-made jobs (Weekly review, Competitor news watch, Topic news digest …).",
       expect="You can point to the frequency, the delivery target, the prompt, Pause and Trigger now."),
     S("Monday 9:00: the week's social drafts (6 min)",
       "The job starts the work; you still approve. It writes drafts into a dated folder and tells you on Telegram — it never posts.",
       where=f"Hermes Desktop — Mia, folder {WSF}",
       prompt="Create a scheduled job called 'Weekly social drafts' that runs every Monday at 9:00 Asia/Singapore time and delivers to my Telegram.\n"
              "Job: in Desktop/kopi-kaki, read campaign-brief.md, research.md and last week's approval-log.md. Following the rules in souls/lin.SOUL.md, souls/farah.SOUL.md and souls/ivy.SOUL.md, draft this week's LinkedIn, Facebook and Instagram posts into outputs/social/weekly/<date>/, "
              "make one image per post with tools/make_post_image.py and a gallery.html. Then message me: 'Drafts ready — reply APPROVE, EDIT or REJECT per post'. Never post or publish anything.\n"
              "Show me the job when it is saved.",
       expect="'Weekly social drafts' appears in Scheduled jobs: every Monday 9:00, delivered to Telegram."),
     S("Friday 10:00: a new video draft on the board (6 min)",
       "This job does not make the video itself: it starts a new run on the Kanban board, so your two HUMAN gates still hold.",
       where=f"Hermes Desktop — Mia, folder {WSF}",
       prompt="Create a scheduled job called 'Weekly video draft' that runs every Friday at 10:00 Asia/Singapore time and delivers to my Telegram.\n"
              "Job: on the kopi-video Kanban board, create a new run for a 15-second clip about this week's best-performing angle from outputs/social/approval-log.md: the same seven cards as Activity 5 with both HUMAN gates (approve the script, approve the exact video). "
              "Message me when the script is waiting for my approval. Nothing is rendered before I approve the script; nothing is published.\n"
              "Show me the job when it is saved.",
       expect="'Weekly video draft' appears in Scheduled jobs: every Friday 10:00."),
     S("Test both now with Trigger now (6 min)",
       "Do not wait until Monday. In Scheduled jobs open each job and click Trigger now. Check Telegram, the new dated folder in outputs/social/weekly/ and the new cards on the kopi-video board.",
       expect="Two Telegram messages; a dated drafts folder with three posts and a gallery; new kopi-video cards waiting at your HUMAN gate."),
     S("Log it and stay in control (4 min)",
       "Automation you cannot see is automation you cannot trust. Record what each job does, then pause the video job after class so it does not spend model credits while nobody is watching.",
       where="Hermes Desktop — Mia",
       prompt="Write outputs/automation/cron-log.md: one row per scheduled job with name, schedule, what the test run produced, model time used, and what still needs my approval. Then list my scheduled jobs with their next run time.",
       expect="cron-log.md with three rows (morning brief, social drafts, video draft); you paused 'Weekly video draft' in Scheduled jobs.",
       decide="Which jobs keep running after class, and which do you pause?"),
    ]
    L["verify"] = ["Scheduled jobs lists 'Weekly social drafts' (Mon 9:00) and 'Weekly video draft' (Fri 10:00)",
                   "Trigger now produced dated drafts, a gallery and new kopi-video cards", "Telegram received both notifications",
                   "Nothing was posted or rendered without your approval", "cron-log.md records every job; the video job is paused after class"]
    L["trouble"] = [("Job never runs", "Hermes Desktop must be open and the laptop awake at that time. Use Trigger now to test."),
                    ("No Telegram message", "Send /sethome in your Telegram chat with Mia, then Trigger now again."),
                    ("Wrong time", "Ask Mia to set the job's timezone to Asia/Singapore, or edit the frequency in Scheduled jobs."),
                    ("The job did more than asked", "Pause it, then tell Mia exactly what to remove from its prompt. Approval steps never move into a cron.")]
    L["challenge"] = "Use the Competitor news watch blueprint for Kopi Kaki's six competitors. What should the job do when it finds a price cut: alert you, or draft a response for your approval?"

# ---------------------------------------------------------------- v3.11 · Topic 3 group activity · three multi-agent simulators
SIM = "https://tertiarycourses.github.io/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents/simulators/"
# Demo mode builds its posts from a short topic: a long brief with dates and prices comes back garbled (run on the live page, 26 Dec 2026).
SIM_SOCIAL = "Launch of Kopi Kaki's Gula Melaka Cold Brew"
SIM_SUPPORT = ("Hi, I pre-ordered 3 Gula Melaka Cold Brews on the app for pick-up at Tiong Bahru on 1 Feb but I was charged twice. "
               "Can I get a refund for the extra charge?")
SIM_ANIM = "A robot barista learns to make the perfect Gula Melaka Cold Brew"

def group_sims(L):
    L["prereq"] = ["A laptop browser (Chrome, Edge or Safari); nothing to install",
                   "Your group: about a third of the class. Group 1 social media, Group 2 customer support, Group 3 animation",
                   "Optional, for live mode: your own Anthropic API key from console.anthropic.com (pay-as-you-go)"]
    L["steps"] = [
     S("Watch the trainer demo: the social media team (5 min)",
       f"The trainer opens {SIM}social-media.html and sends the request below. Watch Mia (coordinator) hand the topic to Rafi (research), then Lin, "
       "Farah and Ivy write the LinkedIn, Facebook and Instagram posts in parallel while Pixel designs the visuals. Each robot's status chip shows Working, Done or Waiting for you.",
       where="Social Media Team simulator · chat box", prompt=SIM_SOCIAL,
       expect="Three platform mock-ups, research notes with sources, then Approve / Request changes / Reject.",
       decide="The trainer asks for one change (a shorter Instagram caption): only Ivy reruns."),
     S("Open your group's simulator (2 min)",
       f"Scan the QR code on the slide or open {SIM} and pick your group's card. Demo mode is on by default: it needs no key and works on slow Wi-Fi. "
       "Every robot is one agent with a name, a role and its own rules; the coordinator is the hub."),
     S("All three groups run now (10 min) · Group 1: social media marketing team",
       "Run Mia's team on your own angle: change the audience (students, tourists, families) and compare the three posts with the demo run.",
       where="Social Media Team simulator · chat box",
       prompt="Launch of Kopi Kaki's Gula Melaka Cold Brew for [students / tourists / families]",
       expect="Three platform posts with visuals, waiting for your decision. Look for what is missing: no price and no opening date, because nobody told the team.",
       decide="Approve one post, request a change to another, reject the third. Who reruns each time?"),
     S("At the same time · Group 2: customer support team",
       "Tara the triage coordinator routes the ticket; Kai, the knowledge-base agent, finds the policy (a small RAG search you can see); the specialists draft; "
       "Joy checks the tone; a refund or an angry customer comes to you.",
       where="Customer Support Team simulator · chat box", prompt=SIM_SUPPORT,
       expect="A drafted reply, the routing decision, the policy it cites and the priority; you Approve, Edit or Escalate.",
       decide="Would you send this reply as is? Compare it with the ticket: the customer was charged twice, but the Demo reply talks about damaged goods. Which of the four failures is that?"),
     S("At the same time · Group 3: animation studio team",
       "Remy the director hands your idea to Quill (script), Sketch (storyboard), Coco (characters), Echo (sound), Flip (animation) and Splice (editing). When they finish, the short plays in the page.",
       where="Animation Studio simulator · chat box", prompt=SIM_ANIM,
       expect="A script, storyboard panels, a character sheet, then the animated short with captions (play, pause, replay)."),
     S("Spot the failure point (5 min)",
       "As a group, write notes.md: the coordinator, the specialists, who worked in parallel and where you approved. Then pick ONE of the four failure modes "
       "(wrong split, misread intent, wrong assignment, wrong context) that could hit your team on a real job, and the guard that would catch it.",
       expect="notes.md with one named failure point and one guard."),
     S("Report back (3 min, one per group)",
       "One speaker per group: what the team did, the riskiest hand-off you saw, and the guard you would add."),
     S("Vote in the live poll (5 min)",
       "Scan the QR code on the poll slide with your phone: will humans and AI agents work as one team in your workplace by the end of 2027? Vote, then tell the person beside you why."),
    ]
    L["verify"] = ["Your group's simulator ran to the approval step", "You captured the team mid-run with two or more robots working",
                   "notes.md names the coordinator, the parallel agents, the human decision, one failure point and its guard"]
    L["trouble"] = [("Nothing moves", "Press Reset, then send the request again. Demo mode needs no key."),
                    ("Live mode says the key is invalid", "Check it starts with sk-ant- and has credit at console.anthropic.com; or switch back to Demo."),
                    ("Too many requests (429)", "Wait a minute or use Demo mode; a classroom sharing one key hits the rate limit fast."),
                    ("The page looks cramped", "Zoom the browser to 90% or use a laptop screen, not a phone.")]
    L["challenge"] = "Design a fourth permanent team for your own department: name the coordinator and three specialists, what each one owns, and the one decision that always comes back to you."

# ---------------------------------------------------------------- v3.11 · Bonus · micro-drama with Meta Muse (replaces Paperclip)
STORYBOARD_PROMPT = (
    "You are a micro-drama writer. Write the storyboard for a [5]-episode vertical micro-drama (9:16, about 10 seconds per episode) "
    "for [Kopi Kaki's Gula Melaka Cold Brew launch].\n"
    "Premise: [an old man flies into Singapore to find the biggest dream of his life; the twist is that his dream is a cup of Gula Melaka Cold Brew].\n"
    "Every episode has three beats: HOOK (the first 2 seconds: a line or image that stops the scroll), BUILD-UP (raise the stakes), "
    "TWIST (an ending that makes people watch the next episode).\n"
    "Across the series: episode 1 is the hook, the middle episodes build up, the last episode is the big twist.\n"
    "For each episode give: title, setting, characters, the three beats as shots, one line of dialogue, and on-screen text of 6 words or fewer.\n"
    "Facts (use only these): [Gula Melaka Cold Brew, SGD 6.80, Kopi Kaki Tiong Bahru flagship, opens 1 Feb 2027, #ShiokColdBrew].\n"
    "Rules: fictional people only; no health or halal claims; no other brands. Return a table, one row per episode.")
CHARSET_PROMPT = (
    "Create a character set for [Uncle Tan]: [a 78-year-old man from Melaka, thin and slightly stooped, short white hair, kind wrinkled smile, "
    "white singlet under an open short-sleeved blue checked shirt, grey slacks, brown sandals, carrying an old brown leather suitcase].\n"
    "One image, three panels side by side on a plain light grey background:\n"
    "1. Full body from the neck down, WITHOUT the head, front view.\n"
    "2. Full body from the back.\n"
    "3. A close-up of the face, front view, gentle smile.\n"
    "Same clothes, colours and proportions in all three panels. Photorealistic, soft daylight, no text.")
EPISODE_PROMPT = (
    "Create episode [5] of [5] of the micro-drama '[Uncle Tan's Biggest Dream]': vertical 9:16, about 10 seconds.\n"
    "Use the attached character set for [Uncle Tan]: keep the same face, hair, clothes and suitcase.\n"
    "Setting: [Kopi Kaki's Tiong Bahru flagship on opening morning, 1 Feb 2027].\n"
    "HOOK (0-3 s): [he stops outside the cafe and sniffs the air].\n"
    "BUILD-UP (3-7 s): [a barista pours gula melaka syrup and coconut cream over cold brew; he takes the first sip].\n"
    "TWIST (7-10 s): [he smiles, eyes wet, and says the line].\n"
    "Dialogue: '[YES. This is my biggest dream.]'\n"
    "On-screen text: '[Gula Melaka Cold Brew · from 1 Feb]'\n"
    "Style: cinematic, warm Singapore daylight, natural colour. No other brands, no health claims.")
# Story B (v3.13, from the ITE edition): a job redesign instead of the product launch
JOB_SET_PROMPT = (
    "Create a character set of [name, role]: [age, look, hair, clothes].\n"
    "One image, three panels on a plain light grey background:\n"
    "1. Full body from the neck down, WITHOUT the head, front view.\n"
    "2. Full body from the back.\n"
    "3. A close-up of the face, front view.\n"
    "Same clothes and colours in all three panels. A fictional person. No text.")
JOB_EPISODES_PROMPT = (
    "Create episode [1] of 5 of the micro-drama '[The Receptionist Who Runs the Front Desk Team]': vertical 9:16, about 10 seconds, in a [Singapore clinic].\n"
    "Use the two attached character sets, [name] and [their manager]: same faces, hair and clothes in every episode.\n"
    "The five episodes, make only the one I ask for:\n"
    "Ep 1: [name] at work today, buried in [the routine task the agent will take].\n"
    "Ep 2: the manager says an AI agent will do [that task] from now on; [name] looks worried.\n"
    "Ep 3: [name] sets the goal and checks the agent's work: [the decision they now own].\n"
    "Ep 4: the agent gets one case wrong; [name] catches it.\n"
    "Ep 5: [name] shows the result to the team and signs it off.\n"
    "Open with a hook in the first 2 seconds and end on a twist. Fictional people only, no company names or logos.")
DEMO_EPISODES = [   # (title, hook, build-up, twist) — the trainer's demo story, v3.11
    ("The Arrival", "Uncle Tan, 78, steps out at Changi with an old suitcase.", "A young taxi driver asks why he came.",
     "“To find the biggest dream of my life.”"),
    ("A Million Dollars?", "At Marina Bay a man in a suit waves a giant cheque at him.", "Cameras flash; a crowd cheers his name.",
     "He shakes his head: “NO.”"),
    ("A Big House?", "An agent unlocks a Sentosa Cove bungalow for him.", "Infinity pool, gold taps, a view of the sea.",
     "He leaves the key on the table: “NO.”"),
    ("A Luxury Car?", "On Orchard Road a red sports car purrs beside him.", "The salesman holds out the key and revs the engine.",
     "“NO.” He turns and follows the smell of kopi."),
    ("The Biggest Dream", "He stops outside Kopi Kaki, Tiong Bahru, opening day 1 Feb 2027.",
     "Gula melaka syrup and coconut cream swirl into cold brew; first sip.", "“YES. This is my biggest dream.”"),
]

def bonus(L, raw):
    L["prereq"] = ["Meta Muse in the Meta AI app or meta.ai (you joined it in Activity 1)",
                   "This lab's data/: brand-guide.md, campaign-brief.md, compliance-rules.md (the facts your episodes may show)",
                   "Optional: a YouTube channel, to share the episodes as Unlisted"]
    L["steps"] = [
     S("Learn the shape: hook, build-up, twist (3 min)",
       "A micro-drama is a series of vertical episodes of about 10 seconds. Each one opens with a HOOK in the first 2 seconds, BUILDS UP the stakes and ends on a "
       "TWIST that makes people watch the next one. The series has the same shape: episode 1 hooks, the middle episodes build up, the last one twists. "
       "Demo story: Uncle Tan flies into Singapore to find the biggest dream of his life. A million dollars? NO. A big house? NO. A luxury car? NO. "
       "A Gula Melaka Cold Brew at Kopi Kaki? YES. To see the format, watch The $500 Dinner Date (Cortexa Films, YouTube Shorts): https://www.youtube.com/shorts/HY3TKF94IW8 and name its hook, build-up and twist."),
     S("Write the storyboard (12 min)", "Use the demo premise or your own. Keep 4 to 7 episodes. Read every row before you film: cut anything that breaks the brief.",
       where="Meta Muse chat (attach campaign-brief.md if your app accepts files)", prompt=STORYBOARD_PROMPT,
       expect="A table: one row per episode, each with a hook, a build-up, a twist, a line of dialogue and short on-screen text.",
       decide="Does every twist make you want the next episode? Are the date, price and place right?"),
     S("Make the character set (10 min)",
       "Run the prompt once per recurring character (Uncle Tan, and the barista if you use one). Save each image: you attach it to every episode.",
       where="Meta Muse chat", prompt=CHARSET_PROMPT,
       expect="One image with three panels: body without the head, the back, a close-up of the face."),
     S("Film one episode per prompt (25 min)",
       "Attach the character set, paste the prompt, fill every [ ] from your storyboard row, and generate. Repeat for each episode (4 to 7). "
       "If Muse makes a still image first, use its animate option to turn it into a clip.",
       where="Meta Muse chat, character set attached", prompt=EPISODE_PROMPT,
       expect="4 to 7 clips with the same face, hair and clothes in each.",
       decide="Same person in every clip? Any wrong fact, logo or claim on screen? Regenerate that episode only."),
     S("Story B, instead of step 3: two character sets for a job redesign",
       "Rather film a job than a drink? Pick a job you know, such as a receptionist, an accounts clerk or a recruiter, and invent the person who does it. "
       "Run this prompt twice: once for that person, once for their manager. Your storyboard is the five-episode list in the next prompt.",
       where="Meta Muse chat", prompt=JOB_SET_PROMPT,
       expect="Two images, three panels each: the person whose job changes, and their manager."),
     S("Story B, instead of step 4: film the job changing hands",
       "Attach both character sets, fill the [ ] and generate. Change the episode number and run it again until you have all five.",
       where="Meta Muse chat, both character sets attached", prompt=JOB_EPISODES_PROMPT,
       expect="Five clips that take one person from doing the routine to owning the result.",
       decide="Which task did the agent take, and which decision did your character keep? If a viewer cannot tell, film episode 3 again."),
     S("Review and share (5 min)",
       "Play the episodes in order. Check the price (SGD 6.80), the date (1 Feb 2027) and the place (Tiong Bahru) against campaign-brief.md, and that nothing claims health benefits. Story B: check that no real person, company or logo appears. "
       "Share as YouTube Unlisted or a shared folder with your team. If the video tool runs out of time, share the storyboard and the character set instead."),
     S("Premiere and vote (5 min)",
       "Each team plays its episodes in order on the big screen (about 1 minute per team). Then everyone votes twice: "
       "scan the QR on the slide or open https://alfredang.github.io/livepoll/?join=217813 (room 217813). "
       "Q1: which micro-drama has the better story, in terms of hooks, escalation and twists? "
       "Q2: which micro-drama has the better video quality, with consistent characters and voice-over? "
       "Your phone moves to Q2 when the trainer does. More than two teams? The trainer adds Team C and more to both questions; your phone shows the new team at once.",
       where="Your phone: alfredang.github.io/livepoll, room 217813",
       expect="Two live bar charts on the projector: best story and best video; the winning teams take a bow.",
       decide="Which hook stopped you scrolling, and which twist made you want episode 2?"),
    ]
    L["verify"] = ["storyboard.md has 4 to 7 episodes, each with a hook, a build-up and a twist",
                   "A character set with three panels for every recurring character",
                   "Every episode was made with the set attached; the hero looks the same throughout",
                   "Every on-screen fact matches campaign-brief.md; no health or halal claims (Story B: no real people, companies or logos)",
                   "Your team played its episodes and the class voted on story (Q1) and video (Q2) in the premiere poll"]
    L["trouble"] = [("The face changes between clips", "Attach the character set to every episode and repeat the look in words (hair, clothes, suitcase)."),
                    ("One long clip instead of an episode", "Ask for one episode per prompt, about 10 seconds."),
                    ("Muse makes images, not video", "Use its animate option on the still, or film the clips in any AI video tool with the same set."),
                    ("No credits or slow generation", "Share the storyboard and the set now; film the episodes after class.")]
    L["challenge"] = "Write episode 6: a stranger in the queue asks Uncle Tan what his dream was. Make it the hook for a second season."


def fill(labs, raw):
    import labs_v34_t2
    by = {L["code"]: L for L in labs}
    labs_v34_t2.setup(by["S2"], raw); labs_v34_t2.act2(by["02"]); labs_v34_t2.act3(by["03"])
    group_sims(by["GA"]); act4(by["04"]); act5(by["05"]); act6(by["06"]); bonus(by["B"], raw)
