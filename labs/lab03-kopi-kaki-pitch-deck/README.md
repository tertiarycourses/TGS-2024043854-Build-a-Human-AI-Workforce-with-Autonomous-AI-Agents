# Lab 3 — Activity 3 — One Agent Builds the Kopi Kaki Pitch Deck with the Slides Tool and a Skill

**Day 1 · Topic 2 · 45 min · Single agent + slides tool + skill · LO2**

> On Friday you ask the bank for SGD 50,000. Mia turns your brief, 60 tasting reviews and six competitors into a deck you can open and edit in PowerPoint.

## Goal
Give one agent a presentation skill and the slides tool, produce an editable deck, and verify its facts and layout before you accept it (LO2; PP Task 2).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. The bank's relationship manager gives you twenty minutes on Friday. You need a deck that states the case, and every number in it must be one you can point to.

## You will deliver
- The kopi-pitch-deck skill imported and switched on for Mia
- outputs/deck/kopi-kaki-pitch.pptx: 8 to 10 slides with editable text, a picture each and speaker notes
- A list of every number in the deck and its source file, checked by you
- PP Task 2, screenshot B: your deck open in PowerPoint or your slide app

## Who does what
- **Agents:** 1 agent: Mia, alone, with the slides tool and one skill
- **You (the human):** Give the ask, check three numbers, approve one revision

## Before you start
- Activity 2 done, with the kopi-kaki folder on your Desktop
- Topics 2 and 3 run on an OpenAI subscription: your paid ChatGPT plan, through OpenAI's own program Codex (Topic 2 Setup, step 3). The agents' work counts towards your plan's usage limits. Without a paid plan, use an API key with credit: your own, or the one your trainer gives the class. The free OpenRouter models allow 50 requests a day (https://openrouter.ai/docs/api/reference/limits), which one activity can use up
- PowerPoint, Keynote, LibreOffice Impress or Google Slides to open the .pptx
- Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there

