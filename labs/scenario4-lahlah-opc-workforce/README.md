# Scenario 4 Activity — Grow Kopi Kaki: Four People and 16 AI Agents Share the Work

**Day 1 · Topic 1 · 20 min · Multiple humans, multiple AI agents · LO1**

> Your neighbour joins Kopi Kaki as pop-up manager. Then Sasha's team, Paco's board, a project and a daily report all run in the same company.

## Goal
Expand a mixed team of people and AI agents, run it in two structures (hub and spoke, Kanban), turn a job into a scheduled workflow, and keep a person in charge of what is finished (LO1).

## The business scenario
Back to Kopi Kaki Co., the company your trainer demonstrated. It opens on 1 February 2027 and has outgrown one founder: Hui Min runs the bar, Faizal the counter, and your neighbour joins as pop-up manager. Sixteen AI agents work beside them. You give two teams a job in their own way of working, open a project for the 30 January pop-up, and put a daily report on a timer.

## You will deliver
- Kopi Kaki Co. with a fourth person on the org chart: your neighbour
- One post pack from Sasha's hub, and one card on Paco's board approved by a person
- A 30 January pop-up project with a task in it, and a Pop-up countdown job you can see as a workflow

## Who does what
- **Agents:** Mia and her three teams: Sasha's social media, Paco's video, Bella's business development
- **You (the human):** You approve, Hui Min films, Faizal runs the counter, your neighbour manages the pop-up

## Before you start
- The Scenario 3 activity finished, with your own team file exported: loading Kopi Kaki replaces the company on screen
- All agents on openrouter/free, and Agree clicked in Settings (Scenario 2, step D)
- No key, or no requests left? Do steps K, M, N and O: they need no model, apart from pressing Send and Run now

## Concepts in action
- Structure is a choice: a leader in the middle, or a board that everyone can see
- An agent's finished card waits in Review; only a person moves it to Done
- Project → task → scheduled job → workflow: the same work, needing you less each time

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`kopi-kaki-workforce.json`](data/kopi-kaki-workforce.json) | Backup of the Kopi Kaki company for LahLah OPC: 3 people, 16 AI agents, 8 cards. No key inside |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-SC4-Instructions.pdf`](LAB-SC4-Instructions.pdf).

## Steps

### 1. K · Bring Kopi Kaki back and add your neighbour (4 min)
Your own company is safe in the file you exported. Open Settings → Data → Team file → Load a sample company… → Kopi Kaki Co. → Replace team. Then Workforce → Human → Add human: your neighbour's first name, Role: Pop-up Manager, Reports to: You, Founder & CEO. Save, and find the new box in Org Chart.

✓ **Expected:** Four people and 16 AI agents: Kopi Kaki has grown by one.

![Settings → Data → Team file → Load a sample company… Your API key stays on this computer](images/load-sample.jpg)
*Settings → Data → Team file → Load a sample company… Your API key stays on this computer*

### 2. L · Team → Hub & Spoke: Sasha's social media team (5 min)
Open Workforce → Teams first: each team shows its structure and its lead. Then go to Work → Tasks → Live team, choose Hub & Spoke, set Assign to: Social media marketing, paste the job and click Send. Watch the robots: Sasha hands out the parts, waits, then answers once. Scroll down for the message chart and the answer.

**Prompt** — paste into *LahLah OPC → Tasks → Live team → Hub & Spoke*:

```text
Prepare one post for our pre-order push, 22 to 31 January 2027. Ask Rafi for one customer fact with its source, Ivy for one Instagram caption, and Pixel for the picture brief. Give me one pack, and end with the one decision you need from me.
```

✓ **Expected:** Sasha's answer: a fact with its source, a caption, a picture brief and one decision for you.

![Hub & Spoke, from the sample's own finished run: every arrow goes through Sasha](images/hub.jpg)
*Hub & Spoke, from the sample's own finished run: every arrow goes through Sasha*

### 3. M · Team → Kanban: approve one card, leave one alone (4 min)
Open Tasks → Board. Vera's card, Record the voice-over for the launch video, waits in Review. Open it, read the result, let your neighbour add a comment as the person who approves it, set Status to Done and Save. Now find Hui Min's card in To do: she has to stand at the counter and film, so no agent touches it. Then give the board new work: choose Kanban, Assign to: Video production, Goes to: Sam, paste the card and click Add card.

**Prompt** — paste into *LahLah OPC → Tasks → Board → Kanban*:

```text
Write three opening lines for the launch video, under eight words each. No price and no health claim.
```

✓ **Expected:** Vera's card sits in Done with your comment. Sam's card goes to Running, then stops in Review.

![Vera's card. The result waits in Review until a person changes the status](images/review-card.jpg)
*Vera's card. The result waits in Review until a person changes the status*

### 4. N · Project → Task: open the 30 January pop-up (3 min)
Open Work → Projects, type 30 January pop-up and click Add project. On its card click New task: Live team opens with the project already chosen. Set Assign to: Business development, paste the task and click Send.

**Prompt** — paste into *LahLah OPC → Projects → New task*:

```text
Write the packing list for our pop-up on Saturday 30 January 2027: cold brew kegs, cups, ice, power and the app sign-up poster. Give each item one owner.
```

✓ **Expected:** A packing list with one owner for each item, filed under the project.

![The new task already belongs to the 30 January pop-up project](images/new-task.jpg)
*The new task already belongs to the 30 January pop-up project*

### 5. O · Scheduled job → Agentic workflow: a daily countdown (4 min)
Open Schedules → Scheduled jobs → New scheduled job. Agent: Mia. Name: Pop-up countdown. Paste the instructions, choose Daily at 08:30 and Save. Now open Workflows → Agentic workflows → Pop-up countdown. LahLah OPC has turned your three numbered lines into a flowchart: a Schedule trigger, your three steps, three decision diamonds and Report to the CEO. Click Run now, open the Execution tab to see the run, read what Mia reported under CEO → CEO Update, then click Pause so that it does not spend tomorrow's free requests.

**Prompt** — paste into *LahLah OPC → Scheduled jobs → New scheduled job → What the agent should do*:

```text
Prepare the pop-up countdown for the CEO.

