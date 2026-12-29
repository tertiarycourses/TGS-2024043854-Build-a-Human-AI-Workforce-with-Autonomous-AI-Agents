# Scenario 4 Activity — Install LahLah OPC and Staff It with People and AI Agents

**Day 1 · Topic 1 · 30 min · Multiple humans, multiple AI agents · LO1**

> Three people, five AI agents, one org chart. In thirty minutes you install the office, add your neighbour to it, and approve the first piece of work.

## Goal
Set up a mixed team of people and AI agents, run it three ways (hub and spoke, Kanban, agent to agent) and keep a person in charge of what is finished (LO1).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. Now you give everyone a desk in the same app. LahLah OPC puts people and AI agents on one org chart and one Kanban board: Wei Ling and Arif keep the work that needs hands, Atlas and four specialists do the writing and planning, and you approve.

## You will deliver
- LahLah OPC running with the Kopi Kaki team: your neighbour and a finance agent added
- PP Task 1 evidence: ONE screenshot of your own org chart in LahLah OPC
- One plan from the hub, one agent card you approved from Review to Done, one card waiting for a person
- Your team saved as a file (Export team file)

## Who does what
- **Agents:** Atlas (chief of staff), Nova (research), Forge (product), Mei (marketing), Echo (customer service), plus Ledger (finance)
- **You (the human):** You, Wei Ling, Arif and your neighbour: assign, taste, check facts, approve

## Before you start
- A Windows 10 or 11 PC (64-bit) or a Mac with macOS 14 or later, and permission to install an app
- An email address for a free OpenRouter account. ChatGPT Plus does not include a key for other apps
- Fictional data only. Free models may log or train on prompts, depending on your settings at https://openrouter.ai/settings/privacy
- Already using LahLah OPC? Export your own team file first: importing replaces the team on that device

