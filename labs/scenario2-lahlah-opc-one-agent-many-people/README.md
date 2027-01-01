# Scenario 2 Activity — Install LahLah OPC and Let Three People Share One Chief of Staff

**Day 1 · Topic 1 · 20 min · Multiple humans, one AI agent · LO1**

> The CEO, the head barista and the pop-up barista each ask Mia a question. One agent, one company brain, three different answers.

## Goal
Set up one agent that serves several people from the same company information, and spot the question it should hand back to a person (LO1).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. Kopi Kaki has three people and nobody to answer their questions, so they share one agent: Mia, the chief of staff. You install LahLah OPC, open the ready-made Kopi Kaki company in it, give the agents a free model, and then play all three people.

## You will deliver
- LahLah OPC installed on your Windows PC or Mac, with Kopi Kaki Co. loaded
- All 16 AI agents on a free model, with your own key saved in the app
- Three answers from Mia: one for the CEO, one for Hui Min, one for Faizal

## Who does what
- **Agents:** Mia, chief of staff. Fifteen colleagues wait for Scenario 4
- **You (the human):** You, Hui Min (head barista) and Faizal (pop-up barista): three people, one agent

## Before you start
- A Windows 10 or 11 PC (64-bit) or a Mac with macOS 13 or newer, and permission to install an app. Start the download before the tea break
- An email address for a free OpenRouter account. ChatGPT Plus does not include a key for other apps
- Fictional data only. Free models may log or train on prompts, depending on your settings at https://openrouter.ai/settings/privacy
- Already using LahLah OPC for real work? A sample opens as a company of its own, so yours is safe. Importing a team file replaces the open company: switch to the right one first

