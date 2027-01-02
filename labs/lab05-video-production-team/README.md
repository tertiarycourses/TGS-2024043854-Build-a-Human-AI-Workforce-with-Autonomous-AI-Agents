# Lab 5 — Activity 5 — Your Video Team on a Kanban Board

**Day 2 · Topic 3 · 110 min · Kanban: cards, stages and your approval after each · LO3**

> Four cards cross a board: claims, script, voice-over, review. Each waits in Review until you have read it. Then Paco renders 20 seconds of video on your laptop, with a voice and music, and you watch before anyone else does.

## Goal
Run a multi-agent video team on a Kanban board with source checks, an independent review and a human approval after every stage, and accept only the exact video you have watched (LO3; PP Task 3).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. The launch needs a 20-second vertical video for the shop's screen and for social media. An agency quotes SGD 3,000 and two weeks. Your video team has this morning.

## You will deliver
- Four cards in Done on the board: claims table, script, voice-over and review, each with its result in a comment
- outputs/video/script.md: the script and voice-over you approved, with Remy's corrections
- outputs/video/launch.mp4: 1080 by 1920 pixels, 20 seconds, with a voice-over and music, and the four pages it was made from
- outputs/video/approvals.md: your decision about the exact file
- PP Task 3, screenshot B: your video playing in a media player

## Who does what
- **Agents:** Paco (lead and producer), Vik (claims), Sam (script), Vera (voice-over), Remy (review)
- **You (the human):** Add each card, read it in Review, move it to Done; watch the video and approve the exact file

## Before you start
- Activity 4 done, with the kopi-kaki folder on your Desktop, and LahLah OPC 4.34.0 or newer
- Topics 2 and 3 run on an OpenAI subscription: your paid ChatGPT plan, through OpenAI's own program Codex (Topic 2 Setup, step 3). The agents' work counts towards your plan's usage limits. Without a paid plan, use an API key with credit: your own, or the one your trainer gives the class. The free OpenRouter models allow 50 requests a day (https://openrouter.ai/docs/api/reference/limits), which one activity can use up
- Company → Company Setting → Agents: Run agents on this Mac (or PC) is on, and A person approves finished cards is on
- A media player: QuickTime on a Mac, Media Player or Films & TV on Windows. Earphones, or the laptop's speaker turned low
- Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there

