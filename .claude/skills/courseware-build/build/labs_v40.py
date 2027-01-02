"""v5.0 (owner request, 2 Jan 2027): Topics 2 and 3 run on an OpenAI subscription (ChatGPT plan through Codex; an API key is plan B). Activity 4 is Hub & Spoke, Activity 5 is Kanban.
The prompts were run word for word in LahLah OPC 4.34.0 on 2 Jan 2027.
v4.0 (owner request, 31 Dec 2026): the whole course runs on LahLah OPC. Topics 2 and 3 leave Hermes Agent.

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
MODEL_NOTE = ("Topics 2 and 3 run on an OpenAI subscription: your paid ChatGPT plan, through OpenAI's own program Codex (Topic 2 Setup, step 3). The agents' work counts towards your plan's usage limits. "
              "Without a paid plan, use an API key with credit: your own, or the one your trainer gives the class. The free OpenRouter models allow 50 requests a day (" + OR_LIMITS + "), which one activity can use up")
LIMIT_FIX = "Your plan's usage limit is reached, or a weak model ran out of steps. Wait for the limit to reset, or switch to an API key: Company → AI Providers, press its card, paste the key, choose a model, then Use for all 16 AI agents…"

# ------------------------------------------------------------------ prompts
# The exact text that was run in LahLah OPC 4.34.0 on 2 Jan 2027: change a word and run it again.
P_HELLO = "List what is in the attached kopi-kaki folder. Then read brand-guide.md and tell me, in three lines, how Kopi Kaki sounds and which two colours come first."
P_KB = "What does a large Gula Melaka Cold Brew cost, and from which date can I order it in the app? Name the text you opened."
P_REMEMBER = "From now on, give every price in Singapore dollars with GST included, and write dates as 1 February 2027."
P_SHARED = "Which rules must you follow before anything goes public? Quote them, and tell me where you read them."
P_TELEGRAM = "Mia, which finished work is waiting for my yes today? Three lines."
P_SKILL = "Add the skill frontend-design from anthropics/skills on skills.sh. Before you add it, tell me in two lines what it will make you do differently."
P_SITE = "Use your frontend-design skill. Build the Kopi Kaki Co. one-page website from website-brief.md in the attached kopi-kaki folder. Read brand-guide.md, campaign-brief.md, compliance-rules.md and product-catalogue.csv first. Work alone: do not hand any part to another agent.\n- Sections: hero (Gula Melaka Cold Brew, SGD 6.80, from 1 February 2027), our story, the menu from product-catalogue.csv, the Tiong Bahru flagship and the weekend pop-ups, an app pre-order button, footer.\n- One self-contained file: inline CSS, no outside libraries or fonts, readable on a 375 px phone. Use assets/kopi-kaki-logo.png with a relative path.\n- No health or halal claims. Say in the footer that Kopi Kaki Co. is a made-up company for a course.\nSave it as outputs/website/index.html, then open it for me. Tell me in five lines what you built and which fact came from which file."
P_SITE_FIX = "Revise outputs/website/index.html: (1) put one button in the hero that says Pre-order in the app, visible without scrolling on a 375 px phone; (2) show the menu in two columns on a laptop and one on a phone; (3) add one line under the price: pre-orders open in the app on 15 January 2027. Save it under the same name, open it again, and write what you changed in outputs/website/review.md."
P_DECK = "Use your kopi-pitch-deck skill and the slides tool. Make the Kopi Kaki Co. pitch deck for Friday's meeting with a bank relationship manager. Read campaign-brief.md, brand-guide.md, product-catalogue.csv, competitors.csv and customer-reviews.csv in the attached folder first. Work alone: do not hand any part to another agent.\n- 8 to 10 slides: the problem · Gula Melaka Cold Brew (SGD 6.80, from 1 February 2027) · what 60 tasters said (average rating and the top three themes, with review IDs) · six competitors and our gap · the launch plan, 15 January to 14 February 2027 · targets (2,500 app pre-orders, 8% engagement, 40,000 video views) · the SGD 15,000 budget · the ask.\n- A headline that states the point on every slide, at most five short bullets, and the source file in the speaker notes of every slide that has a number.\n- Every slide after the cover has a picture. Put assets/cold-brew-product-card.png on the product slide. Draw the others first with the picture tool, 1200 x 1000 pixels, in the brand colours, and save them in outputs/deck/pictures: a bar chart, a timeline, a comparison or one large number, with words you can read from the back of a room. Every number in a picture comes from the files.\n- Do not invent a figure, an award, a partner or a loan amount.\nSave it as outputs/deck/kopi-kaki-pitch.pptx, then open it for me. List every number in the deck with the file it came from."
P_DECK_FIX = "Revise the deck: (1) slide 2's headline states the problem in one sentence; (2) the tasters slide leads with the average rating and the number of reviews; (3) the last slide asks for SGD 50,000 of working capital for the Tiong Bahru flagship: I, the founder, give you that figure. Under it, three short lines: the launch date, the pre-order target and the campaign budget. Draw a new picture for each slide you change, and keep the others. Check every number against its source again, save it under the same name and open it."
P_TEAM_HELLO = "Team, one line each: your job on the launch, and the one file in the attached folder you will read first."
P_POSTS = "Team, we launch Gula Melaka Cold Brew on 1 February 2027. Work in the attached kopi-kaki folder and follow brand-guide.md and compliance-rules.md.\nSasha, run it in this order:\n1. Rafi researches first: outputs/social/research.md with three launch angles, the three things tasters liked most (with review IDs from customer-reviews.csv) and five facts, each with its file.\n2. Then Lin, Farah and Ivy each write one post from Rafi's research: outputs/social/linkedin.md (120 to 180 words, founder's voice), outputs/social/facebook.md (60 to 100 words, for neighbours near Tiong Bahru) and outputs/social/instagram.md (a first line that stops the scroll, 40 to 80 words, 5 to 8 hashtags with #ShiokColdBrew).\n3. Nobody posts anything. End with one table: post, writer, word count, the decision you need from me."
P_PICTURE = "Pixel, draw one picture for each post with the picture tool, all saved in outputs/social/: linkedin-post.png (1200 by 627 pixels), facebook-post.png (1200 by 630 pixels) and instagram-post.png (1080 by 1350 pixels).\nEach picture: Kopi Kaki colours from brand-guide.md, the logo from assets/kopi-kaki-logo.png, a glass of iced cold brew drawn in CSS or SVG, and the first line of that network's post in large letters. Under it: Gula Melaka Cold Brew · SGD 6.80 · from 1 February 2027 · Tiong Bahru. Small, at the bottom: Made with AI, and on the Instagram picture #ShiokColdBrew as well. No people, no other brands, no health claim.\nThen make one page, outputs/social/preview.html, that shows the three posts as a follower would see them: under the headings LinkedIn, Facebook and Instagram, each picture with its writer's text beside it. Open that page for me."
P_APPROVE = "My decisions:\n- LinkedIn: APPROVE\n- Facebook: EDIT. Farah, put the opening date in the first line, cut the post to 80 words, and save it over outputs/social/facebook.md\n- Instagram: APPROVE, picture included\nSasha, when Farah is done, write outputs/social/approval-log.md: each post, my decision, today's date and my reason. Nobody posts anything."
P_REFLECT = "Compare this group chat with Mia working alone yesterday: time to the first draft, how different the three posts sound, the number of my edits, and the cost of coordination. Give me five rows in a table and one recommendation: when should Kopi Kaki use a team, and when one agent?"
P_CARD_CLAIMS = "Claims table for the 20-second launch video\nPaco, assign this to Vik and leave the work to Vik.\nRead the Products, Campaign and Policies pages of the Company Ontology. List at most eight facts the video may use, as a table: claim, page, exact words. A fact without a source is marked UNVERIFIED and may not be used.\nWhen you finish, put the whole table in a comment on this card, so that the next person finds it on the board."
P_CARD_SCRIPT = "Script for the 20-second launch video\nPaco, assign this to Sam and leave the work to Sam.\nTake the facts only from the comment on the finished card \"Claims table for the 20-second launch video\". Write four scenes of five seconds. For each scene: on-screen text of seven words or fewer, one caption line, and one drawing idea without people. The last scene is the end card, which may have more words: Gula Melaka Cold Brew, SGD 6.80, from 1 February 2027, and the small line Made with AI.\nWhen you finish, put the whole script in a comment on this card."
P_CARD_VOICE = "Voice-over for the 20-second launch video\nPaco, assign this to Vera and leave the work to Vera.\nTake the script from the comment on the finished card \"Script for the 20-second launch video\". Write one line for each of the four scenes: ten words or fewer, easy to say aloud in five seconds, and nothing that is not in the script. Read each line once more for tongue-twisters.\nWhen you finish, put the four lines in a comment on this card."
P_CARD_REVIEW = "Review before we render the launch video\nPaco, assign this to Remy, who wrote none of it, and leave the work to Remy.\nRead the comments on the three finished cards of today: claims table, script and voice-over for the 20-second launch video. Check four things: every fact in the script and the voice-over is in the claims table; the on-screen text has seven words or fewer, except on the end card; each voice-over line has ten words or fewer; nothing breaks a rule on the Policies page. Answer PASS or FAIL for each, with the words that fail.\nWhen you finish, put your verdict in a comment on this card: READY FOR THE CEO or SEND BACK."
P_VIDEO_BOARD = "Paco, we render. Read the comments on today's finished cards on the board: the script, the voice-over and Remy's review. I APPROVE the script and the voice-over with the corrections Remy asks for, and no other change. Save the corrected text as outputs/video/script.md.\nThen make the video with the video tool: 1080 by 1920 pixels, four scenes of five seconds, saved as outputs/video/launch.mp4.\nEach scene is one page in Kopi Kaki colours from brand-guide.md: the on-screen text in large letters, the caption line below it, and a drawing in CSS or SVG (the drip, the gula melaka swirl, the glass over ice). Use assets/kopi-kaki-logo.png on the end card. Save the four pages as outputs/video/scene-1.html to scene-4.html as well, so that we can change one later. No people, no other brands, no health claim.\nSound: give each scene Vera's line as its voice, word for word, and choose calm music. Many people watch with the sound off, so the on-screen text must still give the product, the price and the date. The end card says Made with AI. Open the video for me when it is ready."
P_VIDEO_FIX = "Paco, one change: make the end card stronger. In outputs/video/scene-4.html, take the drawing out and put the logo at the top, 300 px wide. Make SGD 6.80 the largest words on the card, on one line, and the date the second largest, also on one line. Keep every other word, and leave clear space between the lines. Look at the page before you go on. Then make the whole video again from the four saved pages, with the same four voice lines and calm music, under the same name, and open it. Remy, read scene-4.html, compare its words with outputs/video/script.md and answer in one line: PASS or FAIL, and why."
P_VIDEO_OK = "I watched outputs/video/launch.mp4 to the end and I APPROVE this version. Paco, write outputs/video/approvals.md: the file's name and size, today's date, my decision and Remy's last verdict. Nobody posts it."
P_VIDEO_REFLECT = "Paco, sum up the video run: how long it took, how many times the video was made, what Remy caught and what I changed. Compare it with an agency quote of SGD 3,000 and two weeks. Which one line in a team member's instructions would cut my review time next week?"
P_JOB = "Draft next week's three social posts for Gula Melaka Cold Brew.\n\n1. Read the Campaign and Policies pages and the company handbook.\n2. Ask Lin, Farah and Ivy for one post each, for the phase of the campaign that next week falls in.\n3. Check each post against the ten rules.\n4. Begin your report with this line, because only I can approve: CEO: schedule: Approve or change the three drafts for next week today.\n5. Then give the three drafts, each under the name of its network. Nobody posts anything."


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
         "A ChatGPT account on a paid plan (Plus, Pro, Business or Edu), and its password or passkey at hand. " + MODEL_NOTE,
         "Nothing extra for step 12: your trainer connects Telegram on the projector. To follow along, have Telegram on your phone",
         "Copy this lab's data folder to your Desktop and name it kopi-kaki. Fictional data only"],
 concepts=["Model = the brain, here your ChatGPT plan; soul.md = the character; system prompt = the orders; tools = the hands; skills = the know-how",
           "A knowledge base is what you hand the agent to look things up in. A memory is what it keeps for itself",
           "The company memory is one handbook that all 16 agents read: write a rule once, and every agent follows it",
           "A channel lets the agent reach you on your phone. It answers only you"],
 flow=[("user", "Profile", "Name, role, avatar.", "human"), ("brain", "Model", "Sign in with ChatGPT.", "human"), ("pen", "Soul + prompt", "Who she is, what she must do.", "human"),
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
  S("3 · Model: give all 16 agents your ChatGPT plan (12 min)",
    "Everything here is a click. Your plan reaches LahLah OPC through Codex, OpenAI's own program, which keeps your sign-in and runs the model. Your trainer puts Codex on the laptop before this step. "
    "Open Company → AI Providers and look at the card OpenAI subscription. If it says Not installed, raise your hand: your trainer prepares the laptop, or you take the API key below.\n"
    "Press OpenAI subscription, then Sign in with ChatGPT. A box shows a code: press Copy code, then Open the sign-in page, sign in to ChatGPT, paste the code and agree. Back in the app the card says Signed in with ChatGPT. "
    "Press GPT-6.2 Sol, then Use for all 16 AI agents…, then Change 16 agents.\n"
    "No paid ChatGPT plan? Press an API key card instead, such as OpenRouter, paste the key from your trainer, press Connect, choose a model and use it for all 16 agents. Never paste a key or a code into a chat or a screenshot.",
    expect="The top of the page says OpenAI subscription · GPT-6.2 Sol, Ready to work, and 16 AI agents now use it. In Mia's editor → AI Model you can still give her a model of her own.",
    decide="Which of your agents deserves the strongest model, and which a faster one?") | {"img": ("lahlah-opc/v50/openai-sub.jpg", "Company → AI Providers. OpenAI subscription is signed in with ChatGPT; the model is chosen on the right")},
  S("4 · Soul: who she is (8 min)",
    "On the Profile tab, scroll to Persona. Press Import soul.md… and choose mia/soul.md in your kopi-kaki folder. Read it: character, values, voice. Change one line so that she sounds like your company, "
    "for example how she delivers bad news. Press Save. Export soul.md… writes the same text back to a file you can share with a colleague.",
    where=CHAT + "Mia", prompt="In two sentences: who are you, and how do you tell me something I will not like?",
    expect="Her answer uses the voice you wrote, not a general assistant's."),
  S("5 · System prompt: what she must do (8 min)",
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
          ("OpenAI subscription says Not installed", "Codex is not on this laptop yet. Ask your trainer to add it, then quit LahLah OPC completely, open it again and press Check again on the card. In a hurry? Use an API key."),
          ("ChatGPT does not accept the code", "Device code sign-in may be off. Look in ChatGPT under Settings, Security, switch it on, and press Sign in with ChatGPT again. A company or school account may need its administrator: use an API key today."),
          ("A company laptop does not allow Codex", "Do not fight the IT policy. Use the API key route: press a key card under Company → AI Providers."),
          ("Mia stops and names a usage limit", LIMIT_FIX),
          ("An API key gives an error 401 or 429", "401: the key is wrong, paste it again. 429: the limit of that key is reached; ask your trainer for another."),
          ("The bot does not answer in Telegram", "Send the eight-character code again within 15 minutes, and keep LahLah OPC open. A second person who writes to the bot gets no answer: it is yours alone."),
          ("Mia says she cannot open files", "No folder is attached to this chat. Press + → Folder… again. New chat takes attachments off."),
          ("Mia ignores the new instruction", "Start a New chat: an instruction is read at the start of a task.")],
 challenge="Duplicate Mia, give the copy another soul.md and GPT-6 Luna, and ask both the supplier question from step 5. Which one would you keep?")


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
 agents="1 agent: Mia, alone, with one new skill", human="Read the skill before it is added, check every price and date, ask for one revision",
 data=["agents", "brand", "brief", "compliance", "catalogue", "reviews"],
 prereq=["Mia set up in the Topic 2 setup, and LahLah OPC 4.34.0 or newer", MODEL_NOTE,
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["A skill from skills.sh is a SKILL.md text in a public GitHub repository. LahLah OPC keeps that text and the reference files beside it, and the agent opens them when it needs them. Nothing in the repository is run",
           "The agent asks before it adds a skill: you read where it comes from, then press Add skill",
           "A saved file is a chip under the answer. Press it, or ask the agent to open it",
           "One agent on purpose. Mia is a chief of staff and likes to delegate; the words Work alone keep the whole page in one voice"],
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
      "img": ("lahlah-opc/v50/site-chat.jpg", "The saved page is a chip under Mia's answer. A press opens it in the browser")},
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
          ("Mia hands the work to other agents", "The line Work alone is missing from your prompt. Press Stop, start a New chat with the folder attached and send the whole brief again."),
          ("The pictures are missing on the page", "The page looks for assets/ two folders up. Keep index.html inside outputs/website in your kopi-kaki folder."),
          ("The answer stops halfway", LIMIT_FIX)],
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
               "outputs/deck/kopi-kaki-pitch.pptx: 8 to 10 slides with editable text, a picture each and speaker notes",
               "A list of every number in the deck and its source file, checked by you",
               "PP Task 2, screenshot B: your deck open in PowerPoint or your slide app"],
 agents="1 agent: Mia, alone, with the slides tool and one skill", human="Give the ask, check three numbers, approve one revision",
 data=["agents", "brand", "brief", "compliance", "catalogue", "competitors", "reviews"],
 prereq=["Activity 2 done, with the kopi-kaki folder on your Desktop", MODEL_NOTE,
         "PowerPoint, Keynote, LibreOffice Impress or Google Slides to open the .pptx",
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["The slides tool writes a real .pptx on your computer: editable text on the left, a picture on the right, 1 to 40 slides",
           "It has no chart button, so Mia draws her charts first with the picture tool, as PNG files, and puts one on each slide",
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
      "img": ("lahlah-opc/v50/deck-chat.jpg", "Mia saved the deck with the slides tool. The chip opens it in PowerPoint")},
  S("3 · Open it from the chat (3 min)",
    "The deck is open in your slide app. If not, press the chip, or type: Open the deck for me. Click into a headline and change a word: it is a real, editable presentation. Undo your change.",
    expect="8 to 10 slides, a picture on every slide after the cover, and speaker notes under the slides that carry a number."),
  S("4 · Check it: content errors and layout errors (8 min)",
    "Check three numbers against the files in your folder: the price in product-catalogue.csv, the average rating in customer-reviews.csv, the budget in campaign-brief.md. "
    "Then page through every slide, pictures included: a number drawn in a chart can be wrong too. Look for text that is cut off or too small to read from the back of a room.",
    expect="You found each of the three numbers in its file, or you found an error to send back.", decide="Which is worse in front of a bank: a wrong number or an ugly slide?"),
  S("5 · One revision, then approve (10 min)", "The loan amount is yours to give. An agent must not invent it.",
    where=CHAT + "Mia, same chat", prompt=P_DECK_FIX, expect="The deck opens again with the three changes, and the last slide asks for SGD 50,000 above three short facts."),
  S("6 · Capture PP Task 2, screenshot B (4 min)",
    "Take ONE readable screenshot of your deck open in PowerPoint or your slide app, with the slide list in view. Save it as outputs/deck/pp-task2-deck.png. "
    "Then open Mia's editor → Memory: after a task this long she may have looked back and written something down.",
    expect="One screenshot of your own deck, saved. Together with screenshot A it is your PP Task 2 evidence."),
 ],
 verify=["outputs/deck/kopi-kaki-pitch.pptx opens and a headline can be edited", "Three numbers checked against their files",
         "The ask is SGD 50,000 because you gave that figure", "Your screenshot shows your own deck"],
 trouble=[("A deck needs a title, or Slide 3 has 11 bullets", "The slides tool refused the deck and told Mia why. She normally fixes it herself. If not, say: make two slides of it."),
          ("PowerPoint is not installed", "Open the .pptx in Keynote or LibreOffice, or upload it to Google Slides."),
          ("The deck has no chart", "The line about pictures is missing from your prompt. Say: draw a bar chart of the three themes with the picture tool and put it on slide 4. A chart made this way is a picture: to change it, ask Mia for a new one."),
          ("A number has no source", "Send it back: Remove every number you cannot point to in a file, and list what you removed."),
          ("The answer stops halfway", LIMIT_FIX)],
 challenge="Ask Mia for the same deck with theme dark, as kopi-kaki-pitch-dark.pptx. Which would you show a bank, and which a room of students?")


def a4():
    return lab(
 num=4, code="04", label="Lab 4", day=2, topic=3, slug="lab04-social-media-marketing-team", icon="megaphone", lo="LO2",
 title="Activity 4 — Your Social Media Team: a Hub & Spoke of Six Agents",
 short="Social team", minutes=50, paradigm="Hub & Spoke: one lead, five agents",
 hook="You write to one agent, Sasha. She is the hub: work goes out to five spokes and comes back to her. Rafi researches, three writers write, Pixel draws a picture for each post, and you watch every hand-off light up. You approve every post.",
 scenario=STORY + " The launch needs a post for LinkedIn, one for Facebook and one for Instagram, each in a different voice and each with its own picture. One agent would write three posts that sound the same.",
 objective="Form a Hub & Spoke team of agents with different roles, souls and skills, coordinate it through a lead with a human approval step, and compare its output and effort with a single agent (LO2; PP Task 3).",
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
 concepts=["Hub & Spoke: your message goes to the lead, the hub, who hands parts to the others, the spokes, and writes one answer. A group chat you make in AI assistant is saved as such a team",
           "Work → Tasks → Live team draws it: a dashed orange line while an agent works, a green line when its answer is back",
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
  S("3 · Post the brief and watch the hub at work (14 min)",
    "Open Work → Tasks → Live team first and keep it beside the chat. Then send one message: it briefs the team. Sasha stands in the centre. The line to Rafi turns orange first, then the lines to the three writers; each turns green when the answer is back. "
    "The bubble beside an agent says what it is doing.",
    where=CHAT + "Team: Kopi Social Team", prompt=P_POSTS,
    expect="Green lines from the agents that worked, Sasha's table in the chat, and chips for the saved files. Our own run took under five minutes.",
    decide="Which two agents worked at the same time, and which one did they all wait for?") | {
      "img": ("lahlah-opc/v50/hub-done.jpg", "Work → Tasks → Live team. Every spoke has answered Sasha, and the chat holds her table and the files")},
  S("4 · Pixel draws a picture for each post (10 min)",
    "Each network wants its own shape: LinkedIn and Facebook are wide, Instagram is tall. The picture tool draws a page on your computer and saves it as a PNG. No picture service is called, and no picture leaves your laptop.",
    where=CHAT + "Team: Kopi Social Team, same chat", prompt=P_PICTURE,
    expect="Three pictures appear under the answer, and preview.html opens in your browser: LinkedIn, Facebook and Instagram, each picture beside its text."),
  S("5 · Review like the founder: APPROVE, EDIT or REJECT (7 min)",
    "Open the three posts from their chips. Check each against brand-guide.md and compliance-rules.md: SGD 6.80, 1 February 2027, no health or halal claim, no other brand. Send one back.",
    where=CHAT + "Team: Kopi Social Team, same chat", prompt=P_APPROVE, expect="Farah's post is shorter, and approval-log.md records three decisions with your reasons."),
  S("6 · Capture PP Task 3, screenshot A (3 min)",
    "Take ONE readable screenshot of your social media post in preview.html: the picture and its caption. One post is enough; all three in one screenshot is better if you can still read them. The Facebook part shows the wording from before your edit: ask Pixel to make it again, or use another post. Save it as outputs/social/pp-task3-post.png. "
    "Then see where a post would go. Type: Sasha, open linkedin.com for me in the browser. A box asks Sasha wants to open www.linkedin.com: press Open page. You post nothing in class.",
    expect="One screenshot of your own post, saved, and LinkedIn open in your browser."),
  S("7 · Reflect: a team or one agent? (3 min)", "Ask the lead, then decide whether you agree.",
    where=CHAT + "Team: Kopi Social Team, same chat", prompt=P_REFLECT, expect="A five-row table and one recommendation.",
    decide="For which of your own tasks is a team worth the extra model calls?"),
 ],
 verify=["Workforce → Teams lists Kopi Social Team as Hub & Spoke, with Sasha as lead", "The chat shows separate bubbles for the agents that worked",
         "outputs/social holds research.md, three posts, three pictures, preview.html and approval-log.md", "No post contains a health or halal claim", "Your screenshot shows your own post"],
 trouble=[("Choose at least two agents", "A group chat needs two ticked agents or more."),
          ("Only Sasha answers", "The lead did the work alone. Say: hand step 1 to Rafi and step 2 to Lin, Farah and Ivy, and do not write the posts yourself."),
          ("A page cannot load anything from the web", "Pixel tried to use a picture from the internet. Say: draw it with CSS or SVG, and use the logo from the attached folder."),
          ("A picture is blank or the text is cut off", "Ask: make the headline at most six words, 96 px high, and keep 80 px free at every edge. Then draw that picture again."),
          ("Pixel asks you to attach the folder", "You chose the team in the menu again: that opens a new chat without attachments. Press + → Folder…, choose kopi-kaki and send the prompt again."),
          ("Only one picture was drawn", "Say: Pixel, draw the other two as well, linkedin-post.png and facebook-post.png, then make preview.html again."),
          ("No box asks to open the page", "Only the agent you write to can open a page, and only an https address. In a group chat that is the lead: write to Sasha."),
          ("The answer stops halfway", "Six agents use many model calls. " + LIMIT_FIX + " Or ask for one post at a time.")],
 challenge="Make a second group chat with Lin as lead and only Rafi and Ivy in it. Give it the same brief. What changed when the lead changed?")


def a5():
    board = "LahLah OPC → Work → Tasks → Kanban → What should the team do?"
    return lab(
 num=5, code="05", label="Lab 5", day=2, topic=3, slug="lab05-video-production-team", icon="video", lo="LO3",
 title="Activity 5 — Your Video Team on a Kanban Board",
 short="Video team", minutes=110, paradigm="Kanban: cards, stages and your approval after each",
 hook="Four cards cross a board: claims, script, voice-over, review. Each waits in Review until you have read it. Then Paco renders 20 seconds of video on your laptop, with a voice and music, and you watch before anyone else does.",
 scenario=STORY + " The launch needs a 20-second vertical video for the shop's screen and for social media. An agency quotes SGD 3,000 and two weeks. Your video team has this morning.",
 objective="Run a multi-agent video team on a Kanban board with source checks, an independent review and a human approval after every stage, and accept only the exact video you have watched (LO3; PP Task 3).",
 deliverables=["Four cards in Done on the board: claims table, script, voice-over and review, each with its result in a comment",
               "outputs/video/script.md: the script and voice-over you approved, with Remy's corrections",
               "outputs/video/launch.mp4: 1080 by 1920 pixels, 20 seconds, with a voice-over and music, and the four pages it was made from",
               "outputs/video/approvals.md: your decision about the exact file",
               "PP Task 3, screenshot B: your video playing in a media player"],
 agents="Paco (lead and producer), Vik (claims), Sam (script), Vera (voice-over), Remy (review)", human="Add each card, read it in Review, move it to Done; watch the video and approve the exact file",
 data=["agents", "brand", "brief", "compliance", "catalogue", "reviews", "video_qa"],
 prereq=["Activity 4 done, with the kopi-kaki folder on your Desktop, and LahLah OPC 4.34.0 or newer", MODEL_NOTE,
         "Company → Company Setting → Agents: Run agents on this Mac (or PC) is on, and A person approves finished cards is on",
         "A media player: QuickTime on a Mac, Media Player or Films & TV on Windows. Earphones, or the laptop's speaker turned low",
         "Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there"],
 concepts=["Kanban: work is a card that moves through stages, Triage, To do, Running, Blocked, Review, Done. Everyone sees where it is and who has it",
           "The card carries the hand-over. Another agent sees a card's title and its last comment, so every card here ends: put the result in a comment on this card",
           "Grounding: the researcher may only use a fact it can point to on a page. That is the idea behind retrieval augmented generation (RAG)",
           "A reviewer that did not make the work catches more. A person still moves the card to Done"],
 flow=[("kanban", "Claims", "Vik: facts with sources.", "agent"), ("pen", "Script", "Sam, then Vera's voice-over.", "agent"), ("eyecheck", "Review", "Remy: READY or SEND BACK.", "agent"),
       ("film", "Render", "Paco makes the MP4.", "agent"), ("user", "Approve", "You, after every stage.", "human")],
 check="Your four cards are in Done, launch.mp4 plays for 20 seconds at 1080 by 1920 with a voice, and approvals.md names the file you watched.",
 steps=[
  S("1 · Open the board and meet the team (8 min)",
    "Open Workforce → Teams → Video production: Paco leads Vik, Sam, Vera and Remy, and Hui Min, your head barista, is on the team too. The team works as Kanban. Now open Work → Tasks and press Kanban: the page shows the Board. "
    "Read the six columns from left to right. The sample company's own cards are already there, and one of them, Render the launch video, is stuck in Blocked. Open it and read why.",
    expect="You can say what each column means, and why that card is blocked."),
  S("2 · Card 1: the claims table (12 min)",
    "Above the board set Assign to: Video production, Goes to: Let Paco assign it, Project: Launch video. Paste the text and press Add card. The first line becomes the card's title. "
    "Watch it: Paco sorts it in Triage, Vik works on it in Running, and it stops in Review.",
    where=board, prompt=P_CARD_CLAIMS,
    expect="The card Claims table for the 20-second launch video stands in Review, with Vik's table in a comment.") | {
      "img": ("lahlah-opc/v50/card-add.jpg", "Work → Tasks → Kanban. Assign to the team, let Paco assign the card, choose the project and press Add card")},
  S("3 · Check the grounding, then say yes (8 min)",
    "Open the card and read the comment at the bottom. Pick the two claims you trust least. Open Company → Company Ontology and find the exact words on the page Vik names. If both are right, drag the card to Done. "
    "If not, write what is wrong in a comment and move the card back to To do: Vik works on it again.",
    expect="Two claims found word for word, and the card in Done because you put it there.",
    decide="A claim marked UNVERIFIED sounds great. Do you use it?"),
  S("4 · Card 2: the script, and your approval (14 min)",
    "Add the next card in the same way. When it reaches Review, read every word: four scenes, seven words or fewer on screen until the end card, SGD 6.80, 1 February 2027, no health or halal claim. The video is made from this text. Move it to Done only if you would sign it.",
    where=board, prompt=P_CARD_SCRIPT,
    expect="A script of four scenes in a comment, and a card you moved to Done.", decide="What would you ask Sam to change, and how will you know the change is right?"),
  S("5 · Card 3: the voice-over (10 min)", "Vera writes for the ear, not for the eye. When her card is in Review, read the four lines aloud with a timer: each must fit into five seconds. Then move the card to Done.",
    where=board, prompt=P_CARD_VOICE, expect="Four lines of ten words or fewer that you can say without stumbling."),
  S("6 · Card 4: an independent review (10 min)", "Remy wrote none of it. Read his verdict with care: SEND BACK is not a failure, it is the cheapest moment to find a mistake, before a video exists. You approve his corrections in the next step. Move the card to Done.",
    where=board, prompt=P_CARD_REVIEW, expect="PASS or FAIL for each of the four checks, and READY FOR THE CEO or SEND BACK.",
    decide="Do you agree with Remy? You may overrule him, but say why."),
  S("7 · Paco renders the video in the team's chat (15 min, mostly the laptop working)",
    "A card holds words; a file needs a folder. Open Workforce → Teams → Video production and press Chat: AI assistant opens on Team: Video production. Attach your kopi-kaki folder with + → Folder…. "
    "Paco reads the four cards, saves the script and draws each scene as a page. Your computer's own voice says each line, with calm music under it. No video or voice service is called.",
    where=CHAT + "Team: Video production, with the kopi-kaki folder attached", prompt=P_VIDEO_BOARD,
    expect="Chips for script.md and launch.mp4 under the answer, and the video open in your media player.") | {
      "img": ("lahlah-opc/v50/video-chat.jpg", "The team's chat after the render. The chip opens launch.mp4 in your media player")},
  S("8 · Watch it to the end (5 min)",
    "No agent can watch this for you: Remy reads the pages, not the film. Play the whole video twice with the sound on: once for the story, once with your finger on the pause button for the words. Can you read every line in the time it is on screen? Does the voice say what the script says? Are the price and the date right? Check V1 to V9 in video-qa-checklist.md.",
    expect="Twenty seconds, four scenes, a voice, music and an end card. You have a list of what you would change.", decide="Would you put this on the screen in your shop?"),
  S("9 · One change, and a second look (10 min)",
    "The new file takes the old one's place, so your earlier viewing no longer counts. Watch the new one.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO_FIX, expect="The video opens again with the price as the largest words on the end card, and Remy answers PASS or FAIL in one line."),
  S("10 · Your final gate: approve the exact video (8 min)",
    "Only you decide. Say yes only to the file you have just watched to the end. Then go back to Work → Tasks → Board: the sample's card Render the launch video began the day in Blocked. The video exists now, so drag that card to Done. Paco may have moved it to Review already.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO_OK, expect="approvals.md names launch.mp4, its size, today's date, your decision and Remy's verdict. No video card is left in Blocked."),
  S("11 · Capture PP Task 3, screenshot B (4 min)",
    "Take ONE readable screenshot of launch.mp4 playing in your media player, with the player's controls in view. Save it as outputs/video/pp-task3-video.png. "
    "Keep the board and the chat as they are: they are your working evidence.",
    expect="One screenshot of your own video, saved. Together with screenshot A it is your PP Task 3 evidence."),
  S("12 · Reflect: what did the board buy you? (6 min)", "Compare effort, cost and quality.",
    where=CHAT + "Team: Video production, same chat", prompt=P_VIDEO_REFLECT, expect="A short summary and one line you could add to a team member's instructions.",
    decide="Hub & Spoke made the posts, Kanban made the video. Which shape fits a job you own at work?"),
 ],
 verify=["Your four cards are in Done, each with its result in a comment", "script.md holds the lines you approved, with Remy's corrections",
         "launch.mp4 plays with a voice and music: 1080 by 1920, 20 seconds", "approvals.md records your decision about that file", "Your screenshot shows your own video playing"],
 trouble=[("A card does not move", "Agents pick up cards while Run agents on this Mac (or PC) is on, two cards at a time, and they look about every 15 seconds. Check Company → Company Setting → Agents. In one of our runs a card waited five minutes in Triage, because Paco was still busy: wait, and do not add it twice."),
          ("Paco did the work himself", "The second line of the card is missing. It must say: leave the work to Vik (or Sam, Vera, Remy)."),
          ("An agent says it cannot find the script", "The result is not in a comment. Open the finished card, copy the script into a comment yourself, and add the next card again."),
          ("There is no Add card button", "Hub & Spoke is pressed, and its button says Send. Press Kanban above the message box."),
          ("Paco asks you to attach the folder", "You chose the team in the menu again: that opens a new chat without attachments. Press + → Folder…, choose kopi-kaki and send the prompt again."),
          ("This computer cannot make H.264 video, so it is a WebM file", "The video is saved as launch.webm. It plays in Chrome or Edge: drag it into a browser window."),
          ("A scene lasts from 1 to 15 seconds, or Scene 2: its words take about 6.3 seconds to say", "The video tool refused and told Paco why. He normally corrects it himself. Or say: Vera, cut that line to eight words."),
          ("Text is cut off at the edge", "Say: keep 120 px free at every edge and make no line longer than 18 characters."),
          ("The video has no sound", "Check the laptop's volume first. Then ask Paco: does the video have a voice and music? If the answer says the voice could not be made, the computer has no voice installed: the video keeps its music."),
          ("The answer stops halfway", "A video run uses many model calls. " + LIMIT_FIX)],
 challenge="Add a fifth card: a 9-second version with three scenes for a story post. Which of the four earlier cards can you use again, and which needs a new review?")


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
    "Press New scheduled job. Agent: Sasha. Paste the text below under What the agent should do. Press Weekly and set 09:00. Five days are pressed: leave Mon and press the others off. What it tells me: Only what I must act on. "
    "Project: Gula Melaka Cold Brew launch. Press Save.",
    where="LahLah OPC → Routines → Scheduled Jobs → New scheduled job → What the agent should do", prompt=P_JOB,
    expect="The job is in the list, with Sasha's name and its next run.") | {"img": ("lahlah-opc/v50/job-form.jpg", "The form for Monday posts. Weekly opens with Mon to Fri pressed: leave only Mon")},
  S("3 · Do not wait until Monday (6 min)",
    "On the Scheduled Jobs page, press Run now (the small triangle) on your job's card. Then open Workflows → Agentic Workflows and open the job: its steps are drawn as a flowchart, and they fill in as it runs.",
    expect="A run appears under Execution, with a time for every step.", decide="Which step took longest, and is that the step you expected?"),
  S("4 · Read what it reports (4 min)",
    "Open CEO → CEO Update. Under Schedules there is one row from Sasha: approve or change the three drafts. Open it and read them. Nothing was posted. Decide as you did in Activity 4.",
    expect="CEO Update shows the drafts, and you approved, edited or rejected each one."),
  S("5 · Stay in control (4 min)",
    "Back in Scheduled Jobs, switch your job off, then on again. Off stops it without deleting it. Decide which of the four jobs should run after class, and switch the others off so that they do not spend model calls while nobody reads the results.",
    expect="Only the jobs you chose are on.", decide="What must a job tell you, so that you still trust it in three months?"),
 ],
 verify=["Scheduled Jobs lists your job: Sasha, weekly, Monday 09:00", "One run is under Agentic Workflows → Execution",
         "CEO Update shows the drafts", "You switched off every job you do not want running"],
 trouble=[("The job did not run", "Run agents on this computer is off, or the job is switched off. Check Company → Company Setting → Agents."),
          ("The run failed", "Open it under Execution and read the step that failed. Most often your plan's usage limit was reached."),
          ("Nothing in CEO Update", "Only what I must act on shows a report whose first line starts with CEO: schedule:. Keep that line in the job, and check that What it tells me is not set to Nothing: Execution only. Then run the job again."),
          ("The job tried to save a file", "A scheduled job has no folder. Ask for the drafts in its report, and make pictures in a chat.")],
 challenge="Write a Friday 10:00 job for Paco: propose next week's video idea in three lines, with the one fact it rests on and its source page. Who should read it first: you, or Remy?")


def apply(labs):
    """Replace the six Hermes labs with their LahLah OPC versions, in place and in the same order."""
    new = {L["code"]: L for L in (setup_t2(), a2(), a3(), a4(), a5(), a6())}
    for i, L in enumerate(labs):
        if L["code"] in new: labs[i] = new[L["code"]]
    assert not [L["code"] for L in labs if L["code"] in new and "Hermes" in repr(L)], "a v4.0 lab still names Hermes"
