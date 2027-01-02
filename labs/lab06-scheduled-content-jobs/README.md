# Lab 6 — Activity 6 — Scheduled Jobs Draft Next Week's Posts While You Sleep

**Day 2 · Topic 3 · 25 min · Scheduled Jobs that start the team's work · LO3**

> Your team works when you tell it to. A scheduled job makes it start on Monday at 9:00 without you, and the drafts wait in CEO Update for your yes.

## Goal
Automate recurring content work with scheduled jobs, keep a human approval gate on every output, and test, read and pause the jobs (LO3).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. After the launch the posts must keep coming every week. You will be behind the counter, so the team has to start by itself and report to you.

## You will deliver
- A scheduled job for Sasha, every Monday at 9:00, that drafts three posts and reports to CEO Update
- One test run, read step by step under Agentic Workflows → Execution
- Both of the sample's weekly jobs understood: what runs, when, and what it tells you

## Who does what
- **Agents:** Sasha and her writers, started by a schedule
- **You (the human):** Write the job, read the first run, approve the drafts, pause the job

## Before you start
- Activity 4 done
- Company → Company Setting → Agents → Run agents on this Mac (or PC) is on. Jobs run while LahLah OPC is open or in the menu bar
- A scheduled job cannot open your folder: it reads the company pages and reports in words. Pictures and videos are made in a chat

## Concepts in action
- A scheduled job is an agentic workflow: its steps are a flowchart, and every run is kept under Execution
- What it tells me decides how loud a job is: everything, only what you must act on, or only problems
- Automation you cannot read is automation you cannot trust: open the run, then decide

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`AGENTS.md`](data/AGENTS.md) | Company rulebook: attach this folder with + → Folder… and ask the agent to read it first |
| [`brand-guide.md`](data/brand-guide.md) | Brand voice, colours, platform formats |
| [`campaign-brief.md`](data/campaign-brief.md) | Gula Melaka Cold Brew campaign brief (offer, KPIs, timeline) |
| [`compliance-rules.md`](data/compliance-rules.md) | C1–C10 brand-safety and escalation rules |
| [`product-catalogue.csv`](data/product-catalogue.csv) | 12 products and prices |
| [`assets/brand-palette.png`](data/assets/brand-palette.png) | Brand image asset |
| [`assets/cold-brew-product-card.png`](data/assets/cold-brew-product-card.png) | Brand image asset |
| [`assets/kopi-kaki-logo.png`](data/assets/kopi-kaki-logo.png) | Brand image asset |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-06-Instructions.pdf`](LAB-06-Instructions.pdf).

## Steps

### 1 · Read a scheduled job like a recipe (4 min)
Open Routines → Scheduled Jobs. The sample has three: Morning brief (Mia), Weekly social posts (Sasha) and Weekly launch video (Paco). Open one: an agent, what it should do, when, and what it tells you. Then open Workflows → Agentic Workflows: the same jobs as flows, each with its last runs.

✓ **Expected:** You can say who runs each of the three jobs, and when.

### 2 · Monday 9:00: next week's posts (7 min)
Press New scheduled job. Agent: Sasha. Paste the text below under What the agent should do. Press Weekly and set 09:00. Five days are pressed: leave Mon and press the others off. What it tells me: Only what I must act on. Project: Gula Melaka Cold Brew launch. Press Save.

**Prompt** — paste into *LahLah OPC → Routines → Scheduled Jobs → New scheduled job → What the agent should do*:

```text
Draft next week's three social posts for Gula Melaka Cold Brew.

1. Read the Campaign and Policies pages and the company handbook.
2. Ask Lin, Farah and Ivy for one post each, for the phase of the campaign that next week falls in.
3. Check each post against the ten rules.
4. Begin your report with this line, because only I can approve: CEO: schedule: Approve or change the three drafts for next week today.
5. Then give the three drafts, each under the name of its network. Nobody posts anything.
```

✓ **Expected:** The job is in the list, with Sasha's name and its next run.

![The form for Monday posts. Weekly opens with Mon to Fri pressed: leave only Mon](images/job-form.jpg)
*The form for Monday posts. Weekly opens with Mon to Fri pressed: leave only Mon*

### 3 · Do not wait until Monday (6 min)
On the Scheduled Jobs page, press Run now (the small triangle) on your job's card. Then open Workflows → Agentic Workflows and open the job: its steps are drawn as a flowchart, and they fill in as it runs.

✓ **Expected:** A run appears under Execution, with a time for every step.

### 4 · Read what it reports (4 min)
Open CEO → CEO Update. Under Schedules there is one row from Sasha: approve or change the three drafts. Open it and read them. Nothing was posted. Decide as you did in Activity 4.

✓ **Expected:** CEO Update shows the drafts, and you approved, edited or rejected each one.

### 5 · Stay in control (4 min)
Back in Scheduled Jobs, switch your job off, then on again. Off stops it without deleting it. Decide which of the four jobs should run after class, and switch the others off so that they do not spend model calls while nobody reads the results.

✓ **Expected:** Only the jobs you chose are on.

## Verification / checkpoint
- [ ] Scheduled Jobs lists your job: Sasha, weekly, Monday 09:00
- [ ] One run is under Agentic Workflows → Execution
- [ ] CEO Update shows the drafts
- [ ] You switched off every job you do not want running

**Checkpoint:** Scheduled Jobs lists your Monday job, its test run shows its steps under Execution, and CEO Update holds the drafts waiting for your yes.

## Troubleshooting

| Symptom | Fix |
|---|---|
| The job did not run | Run agents on this computer is off, or the job is switched off. Check Company → Company Setting → Agents. |
| The run failed | Open it under Execution and read the step that failed. Most often your plan's usage limit was reached. |
| Nothing in CEO Update | Only what I must act on shows a report whose first line starts with CEO: schedule:. Keep that line in the job, and check that What it tells me is not set to Nothing: Execution only. Then run the job again. |
| The job tried to save a file | A scheduled job has no folder. Ask for the drafts in its report, and make pictures in a chat. |

## Stretch challenge
Write a Friday 10:00 job for Paco: propose next week's video idea in three lines, with the one fact it rests on and its source page. Who should read it first: you, or Remy?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
