# -*- coding: utf-8 -*-
"""Learner Guide v5.0: Topics 2 and 3 on LahLah OPC with an OpenAI subscription; social team = Hub & Spoke, video team = Kanban
(owner request, 2 Jan 2027). Every label was read off the running app, 4.34.0."""
import os
MISSING = []

def _oimg(ns, name, cap, w=5.4):
    path = os.path.join(ns["SHOTS"], "lahlah-opc", "v40", name)
    if os.path.exists(path): ns["img"](path, cap, w)
    else: MISSING.append(name)

def _new(ns, name, cap, w=5.4):
    """Screens of LahLah OPC 4.34.0 (2 Jan 2027)."""
    path = os.path.join(ns["SHOTS"], "lahlah-opc", "v434", name)
    if os.path.exists(path): ns["img"](path, cap, w)
    else: MISSING.append(name)

def _v50(ns, name, cap, w=5.4, folder=("lahlah-opc", "v50")):
    path = os.path.join(ns["SHOTS"], *folder, name)
    if os.path.exists(path): ns["img"](path, cap, w)
    else: MISSING.append(name)

def topic2(ns):
    h2, h3, p, bullets, table, src, code, lab_section, LAB = (ns[k] for k in ("h2", "h3", "p", "bullets", "table", "src", "code", "lab_section", "LAB"))
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("2.2 One agent, eleven things you can set")
    p("Mia already works at Kopi Kaki Co. in LahLah OPC: you met her in Scenario 2. Until now she ran on the sample's settings. An employee you never briefed does generic work, so this topic opens her file and sets each part. "
      "Open Workforce → Agent and press the pencil on Mia's card: the editor Edit Mia has six tabs, Profile, AI Model, Memory, Tools & Skills, Channels and Routines.")
    table(["Part", "What it gives Mia", "Where you set it"], [
        ("Name, role, avatar", "Who the team sees and who reports to whom", "Edit Mia → Profile"),
        ("Model", "The brain: your OpenAI subscription, or an API key. The whole company can share one model, and one agent can differ", "Edit Mia → AI Model; keys in Company → AI Providers"),
        ("Soul", "Character, values and voice, kept as soul.md", "Edit Mia → Profile → Persona → Import soul.md… / Export soul.md…"),
        ("System prompt", "What she does on every task and what she never does", "Edit Mia → Profile → System prompt"),
        ("Tools", "Her hands: the planner, the Kanban board, connectors, and files in a chat with a folder", "Edit Mia → Tools & Skills"),
        ("Skills", "Written ways of working, from the library, from skills.sh or your own", "Plugins → Skills, then switch them on in Edit Mia → Tools & Skills"),
        ("Knowledge base", "Texts she looks things up in", "Edit Mia → AI Model → Knowledge base"),
        ("Her own memory", "What she keeps about you and the work, saved as memory.md", "Edit Mia → Memory"),
        ("Company Memory", "One handbook that all 16 agents follow", "Company → Company Memory"),
        ("Channel", "Where you reach her away from the laptop: Telegram, WhatsApp and five more", "Plugins → Channels"),
        ("Learning", "After a longer task she saves a lesson, or a skill she will need again", "Company → Company Setting → Agents → Agents learn from their work")])
    _new(ns, "agent-profile.jpg", "Edit Mia: six tabs, Profile, AI Model, Memory, Tools & Skills, Channels and Routines", 3.6)
    h2("2.3 Model: your ChatGPT plan runs all 16 agents")
    p("The model is the brain, and LahLah OPC does not sell one: you bring it. In Topics 2 and 3 you bring your OpenAI subscription, the paid ChatGPT plan you may already have. There is no key to create and no bill per request: the work counts towards your plan's usage limits.")
    _v50(ns, "signin.png", "Your ChatGPT plan, OpenAI's program Codex on your computer, and the 16 agents it powers", 5.8, ("future",))
    p("**What sits in between.** OpenAI's own program, Codex, keeps the sign-in on your computer and runs the model. LahLah OPC hands it the agent's instructions and gets the answer back. The app never reads, stores or shows your sign-in.")
    bullets(["Your trainer puts Codex on the laptop before the setup lab. You only click.",
             "Open Company → AI Providers → OpenAI subscription and press Sign in with ChatGPT. A card that says Not installed means the laptop still needs Codex: ask your trainer, or use an API key.",
             "A box shows a code. Press Copy code, then Open the sign-in page, sign in to ChatGPT, paste the code and agree. The card then says Signed in with ChatGPT.",
             "Press a model: GPT-6.2 Sol in class. Then Use for all 16 AI agents… and Change 16 agents."])
    _v50(ns, "openai-sub.jpg", "Company → AI Providers: OpenAI subscription, signed in with ChatGPT, with four models to choose from")
    table(["Route", "What you need", "When to take it"], [
        ("OpenAI subscription", "A paid ChatGPT plan such as Plus, Pro, Business or Edu, and Codex on the same computer", "Topics 2 and 3, and every example in this guide"),
        ("API key: OpenAI, Claude, OpenRouter, DeepSeek, Kimi, GLM or MiniMax", "A key from the maker, usually billed per use", "Plan B: no paid plan, a locked company laptop, or the plan's limit is reached. Free OpenRouter models allow 50 requests a day, which one activity can use up"),
        ("Claude subscription", "A paid Claude plan, through Claude Code on the same computer", "If Claude is the plan you already pay for")])
    p("Know the limits. A plan allows a certain amount of work in a window of time, and the amount depends on the plan and the model; when it is used up, the agent stops and says so. One run ends after 30 minutes. On a phone the agents need an API key, because Codex runs on a computer. "
      "A key and a sign-in code are passwords: paste a key only into its card, a code only into OpenAI's page, and neither into a chat or a screenshot.")
    p("One agent can differ: Edit Mia → AI Model → Powered by, Provider, Model and Effort. A careful model for the researcher and a fast one for first drafts is Security Principle 5, right-sized models, in practice.")
    src("Codex, OpenAI's program, and the plans that include it: https://github.com/openai/codex")
    h2("2.4 Soul and system prompt")
    p("Two texts steer an agent, and they answer different questions. The soul says who she is: how she speaks, what she values, how she delivers bad news. The system prompt says what she does on every task and what she never does. "
      "Keep them apart and you can change her voice without touching her rules.")
    table(["", "soul.md", "System prompt"], [
        ("Answers", "Who are you?", "What is your job, and where does it stop?"),
        ("Mia's lines", "Warm, brief, Singapore English; says what she does not know", "Check prices against product-catalogue.csv; never send or post without the CEO's word"),
        ("Where", "Edit Mia → Profile → Persona → Import soul.md…", "Edit Mia → Profile → System prompt"),
        ("Lab file", "mia/soul.md", "mia/system-prompt.md")])
    p("Export soul.md… writes the soul back to a file, so the same character can move to another agent or another company.")
    h2("2.5 Tools and skills")
    p("A tool does something: it adds a task to the planner, moves a Kanban card, writes a file. A skill is know-how: a SKILL.md page of steps, rules and checks that is added to the agent's instructions. "
      "A skill gives Mia neither the tool nor the permission, so check all three.")
    table(["Job", "Tool (the hands)", "Skill (the know-how)"], [
        ("Website", "The file tool writes index.html into your folder; the open tool shows it in your browser", "frontend-design from skills.sh: layout, type, colour"),
        ("Pitch deck", "The slides tool writes an editable .pptx of 1 to 40 slides, text and pictures", "kopi-pitch-deck: problem, product, proof, plan, ask, brand rules and checks"),
        ("Social pictures", "The picture tool draws a page on your laptop and saves a PNG, one for each post", "kopi-brand-voice and the Social posts skill"),
        ("Launch video", "The video tool turns up to 20 scenes into an MP4 of 90 seconds at most, with your computer's voice and music", "short-video-script: hook, one idea per scene, seven words on screen")])
    bullets(["The file, slides, picture and video tools work only in a chat with a folder attached (round + → Folder…). The agent can read and write inside that folder and nowhere else, and it asks before it replaces a file it did not write in this chat.",
             "Plugins → Skills → Add from library offers 20 ready skills, from Research and Presentations to Proofreading. Import a skill folder… takes one from your computer.",
             "Add from skills.sh… takes owner/repo, owner/repo@skill, a skills.sh link or a GitHub link. The dialog says what happens: Only the SKILL.md text of each skill is read. Nothing in the repository is run.",
             "Mia can ask for a skill herself. A box says Mia wants to add the skill frontend-design, with Add skill and No. You decide, after you have read the skill on skills.sh.",
             "Under Connected tools, Pre-order app and Social scheduler are sample connectors, switched off. Nothing in this course posts or sends for real."])
    src("skills.sh, the open directory of agent skills: https://skills.sh ; Anthropic's skills repository: https://github.com/anthropics/skills")
    _new(ns, "skills.jpg", "Plugins → Skills: Add from library, Add from skills.sh…, Import a skill folder… and Add skill")
    oimg("skill-ask.jpg", "Mia asks before she adds a skill: Add skill or No", 4.2)
    h2("2.6 Knowledge base, memory.md and the shared Company Memory")
    table(["Store", "Holds", "Who reads it", "Kopi Kaki example"], [
        ("Knowledge base", "Texts to look things up in; the agent sees the titles and opens one when a task needs it", "The one agent", "product-catalogue.csv and campaign-brief.md, added to Mia"),
        ("Her own memory", "Instructions, Facts, Preferences and Commitments, each with its date", "The one agent", "Reports to the CEO are five lines or fewer"),
        ("Company Memory", "The company handbook, plus a level for each project and each team", "Every agent, on every task", "Every public text ends with the made-up-company line")])
    p("Export memory.md… writes Mia's memory as a plain file: # Memory of Mia, then ## Instructions, ## Facts, ## Preferences and ## Commitments, one line each. Read it, correct it in any text editor, and bring it back with Import memory.md…. "
      "A memory you can read is a memory you can audit: Security Principle 4, traceability.")
    p("**An agent that learns from its work.** With Agents learn from their work switched on (Company → Company Setting → Agents), an agent looks back once after a longer task, or when you correct it. It saves what you will want again to its memory and turns a way of working into a skill of its own, listed under Skills it learned (15 at most). "
      "Open the list after Activity 3 and delete anything you would not have taught her yourself.")
    oimg("memory.jpg", "Edit Mia → Memory: four kinds of memory, Export memory.md… and Import memory.md…, and the skills she learned")
    h2("2.7 A channel: Mia on your phone")
    p("A channel lets you reach an agent away from the laptop. Plugins → Channels lists Telegram, WhatsApp, Discord, Slack, Matrix, Mattermost and Signal. In class you connect Telegram, with one bot for each agent.")
    bullets(["Plugins → Channels → Telegram → Connect, and choose Mia.",
             "In Telegram open BotFather (the official one has a blue tick), send /newbot, give the bot a name and a username that ends in bot.",
             "BotFather answers with a token. Paste it into LahLah OPC and nowhere else: it is the password to your bot.",
             "LahLah OPC shows an 8-character pairing code, good for 15 minutes. Send it to your new bot. From then on only your Telegram account reaches Mia.",
             "LahLah OPC must be running for Mia to answer."])
    src("Telegram bots and BotFather: https://core.telegram.org/bots/features#botfather")
    oimg("telegram.jpg", "Connect Telegram: choose the agent, paste the token from BotFather, then send the pairing code", 4.6)
    h2("2.8 Chat, the + button and files that open from the chat")
    p("AI assistant at the top right is the chat. The menu above the message box says who answers: one of the 16 agents, or a team. The round + attaches Files and photos… or a Folder…; an attached folder shows as a chip above the box. "
      "Every file the agent saves appears as a chip under its answer, and a picture shows as a thumbnail. Press a chip, or ask: Open the website for me. The page opens in your browser, a deck in PowerPoint or your slide app, a video in your player.")
    oimg("attach.jpg", "The round + in the message box: Files and photos… or Folder…", 3.4)

