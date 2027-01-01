# -*- coding: utf-8 -*-
"""Learner Guide v4.0: Topics 2 and 3 on LahLah OPC (owner request, 31 Dec 2026).
Every label was read off the app (4.25.0 tour, 4.26.0 spec sections 58-60)."""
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

def topic2(ns):
    h2, h3, p, bullets, table, src, code, lab_section, LAB = (ns[k] for k in ("h2", "h3", "p", "bullets", "table", "src", "code", "lab_section", "LAB"))
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("2.2 One agent, eleven things you can set")
    p("Mia already works at Kopi Kaki Co. in LahLah OPC: you met her in Scenario 2. Until now she ran on the sample's settings. An employee you never briefed does generic work, so this topic opens her file and sets each part. "
      "Open Workforce → Agent and press the pencil on Mia's card: the editor Edit Mia has six tabs, Profile, AI Model, Memory, Tools & Skills, Channels and Routines.")
    table(["Part", "What it gives Mia", "Where you set it"], [
        ("Name, role, avatar", "Who the team sees and who reports to whom", "Edit Mia → Profile"),
        ("Model", "The brain: an API key or a subscription, chosen for this one agent", "Edit Mia → AI Model; keys in Company → AI Providers"),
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
    h2("2.3 Model: an API key or a subscription")
    p("The model is the brain. LahLah OPC does not sell one: you bring it. Company → AI Providers shows nine cards.")
    table(["Card", "What you need", "In this class"], [
        ("OpenRouter API key", "A key from openrouter.ai; one key reaches many models, free ones included", "The learner route. Free models allow 50 requests a day without credit, so use a small paid model for the file-heavy activities"),
        ("Claude API key · OpenAI API key", "A key from the maker's console, billed per use", "Works for learners who already hold one"),
        ("DeepSeek · Kimi · GLM · MiniMax", "A key from each maker", "Optional"),
        ("Claude subscription", "A paid Claude plan, signed in through Claude Code on the same computer", "Trainer demo: Claude Code is a developer tool, and learners install nothing but LahLah OPC"),
        ("OpenAI subscription", "A ChatGPT plan, signed in through Codex on the same computer", "Trainer demo, for the same reason")])
    p("Press a model on a card to use it. Use for all 16 AI agents… asks Use this for all AI agents? and Change 16 agents moves the whole company in one step. "
      "One agent can differ: Edit Mia → AI Model → Powered by, Provider, Model and Effort. A careful model for the researcher and a fast one for first drafts is Security Principle 5, right-sized models, in practice. "
      "A key is a password: paste it only into its card in AI Providers, never into a chat, a prompt or a screenshot.")
    _new(ns, "providers.jpg", "Company → AI Providers: nine ways to power an agent")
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
    p("Mia, a single agent, adds one UX skill from skills.sh and builds a one-page site: hero, story, menu, where to find the bar and a pre-order button, in Kopi Kaki's colours. She saves it as outputs/website/index.html and opens it in your browser. "
      "Check every price and date against the company files. Your screenshot of the site is the first of the TWO that PP Task 2 asks for.")
    oimg("site-chat.jpg", "Activity 2: the brief, Mia's answer and the index.html chip; the site opens in the browser")
    lab_section(LAB["02"])
    h2("2.10 Activity 3 — one agent builds the pitch deck")
    p("Problem, product, proof, plan, ask. The kopi-pitch-deck skill gives Mia this order, the brand rules and the checks; the slides tool writes an editable .pptx with speaker notes. The tool draws text and pictures and no charts, so a number that matters goes on a slide as a large figure with its source. "
      "Check content errors (a wrong or unsourced number) apart from layout errors (text cut off or overlapping). Your screenshot of the deck is the second of the TWO that PP Task 2 asks for.")
    oimg("deck-chat.jpg", "Activity 3: the deck brief, the kopi-kaki-pitch.pptx chip, and the deck open in PowerPoint")
    lab_section(LAB["03"])

def groups(ns):
    h2, p, bullets, table = ns["h2"], ns["p"], ns["bullets"], ns["table"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("3.5 Group chats: several agents in one conversation")
    bullets(["A team chat puts one lead and its teammates in the same conversation. Workforce → Teams → Chat opens a team you already have; in AI assistant, the menu that says who answers ends with New group chat….",
             "New group chat asks for a Name, the Agents (tick at least two) and a Lead, then Start chat. The group is saved as a Hub & Spoke team on the Teams page, so you can open it again tomorrow.",
             "The lead reads your message, hands each part to a teammate and writes the final answer. Each teammate answers in a bubble of its own, with its avatar and name, and a line under the chat says who is working.",
             "Each agent keeps its own soul, system prompt, model, skills and memory. The Company Memory is the one thing they all share, which is why a rule added there reaches all six at once.",
             "Activity 4 team: Sasha (lead), Rafi (research), Lin (LinkedIn), Farah (Facebook), Ivy (Instagram) and Pixel (pictures). You approve every post; nothing is posted."])
    table(["Structure", "Who talks to whom", "Use it for"], [
        ("One agent", "You and Mia", "One job, one voice: the website, the deck"),
        ("Group chat (Hub & Spoke)", "You brief the lead; the lead hands out parts and answers once", "Parallel work that must read as one campaign: three posts and their pictures"),
        ("Kanban board", "Cards move from To do to Done; people and agents both hold cards", "Known stages and a person's approval: the video")])
    oimg("group-new.jpg", "New group chat: Name, Agents, Lead and Start chat", 4.2)
    oimg("group-chat.jpg", "Kopi Social Team at work: one bubble for each agent, then Sasha's answer and the file chips")

def video(ns):
    h2, p, bullets, table = ns["h2"], ns["p"], ns["bullets"], ns["table"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("3.6 The video team, its tool and its board")
    table(["Who", "Does what", "Hands over"], [
        ("Vik, researcher", "Finds every claim in the company files", "research.md: claim | source file | exact quote"),
        ("Sam, scriptwriter", "Writes four scenes from Vik's claims only", "script.md, which you approve"),
        ("Paco, lead and producer", "Turns the approved script into scenes and renders them", "launch.mp4"),
        ("Vera, voice-over", "Writes one line for each scene, ten words or fewer, to be said aloud", "The voice-over lines in script.md"),
        ("Remy, reviewer", "Did not make the video, so checks it: V1 to V9", "review.md"),
        ("You", "Approve the script, then the exact file you watched", "approvals.md")])
    bullets(["The video tool draws each scene as a page on your laptop and joins the pages with a slow zoom and a fade. No video service is called and nothing leaves the laptop.",
             "What it makes: an MP4 (H.264, 30 frames a second), 1080 by 1920 by default, 1 to 20 scenes of 1 to 15 seconds, 90 seconds at most. Each scene can carry a voice-over line, said by your computer's own voice, and the music is calm, upbeat or none. A line must fit its scene, at about 2.3 words a second: ten words or fewer for a five-second scene.",
             "A scene is a page of text, shapes and pictures from your folder. Pictures from the web are refused, so every image in the video is one you own.",
             "Run the work in the team's chat, with the folder attached: that is where agents can read and write files. Work → Tasks → Board holds the plan and the record: one card for each stage, moved to Done by you.",
             "Group chat or board? A chat talks its way to a result; a board makes the order and the approvals visible. Use the board when the steps are known and the stakes are high."])
    oimg("video-chat.jpg", "Team: Video production. Vik, Sam, Paco and Remy each answer in a bubble; launch.mp4 is a chip you can open")

def jobs(ns):
    h2, p = ns["h2"], ns["p"]
    oimg = lambda n, c, w=5.4: _oimg(ns, n, c, w)
    h2("3.8 Activity 6 — a scheduled job drafts next week's content")
    p("A scheduled job starts an agent's work without you: an agent, what it should do, when, and what it tells you. Routines → Scheduled Jobs → New scheduled job. Every Monday at 09:00 Sasha drafts the week's three posts and reports to CEO → CEO Update. "
      "What it tells me decides how loud the job is: Everything it reports, Only what I must act on, On my phone only, when I must act, Only problems, or Nothing: Execution only. "
      "Every run is recorded step by step under Workflows → Agentic Workflows → Execution.")
    p("Automate the start of the work, never the approval: the drafts wait for your APPROVE, EDIT or REJECT. A scheduled run has no folder attached, so it reports text and saves no files. LahLah OPC must be running when the job is due. "
      "Switch off any job nobody will read: an unread report still costs model calls.")
    _new(ns, "new-job.jpg", "The New scheduled job form as it opens: Agent, What the agent should do, Every…, at, What it tells me and Project", 4.6)

SECURITY = ("In LahLah OPC: an agent reads and writes only inside the folder you attach, and asks before it replaces a file; a new skill needs your Add skill; the Telegram pairing code admits one account; "
            "Agents learn from their work and A person approves finished cards are switches in Company → Company Setting → Agents; every scheduled run is under Execution; and each agent can run on a smaller model.")
