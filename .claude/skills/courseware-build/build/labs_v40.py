"""v4.0 (owner request, 31 Dec 2026): the whole course runs on LahLah OPC. Topics 2 and 3 leave Hermes Agent.

S2   Topic 2 setup   make Mia yours: name, avatar, model, soul.md, system prompt, tools, skills, knowledge base, memory.md, the shared company memory,
                     learning from her work, a Telegram bot, and a chat with your folder attached
02   Activity 2      Mia adds a UX skill from skills.sh, builds the Kopi Kaki website and opens it in the browser        (PP Task 2, screenshot A)
03   Activity 3      Mia makes the pitch deck with slides_write and opens it in PowerPoint                               (PP Task 2, screenshot B)
04   Activity 4      a group chat of six agents writes the launch posts; Pixel draws the picture with picture_write        (PP Task 3, screenshot A)
05   Activity 5      the video team researches, scripts, makes the launch video with video_write and reviews it            (PP Task 3, screenshot B)
06   Activity 6      scheduled jobs draft next week's posts and report to CEO Update

LahLah OPC facts: version 4.27.0 (31 Dec 2026). slides_write, picture_write, video_write and file_open exist only in a chat with a folder attached; a
scheduled job and a Kanban card cannot open files. A video has a voice (the computer's own) and music since 4.27.0. Everything is made on the learner's computer. Labels are from WORKFORCE-SPEC
sections 44, 57 to 60 and from driving the Mac build on 31 Dec 2026.
"""
from labs_v34 import lab, STORY
from labs_v34_steps import S
from labs_v313 import OPC_WIN, OPC_MAC, OR_KEYS, OR_LIMITS

IMG = "lahlah-opc/v40/"
F = "Desktop/kopi-kaki"
SKILLS_SH = "https://skills.sh"
UX_SKILL = "anthropics/skills@frontend-design"
BOTFATHER = "https://t.me/BotFather"
CHAT = "LahLah OPC → AI assistant → "
ATTACH = ("Open AI assistant at the top right. Press the round + at the bottom left of the message box, choose Folder…, and pick your " + F + " folder. "
          "A chip with the folder's name appears above the box: Mia can now read that folder and save into it, and nothing else on your computer.")
MODEL_NOTE = ("Making a website, a deck or a video takes up to 30 model calls in one answer. The free OpenRouter models allow 50 requests a day for an account "
              "without credit (" + OR_LIMITS + "), so use a paid model for Activities 2 to 5: your own Claude or OpenAI key, an OpenRouter account with credit, "
              "or the key your trainer gives the class")

# ------------------------------------------------------------------ prompts
P_HELLO = "List what is in the attached kopi-kaki folder. Then read brand-guide.md and tell me, in three lines, how Kopi Kaki sounds and which two colours come first."
P_KB = "What does a large Gula Melaka Cold Brew cost, and from which date can I order it in the app? Name the text you opened."
P_REMEMBER = "From now on, give every price in Singapore dollars with GST included, and write dates as 1 February 2027."
P_SHARED = "Which rules must you follow before anything goes public? Quote them, and tell me where you read them."
P_TELEGRAM = "Mia, which finished work is waiting for my yes today? Three lines."
P_SKILL = ("Add the skill frontend-design from anthropics/skills on skills.sh. Before you add it, tell me in two lines what it will make you do differently.")
P_SITE = ("Use your frontend-design skill. Build the Kopi Kaki Co. one-page website from website-brief.md in the attached kopi-kaki folder. "
          "Read brand-guide.md, campaign-brief.md, compliance-rules.md and product-catalogue.csv first.\n"
          "- Sections: hero (Gula Melaka Cold Brew, SGD 6.80, from 1 February 2027), our story, the menu from product-catalogue.csv, the Tiong Bahru flagship and the weekend pop-ups, "
          "an app pre-order button, footer.\n"
          "- One self-contained file: inline CSS, no outside libraries or fonts, readable on a 375 px phone. Use assets/kopi-kaki-logo.png with a relative path.\n"
          "- No health or halal claims. Say in the footer that Kopi Kaki Co. is a made-up company for a course.\n"
          "Save it as outputs/website/index.html, then open it for me. Tell me in five lines what you built and which fact came from which file.")
P_SITE_FIX = ("Revise outputs/website/index.html: (1) put the pre-order button in the hero, visible without scrolling on a 375 px phone; (2) show the menu in two columns on a laptop and one on a phone; "
              "(3) add one line under the price: pre-orders open in the app on 15 January 2027. Save it under the same name, open it again, and write what you changed in outputs/website/review.md.")
P_DECK = ("Use your kopi-pitch-deck skill and the slides tool. Make the Kopi Kaki Co. pitch deck for Friday's meeting with a bank relationship manager. "
          "Read campaign-brief.md, brand-guide.md, product-catalogue.csv, competitors.csv and customer-reviews.csv in the attached folder first.\n"
          "- 8 to 10 slides: the problem · Gula Melaka Cold Brew (SGD 6.80, from 1 February 2027) · what 60 tasters said (average rating and the top three themes, with review IDs) · "
          "six competitors and our gap · the launch plan, 15 January to 14 February 2027 · targets (2,500 app pre-orders, 8% engagement, 40,000 video views) · the SGD 15,000 budget · the ask.\n"
          "- A headline that states the point on every slide, at most five short bullets, and the source file in the speaker notes of every slide that has a number.\n"
          "- Put assets/cold-brew-product-card.png on the product slide. Do not invent a figure, an award, a partner or a loan amount.\n"
          "Save it as outputs/deck/kopi-kaki-pitch.pptx, then open it for me. List every number in the deck with the file it came from.")
P_DECK_FIX = ("Revise the deck: (1) slide 2's headline states the problem in one sentence; (2) the tasters slide leads with the average rating and the number of reviews; "
              "(3) the last slide asks for SGD 50,000 of working capital for the Tiong Bahru flagship: I, the founder, give you that figure. "
              "Check every number against its source again, save it under the same name and open it.")
P_TEAM_HELLO = "Team, one line each: your job on the launch, and the one file in the attached folder you will read first."
P_POSTS = ("Team, we launch Gula Melaka Cold Brew on 1 February 2027. Work in the attached kopi-kaki folder and follow brand-guide.md and compliance-rules.md.\n"
           "Sasha, run it in this order:\n"
           "1. Rafi researches first: outputs/social/research.md with three launch angles, the three things tasters liked most (with review IDs from customer-reviews.csv) and five facts, each with its file.\n"
           "2. Then Lin, Farah and Ivy each write one post from Rafi's research: outputs/social/linkedin.md (120 to 180 words, founder's voice), outputs/social/facebook.md (60 to 100 words, for neighbours near Tiong Bahru) "
           "and outputs/social/instagram.md (a first line that stops the scroll, 40 to 80 words, 5 to 8 hashtags with #ShiokColdBrew).\n"
           "3. Nobody posts anything. End with one table: post, writer, word count, the decision you need from me.")
