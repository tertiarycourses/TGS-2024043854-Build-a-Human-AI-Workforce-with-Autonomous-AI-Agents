# Lab 2 — Activity 2 — One Agent Adds a UX Skill and Builds the Kopi Kaki Website

**Day 1 · Topic 2 · 45 min · Single agent + a skill from skills.sh · LO2**

> A startup without a website does not exist. Mia adds a design skill from skills.sh, builds your one-page site and opens it in your browser, in 45 minutes.

## Goal
Add a third-party skill after reading what it does, brief a single agent to build a website with it, and judge the result against the brand guide and the source files (LO2; PP Task 2).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. Tonight people who tasted the cold brew at the pop-up will search for Kopi Kaki. You have a brief, a brand guide, a menu and one employee.

## You will deliver
- The frontend-design skill added from skills.sh and switched on for Mia
- outputs/website/index.html: a one-page Kopi Kaki site that opens in the browser without the internet
- outputs/website/review.md: what you asked Mia to change
- PP Task 2, screenshot A: your website open in the browser

## Who does what
- **Agents:** 1 agent: Mia, alone, with one new skill
- **You (the human):** Read the skill before it is added, check every price and date, ask for one revision

## Before you start
- Mia set up in the Topic 2 setup, and LahLah OPC 4.34.0 or newer
- Topics 2 and 3 run on an OpenAI subscription: your paid ChatGPT plan, through OpenAI's own program Codex (Topic 2 Setup, step 3). The agents' work counts towards your plan's usage limits. Without a paid plan, use an API key with credit: your own, or the one your trainer gives the class. The free OpenRouter models allow 50 requests a day (https://openrouter.ai/docs/api/reference/limits), which one activity can use up
- Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there

