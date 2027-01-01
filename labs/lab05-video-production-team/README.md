# Lab 5 — Activity 5 — Your Video Team Makes the Launch Video

**Day 2 · Topic 3 · 110 min · Agent team with source checks, an independent review and human gates · LO3**

> Vik checks the facts, Sam writes four scenes, Vera writes the voice-over, Paco makes the video on your laptop, with a voice and music, and Remy reviews what he did not make. Nothing leaves the folder until you have watched it.

## Goal
Run a multi-agent video team with source checks, an independent review and human approval gates, and accept only the exact video you have watched (LO3; PP Task 3).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. The launch needs a 20-second vertical video for the shop's screen and for social media. An agency quotes SGD 3,000 and two weeks. Your video team has this morning.

## You will deliver
- outputs/video/research.md: every claim with its source file and exact quote
- outputs/video/script.md: four scenes of five seconds, each with a voice-over line, approved by you
- outputs/video/launch.mp4: 1080 by 1920 pixels, 20 seconds, with a voice-over and music
- outputs/video/review.md: V1 to V9 checked by Remy, and approvals.md with your decision
- PP Task 3, screenshot B: your video playing in a media player

## Who does what
- **Agents:** Paco (lead and producer), Vik (research), Sam (script), Vera (voice-over), Remy (review)
- **You (the human):** Approve the script, watch the video, approve the exact file