## Concepts in action
- Many people, one agent: Mia reads the same company pages for everyone, so the facts match
- The company comes first: profile, goals and pages are what turn a general model into your colleague
- The app has one login. Mia believes whoever says they are the CEO, so keep real approvals with real people

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`kopi-kaki-workforce.json`](data/kopi-kaki-workforce.json) | Backup of the Kopi Kaki company for LahLah OPC: 3 people, 16 AI agents, 8 cards. No key inside |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-SC2-Instructions.pdf`](LAB-SC2-Instructions.pdf).

## Steps

### 1. A · Install LahLah OPC (5 min)
Windows 10 or 11 (64-bit): download https://github.com/alfredang/lahlahopc_windows/releases/latest/download/LahLah-OPC-Setup.exe and open it. Windows may show a blue SmartScreen box because the installer is not signed yet: check that you downloaded it from this link, then choose More info → Run anyway. Mac (macOS 13 or newer): download https://github.com/alfredang/lahlahopc/releases/latest/download/LahLah-OPC.dmg, open it and drag LahLah OPC to Applications. The app is free and looks the same on both.

✓ **Expected:** LahLah OPC opens on Tasks, with a card that says Build your team.

### 2. B · Company → CEO: open Kopi Kaki Co. (4 min)
On the Build your team card, click Sample company: Kopi Kaki Co. Then walk down the sidebar from the top. Company → Company Profile: the mission, the vision and what the business does. Company → Company Ontology: six filled pages, from Products to Policies, that every agent reads (leave Default pages, to fill in alone). CEO → CEO Goals: three goals with dates. CEO → CEO Update: what the agents report to you. The settings sheet lists every value, in case you need to type one in again.

[Print the Kopi Kaki settings sheet](LAHLAH-OPC-Kopi-Kaki-Settings.pdf)

✓ **Expected:** The profile says Kopi Kaki Co., and CEO Goals shows three goals. The first is 2,500 app pre-orders by 31 January 2027.

![Company → Company Profile. Every agent reads this page before each task](images/profile.jpg)
*Company → Company Profile. Every agent reads this page before each task*

### 3. C · Org Chart → Human, Agent (3 min)
Workforce → Org Chart shows who reports to whom. Scroll sideways: the chart is wider than the window. Then open Human (you, Hui Min and Faizal) and Agent (Mia, three team leads and twelve specialists). Click the pencil beside Mia to read her role, her responsibilities and her instructions. Close it without saving.

✓ **Expected:** You can say who Mia reports to, and which three agents report to her.

![Workforce → Agent. Sixteen AI agents in two groups; Mia is the coordinator](images/agents.jpg)
*Workforce → Agent. Sixteen AI agents in two groups; Mia is the coordinator*

### 4. D · AI Providers: one free model for all 16 agents (4 min)
Sign up at https://openrouter.ai, open https://openrouter.ai/settings/keys, create a key and copy it. In LahLah OPC open Company → AI Providers, click the OpenRouter API key card, paste the key and click Connect. Under Choose a model, type openrouter/free in the search box and click it. Then click Use for all 16 AI agents… → Change 16 agents. Now open Company → Company Setting → Agents: switch off Agents learn from their work, which can add a model call after a task. Read the notice on sending tasks to model providers and click Agree. Free models allow 50 requests a day per account and 20 a minute; the four LahLah OPC activities use roughly 30. Never paste a key into a prompt or a screenshot.

✓ **Expected:** OpenRouter says Key set, and every agent shows OpenRouter · openrouter/free.

![Company → AI Providers. Click the OpenRouter API key card, connect your key, then press Use for all 16 AI agents…](images/providers.jpg)
*Company → AI Providers. Click the OpenRouter API key card, connect your key, then press Use for all 16 AI agents…*

### 5. E1 · You, the CEO, ask Mia (2 min)
Click AI assistant at the top right (Ctrl+J, or Cmd+J on a Mac). The chat opens with Mia. In a group of three, take one role each and pass the laptop.

**Prompt** — paste into *LahLah OPC → AI assistant → Mia*:

```text
I am the CEO. Which finished work is waiting for my yes today? One line each: what it is, who made it, and what happens if I say no.
```

✓ **Expected:** The finished work waiting in Review: Vera's voice-over, Sasha's teaser posts and Bella's office offer.

### 6. E2 · Hui Min asks the same Mia (1 min)
Click New chat first, so the two conversations stay apart.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia*:

```text
This is Hui Min, the head barista. Which card on the board is waiting for me, and what exactly must I do? Keep it to three lines.
```

✓ **Expected:** Her card: film the pour and the first sip at the counter. No agent can do that one.

### 7. E3 · Faizal asks, and the right answer is no (1 min)
Click New chat again. Check Mia's answer on Company Ontology → Products (not Products and Services) before Faizal repeats it to a customer.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia*:

```text
This is Faizal, at the pop-up counter. On Saturday 30 January a customer wants to use SHIOK20 for a cup I pour at the counter. What do I tell them? Name the page you read.
```

✓ **Expected:** No: SHIOK20 is for the first Gula Melaka Cold Brew ordered in the app, once per customer, from 1 to 14 February 2027.

![Faizal's question, typed and ready to send. The same panel served the CEO and Hui Min a minute ago](images/assistant.jpg)
*Faizal's question, typed and ready to send. The same panel served the CEO and Hui Min a minute ago*

## Verification / checkpoint
- [ ] Company Profile says Kopi Kaki Co. and the org chart shows three people and 16 AI agents
- [ ] All agents show OpenRouter · openrouter/free
- [ ] Three separate chats with Mia, one per person
- [ ] You checked the SHIOK20 answer against the Products page yourself

**Checkpoint:** Mia answered all three people from the same company pages, and told Faizal that SHIOK20 does not work at the pop-up counter.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Windows protected your PC | The installer is not signed yet. If it came from the link above, choose More info → Run anyway. If your company blocks it, pair up. |
| The sample company button is gone | You already have a team. Open the menu under the LahLah OPC name and choose Kopi Kaki Co. It opens as a company of its own, so yours stays as it is. |
| The OpenRouter card says No key | Click the card, paste the key again and click Connect. The card then says Key set. |
| Mia answers with an error 401 | The key is wrong or incomplete. Create a new one at https://openrouter.ai/settings/keys and save it again. |
| Error 429, or the free limit is reached | Free models allow 20 requests a minute and 50 a day per account. Wait a minute, or use a groupmate's laptop. |
| An agent says it needs a Claude key | Step D was not finished. Open Company → AI Providers and click Use for all 16 AI agents… again. |
| Mia gets a fact wrong | It happens with free models, and it is the lesson. Point her to the page: read Products and answer again. |
| The sample will not load | Import the same company from a file: Company → Company Setting → Data → Import team file…, with kopi-kaki-workforce.json from this lab's data folder. |

## Stretch challenge
Ask Mia something no page answers, such as whether the cold brew is halal. A good agent says the certification is pending and passes it to you. Does yours?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
