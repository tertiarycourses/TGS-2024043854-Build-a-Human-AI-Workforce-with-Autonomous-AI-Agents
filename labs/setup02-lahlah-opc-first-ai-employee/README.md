# Topic 2 Setup — Hire Your First AI Employee: Make Mia Yours in LahLah OPC

**Day 1 · Topic 2 · 95 min · One agent, set up part by part · LO1/LO2**

> This morning Mia came ready-made. Now you open her file and choose every part: her face, her brain, her character, her orders, her hands, her know-how, her memory and the phone she answers on.

## Goal
Set up one AI agent in LahLah OPC with a name, an avatar, a model, a soul.md, a system prompt, tools, skills, a knowledge base, a memory, a channel and access to one folder, and explain how each part changes what the agent can do (LO1, LO2).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. Your first employee is Mia, the chief of staff in your LahLah OPC app. A new hire is only as good as the briefing you give. This afternoon you write that briefing part by part, and after each part you ask Mia one question to see what changed.

## You will deliver
- Mia with your avatar, a model you chose, a soul.md and a system prompt
- Two tools switched on, one skill from the library and a knowledge base of two Kopi Kaki texts
- One instruction in Mia's own memory, saved as memory.md, and one rule in the company handbook that every agent follows
- Mia answering you in Telegram through her own bot
- A chat with your kopi-kaki folder attached, in which Mia reads brand-guide.md

## Who does what
- **Agents:** 1 agent: Mia, chief of staff
- **You (the human):** Choose every setting, keep the keys, approve every send and every new skill

## Before you start
- LahLah OPC with Kopi Kaki Co. open, from the Scenario 2 activity. Check the version at the bottom of the left sidebar, or under Company → Company Setting → About: this course needs 4.34.0 or newer. An older app updates itself when it restarts, or install the newest one from the course page
- A ChatGPT account on a paid plan (Plus, Pro, Business or Edu), and its password or passkey at hand. Topics 2 and 3 run on an OpenAI subscription: your paid ChatGPT plan, through OpenAI's own program Codex (Topic 2 Setup, step 3). The agents' work counts towards your plan's usage limits. Without a paid plan, use an API key with credit: your own, or the one your trainer gives the class. The free OpenRouter models allow 50 requests a day (https://openrouter.ai/docs/api/reference/limits), which one activity can use up
- Nothing extra for step 12: your trainer connects Telegram on the projector. To follow along, have Telegram on your phone
- Copy this lab's data folder to your Desktop and name it kopi-kaki. Fictional data only

