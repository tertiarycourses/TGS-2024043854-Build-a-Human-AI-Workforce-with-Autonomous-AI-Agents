# Lab 4 — Activity 4 — Your Social Media Team: a Hub & Spoke of Six Agents

**Day 2 · Topic 3 · 50 min · Hub & Spoke: one lead, five agents · LO2**

> You write to one agent, Sasha. She is the hub: work goes out to five spokes and comes back to her. Rafi researches, three writers write, Pixel draws a picture for each post, and you watch every hand-off light up. You approve every post.

## Goal
Form a Hub & Spoke team of agents with different roles, souls and skills, coordinate it through a lead with a human approval step, and compare its output and effort with a single agent (LO2; PP Task 3).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. The launch needs a post for LinkedIn, one for Facebook and one for Instagram, each in a different voice and each with its own picture. One agent would write three posts that sound the same.

## You will deliver
- A group chat, Kopi Social Team, with Sasha as lead and Rafi, Lin, Farah, Ivy and Pixel
- outputs/social/research.md, linkedin.md, facebook.md and instagram.md
- outputs/social/linkedin-post.png, facebook-post.png and instagram-post.png: one picture for each post, in that network's size
- outputs/social/preview.html: the three posts as a follower would see them, opened in your browser
- outputs/social/approval-log.md: APPROVE, EDIT or REJECT for each post
- PP Task 3, screenshot A: your social media post, picture and caption

## Who does what
- **Agents:** Sasha (lead), Rafi (research), Lin, Farah and Ivy (writers), Pixel (pictures)
- **You (the human):** Form the team, post the brief, decide on every post. Nothing is posted

## Before you start
- LahLah OPC 4.34.0 or newer with Kopi Kaki Co. open, and the kopi-kaki folder on your Desktop
- Topics 2 and 3 run on an OpenAI subscription: your paid ChatGPT plan, through OpenAI's own program Codex (Topic 2 Setup, step 3). The agents' work counts towards your plan's usage limits. Without a paid plan, use an API key with credit: your own, or the one your trainer gives the class. The free OpenRouter models allow 50 requests a day (https://openrouter.ai/docs/api/reference/limits), which one activity can use up
- Copy this lab's data folder into your Desktop/kopi-kaki folder. Keep the files that are already there