## Concepts in action
- People and agents share one org chart: everyone has a role and a manager
- An agent's finished card waits in Review; only a person moves it to Done
- Three ways to run a team: through a coordinator, on a board, or agent to agent

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`kopi-kaki-workforce.json`](data/kopi-kaki-workforce.json) | The Kopi Kaki team for LahLah OPC: 3 people, 5 AI agents and 2 cards. No key inside |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-SC4-Instructions.pdf`](LAB-SC4-Instructions.pdf).

## Steps

### 1. Install LahLah OPC (5 min)
Windows 10 or 11 (64-bit): download https://github.com/alfredang/lahlahopc_windows/releases/latest/download/LahLah-OPC-Setup.exe and open it. Windows may show a blue SmartScreen box because the installer is not signed yet: check you downloaded it from this link, then choose More info → Run anyway. Mac (macOS 14 or later): download https://github.com/alfredang/lahlahopc/releases/latest/download/LahLah-OPC.dmg, open it and drag LahLah OPC to Applications. The steps below use the Windows labels; where the Mac app differs, the Mac label is in brackets. On a Mac, everything is under Workforce.

✓ **Expected:** LahLah OPC opens on the Work screen, which says Build your team.

### 2. Load the Kopi Kaki team (3 min)
Download kopi-kaki-workforce.json from this lab's data folder. In LahLah OPC open Settings, scroll to Team file and click Import team file… (Mac: Import team file). Choose the file, read what it will replace, and click Replace team.

[Download kopi-kaki-workforce.json](data/kopi-kaki-workforce.json)

✓ **Expected:** Imported: 8 members and 2 cards.

![Settings → Team file → Import team file…, then Replace team](images/import.jpg)
*Settings → Team file → Import team file…, then Replace team*

### 3. Give the agents a brain: a free OpenRouter key (4 min)
Sign up at https://openrouter.ai, open https://openrouter.ai/settings/keys, create a key and copy it. In LahLah OPC open Settings and find AI models. Scroll past Claude, OpenAI and DeepSeek, open More providers → OpenRouter, paste the key into OpenRouter API key (Mac: API key) and click Save. Check that Run agents on this PC (Mac: Run agents on this device) is on. The team already uses openrouter/free, which picks a free model for each call. Free models allow 50 requests a day per account; this lab uses about a dozen. Load models says “It works” even for a wrong key, so the real test is step 5. Never paste a key into a prompt or a screenshot.

✓ **Expected:** OpenRouter shows Key set (Mac: API key saved on this device).

![Settings → AI models → More providers → OpenRouter, after Save](images/key.jpg)
*Settings → AI models → More providers → OpenRouter, after Save*

### 4. Put your neighbour and a finance agent on the org chart (4 min)
Open Team → Add human (Mac: Add person). Type your neighbour's first name and a role, choose Reports to: You, and Save. Then Add from a template… → Finance: an agent called Ledger appears. Click Ledger, set Provider to OpenRouter and Model to openrouter/free, then Save; the template starts on a paid model. Open Org chart to see everyone, and take ONE screenshot of it. PP Task 1 asks for that picture and for what your OPC does: its business, and the job of each person and agent.

✓ **Expected:** Ten members: four people and six AI agents. One screenshot of your own org chart, saved for PP Task 1.

![Four people and six AI agents on one org chart. Priya is the neighbour in our run](images/org-chart.jpg)
*Four people and six AI agents on one org chart. Priya is the neighbour in our run*

### 5. Hub & Spoke: brief the chief of staff (5 min)
Open Work and keep Hub & Spoke selected. Paste the task and click Send. The first time, read the notice about sending data to a model provider and click Agree. Atlas hands parts to Nova, Forge and Mei, then writes one plan. It usually takes a minute or two. If the answer runs off the right edge, maximise the window or scroll sideways.

**Prompt** — paste into *LahLah OPC → Work → Hub & Spoke*:

```text
Plan our Saturday pop-up at Tiong Bahru on 30 January 2027. Ask Nova which customers to expect, Forge what we should bring, and Mei for one Instagram caption. Give me one plan and the decision you need from me.
```

✓ **Expected:** One plan from Atlas, with the hand-offs to Nova, Forge and Mei listed above it.

![Atlas delegates to Nova, Forge and Mei, then answers once. The words and dates will differ in your run (this screenshot was taken before the launch moved to 1 Feb 2027)](images/hub.jpg)
*Atlas delegates to Nova, Forge and Mei, then answers once. The words and dates will differ in your run (this screenshot was taken before the launch moved to 1 Feb 2027)*

### 6. Kanban: give Mei a card (2 min)
Switch to Kanban. Paste the task, set Assign to: Mei, and click Add card. Always choose a name: a card left in Triage can come back Blocked.

**Prompt** — paste into *LahLah OPC → Work → Kanban · Assign to: Mei*:

```text
Write a welcome message for customers who pre-order in the app
```

✓ **Expected:** The card goes to Running, then stops in Review.

![Mei's card is running; the cards for Wei Ling and Arif wait in To do](images/kanban.jpg)
*Mei's card is running; the cards for Wei Ling and Arif wait in To do*

### 7. Kanban: give Wei Ling a card (1 min)
Some work needs a tongue. Paste this task, set Assign to: Wei Ling, and click Add card.

**Prompt** — paste into *LahLah OPC → Work → Kanban · Assign to: Wei Ling*:

```text
Taste the oat-milk version and check it holds over ice for 20 minutes
```

✓ **Expected:** The card stays in To do: no agent touches a person's work.

### 8. Be the boss: Review to Done (2 min)
Open Mei's card and read the result. Let your neighbour check it: price, dates, no health claims. Add a comment that names who approved it, change Status to Done and Save.

✓ **Expected:** Mei's card sits in Done with your comment.

![The result waits in Review until a person changes the status (this screenshot still shows the old launch date; yours says 1 February 2027)](images/review-card.jpg)
*The result waits in Review until a person changes the status (this screenshot still shows the old launch date; yours says 1 February 2027)*

### 9. A2A: let two agents talk, then save the team (4 min)
Switch to A2A, choose Mei under Goes to, paste the task and click Send. Mei messages Echo before she writes. Then go to Settings → Team file → Export team file… (Mac: Export team file) and save your company. The file holds the team and the cards, never your key.

**Prompt** — paste into *LahLah OPC → Work → A2A · Goes to: Mei*:

```text
Write one Facebook post for the 1 February 2027 opening. Before you answer, message Echo and ask which customer question the post should answer.
```

✓ **Expected:** A message to Echo, Echo's reply, then Mei's post. One exported team file.

![Mei messages Echo, reads the reply, then writes the post (this screenshot still shows the old launch date; yours says 1 February 2027)](images/a2a.jpg)
*Mei messages Echo, reads the reply, then writes the post (this screenshot still shows the old launch date; yours says 1 February 2027)*

## Verification / checkpoint
- [ ] The org chart shows four people and six agents
- [ ] Your PP Task 1 screenshot shows your own org chart, with no key on screen
- [ ] The Hub & Spoke run lists hand-offs to Nova, Forge and Mei
- [ ] A person moved Mei's card from Review to Done
- [ ] Wei Ling's card is still in To do
- [ ] You checked the caption for the SHIOK20 offer: the code works in the app from 1 to 14 February 2027, so it must not promise a discount at a 30 January pop-up

**Checkpoint:** Your org chart shows people and agents together, at least one agent card moved from Review to Done by a person, and you checked the caption against the SHIOK20 dates.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Windows protected your PC | The installer is not signed yet. If it came from the link above, choose More info → Run anyway. If your company blocks it, pair up. |
| A run fails with 401 | The key is wrong or incomplete. Create a new one at https://openrouter.ai/settings/keys and save it again in Settings → AI models → More providers → OpenRouter. |
| A run fails with 429, or the free limit is reached | Free models allow 20 requests a minute and 50 a day per account. Wait a minute, or use your neighbour's laptop. |
| An agent says it needs a Claude key | Its model is still the template default. Open the agent in Team and set Provider OpenRouter, Model openrouter/free. |
| A card is Blocked | Open it, choose a name under Assigned to, set Status to To do and Save. |
| The answer runs off the screen | Maximise the window or scroll sideways. The full answer is also under Runs. |
| You cannot get a key | Import the team file, build the org chart and add the cards, then watch a neighbour's agents run. On an empty team, Load a sample company shows a finished example. |
| The answers look different from the slides | They should. openrouter/free picks a different free model each time, and some follow instructions less well than others. Send it again. |

## Stretch challenge
Build your own department: a coordinator, three agents and two real colleagues. Whose name goes in Reports to for each agent?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2026 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