## Concepts in action
- A skill from skills.sh is a SKILL.md text in a public GitHub repository. LahLah OPC keeps that text and the reference files beside it, and the agent opens them when it needs them. Nothing in the repository is run
- The agent asks before it adds a skill: you read where it comes from, then press Add skill
- A saved file is a chip under the answer. Press it, or ask the agent to open it
- One agent on purpose. Mia is a chief of staff and likes to delegate; the words Work alone keep the whole page in one voice

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`AGENTS.md`](data/AGENTS.md) | Company rulebook: attach this folder with + → Folder… and ask the agent to read it first |
| [`brand-guide.md`](data/brand-guide.md) | Brand voice, colours, platform formats |
| [`campaign-brief.md`](data/campaign-brief.md) | Gula Melaka Cold Brew campaign brief (offer, KPIs, timeline) |
| [`compliance-rules.md`](data/compliance-rules.md) | C1–C10 brand-safety and escalation rules |
| [`product-catalogue.csv`](data/product-catalogue.csv) | 12 products and prices |
| [`customer-reviews.csv`](data/customer-reviews.csv) | 60 synthetic customer reviews |
| [`assets/brand-palette.png`](data/assets/brand-palette.png) | Brand image asset |
| [`assets/cold-brew-product-card.png`](data/assets/cold-brew-product-card.png) | Brand image asset |
| [`assets/kopi-kaki-logo.png`](data/assets/kopi-kaki-logo.png) | Brand image asset |
| [`website-brief.md`](data/website-brief.md) | One-page website brief |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-02-Instructions.pdf`](LAB-02-Instructions.pdf).

## Steps

### 1 · Attach the folder and read the brief (3 min)
Open AI assistant at the top right. Press the round + at the bottom left of the message box, choose Folder…, and pick your Desktop/kopi-kaki folder. A chip with the folder's name appears above the box: Mia can now read that folder and save into it, and nothing else on your computer.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia, with the kopi-kaki folder attached*:

```text
Read website-brief.md and tell me in three lines what you will build, for whom, and how we will know it is done.
```

✓ **Expected:** Three lines that name the audience, the sections and the definition of done.

### 2 · Choose a UX skill on skills.sh (5 min)
Open https://skills.sh in your browser and search for frontend and design. Open frontend-design by Anthropic (anthropics/skills) and read its SKILL.md: it is a page of instructions on layout, type and colour. A skill can also carry scripts. LahLah OPC reads the SKILL.md text and nothing else.

✓ **Expected:** You can say in one sentence what the skill tells an agent to do.

### 3 · Mia adds the skill, after you say yes (6 min)
Ask Mia in the chat. She looks the skill up and a box asks you: Mia wants to add the skill frontend-design, with what it is for and where it comes from. Press Add skill. The other way is by hand: Plugins → Skills → Add from skills.sh…, type anthropics/skills@frontend-design, press Find skills, then Add, and switch it on in Mia's editor.

**Prompt** — paste into *LahLah OPC → AI assistant → Mia*:

```text
Add the skill frontend-design from anthropics/skills on skills.sh. Before you add it, tell me in two lines what it will make you do differently.
```

✓ **Expected:** Mia says the skill is added and switched on for her. Plugins → Skills lists frontend-design.

![Mia asks before she adds a skill. The box names the skill and the repository it comes from](images/skill-ask.jpg)
*Mia asks before she adds a skill. The box names the skill and the repository it comes from*

### 4 · Brief Mia like a design agency (16 min)
Press New chat so that the new skill is read, and attach the kopi-kaki folder again. Send the brief. While she works, the line under the chat says what she is doing.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia, with the kopi-kaki folder attached*:

```text
Use your frontend-design skill. Build the Kopi Kaki Co. one-page website from website-brief.md in the attached kopi-kaki folder. Read brand-guide.md, campaign-brief.md, compliance-rules.md and product-catalogue.csv first. Work alone: do not hand any part to another agent.
- Sections: hero (Gula Melaka Cold Brew, SGD 6.80, from 1 February 2027), our story, the menu from product-catalogue.csv, the Tiong Bahru flagship and the weekend pop-ups, an app pre-order button, footer.
- One self-contained file: inline CSS, no outside libraries or fonts, readable on a 375 px phone. Use assets/kopi-kaki-logo.png with a relative path.
- No health or halal claims. Say in the footer that Kopi Kaki Co. is a made-up company for a course.
Save it as outputs/website/index.html, then open it for me. Tell me in five lines what you built and which fact came from which file.
```

✓ **Expected:** A chip kopi-kaki/outputs/website/index.html under her answer, and the page open in your browser.

![The saved page is a chip under Mia's answer. A press opens it in the browser](images/site-chat.jpg)
*The saved page is a chip under Mia's answer. A press opens it in the browser*

### 5 · Check it like a customer (5 min)
The page is open in your browser. If not, press the chip, or type: Open the website for me. Make the window as narrow as a phone. Check the price, the date and the pop-up line against the files in your folder, and look for any health or halal claim.

✓ **Expected:** SGD 6.80, 1 February 2027 and Tiong Bahru are right, and nothing is cut off at phone width.

### 6 · Ask for one change an agent can test (6 min)
Not 'make it nicer'. Say what must be true when she is done.

**Prompt** — paste into *LahLah OPC → AI assistant → Mia, same chat*:

```text
Revise outputs/website/index.html: (1) put one button in the hero that says Pre-order in the app, visible without scrolling on a 375 px phone; (2) show the menu in two columns on a laptop and one on a phone; (3) add one line under the price: pre-orders open in the app on 15 January 2027. Save it under the same name, open it again, and write what you changed in outputs/website/review.md.
```

✓ **Expected:** The page opens again with the button in the hero, and review.md lists the three changes.

### 7 · Capture PP Task 2, screenshot A (4 min)
Take ONE readable screenshot of your website open in the browser, with the hero and the price in view. Save it as outputs/website/pp-task2-website.png. Keep the chat: an assessor may ask to see how the site was made.

✓ **Expected:** One screenshot of your own site, saved.

## Verification / checkpoint
- [ ] Plugins → Skills lists frontend-design, and it is switched on in Mia's editor
- [ ] outputs/website/index.html opens without the internet
- [ ] Price, date and place match the source files
- [ ] review.md names your changes
- [ ] Your screenshot shows your own site

**Checkpoint:** index.html opens in the browser, shows SGD 6.80 and 1 February 2027, reads well at phone width, and your screenshot is saved.

## Troubleshooting

| Symptom | Fix |
|---|---|
| GitHub could not be reached | The skill is fetched from GitHub. Check the internet, or build the site without it: delete the first sentence of the brief. |
| anthropics/skills has many skills | Mia names them and asks which one. Answer: frontend-design. |
| Mia says the file is saved, but no chip appears | Ask: List what is in outputs/website. If it is empty, send the brief again in a new chat with the folder attached. |
| Mia hands the work to other agents | The line Work alone is missing from your prompt. Press Stop, start a New chat with the folder attached and send the whole brief again. |
| The pictures are missing on the page | The page looks for assets/ two folders up. Keep index.html inside outputs/website in your kopi-kaki folder. |
| The answer stops halfway | Your plan's usage limit is reached, or a weak model ran out of steps. Wait for the limit to reset, or switch to an API key: Company → AI Providers, press its card, paste the key, choose a model, then Use for all 16 AI agents… |

## Stretch challenge
Add web-design-guidelines from vercel-labs/agent-skills as well, and ask Mia to audit her own page with it. What did the second skill catch?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
