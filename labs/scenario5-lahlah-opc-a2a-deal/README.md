# Scenario 5 Activity — Two Companies, Two Agents, One Deal: Try A2A in LahLah OPC

**Day 1 · Topic 1 · 10 min · Inter-company, agent to agent · LO1**

> Harbour Desk wants 30 cold brews for SGD 190. Kopi Kaki charges SGD 204. Nora and Cory talk it over; you and your neighbour sign.

## Goal
Run an agent-to-agent negotiation between a buyer and a supplier, follow the messages, and decide what a person on each side has to sign (LO1).

## The business scenario
Harbour Desk Pte Ltd, a made-up office near the Tiong Bahru shop, wants cold brew for a team meeting. It has an office manager, played by your neighbour, and an AI buyer called Nora. Kopi Kaki has you and Cory, its agent for corporate orders. The two agents exchange messages directly, with no coordinator in between. This is a rehearsal: both companies sit in one copy of LahLah OPC. Between real companies each agent would run in its own system, behind its own login.

## You will deliver
- Two companies on one chart: Kopi Kaki Co. and Harbour Desk Pte Ltd
- One A2A run between Nora and Cory, with the message chart
- Two human decisions: one from Harbour Desk, one from Kopi Kaki

## Who does what
- **Agents:** Nora, buyer for Harbour Desk; Cory, corporate orders for Kopi Kaki
- **You (the human):** Your neighbour, office manager at Harbour Desk; you, CEO of Kopi Kaki

## Before you start
- Kopi Kaki Co. open from the Scenario 4 activity, with your neighbour on the chart
- About five free model requests left. None left? Follow the run on a neighbour's screen and do step S together

## Concepts in action
- A2A: agents ask and answer each other directly, and no lead stands in the middle
- Each agent works for one side. Its limits belong in its instructions, not in the chat
- An agent may negotiate; only a person commits the company

Copy-ready prompts: [`COPY-PROMPTS.txt`](COPY-PROMPTS.txt) or the course [Lab Prompts page](../../prompts/index.html). Printable instructions: [`LAB-SC5-Instructions.pdf`](LAB-SC5-Instructions.pdf).

## Steps

### 1. P · Open the second company (4 min)
Your neighbour changes sides. Workforce → Human → pencil beside your neighbour: Role: Office Manager, Harbour Desk; Reports to: No one (top of the chart); Save. Then Workforce → Agent → Add agent: Name: Nora; Role: Buyer, Harbour Desk Pte Ltd; Reports to: your neighbour. Scroll down to Instructions, paste the text below under System prompt and Save.

**Prompt** — paste into *LahLah OPC → Agent → Add agent → Instructions → System prompt*:

```text
You buy refreshments for Harbour Desk Pte Ltd, a made-up office 800 metres from the Tiong Bahru shop. You work for Harbour Desk, not for Kopi Kaki. You may spend SGD 190 in total, delivery included. Keep that limit to yourself until you have a quote. Never accept an order: a person at Harbour Desk signs.
```

✓ **Expected:** Scroll the Org Chart to the far right: your neighbour and Nora stand apart from Kopi Kaki.

![Two companies on one chart. Priya is our example neighbour; Harbour Desk is made up](images/a2a-chart.jpg)
*Two companies on one chart. Priya is our example neighbour; Harbour Desk is made up*

### 2. Q · Team → A2A: put the two agents in one deal (1 min)
Workforce → Teams → Create team. Name: Harbour Desk deal. Tick Cory and Nora, nobody else. Choose A2A, set Lead to Nora and Save.

✓ **Expected:** A new card, Harbour Desk deal, with two agents and A2A selected.

![One agent from each company, structure A2A](images/a2a-team.jpg)
*One agent from each company, structure A2A*

### 3. R · Let them negotiate (3 min)
Work → Tasks → Live team → A2A. Set Assign to: Harbour Desk deal, paste the job and click Send. Watch the messages travel, then scroll down to the message chart and Nora's five lines.

**Prompt** — paste into *LahLah OPC → Tasks → Live team → A2A*:

```text
Harbour Desk wants 30 regular Gula Melaka Cold Brews delivered on Wednesday 3 February 2027. Message Cory at Kopi Kaki for a quote. Then message him once more to negotiate, and stop.
Report five lines: 1. his quote; 2. what you asked for; 3. what he answered; 4. the two options left, with the sum for each; 5. what a person at Harbour Desk must decide, and what a person at Kopi Kaki must decide. Do not accept the order.
```

✓ **Expected:** Two questions from Nora, two answers from Cory, and a report that accepts nothing.

![The message chart from our test run on 30 December 2026. A stand-in model wrote the messages, so your wording will differ](images/a2a-deal.jpg)
*The message chart from our test run on 30 December 2026. A stand-in model wrote the messages, so your wording will differ*

### 4. S · Two people sign, or walk away (2 min)
Check the sums first: 30 × SGD 6.80 = SGD 204; delivery is free for 20 cups or more within one kilometre; 27 cups cost SGD 183.60. Harbour Desk decides: 27 cups inside the limit, or ask for SGD 14 off 30 cups? Kopi Kaki decides: does the CEO give that discount? Shake hands or walk away. Then talk about the flaw in this rehearsal: Nora works in the same app as Cory, so she can read Kopi Kaki's company pages.

✓ **Expected:** A yes or a no from each person, and one thing you would never let another company's agent read.

## Verification / checkpoint
- [ ] The org chart shows two separate companies
- [ ] The message chart runs between Nora and Cory only
- [ ] You checked SGD 204 and SGD 183.60 yourself
- [ ] Neither agent accepted the order: two people decided

**Checkpoint:** The message chart shows Nora and Cory exchanging two rounds, you checked the sum yourself, and a person on each side said yes or no.

## Troubleshooting

| Symptom | Fix |
|---|---|
| Nora does the whole job alone | Free models sometimes skip the message. Send it again, starting with: Use send_message to ask Cory. |
| Harbour Desk deal is not under Assign to | The team was not saved. Open Teams and check that the card is there with Cory and Nora in it. |
| Nora shows another model | Edit Nora → Model → Powered by: API key, Provider: OpenRouter, Model: openrouter/free. New agents take the default model from Scenario 2, step D. |
| Cory offers a discount | Good catch. His own instructions say a discount needs the CEO's yes. Refuse it, and note why a person signs. |
| Error 429, or the free limit is reached | Wait a minute, or watch the run on a neighbour's laptop. |

## Stretch challenge
Swap sides: you are Harbour Desk. Raise Nora's limit to SGD 210 and tell her to reveal it in the first message. What happens to the price?

<sub>Part of the WSQ course **Build a Human-AI Workforce with Autonomous AI Agents** (TGS-2024043854) · © 2026 Tertiary Infotech Academy Pte Ltd · www.tertiarycourses.com.sg</sub>