## Concepts in action
- Kanban: work is a card that moves through stages, Triage, To do, Running, Blocked, Review, Done. Everyone sees where it is and who has it
- The card carries the hand-over. Another agent sees a card's title and its last comment, so every card here ends: put the result in a comment on this card
- Grounding: the researcher may only use a fact it can point to on a page. That is the idea behind retrieval augmented generation (RAG)
- A reviewer that did not make the work catches more. A person still moves the card to Done

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`AGENTS.md`](data/AGENTS.md) | Company rulebook: attach this folder with + → Folder… and ask the agent to read it first |
| [`brand-guide.md`](data/brand-guide.md) | Brand voice, colours, platform formats |
| [`campaign-brief.md`](data/campaign-brief.md) | Gula Melaka Cold Brew campaign brief (offer, KPIs, timeline) |
| [`compliance-rules.md`](data/compliance-rules.md) | C1–C10 brand-safety and escalation rules |
| [`product-catalogue.csv`](data/product-catalogue.csv) | 12 products and prices |
| [`customer-reviews.csv`](data/customer-reviews.csv) | 60 synthetic customer reviews |
| [`video-qa-checklist.md`](data/video-qa-checklist.md) | V1–V9 video QA checks |
| [`assets/brand-palette.png`](data/assets/brand-palette.png) | Brand image asset |
| [`assets/cold-brew-product-card.png`](data/assets/cold-brew-product-card.png) | Brand image asset |
| [`assets/kopi-kaki-logo.png`](data/assets/kopi-kaki-logo.png) | Brand image asset |
| [`scene-template.html`](data/scene-template.html) | One video scene as a page of 1080 by 1920 pixels, to copy |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-05-Instructions.pdf`](LAB-05-Instructions.pdf).

## Steps

### 1 · Open the board and meet the team (8 min)
Open Workforce → Teams → Video production: Paco leads Vik, Sam, Vera and Remy, and Hui Min, your head barista, is on the team too. The team works as Kanban. Now open Work → Tasks and press Kanban: the page shows the Board. Read the six columns from left to right. The sample company's own cards are already there, and one of them, Render the launch video, is stuck in Blocked. Open it and read why.

✓ **Expected:** You can say what each column means, and why that card is blocked.

### 2 · Card 1: the claims table (12 min)
Above the board set Assign to: Video production, Goes to: Let Paco assign it, Project: Launch video. Paste the text and press Add card. The first line becomes the card's title. Watch it: Paco sorts it in Triage, Vik works on it in Running, and it stops in Review.

**Prompt** — paste into *LahLah OPC → Work → Tasks → Kanban → What should the team do?*:

```text
Claims table for the 20-second launch video
Paco, assign this to Vik and leave the work to Vik.
Read the Products, Campaign and Policies pages of the Company Ontology. List at most eight facts the video may use, as a table: claim, page, exact words. A fact without a source is marked UNVERIFIED and may not be used.
When you finish, put the whole table in a comment on this card, so that the next person finds it on the board.
```

✓ **Expected:** The card Claims table for the 20-second launch video stands in Review, with Vik's table in a comment.

![Work → Tasks → Kanban. Assign to the team, let Paco assign the card, choose the project and press Add card](images/card-add.jpg)
*Work → Tasks → Kanban. Assign to the team, let Paco assign the card, choose the project and press Add card*

### 3 · Check the grounding, then say yes (8 min)
Open the card and read the comment at the bottom. Pick the two claims you trust least. Open Company → Company Ontology and find the exact words on the page Vik names. If both are right, drag the card to Done. If not, write what is wrong in a comment and move the card back to To do: Vik works on it again.

✓ **Expected:** Two claims found word for word, and the card in Done because you put it there.

### 4 · Card 2: the script, and your approval (14 min)
Add the next card in the same way. When it reaches Review, read every word: four scenes, seven words or fewer on screen until the end card, SGD 6.80, 1 February 2027, no health or halal claim. The video is made from this text. Move it to Done only if you would sign it.

**Prompt** — paste into *LahLah OPC → Work → Tasks → Kanban → What should the team do?*:

```text
Script for the 20-second launch video
Paco, assign this to Sam and leave the work to Sam.
Take the facts only from the comment on the finished card "Claims table for the 20-second launch video". Write four scenes of five seconds. For each scene: on-screen text of seven words or fewer, one caption line, and one drawing idea without people. The last scene is the end card, which may have more words: Gula Melaka Cold Brew, SGD 6.80, from 1 February 2027, and the small line Made with AI.
When you finish, put the whole script in a comment on this card.
```

✓ **Expected:** A script of four scenes in a comment, and a card you moved to Done.

### 5 · Card 3: the voice-over (10 min)
Vera writes for the ear, not for the eye. When her card is in Review, read the four lines aloud with a timer: each must fit into five seconds. Then move the card to Done.

**Prompt** — paste into *LahLah OPC → Work → Tasks → Kanban → What should the team do?*:

```text
Voice-over for the 20-second launch video
Paco, assign this to Vera and leave the work to Vera.
Take the script from the comment on the finished card "Script for the 20-second launch video". Write one line for each of the four scenes: ten words or fewer, easy to say aloud in five seconds, and nothing that is not in the script. Read each line once more for tongue-twisters.
When you finish, put the four lines in a comment on this card.
```

✓ **Expected:** Four lines of ten words or fewer that you can say without stumbling.

### 6 · Card 4: an independent review (10 min)
Remy wrote none of it. Read his verdict with care: SEND BACK is not a failure, it is the cheapest moment to find a mistake, before a video exists. You approve his corrections in the next step. Move the card to Done.

**Prompt** — paste into *LahLah OPC → Work → Tasks → Kanban → What should the team do?*:

```text
Review before we render the launch video
Paco, assign this to Remy, who wrote none of it, and leave the work to Remy.
Read the comments on the three finished cards of today: claims table, script and voice-over for the 20-second launch video. Check four things: every fact in the script and the voice-over is in the claims table; the on-screen text has seven words or fewer, except on the end card; each voice-over line has ten words or fewer; nothing breaks a rule on the Policies page. Answer PASS or FAIL for each, with the words that fail.
When you finish, put your verdict in a comment on this card: READY FOR THE CEO or SEND BACK.
```

✓ **Expected:** PASS or FAIL for each of the four checks, and READY FOR THE CEO or SEND BACK.

### 7 · Paco renders the video in the team's chat (15 min, mostly the laptop working)
A card holds words; a file needs a folder. Open Workforce → Teams → Video production and press Chat: AI assistant opens on Team: Video production. Attach your kopi-kaki folder with + → Folder…. Paco reads the four cards, saves the script and draws each scene as a page. Your computer's own voice says each line, with calm music under it. No video or voice service is called.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, with the kopi-kaki folder attached*:

```text
Paco, we render. Read the comments on today's finished cards on the board: the script, the voice-over and Remy's review. I APPROVE the script and the voice-over with the corrections Remy asks for, and no other change. Save the corrected text as outputs/video/script.md.
Then make the video with the video tool: 1080 by 1920 pixels, four scenes of five seconds, saved as outputs/video/launch.mp4.
Each scene is one page in Kopi Kaki colours from brand-guide.md: the on-screen text in large letters, the caption line below it, and a drawing in CSS or SVG (the drip, the gula melaka swirl, the glass over ice). Use assets/kopi-kaki-logo.png on the end card. Save the four pages as outputs/video/scene-1.html to scene-4.html as well, so that we can change one later. No people, no other brands, no health claim.
Sound: give each scene Vera's line as its voice, word for word, and choose calm music. Many people watch with the sound off, so the on-screen text must still give the product, the price and the date. The end card says Made with AI. Open the video for me when it is ready.
```

✓ **Expected:** Chips for script.md and launch.mp4 under the answer, and the video open in your media player.

![The team's chat after the render. The chip opens launch.mp4 in your media player](images/video-chat.jpg)
*The team's chat after the render. The chip opens launch.mp4 in your media player*

### 8 · Watch it to the end (5 min)
No agent can watch this for you: Remy reads the pages, not the film. Play the whole video twice with the sound on: once for the story, once with your finger on the pause button for the words. Can you read every line in the time it is on screen? Does the voice say what the script says? Are the price and the date right? Check V1 to V9 in video-qa-checklist.md.

✓ **Expected:** Twenty seconds, four scenes, a voice, music and an end card. You have a list of what you would change.

### 9 · One change, and a second look (10 min)
The new file takes the old one's place, so your earlier viewing no longer counts. Watch the new one.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
Paco, one change: make the end card stronger. In outputs/video/scene-4.html, take the drawing out and put the logo at the top, 300 px wide. Make SGD 6.80 the largest words on the card, on one line, and the date the second largest, also on one line. Keep every other word, and leave clear space between the lines. Look at the page before you go on. Then make the whole video again from the four saved pages, with the same four voice lines and calm music, under the same name, and open it. Remy, read scene-4.html, compare its words with outputs/video/script.md and answer in one line: PASS or FAIL, and why.
```