## Before you start
- Activity 4 done, with the kopi-kaki folder on your Desktop, and LahLah OPC 4.34.0 or newer
- Making a website, a deck or a video takes up to 30 model calls in one answer. The free OpenRouter models allow 50 requests a day for an account without credit (https://openrouter.ai/docs/api/reference/limits), so use a paid model for Activities 2 to 5: your own Claude or OpenAI key, an OpenRouter account with credit, or the key your trainer gives the class
- A media player: QuickTime on a Mac, Media Player or Films & TV on Windows. Earphones, or the laptop's speaker turned low
- Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there

## Concepts in action
- Grounding: the researcher may only use a fact it can point to in a source file. That is the idea behind retrieval augmented generation (RAG)
- The video tool turns up to 20 scenes, each a page of HTML, into one MP4 on your computer: 90 seconds at most. Your computer's own voice reads each scene's line, and the tool adds calm or upbeat music
- A reviewer that did not make the work catches more. A person still approves the exact file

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

### 1 · Open the team's chat and plan on the board (8 min)
Open Workforce → Teams → Video production: Paco leads Vik, Sam, Vera and Remy, and Hui Min, your head barista, is on the team too. Press Chat on the team's card: AI assistant opens on Team: Video production. Attach your kopi-kaki folder with + → Folder…. Then open Work → Tasks → Board, choose Kanban, and read the cards the team already has. A card is a plan and a record. The files are made in the chat, because only a chat can have a folder attached.

✓ **Expected:** The chat says Team: Video production and shows the kopi-kaki chip. The board shows the team's cards in its columns.

### 2 · Research and script (14 min)
Vik may only use what he can point to. Sam may only use what Vik found.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, with the kopi-kaki folder attached*:

```text
Paco, we make the 20-second launch video today. First, Vik researches: outputs/video/research.md as a table with claim, source file and exact quote, from campaign-brief.md, product-catalogue.csv, brand-guide.md and customer-reviews.csv in the attached folder. Anything without a source is marked UNVERIFIED and may not be used. Then Sam writes outputs/video/script.md from that table only: four scenes of five seconds, each with on-screen text of at most seven words and a caption line. Then Vera adds a voice-over line to each scene in the same file: at most ten words, written to be said aloud in five seconds, with nothing that is not in Vik's table. End card: Gula Melaka Cold Brew · SGD 6.80 · from 1 February 2027 · Tiong Bahru. Stop there and show me the script. Do not make the video yet.
```

✓ **Expected:** Bubbles from Vik, Sam and Vera, and two chips: research.md and script.md. No video yet.

### 3 · Check the research: grounding (6 min)
Open research.md from its chip. Pick the two claims you trust least.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
Vik, pick two claims from outputs/video/research.md. For each, show me the exact line in the source file that supports it.
```

✓ **Expected:** For each claim, the exact line and its file. Open one file and find the line yourself.

### 4 · Your first gate: approve the script (7 min)
Open script.md. Four scenes, five seconds each, on-screen text of seven words or fewer, a voice-over line of ten words or fewer, SGD 6.80, 1 February 2027, no health or halal claim. Change one line if you want: tell Sam which and why. The video is made from the script you approve, so read every word.

✓ **Expected:** A script you would sign. Your approval is the first line of the next prompt.

### 5 · Paco makes the video (20 min, mostly the laptop working)
The video tool draws each scene as a page and puts the pages together, with a slow zoom and a fade between scenes. Your computer's own voice says each scene's line, and the tool plays calm music under it. It runs on your laptop: no video or voice service is called.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
I have read outputs/video/script.md and I APPROVE it as written. Paco, make the video with the video tool: 1080 by 1920 pixels, four scenes of five seconds, saved as outputs/video/launch.mp4.
Each scene is one page in Kopi Kaki colours: large on-screen text from the script, the caption line below it, and a drawing in CSS or SVG (the drip, the gula melaka swirl, the glass over ice). Use assets/kopi-kaki-logo.png on the end card. No people, no other brands, no health claim.
Sound: give each scene Vera's voice-over line from the script as its voice, word for word, and choose calm music. Many people watch with the sound off, so the on-screen text must still give the product, the price and the date.
Then open the video for me and tell me its size, its length, whether it has a voice and music, and what each scene shows.
```

✓ **Expected:** A chip kopi-kaki/outputs/video/launch.mp4, an answer that says the video has a voice and music, and the video open in your media player.

![Paco saved launch.mp4 with the video tool. The chip opens it in your media player](images/video-chat.jpg)
*Paco saved launch.mp4 with the video tool. The chip opens it in your media player*

### 6 · Watch it to the end (5 min)
Play the whole video twice with the sound on: once for the story, once with your finger on the pause button for the words. Can you read every line in the time it is on screen? Does the voice say what the script says? Is the price right?

✓ **Expected:** Twenty seconds, four scenes, a voice, music and an end card. You have a list of what you would change.

### 7 · An independent review (12 min)
Remy did not make the video, so Remy checks it.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
Remy, you did not make this video, so you review it. Read outputs/video/script.md, outputs/video/research.md and video-qa-checklist.md, and ask Paco for the exact pages he used for the four scenes. Check V1 to V9 one by one. Write outputs/video/review.md: PASS or FAIL for each check with what you looked at, and one line at the top: READY FOR THE CEO or SEND BACK. You never approve for me.
```

✓ **Expected:** review.md with PASS or FAIL for V1 to V9, and a verdict in its first line.

### 8 · One change, and a second look (15 min)
The new file takes the old one's place, so your earlier viewing no longer counts. Watch the new one.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
Paco, one change: on the end card, make the price and the date twice as large and put the logo above them. Keep the voice and the music as they are. Make the video again under the same name and open it. Remy, check the end card again and update outputs/video/review.md.
```

✓ **Expected:** The video opens again with a larger price and date, and review.md is updated.

### 9 · Your final gate: approve the exact video (8 min)
Only you decide. Say yes only to the file you have just watched to the end. Then open Work → Tasks → Board and move the team's launch video card to Done, or add one and finish it.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
I watched outputs/video/launch.mp4 to the end and I APPROVE this version. Paco, write outputs/video/approvals.md: the file's name and size, today's date, my decision and Remy's verdict. Nobody posts it.
```

✓ **Expected:** approvals.md names launch.mp4, its size, today's date, your decision and Remy's verdict.

### 10 · Capture PP Task 3, screenshot B (5 min)
Take ONE readable screenshot of launch.mp4 playing in your media player, with the player's controls in view. Save it as outputs/video/pp-task3-video.png. Keep research.md, review.md and approvals.md: they are your working evidence.

✓ **Expected:** One screenshot of your own video, saved. Together with screenshot A it is your PP Task 3 evidence.

### 11 · Reflect: what did the team buy you? (10 min)
Compare effort, cost and quality.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Video production, same chat*:

```text
Paco, sum up the video run: how long it took, how many times the video was made, what Remy caught and what I changed. Compare it with an agency quote of SGD 3,000 and two weeks. Which one line in a team member's instructions would cut my review time next week?
```

✓ **Expected:** A short summary and one line you could add to a team member's instructions.

## Verification / checkpoint
- [ ] research.md gives a source file and a quote for every claim
- [ ] script.md has four scenes and you approved it before the video was made
- [ ] launch.mp4 plays with a voice and music: 1080 by 1920, 20 seconds
- [ ] review.md checks V1 to V9 and approvals.md records your decision
- [ ] Your screenshot shows your own video playing

**Checkpoint:** launch.mp4 plays for 20 seconds at 1080 by 1920, review.md says READY FOR THE CEO, and approvals.md names the file you watched.

## Troubleshooting

| Symptom | Fix |
|---|---|
| This computer cannot make H.264 video, so it is a WebM file | The video is saved as launch.webm. It plays in Chrome or Edge: drag it into a browser window. |
| A scene lasts from 1 to 15 seconds, or A video is at most 90 seconds long | The video tool refused and told Paco why. He normally corrects it himself. |
| The page could not be drawn. Make it simpler | A scene was too heavy. Say: use flat colours and one drawing per scene. |
| Text is cut off at the edge | Say: keep 120 px free at every edge and make no line longer than 18 characters. |
| The video has no sound | Check the laptop's volume first. Then ask Paco: does the video have a voice and music? The video tool tells him what it made. An app older than 4.27.0 makes silent videos: update it. If the answer says the voice could not be made, the computer has no voice installed: the video keeps its music. |
| Scene 2: its words take about 6.3 seconds to say | The voice-over line is too long for the scene. Paco normally shortens it himself. Or say: Vera, cut that line to eight words. |
| The answer stops halfway | A team run with a video uses many model calls. Making a website, a deck or a video takes up to 30 model calls in one answer. The free OpenRouter models allow 50 requests a day for an account without credit (https://openrouter.ai/docs/api/reference/limits), so use a paid model for Activities 2 to 5: your own Claude or OpenAI key, an OpenRouter account with credit, or the key your trainer gives the class. |

## Stretch challenge
Ask Paco for a 9-second version with three scenes for a story post, as launch-short.mp4. Does Remy's checklist still pass?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