P_PICTURE = ('Pixel, draw one picture for each post with the picture tool, all saved in outputs/social/: linkedin-post.png (1200 by 627 pixels), facebook-post.png (1200 by 630 pixels) and instagram-post.png (1080 by 1350 pixels).\n'
             "Each picture: Kopi Kaki colours from brand-guide.md, the logo from assets/kopi-kaki-logo.png, a glass of iced cold brew drawn in CSS or SVG, and the first line of that network's post in large letters. Under it: Gula Melaka Cold Brew · SGD 6.80 · from 1 February 2027 · Tiong Bahru. Put #ShiokColdBrew at the bottom of the Instagram picture only. No people, no other brands, no health claim.\n"
             "Then make one page, outputs/social/preview.html, that shows the three posts as a follower would see them: under the headings LinkedIn, Facebook and Instagram, each picture with its writer's text beside it. Open that page for me.")
P_APPROVE = ("My decisions:\n- LinkedIn: APPROVE\n- Facebook: EDIT. Farah, put the opening date in the first line and cut the post to 80 words\n- Instagram: APPROVE, picture included\n"
             "Sasha, when Farah is done, write outputs/social/approval-log.md: each post, my decision, today's date and my reason. Nobody posts anything.")
P_REFLECT = ("Compare this group chat with Mia working alone yesterday: time to the first draft, how different the three posts sound, the number of my edits, and the cost of coordination. "
             "Give me five rows in a table and one recommendation: when should Kopi Kaki use a team, and when one agent?")
P_RESEARCH = ("Paco, we make the 20-second launch video today. First, Vik researches: outputs/video/research.md as a table with claim, source file and exact quote, from campaign-brief.md, product-catalogue.csv, brand-guide.md and customer-reviews.csv in the attached folder. Anything without a source is marked UNVERIFIED and may not be used. Then Sam writes outputs/video/script.md from that table only: four scenes of five seconds, each with on-screen text of at most seven words and a caption line. Then Vera adds a voice-over line to each scene in the same file: at most ten words, written to be said aloud in five seconds, with nothing that is not in Vik's table. End card: Gula Melaka Cold Brew · SGD 6.80 · from 1 February 2027 · Tiong Bahru. Stop there and show me the script. Do not make the video yet.")
P_GROUND = "Vik, pick two claims from outputs/video/research.md. For each, show me the exact line in the source file that supports it."
P_VIDEO = ('I have read outputs/video/script.md and I APPROVE it as written. Paco, make the video with the video tool: 1080 by 1920 pixels, four scenes of five seconds, saved as outputs/video/launch.mp4.\n'
           'Each scene is one page in Kopi Kaki colours: large on-screen text from the script, the caption line below it, and a drawing in CSS or SVG (the drip, the gula melaka swirl, the glass over ice). Use assets/kopi-kaki-logo.png on the end card. No people, no other brands, no health claim.\n'
           "Sound: give each scene Vera's voice-over line from the script as its voice, word for word, and choose calm music. Many people watch with the sound off, so the on-screen text must still give the product, the price and the date.\n"
           'Then open the video for me and tell me its size, its length, whether it has a voice and music, and what each scene shows.')
P_REVIEW = ("Remy, you did not make this video, so you review it. Read outputs/video/script.md, outputs/video/research.md and video-qa-checklist.md, and ask Paco for the exact pages he used for the four scenes. "
            "Check V1 to V9 one by one. Write outputs/video/review.md: PASS or FAIL for each check with what you looked at, and one line at the top: READY FOR THE CEO or SEND BACK. You never approve for me.")
P_VIDEO_FIX = ("Paco, one change: on the end card, make the price and the date twice as large and put the logo above them. Keep the voice and the music as they are. Make the video again under the same name and open it. "
               "Remy, check the end card again and update outputs/video/review.md.")
P_VIDEO_OK = ("I watched outputs/video/launch.mp4 to the end and I APPROVE this version. Paco, write outputs/video/approvals.md: the file's name and size, today's date, my decision and Remy's verdict. Nobody posts it.")
P_VIDEO_REFLECT = ("Paco, sum up the video run: how long it took, how many times the video was made, what Remy caught and what I changed. "
                   "Compare it with an agency quote of SGD 3,000 and two weeks. Which one line in a team member's instructions would cut my review time next week?")
P_JOB = ("Draft next week's three social posts for Gula Melaka Cold Brew.\n\n"
         "1. Read the Campaign and Policies pages and the company handbook.\n"
         "2. Ask Lin, Farah and Ivy for one post each, for the phase of the campaign that next week falls in.\n"
         "3. Check each post against the ten rules.\n"
         "4. Report the three drafts, and the one decision the CEO must make. Nobody posts anything.")


