# Group Activity — Multi-Agent Simulators: Three Teams, Three Groups

**Day 2 · Topic 3 · 30 min · A coordinator and named specialists; you approve · LO2**

> Watch a coordinator split one request, hand it to named specialists and bring it back for your approval. Then catch the moment it could go wrong.

## Goal
Observe how a coordinator agent decomposes a request, routes work to specialist agents and returns it for human approval, and spot the four multi-agent failure points in a running team (LO2).

## The business scenario
You are the founder-CEO of Kopi Kaki Co., a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 Feb 2027 with the Gula Melaka Cold Brew (SGD 6.80, #ShiokColdBrew); until then you sell at weekend pop-ups and take app pre-orders. Your team is two baristas — and the AI agents you set up in this course. Before your six-agent social team goes to work in Activity 4, you watch three permanent agent teams work in a browser simulator: a social media marketing team, a customer support desk and an animation studio. The trainer runs the social media team first; then the class splits into three groups, one team each, and every group reports where its coordinator could fail.

## You will deliver
- One run of your group's simulator to the approval step (demo mode is enough)
- A screenshot of your team mid-run, with two or more robots working at once
- notes.md: the coordinator, the specialists, who worked in parallel, where you approved, and one place the team could fail
- A one-minute report-back to the class

## Who does what
- **Agents:** 3 permanent teams, each run by a coordinator: Mia's social team, Tara's support desk, Remy's animation studio
- **You (the human):** You send the request, approve, ask for changes or reject; your group names the riskiest hand-off

## Before you start
- A laptop browser (Chrome, Edge or Safari); nothing to install
- Your group: about a third of the class. Group 1 social media, Group 2 customer support, Group 3 animation
- Optional, for live mode: your own Anthropic API key from console.anthropic.com (pay-as-you-go)

## Concepts in action
- Coordinator (hub) and specialists (spokes): one plan, many hand-offs
- Permanent team: the same named agents, roles and rules on every request
- Parallel where jobs are independent, in sequence where one needs another's output
- The four failure points: wrong split, misread intent, wrong assignment, wrong context

## Lab files (`data/`)

| File | What it is |
|---|---|
| [`assets/brand-palette.png`](data/assets/brand-palette.png) | Brand image asset |
| [`assets/cold-brew-product-card.png`](data/assets/cold-brew-product-card.png) | Brand image asset |
| [`assets/kopi-kaki-logo.png`](data/assets/kopi-kaki-logo.png) | Brand image asset |
| [`simulators.md`](data/simulators.md) | The three simulator teams, links and the four failure points |

_All company data in this lab (Kopi Kaki Co., people, reviews, comments, metrics, competitors) is fictional and generated for training._

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-GA-Instructions.pdf`](LAB-GA-Instructions.pdf).

## Steps

### 1. Watch the trainer demo: the social media team (5 min)
The trainer opens https://tertiarycourses.github.io/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents/simulators/social-media.html and sends the request below. Watch Mia (coordinator) hand the topic to Rafi (research), then Lin, Farah and Ivy write the LinkedIn, Facebook and Instagram posts in parallel while Pixel designs the visuals. Each robot's status chip shows Working, Done or Waiting for you.

**Prompt** — paste into *Social Media Team simulator · chat box*:

```text
Launch of Kopi Kaki's Gula Melaka Cold Brew
```

✓ **Expected:** Three platform mock-ups, research notes with sources, then Approve / Request changes / Reject.

### 2. Open your group's simulator (2 min)
Scan the QR code on the slide or open https://tertiarycourses.github.io/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents/simulators/ and pick your group's card. Demo mode is on by default: it needs no key and works on slow Wi-Fi. Every robot is one agent with a name, a role and its own rules; the coordinator is the hub.

### 3. All three groups run now (10 min) · Group 1: social media marketing team
Run Mia's team on your own angle: change the audience (students, tourists, families) and compare the three posts with the demo run.

**Prompt** — paste into *Social Media Team simulator · chat box*:

```text
Launch of Kopi Kaki's Gula Melaka Cold Brew for [students / tourists / families]
```

✓ **Expected:** Three platform posts with visuals, waiting for your decision. Look for what is missing: no price and no opening date, because nobody told the team.

### 4. At the same time · Group 2: customer support team
Tara the triage coordinator routes the ticket; Kai, the knowledge-base agent, finds the policy (a small RAG search you can see); the specialists draft; Joy checks the tone; a refund or an angry customer comes to you.

**Prompt** — paste into *Customer Support Team simulator · chat box*:

```text
Hi, I pre-ordered 3 Gula Melaka Cold Brews on the app for pick-up at Tiong Bahru on 1 Feb but I was charged twice. Can I get a refund for the extra charge?
```

✓ **Expected:** A drafted reply, the routing decision, the policy it cites and the priority; you Approve, Edit or Escalate.

### 5. At the same time · Group 3: animation studio team
Remy the director hands your idea to Quill (script), Sketch (storyboard), Coco (characters), Echo (sound), Flip (animation) and Splice (editing). When they finish, the short plays in the page.

**Prompt** — paste into *Animation Studio simulator · chat box*:

```text
A robot barista learns to make the perfect Gula Melaka Cold Brew
```

✓ **Expected:** A script, storyboard panels, a character sheet, then the animated short with captions (play, pause, replay).

### 6. Spot the failure point (5 min)
As a group, write notes.md: the coordinator, the specialists, who worked in parallel and where you approved. Then pick ONE of the four failure modes (wrong split, misread intent, wrong assignment, wrong context) that could hit your team on a real job, and the guard that would catch it.

✓ **Expected:** notes.md with one named failure point and one guard.

### 7. Report back (3 min, one per group)
One speaker per group: what the team did, the riskiest hand-off you saw, and the guard you would add.

### 8. Vote in the live poll (5 min)
Scan the QR code on the poll slide with your phone: will humans and AI agents work as one team in your workplace by the end of 2027? Vote, then tell the person beside you why.

## Verification / checkpoint
- [ ] Your group's simulator ran to the approval step
- [ ] You captured the team mid-run with two or more robots working
- [ ] notes.md names the coordinator, the parallel agents, the human decision, one failure point and its guard

**Checkpoint:** Each group ran its simulator to the approval step, can name the coordinator and the parallel agents, and named one realistic failure point and its guard.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Nothing moves | Press Reset, then send the request again. Demo mode needs no key. |
| Live mode says the key is invalid | Check it starts with sk-ant- and has credit at console.anthropic.com; or switch back to Demo. |
| Too many requests (429) | Wait a minute or use Demo mode; a classroom sharing one key hits the rate limit fast. |
| The page looks cramped | Zoom the browser to 90% or use a laptop screen, not a phone. |

## Stretch challenge
Design a fourth permanent team for your own department: name the coordinator and three specialists, what each one owns, and the one decision that always comes back to you.

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2026 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