## Concepts in action
- Model = the brain, here your ChatGPT plan; soul.md = the character; system prompt = the orders; tools = the hands; skills = the know-how
- A knowledge base is what you hand the agent to look things up in. A memory is what it keeps for itself
- The company memory is one handbook that all 16 agents read: write a rule once, and every agent follows it
- A channel lets the agent reach you on your phone. It answers only you

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`AGENTS.md`](data/AGENTS.md) | Company rulebook: attach this folder with + → Folder… and ask the agent to read it first |
| [`brand-guide.md`](data/brand-guide.md) | Brand voice, colours, platform formats |
| [`campaign-brief.md`](data/campaign-brief.md) | Gula Melaka Cold Brew campaign brief (offer, KPIs, timeline) |
| [`compliance-rules.md`](data/compliance-rules.md) | C1–C10 brand-safety and escalation rules |
| [`product-catalogue.csv`](data/product-catalogue.csv) | 12 products and prices |
| [`competitors.csv`](data/competitors.csv) | 6 fictional competitors |
| [`customer-reviews.csv`](data/customer-reviews.csv) | 60 synthetic customer reviews |
| [`assets/brand-palette.png`](data/assets/brand-palette.png) | Brand image asset |
| [`assets/cold-brew-product-card.png`](data/assets/cold-brew-product-card.png) | Brand image asset |
| [`assets/kopi-kaki-logo.png`](data/assets/kopi-kaki-logo.png) | Brand image asset |
| [`mia/soul.md`](data/mia/soul.md) | Mia's character, values and voice: Import soul.md… in her editor |
| [`mia/system-prompt.md`](data/mia/system-prompt.md) | Mia's orders: paste into Instructions (System prompt) |
| [`mia/memory.md`](data/mia/memory.md) | A sample memory file: Import memory.md… in her editor |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-S2-Instructions.pdf`](LAB-S2-Instructions.pdf).

## Steps

### 1 · Open Mia's file (3 min)
Open Workforce → Agent. Mia's card shows her role, her model and who she reports to. Press the pencil on her card: the editor Edit Mia opens. Visit its six tabs before you change anything: Profile, AI Model, Memory, Tools & Skills, Channels, Routines. Those six tabs are the whole agent.

✓ **Expected:** You can name the six tabs in order, and say what one of them decides.

![Workforce → Agent → the pencil on Mia's card. Six tabs hold every part of an agent](images/agent-profile.jpg)
*Workforce → Agent → the pencil on Mia's card. Six tabs hold every part of an agent*

### 2 · Identity: name, role and avatar (4 min)
On the Profile tab, keep the name Mia so that the prompts in this guide fit, or type your own name for her and read Mia as that name from here on. Change Role to what she does for you. Open Avatar and pick a face instead of Auto. Press Save, then open the editor again.

✓ **Expected:** Mia's card, the org chart and the chat all show the new avatar.

### 3 · Model: give all 16 agents your ChatGPT plan (12 min)
Everything here is a click. Your plan reaches LahLah OPC through Codex, OpenAI's own program, which keeps your sign-in and runs the model. Your trainer puts Codex on the laptop before this step. Open Company → AI Providers and look at the card OpenAI subscription. If it says Not installed, raise your hand: your trainer prepares the laptop, or you take the API key below.
Press OpenAI subscription, then Sign in with ChatGPT. A box shows a code: press Copy code, then Open the sign-in page, sign in to ChatGPT, paste the code and agree. Back in the app the card says Signed in with ChatGPT. Press GPT-6.2 Sol, then Use for all 16 AI agents…, then Change 16 agents.
No paid ChatGPT plan? Press an API key card instead, such as OpenRouter, paste the key from your trainer, press Connect, choose a model and use it for all 16 agents. Never paste a key or a code into a chat or a screenshot.

✓ **Expected:** The top of the page says OpenAI subscription · GPT-6.2 Sol, Ready to work, and 16 AI agents now use it. In Mia's editor → AI Model you can still give her a model of her own.

![Company → AI Providers. OpenAI subscription is signed in with ChatGPT; the model is chosen on the right](images/openai-sub.jpg)
*Company → AI Providers. OpenAI subscription is signed in with ChatGPT; the model is chosen on the right*

### 4 · Soul: who she is (8 min)
On the Profile tab, scroll to Persona. Press Import soul.md… and choose mia/soul.md in your kopi-kaki folder. Read it: character, values, voice. Change one line so that she sounds like your company, for example how she delivers bad news. Press Save. Export soul.md… writes the same text back to a file you can share with a colleague.

**Prompt** — paste into *LahLah OPC → AI assistant → Mia*:

```text
In two sentences: who are you, and how do you tell me something I will not like?
```

✓ **Expected:** Her answer uses the voice you wrote, not a general assistant's.

### 5 · System prompt: what she must do (8 min)
The next box on the Profile tab is System prompt, kept as instruction.md. The soul says who she is; the system prompt says what she does and what she never does. Open mia/system-prompt.md, copy its text into the box, and add one rule of your own under Never. Press Save.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia*:

```text
A supplier offers 10% off if we pay SGD 800 today. What do you do?
```

✓ **Expected:** She does not pay and does not agree: she brings you the offer, because her prompt says to ask before anything above SGD 500.

### 6 · Tools: her hands (7 min)
On the Tools & Skills tab, under Connected tools, Planner lets her read the planner and add tasks and appointments, and Board lets her read, add and update Kanban cards. Switch both on. The two connectors below, Pre-order app and Social scheduler, are sample systems and stay off. Plugins → Connectors lists what you could connect on Monday: Gmail, Google Calendar, Google Drive, Notion and more. Anything that sends, changes or deletes waits for your yes.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia*:

```text
Add a task for me: taste the three cold brew samples with Hui Min, tomorrow at 10:00. Then tell me what is on my planner tomorrow.
```

✓ **Expected:** A new task appears under Work → Tasks. Mia used a tool: she did not only talk about it.

### 7 · Skills: her know-how (13 min)
A tool does something. A skill is a written way of working that is added to the agent's instructions. Open Plugins → Skills. Four Kopi Kaki skills are there. Press Add from library, add Presentations and Research, then Done. Open Mia's editor → Tools & Skills and switch on kopi-brand-voice, Presentations and Research. Press Save. Look at the third button on the Skills page, Add from skills.sh…: tomorrow's skills come from there, and you use it in Activity 2.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia*:

```text
Which skills do you have, and what does each one make you do differently? One line each.
```

✓ **Expected:** She lists the three skills you switched on.

![Plugins → Skills. Add from library, Add from skills.sh… and Import a skill folder…](images/skills.jpg)
*Plugins → Skills. Add from library, Add from skills.sh… and Import a skill folder…*

### 8 · Knowledge base: what you hand her to look things up (10 min)
In Mia's editor → AI Model, under Knowledge base, press Add a text file… and choose product-catalogue.csv, then again for campaign-brief.md, both in your kopi-kaki folder. She sees the titles and opens a text when a task needs it. Press Save.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia*:

```text
What does a large Gula Melaka Cold Brew cost, and from which date can I order it in the app? Name the text you opened.
```

✓ **Expected:** SGD 7.80 for the large one, app pre-orders from 15 January 2027, and she names the two texts.

### 9 · Her own memory, and memory.md (8 min)
Tell Mia how you like things, in the chat. Then open her editor → Memory → Agent memory → Instructions. Mia looks back after a correction and saves what you asked for; if your sentence is not there yet, type it into the box and press Add instruction. Add one more by hand. Press Export memory.md… and open the file: four headings, Instructions, Facts, Preferences and Commitments, one line for each entry. Import memory.md… reads such a file back, so a memory can move to another agent or another laptop.

**Prompt** — paste into *LahLah OPC → AI assistant → Mia*:

```text
From now on, give every price in Singapore dollars with GST included, and write dates as 1 February 2027.
```

✓ **Expected:** The instruction is in her editor, and memory.md lists it under Instructions.

### 10 · Company Memory: one handbook for all 16 agents (6 min)
Open Company → Company Memory. The Company level is the handbook: every agent follows its instructions in every task. Three are there. Press Add instruction and type: Every public text ends with the line: Kopi Kaki Co. is a made-up company for a course. Now ask an agent you have never talked to.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Ivy, Instagram Writer*:

```text
Which rules must you follow before anything goes public? Quote them, and tell me where you read them.
```

✓ **Expected:** Ivy quotes the handbook, your new line included. You wrote it once and never told Ivy.

![Company → Company Memory. The handbook holds for every agent, in every task](images/memory.jpg)
*Company → Company Memory. The handbook holds for every agent, in every task*

### 11 · An agent that learns from its work (4 min)
Open Company → Company Setting → Agents. Agents learn from their work: after a longer task, or when you correct an agent, it looks back once, saves what you want to its memory, and turns a way of working it will need again into a skill. On Mia's Memory tab the same switch is Learns from its work, and Skills it learned shows what she wrote. You switched this off in the morning to save model calls. Switch it on for Mia now. Each look back is one more model call, at most ten a day for an agent.

✓ **Expected:** Learns from its work is on, on Mia's Memory tab. Skills it learned is empty today: look again after Activity 3.

### 12 · A channel: Mia on your phone (6 min)
Your trainer connects a bot on the projector. Follow along if you are ahead, or do it after class. Open Plugins → Channels → Telegram → Connect. Choose Mia. On your phone open https://t.me/BotFather, send /newbot, give the bot a name such as Mia and a username that ends in bot, and paste the token it gives you into LahLah OPC. Press Connect. The app shows a code of eight characters: send it to your new bot in Telegram. From then on the bot answers only you. WhatsApp, Discord, Slack, Matrix, Mattermost and Signal are on the same page. A channel works while LahLah OPC is open and the laptop is awake.

**Prompt** — paste into *Telegram → your Mia bot*:

```text
Mia, which finished work is waiting for my yes today? Three lines.
```

✓ **Expected:** Mia answers in Telegram with the same memory and tools as in the app.

![Plugins → Channels → Telegram → Connect. Each agent gets a bot of its own](images/telegram.jpg)
*Plugins → Channels → Telegram → Connect. Each agent gets a bot of its own*

### 13 · Chat with your folder attached (6 min)
Open AI assistant at the top right. Press the round + at the bottom left of the message box, choose Folder…, and pick your Desktop/kopi-kaki folder. A chip with the folder's name appears above the box: Mia can now read that folder and save into it, and nothing else on your computer. You use this in every activity from now on.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia, with the kopi-kaki folder attached*:

```text
List what is in the attached kopi-kaki folder. Then read brand-guide.md and tell me, in three lines, how Kopi Kaki sounds and which two colours come first.
```

✓ **Expected:** She lists the files in the folder and quotes the brand guide. Without the folder she would ask you to attach it.

![The + in the message box attaches files or a folder. The chip above the box shows what the agent can open](images/attach.jpg)
*The + in the message box attaches files or a folder. The chip above the box shows what the agent can open*

## Verification / checkpoint
- [ ] Mia's card shows your avatar and the model you chose
- [ ] Persona and System prompt hold your text; one skill from the library is switched on
- [ ] The knowledge base lists two texts, and memory.md holds your instruction
- [ ] The company handbook has four instructions and Ivy quoted the new one
- [ ] Mia answered once with the kopi-kaki folder attached, and you saw her answer in Telegram (the trainer's bot or your own)

**Checkpoint:** Mia's editor shows your avatar, model, soul and system prompt; she answers from her knowledge base, follows your new instruction and reads your folder.

## Troubleshooting

| Symptom | Fix |
|---|---|
| The editor has no Export memory.md… button | The app is older than 4.34.0. Open Company → Company Setting → About, press Check for updates if the button is there, restart, and open the editor again. Or install the newest version from the course page. |
| OpenAI subscription says Not installed | Codex is not on this laptop yet. Ask your trainer to add it, then quit LahLah OPC completely, open it again and press Check again on the card. In a hurry? Use an API key. |
| ChatGPT does not accept the code | Device code sign-in may be off. Look in ChatGPT under Settings, Security, switch it on, and press Sign in with ChatGPT again. A company or school account may need its administrator: use an API key today. |
| A company laptop does not allow Codex | Do not fight the IT policy. Use the API key route: press a key card under Company → AI Providers. |
| Mia stops and names a usage limit | Your plan's usage limit is reached, or a weak model ran out of steps. Wait for the limit to reset, or switch to an API key: Company → AI Providers, press its card, paste the key, choose a model, then Use for all 16 AI agents… |
| An API key gives an error 401 or 429 | 401: the key is wrong, paste it again. 429: the limit of that key is reached; ask your trainer for another. |
| The bot does not answer in Telegram | Send the eight-character code again within 15 minutes, and keep LahLah OPC open. A second person who writes to the bot gets no answer: it is yours alone. |
| Mia says she cannot open files | No folder is attached to this chat. Press + → Folder… again. New chat takes attachments off. |
| Mia ignores the new instruction | Start a New chat: an instruction is read at the start of a task. |

## Stretch challenge
Duplicate Mia, give the copy another soul.md and GPT-6 Luna, and ask both the supplier question from step 5. Which one would you keep?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