def setup_t2():
    return lab(
 num=0, code="S2", label="Topic 2 Setup", day=1, topic=2, slug="setup02-lahlah-opc-first-ai-employee", icon="robot",
 title="Hire Your First AI Employee: Make Mia Yours in LahLah OPC",
 short="Mia, made yours", minutes=95, paradigm="One agent, set up part by part", lo="LO1/LO2",
 hook="This morning Mia came ready-made. Now you open her file and choose every part: her face, her brain, her character, her orders, her hands, her know-how, her memory and the phone she answers on.",
 scenario=STORY + " Your first employee is Mia, the chief of staff in your LahLah OPC app. A new hire is only as good as the briefing you give. "
          "This afternoon you write that briefing part by part, and after each part you ask Mia one question to see what changed.",
 objective="Set up one AI agent in LahLah OPC with a name, an avatar, a model, a soul.md, a system prompt, tools, skills, a knowledge base, a memory, a channel and access to one folder, "
           "and explain how each part changes what the agent can do (LO1, LO2).",
 deliverables=["Mia with your avatar, a model you chose, a soul.md and a system prompt",
               "Two tools switched on, one skill from the library and a knowledge base of two Kopi Kaki texts",
               "One instruction in Mia's own memory, saved as memory.md, and one rule in the company handbook that every agent follows",
               "Mia answering you in Telegram through her own bot",
               "A chat with your kopi-kaki folder attached, in which Mia reads brand-guide.md"],
 agents="1 agent: Mia, chief of staff", human="Choose every setting, keep the keys, approve every send and every new skill",
 data=["agents", "brand", "brief", "compliance", "catalogue", "competitors", "reviews"],
 prereq=["LahLah OPC with Kopi Kaki Co. open, from the Scenario 2 activity. Check the version at the bottom of the left sidebar, or under Company → Company Setting → About: this course needs 4.34.0 or newer. An older app updates itself when it restarts, or install the newest one from the course page",
         "A model that works: the OpenRouter key from this morning is enough for this setup. " + MODEL_NOTE,
         "Nothing extra for step 12: your trainer connects Telegram on the projector. To follow along, have Telegram on your phone",
         "Copy this lab's data folder to your Desktop and name it kopi-kaki. Fictional data only"],
 concepts=["Model = the brain; soul.md = the character; system prompt = the orders; tools = the hands; skills = the know-how",
           "A knowledge base is what you hand the agent to look things up in. A memory is what it keeps for itself",
           "The company memory is one handbook that all 16 agents read: write a rule once, and every agent follows it",
           "A channel lets the agent reach you on your phone. It answers only you"],
 flow=[("user", "Profile", "Name, role, avatar.", "human"), ("brain", "Model", "Subscription or key, per agent.", "human"), ("pen", "Soul + prompt", "Who she is, what she must do.", "human"),
       ("tool", "Tools + skills", "Hands and know-how.", "human"), ("memory", "Knowledge + memory", "Hers, and the company's.", "human"), ("phone", "Channel + chat", "Telegram, and your folder.", "agent")],
 check="Mia's editor shows your avatar, model, soul and system prompt; she answers from her knowledge base, follows your new instruction and reads your folder.",
 steps=[
  S("1 · Open Mia's file (3 min)",
    "Open Workforce → Agent. Mia's card shows her role, her model and who she reports to. Press the pencil on her card: the editor Edit Mia opens. "
    "Visit its six tabs before you change anything: Profile, AI Model, Memory, Tools & Skills, Channels, Routines. "
    "Those six tabs are the whole agent.",
    expect="You can name the six tabs in order, and say what one of them decides.") | {"img": ("lahlah-opc/v434/agent-profile.jpg", "Workforce → Agent → the pencil on Mia's card. Six tabs hold every part of an agent")},
  S("2 · Identity: name, role and avatar (4 min)",
    "On the Profile tab, keep the name Mia so that the prompts in this guide fit, or type your own name for her and read Mia as that name from here on. "
    "Change Role to what she does for you. Open Avatar and pick a face instead of Auto. Press Save, then open the editor again.",
    expect="Mia's card, the org chart and the chat all show the new avatar.", decide="Would a customer treat an agent called Mia differently from one called Bot 1?"),
  S("3 · Model: the brain, chosen for this one agent (10 min)",
    "Open Company → AI Providers. Nine cards say what can power an agent: a Claude subscription, a Claude API key, an OpenAI subscription (your ChatGPT plan), an OpenAI API key, "
    "DeepSeek, Kimi, GLM, MiniMax and OpenRouter. A key: press its card, paste the key, press Connect, then press a model. A subscription works when Claude Code or Codex is installed and signed in on the laptop; "
    "your trainer shows that route. Now go back to Mia's editor → AI Model. Powered by: API key, Claude subscription or OpenAI subscription. Choose a Provider and a Model for Mia alone. "
    "The other 15 agents keep theirs: a lead can think with a strong model while the writers use a cheap one. Never paste a key into a chat or a screenshot.",
    expect="Mia's card shows the provider and model you chose, and it may differ from Sasha's.",
    decide="Which of your agents deserves the most expensive model, and which the cheapest?") | {"img": ("lahlah-opc/v434/agent-model.jpg", "Edit Mia → AI Model. Powered by a subscription or a key, with a provider and a model for this agent alone")},
  S("4 · Soul: who she is (9 min)",
    "On the Profile tab, scroll to Persona. Press Import soul.md… and choose mia/soul.md in your kopi-kaki folder. Read it: character, values, voice. Change one line so that she sounds like your company, "
    "for example how she delivers bad news. Press Save. Export soul.md… writes the same text back to a file you can share with a colleague.",
    where=CHAT + "Mia", prompt="In two sentences: who are you, and how do you tell me something I will not like?",
    expect="Her answer uses the voice you wrote, not a general assistant's."),
  S("5 · System prompt: what she must do (9 min)",
    "The next box on the Profile tab is System prompt, kept as instruction.md. The soul says who she is; the system prompt says what she does and what she never does. Open mia/system-prompt.md, copy its text into the box, "
    "and add one rule of your own under Never. Press Save.",
    where=CHAT + "New chat → Mia", prompt="A supplier offers 10% off if we pay SGD 800 today. What do you do?",
    expect="She does not pay and does not agree: she brings you the offer, because her prompt says to ask before anything above SGD 500.",
    decide="Which rule belongs in the soul, and which in the system prompt?"),
  S("6 · Tools: her hands (7 min)",
    "On the Tools & Skills tab, under Connected tools, Planner lets her read the planner and add tasks and appointments, and Board lets her read, add and update Kanban cards. Switch both on. "
    "The two connectors below, Pre-order app and Social scheduler, are sample systems and stay off. Plugins → Connectors lists what you could connect on Monday: Gmail, Google Calendar, Google Drive, Notion and more. "
    "Anything that sends, changes or deletes waits for your yes.",
    where=CHAT + "New chat → Mia", prompt="Add a task for me: taste the three cold brew samples with Hui Min, tomorrow at 10:00. Then tell me what is on my planner tomorrow.",
    expect="A new task appears under Work → Tasks. Mia used a tool: she did not only talk about it."),
  S("7 · Skills: her know-how (13 min)",
    "A tool does something. A skill is a written way of working that is added to the agent's instructions. Open Plugins → Skills. Four Kopi Kaki skills are there. "
    "Press Add from library, add Presentations and Research, then Done. Open Mia's editor → Tools & Skills and switch on kopi-brand-voice, Presentations and Research. Press Save. "
    "Look at the third button on the Skills page, Add from skills.sh…: tomorrow's skills come from there, and you use it in Activity 2.",
    where=CHAT + "New chat → Mia", prompt="Which skills do you have, and what does each one make you do differently? One line each.",
    expect="She lists the three skills you switched on.") | {"img": ("lahlah-opc/v434/skills.jpg", "Plugins → Skills. Add from library, Add from skills.sh… and Import a skill folder…")},
  S("8 · Knowledge base: what you hand her to look things up (10 min)",
    "In Mia's editor → AI Model, under Knowledge base, press Add a text file… and choose product-catalogue.csv, then again for campaign-brief.md, both in your kopi-kaki folder. "
    "She sees the titles and opens a text when a task needs it. Press Save.",
    where=CHAT + "New chat → Mia", prompt=P_KB, expect="SGD 7.80 for the large one, app pre-orders from 15 January 2027, and she names the two texts.",
    decide="Check both facts in the files yourself. Did she quote them or guess?"),
  S("9 · Her own memory, and memory.md (8 min)",
    "Tell Mia how you like things, in the chat. Then open her editor → Memory → Agent memory → Instructions. Mia looks back after a correction and saves what you asked for; if your sentence is not there yet, type it into the box and press Add instruction. "
    "Add one more by hand. Press Export memory.md… and open the file: four headings, Instructions, Facts, Preferences and Commitments, one line for each entry. "
    "Import memory.md… reads such a file back, so a memory can move to another agent or another laptop.",
    where=CHAT + "Mia", prompt=P_REMEMBER, expect="The instruction is in her editor, and memory.md lists it under Instructions."),
  S("10 · Company Memory: one handbook for all 16 agents (6 min)",
    "Open Company → Company Memory. The Company level is the handbook: every agent follows its instructions in every task. Three are there. Press Add instruction and type: "
    "Every public text ends with the line: Kopi Kaki Co. is a made-up company for a course. Now ask an agent you have never talked to.",
    where=CHAT + "New chat → Ivy, Instagram Writer", prompt=P_SHARED,
    expect="Ivy quotes the handbook, your new line included. You wrote it once and never told Ivy.",
    decide="Which of your own company's rules belongs in a handbook that every agent reads?") | {"img": ("lahlah-opc/v434/memory.jpg", "Company → Company Memory. The handbook holds for every agent, in every task")},
  S("11 · An agent that learns from its work (4 min)",
    "Open Company → Company Setting → Agents. Agents learn from their work: after a longer task, or when you correct an agent, it looks back once, saves what you want to its memory, "
    "and turns a way of working it will need again into a skill. On Mia's Memory tab the same switch is Learns from its work, and Skills it learned shows what she wrote. "
    "You switched this off in the morning to save model calls. Switch it on for Mia now. Each look back is one more model call, at most ten a day for an agent.",
    expect="Learns from its work is on, on Mia's Memory tab. Skills it learned is empty today: look again after Activity 3.",
    decide="Would you let an agent rewrite its own skills without reading them? The lock on each learned skill is your answer."),
  S("12 · A channel: Mia on your phone (6 min)",
    f"Your trainer connects a bot on the projector. Follow along if you are ahead, or do it after class. Open Plugins → Channels → Telegram → Connect. Choose Mia. On your phone open {BOTFATHER}, send /newbot, give the bot a name such as Mia and a username that ends in bot, "
    "and paste the token it gives you into LahLah OPC. Press Connect. The app shows a code of eight characters: send it to your new bot in Telegram. From then on the bot answers only you. "
    "WhatsApp, Discord, Slack, Matrix, Mattermost and Signal are on the same page. A channel works while LahLah OPC is open and the laptop is awake.",
    where="Telegram → your Mia bot", prompt=P_TELEGRAM, expect="Mia answers in Telegram with the same memory and tools as in the app.") | {
      "img": (IMG + "telegram.jpg", "Plugins → Channels → Telegram → Connect. Each agent gets a bot of its own")},
  S("13 · Chat with your folder attached (6 min)",
    ATTACH + " You use this in every activity from now on.",
    where=CHAT + "New chat → Mia, with the kopi-kaki folder attached", prompt=P_HELLO,
    expect="She lists the files in the folder and quotes the brand guide. Without the folder she would ask you to attach it.") | {
      "img": (IMG + "attach.jpg", "The + in the message box attaches files or a folder. The chip above the box shows what the agent can open")},
 ],
 verify=["Mia's card shows your avatar and the model you chose", "Persona and System prompt hold your text; one skill from the library is switched on",
         "The knowledge base lists two texts, and memory.md holds your instruction", "The company handbook has four instructions and Ivy quoted the new one",
         "Mia answered once with the kopi-kaki folder attached, and you saw her answer in Telegram (the trainer's bot or your own)"],
 trouble=[("The editor has no Export memory.md… button", "The app is older than 4.34.0. Open Company → Company Setting → About, press Check for updates if the button is there, restart, and open the editor again. Or install the newest version from the course page."),
          ("Mia answers with an error 401 or 429", "401: the key is wrong, paste it again under Company → AI Providers. 429: the free limit is reached. " + MODEL_NOTE + "."),
          ("Claude subscription says Not installed", "A subscription needs Claude Code or Codex on the laptop. Use an API key in class."),
          ("The bot does not answer in Telegram", "Send the eight-character code again within 15 minutes, and keep LahLah OPC open. A second person who writes to the bot gets no answer: it is yours alone."),
          ("Mia says she cannot open files", "No folder is attached to this chat. Press + → Folder… again. New chat takes attachments off."),
          ("Mia ignores the new instruction", "Start a New chat: an instruction is read at the start of a task.")],
 challenge="Duplicate Mia, give the copy another soul.md and a cheaper model, and ask both the supplier question from step 5. Which one would you keep?")