✓ **Expected:** The video opens again with the price as the largest words on the end card, and Remy answers PASS or FAIL in one line.

### 10 · Your final gate: approve the exact video (8 min)
Only you decide. Say yes only to the file you have just watched to the end. Then go back to Work → Tasks → Board: the sample's card Render the launch video began the day in Blocked. The video exists now, so drag that card to Done. Paco may have moved it to Review already.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
I watched outputs/video/launch.mp4 to the end and I APPROVE this version. Paco, write outputs/video/approvals.md: the file's name and size, today's date, my decision and Remy's last verdict. Nobody posts it.
```

✓ **Expected:** approvals.md names launch.mp4, its size, today's date, your decision and Remy's verdict. No video card is left in Blocked.

### 11 · Capture PP Task 3, screenshot B (4 min)
Take ONE readable screenshot of launch.mp4 playing in your media player, with the player's controls in view. Save it as outputs/video/pp-task3-video.png. Keep the board and the chat as they are: they are your working evidence.

✓ **Expected:** One screenshot of your own video, saved. Together with screenshot A it is your PP Task 3 evidence.

### 12 · Reflect: what did the board buy you? (6 min)
Compare effort, cost and quality.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
Paco, sum up the video run: how long it took, how many times the video was made, what Remy caught and what I changed. Compare it with an agency quote of SGD 3,000 and two weeks. Which one line in a team member's instructions would cut my review time next week?
```

✓ **Expected:** A short summary and one line you could add to a team member's instructions.

## Verification / checkpoint
- [ ] Your four cards are in Done, each with its result in a comment
- [ ] script.md holds the lines you approved, with Remy's corrections
- [ ] launch.mp4 plays with a voice and music: 1080 by 1920, 20 seconds
- [ ] approvals.md records your decision about that file
- [ ] Your screenshot shows your own video playing

**Checkpoint:** Your four cards are in Done, launch.mp4 plays for 20 seconds at 1080 by 1920 with a voice, and approvals.md names the file you watched.

## Troubleshooting

| Symptom | Fix |
|---|---|
| A card does not move | Agents pick up cards while Run agents on this Mac (or PC) is on, two cards at a time, and they look about every 15 seconds. Check Company → Company Setting → Agents. In one of our runs a card waited five minutes in Triage, because Paco was still busy: wait, and do not add it twice. |
| Paco did the work himself | The second line of the card is missing. It must say: leave the work to Vik (or Sam, Vera, Remy). |
| An agent says it cannot find the script | The result is not in a comment. Open the finished card, copy the script into a comment yourself, and add the next card again. |
| There is no Add card button | Hub & Spoke is pressed, and its button says Send. Press Kanban above the message box. |
| Paco asks you to attach the folder | You chose the team in the menu again: that opens a new chat without attachments. Press + → Folder…, choose kopi-kaki and send the prompt again. |
| This computer cannot make H.264 video, so it is a WebM file | The video is saved as launch.webm. It plays in Chrome or Edge: drag it into a browser window. |
| A scene lasts from 1 to 15 seconds, or Scene 2: its words take about 6.3 seconds to say | The video tool refused and told Paco why. He normally corrects it himself. Or say: Vera, cut that line to eight words. |
| Text is cut off at the edge | Say: keep 120 px free at every edge and make no line longer than 18 characters. |
| The video has no sound | Check the laptop's volume first. Then ask Paco: does the video have a voice and music? If the answer says the voice could not be made, the computer has no voice installed: the video keeps its music. |
| The answer stops halfway | A video run uses many model calls. Your plan's usage limit is reached, or a weak model ran out of steps. Wait for the limit to reset, or switch to an API key: Company → AI Providers, press its card, paste the key, choose a model, then Use for all 16 AI agents… |

## Stretch challenge
Add a fifth card: a 9-second version with three scenes for a story post. Which of the four earlier cards can you use again, and which needs a new review?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