def acts2(ns):
    h2, p, lab_section, LAB = ns["h2"], ns["p"], ns["lab_section"], ns["LAB"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    lab_section(LAB["S2"])
    h2("2.9 Activity 2 — one agent builds the Kopi Kaki website")
    _v50(ns, "solo.png", "One agent, one skill at a time: Mia makes the website, then the pitch deck", 5.8, ("future",))
    p("Mia, a single agent, adds one UX skill from skills.sh and builds a one-page site: hero, story, menu, where to find the bar and a pre-order button, in Kopi Kaki's colours. She saves it as outputs/website/index.html and opens it in your browser. "
      "Check every price and date against the company files. Your screenshot of the site is the first of the TWO that PP Task 2 asks for.")
    _v50(ns, "site-chat.jpg", "Activity 2: the brief, Mia's answer and the index.html chip; the site opens in the browser")
    lab_section(LAB["02"])
    h2("2.10 Activity 3 — one agent builds the pitch deck")
    p("Problem, product, proof, plan, ask. The kopi-pitch-deck skill gives Mia this order, the brand rules and the checks; the slides tool writes an editable .pptx with speaker notes. The slides tool has no chart button, so Mia draws the charts, the timeline and the large numbers first with the picture tool and places one on each slide. Each picture is a PNG: to change a chart, ask her for a new one. "
      "Check content errors (a wrong or unsourced number) apart from layout errors (text cut off or overlapping). Your screenshot of the deck is the second of the TWO that PP Task 2 asks for.")
    _v50(ns, "deck-chat.jpg", "Activity 3: the deck brief, the kopi-kaki-pitch.pptx chip, and the deck open in PowerPoint")
    lab_section(LAB["03"])

def groups(ns):
    h2, p, bullets, table = ns["h2"], ns["p"], ns["bullets"], ns["table"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("3.5 Hub & Spoke: one lead, five agents, three posts")
    _v50(ns, "hub.png", "The social team. Sasha is the hub: she hands out the parts and collects the results", 5.8, ("future",))
    p("In a Hub & Spoke team you write to one agent, the lead. Sasha reads your brief, hands the parts to Rafi, Lin, Farah, Ivy and Pixel, and writes one answer. The writers never talk to each other, so three posts for three networks can be written at the same time and still read as one campaign.")
    bullets(["Make the team in AI assistant: the menu that says who answers ends with New group chat…. Give it a Name, tick the Agents (two or more), choose the Lead and press Start chat. LahLah OPC saves it as a Hub & Spoke team under Workforce → Teams, so you can open it again tomorrow.",
             "Watch it work: Work → Tasks → Live team. The lead stands in the centre. A dashed orange line means the agent is working, a green line means its answer is back, and the bubble beside the agent says what it is doing.",
             "Each agent keeps its own soul, system prompt, model, skills and memory. The Company Memory is the one thing they all share, which is why a rule added there reaches all six at once.",
             "Stay in the same chat. If you choose the team again in the menu, a new chat opens without your folder.",
             "You approve every post; nothing is posted."])
    _v50(ns, "hub-done.jpg", "Work → Tasks → Live team: every spoke has answered Sasha")
    oimg("group-new.jpg", "New group chat: Name, Agents, Lead and Start chat", 4.2)
    table(["Shape", "How work travels", "Use it for"], [
        ("One agent", "You brief Mia and she does all of it", "One job, one voice: the website, the deck"),
        ("Hub & Spoke", "You brief the lead; the lead hands out parts and answers once", "Parallel work that must read as one campaign: three posts and their pictures"),
        ("Kanban", "A card moves through stages and waits for your yes in Review", "Known stages in a fixed order, with a person's approval: the video")])

def video(ns):
    h2, p, bullets, table = ns["h2"], ns["p"], ns["bullets"], ns["table"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("3.6 Kanban: a video moves across the board, one approval at a time")
    _v50(ns, "kanban.png", "The video team. Each card waits in Review until a person moves it to Done", 5.8, ("future",))
    p("Work → Tasks → Kanban shows the board. Assign to says which team, Goes to says Let Paco assign it, and Add card puts your text on the board; its first line becomes the title. Paco sorts the card, the right agent works on it, and it stops in Review. Only a person moves a card from Review to Done.")
    table(["Column", "What it means", "Who moves the card on"], [
        ("Triage", "New, and not yet given to anyone", "Paco, the lead"),
        ("To do", "It has an owner and waits for its turn", "The app starts it, two cards at a time at most"),
        ("Running", "An agent is working on it now", "The agent"),
        ("Blocked", "Something is missing, and the card says what", "You, or the agent once it has what it needs"),
        ("Review", "The work is finished and waits for your judgement", "You"),
        ("Done", "You approved it", "Nobody: it is the record")])
    table(["Card", "Who works on it", "What you check before Done"], [
        ("1 · Claims table", "Vik, researcher", "Two claims, word for word, in Company Ontology"),
        ("2 · Script", "Sam, scriptwriter", "Every word, the price, the date, no health or halal claim"),
        ("3 · Voice-over", "Vera, voice-over", "Read aloud, each line fits into five seconds"),
        ("4 · Review", "Remy, who made none of it", "Do you agree with READY or SEND BACK?"),
        ("Then: the render", "Paco, in the team's chat with your folder attached", "The exact video, watched to the end")])
    bullets(["Put the result in a comment on this card. Another agent sees a card's title, its status and its last comment, so the hand-over must stand on the card. That one line in every card keeps the line moving.",
             "A card holds words; a file needs a folder. Agents read and write files only in a chat with a folder attached, so Paco renders in the team's chat after the four cards are done.",
             "The video tool draws each scene as a page on your laptop and joins the pages with a slow zoom and a fade. No video service is called.",
             "What it makes: an MP4 (H.264, 30 frames a second), 1080 by 1920 by default, 1 to 20 scenes of 1 to 15 seconds, 90 seconds at most. Each scene can carry a voice-over line, said by your computer's own voice, and the music is calm, upbeat or none. A line must fit its scene, at about 2.3 words a second: ten words or fewer for a five-second scene.",
             "A scene is a page of text, shapes and pictures from your folder. Pictures from the web are refused, so every image in the video is one you own."])
    _v50(ns, "board-live.jpg", "The Board with the video team's cards")
    _v50(ns, "video-chat.jpg", "The render in the team's chat: launch.mp4 is a chip you can open")

def jobs(ns):
    h2, p = ns["h2"], ns["p"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("3.8 Activity 6 — a scheduled job drafts next week's content")
    p("A scheduled job starts an agent's work without you: an agent, what it should do, when, and what it tells you. Routines → Scheduled Jobs → New scheduled job. Every Monday at 09:00 Sasha drafts the week's three posts and reports to CEO → CEO Update. "
      "What it tells me decides how loud the job is: Everything it reports, Only what I must act on, On my phone only, when I must act, Only problems, or Nothing: Execution only. "
      "Every run is recorded step by step under Workflows → Agentic Workflows → Execution.")
    p("Automate the start of the work, never the approval: the drafts wait for your APPROVE, EDIT or REJECT. A scheduled run has no folder attached, so it reports text and saves no files. LahLah OPC must be running when the job is due. "
      "Switch off any job nobody will read: an unread report still costs model calls.")
    _v50(ns, "job-form.jpg", "New scheduled job, filled in for Monday posts. Weekly opens with Monday to Friday pressed: leave only Mon", 4.6)

SECURITY = ("In LahLah OPC: an agent reads and writes only inside the folder you attach, and asks before it replaces a file; a new skill needs your Add skill; the Telegram pairing code admits one account; "
            "Agents learn from their work and A person approves finished cards are switches in Company → Company Setting → Agents; every scheduled run is under Execution; and each agent can run on a smaller model.")