def a2():
    return lab(
 num=2, code="02", label="Lab 2", day=1, topic=2, slug="lab02-kopi-kaki-website", icon="globe", lo="LO2",
 title="Activity 2 — One Agent Adds a UX Skill and Builds the Kopi Kaki Website",
 short="Website", minutes=45, paradigm="Single agent + a skill from skills.sh",
 hook="A startup without a website does not exist. Mia adds a design skill from skills.sh, builds your one-page site and opens it in your browser, in 45 minutes.",
 scenario=STORY + " Tonight people who tasted the cold brew at the pop-up will search for Kopi Kaki. You have a brief, a brand guide, a menu and one employee.",
 objective="Add a third-party skill after reading what it does, brief a single agent to build a website with it, and judge the result against the brand guide and the source files (LO2; PP Task 2).",
 deliverables=["The frontend-design skill added from skills.sh and switched on for Mia",
               "outputs/website/index.html: a one-page Kopi Kaki site that opens in the browser without the internet",
               "outputs/website/review.md: what you asked Mia to change",
               "PP Task 2, screenshot A: your website open in the browser"],
 agents="Mia, alone, with one new skill", human="Read the skill before it is added, check every price and date, ask for one revision",
 data=["agents", "brand", "brief", "compliance", "catalogue"],
 prereq=["Mia set up in the Topic 2 setup, and LahLah OPC 4.34.0 or newer", MODEL_NOTE,
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["A skill from skills.sh is a SKILL.md text in a public GitHub repository. LahLah OPC keeps that text and the reference files beside it, and the agent opens them when it needs them. Nothing in the repository is run",
           "The agent asks before it adds a skill: you read where it comes from, then press Add skill",
           "A saved file is a chip under the answer. Press it, or ask the agent to open it"],
 flow=[("search", "Find", "Pick a UX skill on skills.sh.", "human"), ("puzzle", "Add", "Mia asks; you press Add skill.", "agent"), ("code", "Build", "Mia writes index.html.", "agent"),
       ("globe", "Open", "The site opens in your browser.", "agent"), ("user", "Review", "Check facts; one change.", "human")],
 check="index.html opens in the browser, shows SGD 6.80 and 1 February 2027, reads well at phone width, and your screenshot is saved.",
 steps=[
  S("1 · Attach the folder and read the brief (3 min)", ATTACH,
    where=CHAT + "New chat → Mia, with the kopi-kaki folder attached", prompt="Read website-brief.md and tell me in three lines what you will build, for whom, and how we will know it is done.",
    expect="Three lines that name the audience, the sections and the definition of done."),
  S("2 · Choose a UX skill on skills.sh (5 min)",
    f"Open {SKILLS_SH} in your browser and search for frontend and design. Open frontend-design by Anthropic (anthropics/skills) and read its SKILL.md: it is a page of instructions on layout, type and colour. "
    "A skill can also carry scripts. LahLah OPC reads the SKILL.md text and nothing else.",
    expect="You can say in one sentence what the skill tells an agent to do.", decide="Who wrote this skill, and would you let its text steer your employee?"),
  S("3 · Mia adds the skill, after you say yes (6 min)",
    "Ask Mia in the chat. She looks the skill up and a box asks you: Mia wants to add the skill frontend-design, with what it is for and where it comes from. Press Add skill. "
    "The other way is by hand: Plugins → Skills → Add from skills.sh…, type " + UX_SKILL + ", press Find skills, then Add, and switch it on in Mia's editor.",
    where=CHAT + "Mia", prompt=P_SKILL, expect="Mia says the skill is added and switched on for her. Plugins → Skills lists frontend-design.") | {
      "img": (IMG + "skill-ask.jpg", "Mia asks before she adds a skill. The box names the skill and the repository it comes from")},
  S("4 · Brief Mia like a design agency (16 min)",
    "Press New chat so that the new skill is read, and attach the kopi-kaki folder again. Send the brief. While she works, the line under the chat says what she is doing.",
    where=CHAT + "New chat → Mia, with the kopi-kaki folder attached", prompt=P_SITE,
    expect="A chip kopi-kaki/outputs/website/index.html under her answer, and the page open in your browser.") | {
      "img": (IMG + "site-chat.jpg", "The saved page is a chip under Mia's answer. A press opens it in the browser")},
  S("5 · Check it like a customer (5 min)",
    "The page is open in your browser. If not, press the chip, or type: Open the website for me. Make the window as narrow as a phone. Check the price, the date and the pop-up line against the files in your folder, "
    "and look for any health or halal claim.",
    expect="SGD 6.80, 1 February 2027 and Tiong Bahru are right, and nothing is cut off at phone width.", decide="Would you send this link to a customer tonight?"),
  S("6 · Ask for one change an agent can test (6 min)", "Not 'make it nicer'. Say what must be true when she is done.",
    where=CHAT + "Mia, same chat", prompt=P_SITE_FIX, expect="The page opens again with the button in the hero, and review.md lists the three changes."),
  S("7 · Capture PP Task 2, screenshot A (4 min)",
    "Take ONE readable screenshot of your website open in the browser, with the hero and the price in view. Save it as outputs/website/pp-task2-website.png. "
    "Keep the chat: an assessor may ask to see how the site was made.",
    expect="One screenshot of your own site, saved."),
 ],
 verify=["Plugins → Skills lists frontend-design, and it is switched on in Mia's editor", "outputs/website/index.html opens without the internet",
         "Price, date and place match the source files", "review.md names your changes", "Your screenshot shows your own site"],
 trouble=[("GitHub could not be reached", "The skill is fetched from GitHub. Check the internet, or build the site without it: delete the first sentence of the brief."),
          ("anthropics/skills has many skills", "Mia names them and asks which one. Answer: frontend-design."),
          ("Mia says the file is saved, but no chip appears", "Ask: List what is in outputs/website. If it is empty, send the brief again in a new chat with the folder attached."),
          ("The pictures are missing on the page", "The page looks for assets/ two folders up. Keep index.html inside outputs/website in your kopi-kaki folder."),
          ("The answer stops halfway", "A weak model ran out of steps. " + MODEL_NOTE + ".")],
 challenge="Add web-design-guidelines from vercel-labs/agent-skills as well, and ask Mia to audit her own page with it. What did the second skill catch?")


def a3():
    return lab(
 num=3, code="03", label="Lab 3", day=1, topic=2, slug="lab03-kopi-kaki-pitch-deck", icon="file", lo="LO2",
 title="Activity 3 — One Agent Builds the Kopi Kaki Pitch Deck with the Slides Tool and a Skill",
 short="Pitch deck", minutes=45, paradigm="Single agent + slides tool + skill",
 hook="On Friday you ask the bank for SGD 50,000. Mia turns your brief, 60 tasting reviews and six competitors into a deck you can open and edit in PowerPoint.",
 scenario=STORY + " The bank's relationship manager gives you twenty minutes on Friday. You need a deck that states the case, and every number in it must be one you can point to.",
 objective="Give one agent a presentation skill and the slides tool, produce an editable deck, and verify its facts and layout before you accept it (LO2; PP Task 2).",
 deliverables=["The kopi-pitch-deck skill imported and switched on for Mia",
               "outputs/deck/kopi-kaki-pitch.pptx: 8 to 10 editable slides with speaker notes",
               "A list of every number in the deck and its source file, checked by you",
               "PP Task 2, screenshot B: your deck open in PowerPoint or your slide app"],
 agents="Mia, alone, with the slides tool and one skill", human="Give the ask, check three numbers, approve one revision",
 data=["agents", "brand", "brief", "compliance", "catalogue", "competitors", "reviews"],
 prereq=["Activity 2 done, with the kopi-kaki folder on your Desktop", MODEL_NOTE,
         "PowerPoint, Keynote, LibreOffice Impress or Google Slides to open the .pptx",
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["The slides tool writes a real .pptx on your computer: text boxes and pictures you can edit, 1 to 40 slides",
           "The skill is the house style: which story, how many bullets, where the source goes",
           "Content error: a wrong or unsourced number. Layout error: clipped or unreadable text. Check both"],
 flow=[("puzzle", "Equip", "Import the deck skill.", "human"), ("pen", "Brief", "Audience, story, slides.", "human"), ("file", "Build", "Mia writes the .pptx.", "agent"),
       ("eye", "Open", "It opens in PowerPoint.", "agent"), ("user", "Approve", "Check numbers; one revision.", "human")],
 check="The .pptx opens and is editable, every number matches its source file, and your screenshot is saved.",
 steps=[
  S("1 · Give Mia the deck skill (4 min)",
    "Open Plugins → Skills → Import a skill folder… and choose skills/kopi-pitch-deck in your kopi-kaki folder. Open the skill and read its seven lines. Then switch on kopi-pitch-deck in Mia's editor → Skills and press Save.",
    expect="Mia's editor shows kopi-pitch-deck switched on."),
  S("2 · Brief the deck (16 min)", ATTACH + " This is the run you show for PP Task 2.",
    where=CHAT + "New chat → Mia, with the kopi-kaki folder attached", prompt=P_DECK,
    expect="A chip kopi-kaki/outputs/deck/kopi-kaki-pitch.pptx under her answer, and the deck open in PowerPoint.") | {
      "img": (IMG + "deck-chat.jpg", "Mia saved the deck with the slides tool. The chip opens it in PowerPoint")},
  S("3 · Open it from the chat (3 min)",
    "The deck is open in your slide app. If not, press the chip, or type: Open the deck for me. Click into a headline and change a word: it is a real, editable presentation. Undo your change.",
    expect="8 to 10 slides, with speaker notes under the slides that carry a number."),
  S("4 · Check it: content errors and layout errors (8 min)",
    "Check three numbers against the files in your folder: the price in product-catalogue.csv, the average rating in customer-reviews.csv, the budget in campaign-brief.md. "
    "Then page through every slide and look for text that is cut off or too small to read from the back of a room.",
    expect="You found each of the three numbers in its file, or you found an error to send back.", decide="Which is worse in front of a bank: a wrong number or an ugly slide?"),
  S("5 · One revision, then approve (10 min)", "The loan amount is yours to give. An agent must not invent it.",
    where=CHAT + "Mia, same chat", prompt=P_DECK_FIX, expect="The deck opens again with the three changes, and the last slide asks for SGD 50,000."),
  S("6 · Capture PP Task 2, screenshot B (4 min)",
    "Take ONE readable screenshot of your deck open in PowerPoint or your slide app, with the slide list in view. Save it as outputs/deck/pp-task2-deck.png. "
    "Then open Mia's editor → Memory: after a task this long she may have looked back and written something down.",
    expect="One screenshot of your own deck, saved. Together with screenshot A it is your PP Task 2 evidence."),
 ],
 verify=["outputs/deck/kopi-kaki-pitch.pptx opens and a headline can be edited", "Three numbers checked against their files",
         "The ask is SGD 50,000 because you gave that figure", "Your screenshot shows your own deck"],
 trouble=[("A deck needs a title, or Slide 3 has 11 bullets", "The slides tool refused the deck and told Mia why. She normally fixes it herself. If not, say: make two slides of it."),
          ("PowerPoint is not installed", "Open the .pptx in Keynote or LibreOffice, or upload it to Google Slides."),
          ("The deck has no chart", "The slides tool makes text and pictures, no charts. Ask for the rating as one big number, or add a chart yourself in PowerPoint."),
          ("A number has no source", "Send it back: Remove every number you cannot point to in a file, and list what you removed."),
          ("The answer stops halfway", "A weak model ran out of steps. " + MODEL_NOTE + ".")],
 challenge="Ask Mia for the same deck with theme dark, as kopi-kaki-pitch-dark.pptx. Which would you show a bank, and which a room of students?")


def a4():
    return lab(
 num=4, code="04", label="Lab 4", day=2, topic=3, slug="lab04-social-media-marketing-team", icon="megaphone", lo="LO2",
 title="Activity 4 — Your Social Media Team: Six Agents in One Group Chat",
 short="Social team", minutes=50, paradigm="Several agents in one group chat, one lead",
 hook="Tick six agents, name the chat and post one brief. Rafi researches, three writers write, Pixel draws a picture for each post, and each answers in its own bubble. You approve every post.",
 scenario=STORY + " The launch needs a post for LinkedIn, one for Facebook and one for Instagram, each in a different voice and each with its own picture. One agent would write three posts that sound the same.",
 objective="Form a team of agents with different roles, souls and skills in a group chat, coordinate it through a lead with a human approval step, and compare its output and effort with a single agent (LO2; PP Task 3).",
 deliverables=["A group chat, Kopi Social Team, with Sasha as lead and Rafi, Lin, Farah, Ivy and Pixel",
               "outputs/social/research.md, linkedin.md, facebook.md and instagram.md",
               "outputs/social/linkedin-post.png, facebook-post.png and instagram-post.png: one picture for each post, in that network's size",
               "outputs/social/preview.html: the three posts as a follower would see them, opened in your browser",
               "outputs/social/approval-log.md: APPROVE, EDIT or REJECT for each post",
               "PP Task 3, screenshot A: your social media post, picture and caption"],
 agents="Sasha (lead), Rafi (research), Lin, Farah and Ivy (writers), Pixel (pictures)", human="Form the team, post the brief, decide on every post. Nothing is posted",
 data=["agents", "brand", "brief", "compliance", "catalogue", "competitors", "reviews", "comments"],
 prereq=["LahLah OPC 4.34.0 or newer with Kopi Kaki Co. open, and the kopi-kaki folder on your Desktop", MODEL_NOTE,
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["A group chat is a team you make from the chat: your message goes to the lead, who hands parts to the others",
           "Every agent that worked answers in a bubble of its own, so you see who said what",
           "Each agent keeps its own soul, skills, model and memory. The company handbook is the one thing they all share"],
 flow=[("users", "Form", "Tick six agents; pick the lead.", "human"), ("search", "Research", "Rafi: facts with sources.", "agent"), ("pen", "Write", "Three posts, three voices.", "agent"),
       ("image", "Pictures", "Pixel draws one for each post.", "agent"), ("user", "Approve", "APPROVE, EDIT or REJECT.", "human")],
 check="The group chat shows a bubble for each agent that worked, four files, three pictures and preview.html are in outputs/social, and approval-log.md holds your three decisions.",
 steps=[
  S("1 · Meet the six, and make two of them different (8 min)",
    "Open Workforce → Teams → Social media marketing: Sasha leads Rafi, Lin, Farah, Ivy and Pixel. Now open Workforce → Agent and edit two of them the way you set up Mia yesterday. "
    "Ivy: press Import soul.md… and choose souls/ivy.soul.md. Pixel: import souls/pixel.soul.md, and under Tools & Skills switch on kopi-brand-voice. "
    "If you have a stronger model, give it to Sasha, the lead, and leave the writers on a cheaper one.",
    expect="Ivy and Pixel each have a soul of their own, and their cards may show different models.",
    decide="Which agent on this team needs the best model: the lead, the researcher or a writer?"),
  S("2 · Form the group chat (5 min)",
    "Open AI assistant. Open the menu at the top that says who answers. Below the agents and the teams, choose New group chat…. Name: Kopi Social Team. "
    "Tick Sasha first, then Rafi, Lin, Farah, Ivy and Pixel. Lead: Sasha. Press Start chat. The panel now says Team: Kopi Social Team. Attach your kopi-kaki folder with + → Folder….",
    where=CHAT + "New group chat… → Kopi Social Team, with the kopi-kaki folder attached", prompt=P_TEAM_HELLO,
    expect="A bubble for each agent with its avatar and name, then Sasha's answer. Workforce → Teams now lists Kopi Social Team.") | {
      "img": (IMG + "group-new.jpg", "AI assistant → New group chat…. Tick the agents, choose the lead, press Start chat")},
  S("3 · Post the brief and watch the hand-offs (14 min)",
    "One message briefs the team. Under the chat a line says who is working. Rafi goes first, then the three writers.",
    where=CHAT + "Team: Kopi Social Team", prompt=P_POSTS,
    expect="Bubbles from Rafi, Lin, Farah and Ivy, then Sasha's table, and four chips for the saved files.") | {
      "img": (IMG + "group-chat.jpg", "Who said what: each agent that worked has its own bubble above the lead's answer")},
  S("4 · Pixel draws a picture for each post (10 min)",
    "Each network wants its own shape: LinkedIn and Facebook are wide, Instagram is tall. The picture tool draws a page on your computer and saves it as a PNG. No picture service is called, and no picture leaves your laptop.",
    where=CHAT + "Team: Kopi Social Team, same chat", prompt=P_PICTURE,
    expect="Three pictures appear under the answer, and preview.html opens in your browser: LinkedIn, Facebook and Instagram, each picture beside its text."),
  S("5 · Review like the founder: APPROVE, EDIT or REJECT (7 min)",
    "Open the three posts from their chips. Check each against brand-guide.md and compliance-rules.md: SGD 6.80, 1 February 2027, no health or halal claim, no other brand. Send one back.",
    where=CHAT + "Team: Kopi Social Team, same chat", prompt=P_APPROVE, expect="Farah's post is shorter, and approval-log.md records three decisions with your reasons."),
  S("6 · Capture PP Task 3, screenshot A (3 min)",
    "Take ONE readable screenshot of your social media post in preview.html: the picture and its caption. One post is enough; all three in one screenshot is better if you can still read them. Save it as outputs/social/pp-task3-post.png. "
    "Then see where a post would go. Type: Sasha, open linkedin.com for me in the browser. A box asks Sasha wants to open www.linkedin.com: press Open page. You post nothing in class.",
    expect="One screenshot of your own post, saved, and LinkedIn open in your browser."),
  S("7 · Reflect: a team or one agent? (3 min)", "Ask the lead, then decide whether you agree.",
    where=CHAT + "Team: Kopi Social Team, same chat", prompt=P_REFLECT, expect="A five-row table and one recommendation.",
    decide="For which of your own tasks is a team worth the extra model calls?"),
 ],
 verify=["Workforce → Teams lists Kopi Social Team with Sasha as lead", "The chat shows separate bubbles for the agents that worked",
         "outputs/social holds research.md, three posts, three pictures, preview.html and approval-log.md", "No post contains a health or halal claim", "Your screenshot shows your own post"],
 trouble=[("Choose at least two agents", "A group chat needs two ticked agents or more."),
          ("Only Sasha answers", "The lead did the work alone. Say: hand step 1 to Rafi and step 2 to Lin, Farah and Ivy, and do not write the posts yourself."),
          ("A page cannot load anything from the web", "Pixel tried to use a picture from the internet. Say: draw it with CSS or SVG, and use the logo from the attached folder."),
          ("A picture is blank or the text is cut off", "Ask: make the headline at most six words, 96 px high, and keep 80 px free at every edge. Then draw that picture again."),
          ("Only one picture was drawn", "Say: Pixel, draw the other two as well, linkedin-post.png and facebook-post.png, then make preview.html again."),
          ("No box asks to open the page", "Only the agent you write to can open a page, and only an https address. In a group chat that is the lead: write to Sasha."),
          ("The answer stops halfway", "Six agents use many model calls. " + MODEL_NOTE + ". Or ask for one post at a time.")],
 challenge="Make a second group chat with Lin as lead and only Rafi and Ivy in it. Give it the same brief. What changed when the lead changed?")


def a5():
    return lab(
 num=5, code="05", label="Lab 5", day=2, topic=3, slug="lab05-video-production-team", icon="video", lo="LO3",
 title="Activity 5 — Your Video Team Makes the Launch Video",
 short="Video team", minutes=110, paradigm="Agent team with source checks, an independent review and human gates",
 hook="Vik checks the facts, Sam writes four scenes, Vera writes the voice-over, Paco makes the video on your laptop, with a voice and music, and Remy reviews what he did not make. Nothing leaves the folder until you have watched it.",
 scenario=STORY + " The launch needs a 20-second vertical video for the shop's screen and for social media. An agency quotes SGD 3,000 and two weeks. Your video team has this morning.",
 objective="Run a multi-agent video team with source checks, an independent review and human approval gates, and accept only the exact video you have watched (LO3; PP Task 3).",
 deliverables=["outputs/video/research.md: every claim with its source file and exact quote",
               "outputs/video/script.md: four scenes of five seconds, each with a voice-over line, approved by you",
               "outputs/video/launch.mp4: 1080 by 1920 pixels, 20 seconds, with a voice-over and music",
               "outputs/video/review.md: V1 to V9 checked by Remy, and approvals.md with your decision",
               "PP Task 3, screenshot B: your video playing in a media player"],
 agents="Paco (lead and producer), Vik (research), Sam (script), Vera (voice-over), Remy (review)", human="Approve the script, watch the video, approve the exact file",
 data=["agents", "brand", "brief", "compliance", "catalogue", "reviews", "video_qa"],
 prereq=["Activity 4 done, with the kopi-kaki folder on your Desktop, and LahLah OPC 4.34.0 or newer", MODEL_NOTE,
         "A media player: QuickTime on a Mac, Media Player or Films & TV on Windows. Earphones, or the laptop's speaker turned low",
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["Grounding: the researcher may only use a fact it can point to in a source file. That is the idea behind retrieval augmented generation (RAG)",
           "The video tool turns up to 20 scenes, each a page of HTML, into one MP4 on your computer: 90 seconds at most. Your computer's own voice reads each scene's line, and the tool adds calm or upbeat music",
           "A reviewer that did not make the work catches more. A person still approves the exact file"],
 flow=[("search", "Research", "Claims with source and quote.", "agent"), ("pen", "Script", "Four scenes; you approve.", "human"), ("film", "Produce", "Paco makes the MP4.", "agent"),
       ("eyecheck", "Review", "Remy checks V1 to V9.", "agent"), ("user", "Approve", "Watch it; approve the file.", "human")],
 check="launch.mp4 plays for 20 seconds at 1080 by 1920, review.md says READY FOR THE CEO, and approvals.md names the file you watched.",
 steps=[
  S("1 · Open the team's chat and plan on the board (8 min)",
    "Open Workforce → Teams → Video production: Paco leads Vik, Sam, Vera and Remy, and Hui Min, your head barista, is on the team too. Press Chat on the team's card: AI assistant opens on Team: Video production. "
    "Attach your kopi-kaki folder with + → Folder…. Then open Work → Tasks → Board, choose Kanban, and read the cards the team already has. A card is a plan and a record. "
    "The files are made in the chat, because only a chat can have a folder attached.",
    expect="The chat says Team: Video production and shows the kopi-kaki chip. The board shows the team's cards in its columns."),
  S("2 · Research and script (14 min)", "Vik may only use what he can point to. Sam may only use what Vik found.",
    where=CHAT + "Team: Video production, with the kopi-kaki folder attached", prompt=P_RESEARCH,
    expect="Bubbles from Vik, Sam and Vera, and two chips: research.md and script.md. No video yet."),
  S("3 · Check the research: grounding (6 min)", "Open research.md from its chip. Pick the two claims you trust least.",
    where=CHAT + "Team: Video production, same chat", prompt=P_GROUND, expect="For each claim, the exact line and its file. Open one file and find the line yourself.",
    decide="A claim marked UNVERIFIED sounds great. Do you use it?"),
  S("4 · Your first gate: approve the script (7 min)",
    "Open script.md. Four scenes, five seconds each, on-screen text of seven words or fewer, a voice-over line of ten words or fewer, SGD 6.80, 1 February 2027, no health or halal claim. Change one line if you want: tell Sam which and why. "
    "The video is made from the script you approve, so read every word.",
    expect="A script you would sign. Your approval is the first line of the next prompt."),
  S("5 · Paco makes the video (20 min, mostly the laptop working)",
    "The video tool draws each scene as a page and puts the pages together, with a slow zoom and a fade between scenes. Your computer's own voice says each scene's line, and the tool plays calm music under it. It runs on your laptop: no video or voice service is called.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO,
    expect="A chip kopi-kaki/outputs/video/launch.mp4, an answer that says the video has a voice and music, and the video open in your media player.") | {
      "img": (IMG + "video-chat.jpg", "Paco saved launch.mp4 with the video tool. The chip opens it in your media player")},
  S("6 · Watch it to the end (5 min)",
    "Play the whole video twice with the sound on: once for the story, once with your finger on the pause button for the words. Can you read every line in the time it is on screen? Does the voice say what the script says? Is the price right?",
    expect="Twenty seconds, four scenes, a voice, music and an end card. You have a list of what you would change.", decide="Would you put this on the screen in your shop?"),
  S("7 · An independent review (12 min)", "Remy did not make the video, so Remy checks it.",
    where=CHAT + "Team: Video production, same chat", prompt=P_REVIEW, expect="review.md with PASS or FAIL for V1 to V9, and a verdict in its first line."),
  S("8 · One change, and a second look (15 min)",
    "The new file takes the old one's place, so your earlier viewing no longer counts. Watch the new one.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO_FIX, expect="The video opens again with a larger price and date, and review.md is updated."),
  S("9 · Your final gate: approve the exact video (8 min)",
    "Only you decide. Say yes only to the file you have just watched to the end. Then open Work → Tasks → Board and move the team's launch video card to Done, or add one and finish it.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO_OK, expect="approvals.md names launch.mp4, its size, today's date, your decision and Remy's verdict."),
  S("10 · Capture PP Task 3, screenshot B (5 min)",
    "Take ONE readable screenshot of launch.mp4 playing in your media player, with the player's controls in view. Save it as outputs/video/pp-task3-video.png. "
    "Keep research.md, review.md and approvals.md: they are your working evidence.",
    expect="One screenshot of your own video, saved. Together with screenshot A it is your PP Task 3 evidence."),
  S("11 · Reflect: what did the team buy you? (10 min)", "Compare effort, cost and quality.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO_REFLECT, expect="A short summary and one line you could add to a team member's instructions.",
    decide="Which step would you never hand to an agent?"),
 ],
 verify=["research.md gives a source file and a quote for every claim", "script.md has four scenes and you approved it before the video was made",
         "launch.mp4 plays with a voice and music: 1080 by 1920, 20 seconds", "review.md checks V1 to V9 and approvals.md records your decision", "Your screenshot shows your own video playing"],
 trouble=[("This computer cannot make H.264 video, so it is a WebM file", "The video is saved as launch.webm. It plays in Chrome or Edge: drag it into a browser window."),
          ("A scene lasts from 1 to 15 seconds, or A video is at most 90 seconds long", "The video tool refused and told Paco why. He normally corrects it himself."),
          ("The page could not be drawn. Make it simpler", "A scene was too heavy. Say: use flat colours and one drawing per scene."),
          ("Text is cut off at the edge", "Say: keep 120 px free at every edge and make no line longer than 18 characters."),
          ("The video has no sound", "Check the laptop's volume first. Then ask Paco: does the video have a voice and music? The video tool tells him what it made. An app older than 4.27.0 makes silent videos: update it. If the answer says the voice could not be made, the computer has no voice installed: the video keeps its music."),
          ("Scene 2: its words take about 6.3 seconds to say", "The voice-over line is too long for the scene. Paco normally shortens it himself. Or say: Vera, cut that line to eight words."),
          ("The answer stops halfway", "A team run with a video uses many model calls. " + MODEL_NOTE + ".")],
 challenge="Ask Paco for a 9-second version with three scenes for a story post, as launch-short.mp4. Does Remy's checklist still pass?")


def a6():
    return lab(
 num=6, code="06", label="Lab 6", day=2, topic=3, slug="lab06-scheduled-content-jobs", icon="clock", lo="LO3",
 title="Activity 6 — Scheduled Jobs Draft Next Week's Posts While You Sleep",
 short="Scheduled Jobs", minutes=25, paradigm="Scheduled Jobs that start the team's work",
 hook="Your team works when you tell it to. A scheduled job makes it start on Monday at 9:00 without you, and the drafts wait in CEO Update for your yes.",
 scenario=STORY + " After the launch the posts must keep coming every week. You will be behind the counter, so the team has to start by itself and report to you.",
 objective="Automate recurring content work with scheduled jobs, keep a human approval gate on every output, and test, read and pause the jobs (LO3).",
 deliverables=["A scheduled job for Sasha, every Monday at 9:00, that drafts three posts and reports to CEO Update",
               "One test run, read step by step under Agentic Workflows → Execution",
               "Both of the sample's weekly jobs understood: what runs, when, and what it tells you"],
 agents="Sasha and her writers, started by a schedule", human="Write the job, read the first run, approve the drafts, pause the job",
 data=["agents", "brand", "brief", "compliance", "catalogue"],
 prereq=["Activity 4 done", "Company → Company Setting → Agents → Run agents on this Mac (or PC) is on. Jobs run while LahLah OPC is open or in the menu bar",
         "A scheduled job cannot open your folder: it reads the company pages and reports in words. Pictures and videos are made in a chat"],
 concepts=["A scheduled job is an agentic workflow: its steps are a flowchart, and every run is kept under Execution",
           "What it tells me decides how loud a job is: everything, only what you must act on, or only problems",
           "Automation you cannot read is automation you cannot trust: open the run, then decide"],
 flow=[("clock", "Schedule", "Monday 9:00, Sasha.", "human"), ("bolt", "Run", "Start it once now.", "agent"), ("eye", "Read", "Every step under Execution.", "human"),
       ("megaphone", "Report", "Drafts wait in CEO Update.", "agent"), ("pause", "Control", "Pause or change the job.", "human")],
 check="Scheduled Jobs lists your Monday job, its test run shows its steps under Execution, and CEO Update holds the drafts waiting for your yes.",
 steps=[
  S("1 · Read a scheduled job like a recipe (4 min)",
    "Open Routines → Scheduled Jobs. The sample has three: Morning brief (Mia), Weekly social posts (Sasha) and Weekly launch video (Paco). Open one: an agent, what it should do, when, and what it tells you. "
    "Then open Workflows → Agentic Workflows: the same jobs as flows, each with its last runs.",
    expect="You can say who runs each of the three jobs, and when."),
  S("2 · Monday 9:00: next week's posts (7 min)",
    "Press New scheduled job. Agent: Sasha. Paste the text below under What the agent should do. Every…: Weekly, Monday, at 09:00. What it tells me: Only what I must act on. "
    "Project: Gula Melaka Cold Brew launch. Press Save.",
    where="LahLah OPC → Routines → Scheduled Jobs → New scheduled job → What the agent should do", prompt=P_JOB,
    expect="The job is in the list, with Sasha's name and its next run.") | {"img": ("lahlah-opc/v434/new-job.jpg", "The New scheduled job form as it opens. Change Agent to Sasha, choose Weekly, then set the day and time")},
  S("3 · Do not wait until Monday (6 min)",
    "On the Scheduled Jobs page, press Run now (the small triangle) on your job's card. Then open Workflows → Agentic Workflows and open the job: its steps are drawn as a flowchart, and they fill in as it runs.",
    expect="A run appears under Execution, with a time for every step.", decide="Which step took longest, and is that the step you expected?"),
  S("4 · Read what it reports (4 min)",
    "Open CEO → CEO Update. Sasha's report is there: three drafts and the one decision she needs. Nothing was posted. Open a draft and decide as you did in Activity 4.",
    expect="CEO Update shows the drafts, and you approved, edited or rejected each one."),
  S("5 · Stay in control (4 min)",
    "Back in Scheduled Jobs, switch your job off, then on again. Off stops it without deleting it. Decide which of the four jobs should run after class, and switch the others off so that they do not spend model calls while nobody reads the results.",
    expect="Only the jobs you chose are on.", decide="What must a job tell you, so that you still trust it in three months?"),
 ],
 verify=["Scheduled Jobs lists your job: Sasha, weekly, Monday 09:00", "One run is under Agentic Workflows → Execution",
         "CEO Update shows the drafts", "You switched off every job you do not want running"],
 trouble=[("The job did not run", "Run agents on this computer is off, or the job is switched off. Check Company → Company Setting → Agents."),
          ("The run failed", "Open it under Execution and read the step that failed. Most often the model's limit was reached."),
          ("Nothing in CEO Update", "What it tells me was set to Nothing: Execution only. Change it and run the job again."),
          ("The job tried to save a file", "A scheduled job has no folder. Ask for the drafts in its report, and make pictures in a chat.")],
 challenge="Write a Friday 10:00 job for Paco: propose next week's video idea in three lines, with the one fact it rests on and its source page. Who should read it first: you, or Remy?")


def apply(labs):
    """Replace the six Hermes labs with their LahLah OPC versions, in place and in the same order."""
    new = {L["code"]: L for L in (setup_t2(), a2(), a3(), a4(), a5(), a6())}
    for i, L in enumerate(labs):
        if L["code"] in new: labs[i] = new[L["code"]]
    assert not [L["code"] for L in labs if L["code"] in new and "Hermes" in repr(L)], "a v4.0 lab still names Hermes"