## Concepts in action
- The slides tool writes a real .pptx on your computer: editable text on the left, a picture on the right, 1 to 40 slides
- It has no chart button, so Mia draws her charts first with the picture tool, as PNG files, and puts one on each slide
- The skill is the house style: which story, how many bullets, where the source goes
- Content error: a wrong or unsourced number. Layout error: clipped or unreadable text. Check both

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
| [`skills/kopi-pitch-deck/SKILL.md`](data/skills/kopi-pitch-deck/SKILL.md) | A skill folder: Plugins → Skills → Import a skill folder… |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-03-Instructions.pdf`](LAB-03-Instructions.pdf).

## Steps

### 1 · Give Mia the deck skill (4 min)
Open Plugins → Skills → Import a skill folder… and choose skills/kopi-pitch-deck in your kopi-kaki folder. Open the skill and read its seven lines. Then switch on kopi-pitch-deck in Mia's editor → Skills and press Save.

✓ **Expected:** Mia's editor shows kopi-pitch-deck switched on.

### 2 · Brief the deck (16 min)
Open AI assistant at the top right. Press the round + at the bottom left of the message box, choose Folder…, and pick your Desktop/kopi-kaki folder. A chip with the folder's name appears above the box: Mia can now read that folder and save into it, and nothing else on your computer. This is the run you show for PP Task 2.

**Prompt** — paste into *LahLah OPC → AI assistant → New chat → Mia, with the kopi-kaki folder attached*:

```text
Use your kopi-pitch-deck skill and the slides tool. Make the Kopi Kaki Co. pitch deck for Friday's meeting with a bank relationship manager. Read campaign-brief.md, brand-guide.md, product-catalogue.csv, competitors.csv and customer-reviews.csv in the attached folder first. Work alone: do not hand any part to another agent.
- 8 to 10 slides: the problem · Gula Melaka Cold Brew (SGD 6.80, from 1 February 2027) · what 60 tasters said (average rating and the top three themes, with review IDs) · six competitors and our gap · the launch plan, 15 January to 14 February 2027 · targets (2,500 app pre-orders, 8% engagement, 40,000 video views) · the SGD 15,000 budget · the ask.
- A headline that states the point on every slide, at most five short bullets, and the source file in the speaker notes of every slide that has a number.
- Every slide after the cover has a picture. Put assets/cold-brew-product-card.png on the product slide. Draw the others first with the picture tool, 1200 x 1000 pixels, in the brand colours, and save them in outputs/deck/pictures: a bar chart, a timeline, a comparison or one large number, with words you can read from the back of a room. Every number in a picture comes from the files.
- Do not invent a figure, an award, a partner or a loan amount.
Save it as outputs/deck/kopi-kaki-pitch.pptx, then open it for me. List every number in the deck with the file it came from.
```

✓ **Expected:** A chip kopi-kaki/outputs/deck/kopi-kaki-pitch.pptx under her answer, and the deck open in PowerPoint.

![Mia saved the deck with the slides tool. The chip opens it in PowerPoint](images/deck-chat.jpg)
*Mia saved the deck with the slides tool. The chip opens it in PowerPoint*

### 3 · Open it from the chat (3 min)
The deck is open in your slide app. If not, press the chip, or type: Open the deck for me. Click into a headline and change a word: it is a real, editable presentation. Undo your change.

✓ **Expected:** 8 to 10 slides, a picture on every slide after the cover, and speaker notes under the slides that carry a number.

### 4 · Check it: content errors and layout errors (8 min)
Check three numbers against the files in your folder: the price in product-catalogue.csv, the average rating in customer-reviews.csv, the budget in campaign-brief.md. Then page through every slide, pictures included: a number drawn in a chart can be wrong too. Look for text that is cut off or too small to read from the back of a room.

✓ **Expected:** You found each of the three numbers in its file, or you found an error to send back.

### 5 · One revision, then approve (10 min)
The loan amount is yours to give. An agent must not invent it.

**Prompt** — paste into *LahLah OPC → AI assistant → Mia, same chat*:

```text
Revise the deck: (1) slide 2's headline states the problem in one sentence; (2) the tasters slide leads with the average rating and the number of reviews; (3) the last slide asks for SGD 50,000 of working capital for the Tiong Bahru flagship: I, the founder, give you that figure. Under it, three short lines: the launch date, the pre-order target and the campaign budget. Draw a new picture for each slide you change, and keep the others. Check every number against its source again, save it under the same name and open it.
```

✓ **Expected:** The deck opens again with the three changes, and the last slide asks for SGD 50,000 above three short facts.

### 6 · Capture PP Task 2, screenshot B (4 min)
Take ONE readable screenshot of your deck open in PowerPoint or your slide app, with the slide list in view. Save it as outputs/deck/pp-task2-deck.png. Then open Mia's editor → Memory: after a task this long she may have looked back and written something down.

✓ **Expected:** One screenshot of your own deck, saved. Together with screenshot A it is your PP Task 2 evidence.

## Verification / checkpoint
- [ ] outputs/deck/kopi-kaki-pitch.pptx opens and a headline can be edited
- [ ] Three numbers checked against their files
- [ ] The ask is SGD 50,000 because you gave that figure
- [ ] Your screenshot shows your own deck

**Checkpoint:** The .pptx opens and is editable, every number matches its source file, and your screenshot is saved.

## Troubleshooting

| Symptom | Fix |
|---|---|
| A deck needs a title, or Slide 3 has 11 bullets | The slides tool refused the deck and told Mia why. She normally fixes it herself. If not, say: make two slides of it. |
| PowerPoint is not installed | Open the .pptx in Keynote or LibreOffice, or upload it to Google Slides. |
| The deck has no chart | The line about pictures is missing from your prompt. Say: draw a bar chart of the three themes with the picture tool and put it on slide 4. A chart made this way is a picture: to change it, ask Mia for a new one. |
| A number has no source | Send it back: Remove every number you cannot point to in a file, and list what you removed. |
| The answer stops halfway | Your plan's usage limit is reached, or a weak model ran out of steps. Wait for the limit to reset, or switch to an API key: Company → AI Providers, press its card, paste the key, choose a model, then Use for all 16 AI agents… |

## Stretch challenge
Ask Mia for the same deck with theme dark, as kopi-kaki-pitch-dark.pptx. Which would you show a bank, and which a room of students?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