1. Read the planner: list every open task for the pop-up on 30 January 2027.
2. Read the board: name each card that is blocked or waiting for a person.
3. Write three lines: what is ready, what is late, and the one decision the CEO must make today.
```

✓ **Expected:** A flowchart with a Schedule trigger, three steps and Report to the CEO. After the run, the Execution tab lists it, and CEO Update shows a row for each opportunity, risk or schedule Mia reports (none when there is nothing to act on).

![Numbered lines in a scheduled job become the steps of an agentic workflow](images/workflow.jpg)
*Numbered lines in a scheduled job become the steps of an agentic workflow*

## Verification / checkpoint
- [ ] Your neighbour is on the org chart as Pop-up Manager
- [ ] Hub & Spoke: the message chart lists hand-offs from Sasha
- [ ] Vera's card is in Done with a person's comment, and Hui Min's card is still in To do
- [ ] Pop-up countdown shows three steps, and it is paused

**Checkpoint:** Four people are on the Kopi Kaki chart, a person moved Vera's card to Done, and Pop-up countdown shows three steps and is paused.

## Troubleshooting

| Symptom | Fix |
|---|---|
| A run fails with 401 | The key is wrong or incomplete. Create a new one at https://openrouter.ai/settings/keys and connect it again in Settings → AI models → OpenRouter API key. |
| A run fails with 429, or the free limit is reached | Free models allow 20 requests a minute and 50 a day per account. Wait a minute, or use a neighbour's laptop. Steps K and M need no model. |
| Your card is Blocked | It was left for the lead to assign. Open it, choose a name under Assigned to, set Status to To do and Save. |
| The workflow shows one step, not three | The steps come from the numbered lines. Edit the job and keep 1., 2. and 3. at the start of each line. |
| You want your own company back | Settings → Data → Team file → Import team file… → choose the .json you exported → Replace team. Export Kopi Kaki first if you want to keep your changes. |
| The answers look different from the slides | They should. openrouter/free picks a different free model each time, and some follow instructions less well than others. Send it again. |

## Stretch challenge
Kopi Kaki needs a fifth person or a seventeenth agent before the opening. Which one would you add, who would they report to, and why not the other?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2026 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