## Concepts in action
- Hub & Spoke: your message goes to the lead, the hub, who hands parts to the others, the spokes, and writes one answer. A group chat you make in AI assistant is saved as such a team
- Work → Tasks → Live team draws it: a dashed orange line while an agent works, a green line when its answer is back
- Every agent that worked answers in a bubble of its own, so you see who said what
- Each agent keeps its own soul, skills, model and memory. The company handbook is the one thing they all share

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
| [`social-comments.csv`](data/social-comments.csv) | 20 social comments incl. complaints, legal, PII, spam |
| [`assets/brand-palette.png`](data/assets/brand-palette.png) | Brand image asset |
| [`assets/cold-brew-product-card.png`](data/assets/cold-brew-product-card.png) | Brand image asset |
| [`assets/kopi-kaki-logo.png`](data/assets/kopi-kaki-logo.png) | Brand image asset |
| [`souls/ivy.soul.md`](data/souls/ivy.soul.md) | A soul.md for one agent: Import soul.md… in its editor |
| [`souls/pixel.soul.md`](data/souls/pixel.soul.md) | A soul.md for one agent: Import soul.md… in its editor |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-04-Instructions.pdf`](LAB-04-Instructions.pdf).

## Steps

### 1 · Meet the six, and make two of them different (8 min)
Open Workforce → Teams → Social media marketing: Sasha leads Rafi, Lin, Farah, Ivy and Pixel. Now open Workforce → Agent and edit two of them the way you set up Mia yesterday. Ivy: press Import soul.md… and choose souls/ivy.soul.md. Pixel: import souls/pixel.soul.md, and under Tools & Skills switch on kopi-brand-voice. If you have a stronger model, give it to Sasha, the lead, and leave the writers on a cheaper one.

✓ **Expected:** Ivy and Pixel each have a soul of their own, and their cards may show different models.

### 2 · Form the group chat (5 min)
Open AI assistant. Open the menu at the top that says who answers. Below the agents and the teams, choose New group chat…. Name: Kopi Social Team. Tick Sasha first, then Rafi, Lin, Farah, Ivy and Pixel. Lead: Sasha. Press Start chat. The panel now says Team: Kopi Social Team. Attach your kopi-kaki folder with + → Folder….

**Prompt** — paste into *LahLah OPC → AI assistant → New group chat… → Kopi Social Team, with the kopi-kaki folder attached*:

```text
Team, one line each: your job on the launch, and the one file in the attached folder you will read first.
```

✓ **Expected:** A bubble for each agent with its avatar and name, then Sasha's answer. Workforce → Teams now lists Kopi Social Team.

![AI assistant → New group chat…. Tick the agents, choose the lead, press Start chat](images/group-new.jpg)
*AI assistant → New group chat…. Tick the agents, choose the lead, press Start chat*

### 3 · Post the brief and watch the hub at work (14 min)
Open Work → Tasks → Live team first and keep it beside the chat. Then send one message: it briefs the team. Sasha stands in the centre. The line to Rafi turns orange first, then the lines to the three writers; each turns green when the answer is back. The bubble beside an agent says what it is doing.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Kopi Social Team*:

```text
Team, we launch Gula Melaka Cold Brew on 1 February 2027. Work in the attached kopi-kaki folder and follow brand-guide.md and compliance-rules.md.
Sasha, run it in this order:
1. Rafi researches first: outputs/social/research.md with three launch angles, the three things tasters liked most (with review IDs from customer-reviews.csv) and five facts, each with its file.
2. Then Lin, Farah and Ivy each write one post from Rafi's research: outputs/social/linkedin.md (120 to 180 words, founder's voice), outputs/social/facebook.md (60 to 100 words, for neighbours near Tiong Bahru) and outputs/social/instagram.md (a first line that stops the scroll, 40 to 80 words, 5 to 8 hashtags with #ShiokColdBrew).
3. Nobody posts anything. End with one table: post, writer, word count, the decision you need from me.
```

✓ **Expected:** Green lines from the agents that worked, Sasha's table in the chat, and chips for the saved files. Our own run took under five minutes.

![Work → Tasks → Live team. Every spoke has answered Sasha, and the chat holds her table and the files](images/hub-done.jpg)
*Work → Tasks → Live team. Every spoke has answered Sasha, and the chat holds her table and the files*

### 4 · Pixel draws a picture for each post (10 min)
Each network wants its own shape: LinkedIn and Facebook are wide, Instagram is tall. The picture tool draws a page on your computer and saves it as a PNG. No picture service is called, and no picture leaves your laptop.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Kopi Social Team, same chat*:

```text
Pixel, draw one picture for each post with the picture tool, all saved in outputs/social/: linkedin-post.png (1200 by 627 pixels), facebook-post.png (1200 by 630 pixels) and instagram-post.png (1080 by 1350 pixels).
Each picture: Kopi Kaki colours from brand-guide.md, the logo from assets/kopi-kaki-logo.png, a glass of iced cold brew drawn in CSS or SVG, and the first line of that network's post in large letters. Under it: Gula Melaka Cold Brew · SGD 6.80 · from 1 February 2027 · Tiong Bahru. Small, at the bottom: Made with AI, and on the Instagram picture #ShiokColdBrew as well. No people, no other brands, no health claim.
Then make one page, outputs/social/preview.html, that shows the three posts as a follower would see them: under the headings LinkedIn, Facebook and Instagram, each picture with its writer's text beside it. Open that page for me.
```

✓ **Expected:** Three pictures appear under the answer, and preview.html opens in your browser: LinkedIn, Facebook and Instagram, each picture beside its text.

### 5 · Review like the founder: APPROVE, EDIT or REJECT (7 min)
Open the three posts from their chips. Check each against brand-guide.md and compliance-rules.md: SGD 6.80, 1 February 2027, no health or halal claim, no other brand. Send one back.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Kopi Social Team, same chat*:

```text
My decisions:
- LinkedIn: APPROVE
- Facebook: EDIT. Farah, put the opening date in the first line, cut the post to 80 words, and save it over outputs/social/facebook.md
- Instagram: APPROVE, picture included
Sasha, when Farah is done, write outputs/social/approval-log.md: each post, my decision, today's date and my reason. Nobody posts anything.
```

✓ **Expected:** Farah's post is shorter, and approval-log.md records three decisions with your reasons.

### 6 · Capture PP Task 3, screenshot A (3 min)
Take ONE readable screenshot of your social media post in preview.html: the picture and its caption. One post is enough; all three in one screenshot is better if you can still read them. The Facebook part shows the wording from before your edit: ask Pixel to make it again, or use another post. Save it as outputs/social/pp-task3-post.png. Then see where a post would go. Type: Sasha, open linkedin.com for me in the browser. A box asks Sasha wants to open www.linkedin.com: press Open page. You post nothing in class.

✓ **Expected:** One screenshot of your own post, saved, and LinkedIn open in your browser.

### 7 · Reflect: a team or one agent? (3 min)
Ask the lead, then decide whether you agree.

**Prompt** — paste into *LahLah OPC → AI assistant → Team: Kopi Social Team, same chat*:

```text
Compare this group chat with Mia working alone yesterday: time to the first draft, how different the three posts sound, the number of my edits, and the cost of coordination. Give me five rows in a table and one recommendation: when should Kopi Kaki use a team, and when one agent?
```

✓ **Expected:** A five-row table and one recommendation.

## Verification / checkpoint
- [ ] Workforce → Teams lists Kopi Social Team as Hub & Spoke, with Sasha as lead
- [ ] The chat shows separate bubbles for the agents that worked
- [ ] outputs/social holds research.md, three posts, three pictures, preview.html and approval-log.md
- [ ] No post contains a health or halal claim
- [ ] Your screenshot shows your own post

**Checkpoint:** The group chat shows a bubble for each agent that worked, four files, three pictures and preview.html are in outputs/social, and approval-log.md holds your three decisions.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Choose at least two agents | A group chat needs two ticked agents or more. |
| Only Sasha answers | The lead did the work alone. Say: hand step 1 to Rafi and step 2 to Lin, Farah and Ivy, and do not write the posts yourself. |
| A page cannot load anything from the web | Pixel tried to use a picture from the internet. Say: draw it with CSS or SVG, and use the logo from the attached folder. |
| A picture is blank or the text is cut off | Ask: make the headline at most six words, 96 px high, and keep 80 px free at every edge. Then draw that picture again. |
| Pixel asks you to attach the folder | You chose the team in the menu again: that opens a new chat without attachments. Press + → Folder…, choose kopi-kaki and send the prompt again. |
| Only one picture was drawn | Say: Pixel, draw the other two as well, linkedin-post.png and facebook-post.png, then make preview.html again. |
| No box asks to open the page | Only the agent you write to can open a page, and only an https address. In a group chat that is the lead: write to Sasha. |
| The answer stops halfway | Six agents use many model calls. Your plan's usage limit is reached, or a weak model ran out of steps. Wait for the limit to reset, or switch to an API key: Company → AI Providers, press its card, paste the key, choose a model, then Use for all 16 AI agents… Or ask for one post at a time. |

## Stretch challenge
Make a second group chat with Lin as lead and only Rafi and Ivy in it. Give it the same brief. What changed when the lead changed?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2027 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
