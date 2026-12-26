# Multi-Agent Simulators: human–AI collaboration you can watch

Three browser simulators for *Build a Human–AI Workforce with Autonomous AI Agents* (Topic 1 Scenario 3 and the Topic 3 group activity). Each one puts a **permanent team of named AI agents** on screen as robots. You send a request in a chat, the **coordinator agent** plans the work and briefs the team, every robot shows what it is doing right now, and **nothing goes out until you approve it**.

Open `index.html` (the hub) or go straight to a simulator.

| Simulator | Coordinator | Permanent team | What you get |
|---|---|---|---|
| [Social media marketing](social-media.html) | **Mia**, Coordinator | **Rafi** Topic Researcher · **Lin** LinkedIn Writer · **Farah** Facebook Writer · **Ivy** Instagram Writer · **Pixel** Image Creator | A research brief with claims to verify, three platform posts in realistic mock-ups, and one visual per platform. Pixel writes a JSON design spec that the page draws as SVG art. |
| [Customer support](customer-support.html) | **Tara**, Triage Coordinator | **Kai** Knowledge Base Agent (RAG over a 6-policy KB on screen) · **Omar** Orders & Billing (5-order mock database) · **Dex** Technical Support · **Joy** Tone & QA Reviewer | A triaged ticket, policy citations, an order check, a drafted reply with a QA checklist, and an escalation flag. Refunds above S$30 and angry customers always reach you. |
| [Animation studio](animation.html) | **Remy**, Director | **Quill** Scriptwriter · **Coco** Character Designer · **Sketch** Storyboard Artist · **Echo** Sound & Voice Designer · **Flip** Animator · **Splice** Editor | A script, a character sheet, storyboard frames, a sound plan and a scene list that **plays as a 20–25 second animated short** (play/pause, replay, scene jumps, captions, optional browser voice-over). |

The names in the social media team match Activity 4 of the course (Mia and her five specialists).

## What to point out in class

- **Hub and spoke.** Briefs and deliverables travel as packets along the wires, always through the coordinator.
- **Parallel and sequential work.** Lin, Farah and Ivy write at the same time; Pixel waits for all three. Coco, Sketch and Echo work together; Flip waits for Sketch and Coco.
- **Only the agents a job needs.** Tara skips specialists a ticket does not need (they turn grey: *Not needed*).
- **Human in the loop.** *Approve*, *Request changes* (only the affected agents redo their part, everyone else's work is kept) or *Reject*. The support team adds *Edit reply* and *Escalate to a human*.
- **Grounding.** Kai quotes the policy he used. Rafi lists the claims you must check before posting.

Robot states: idle (bobbing, blinking), briefed (glow), thinking (antenna pulse and "…"), working (laptop, typing arms, progress ring, spinning gear, speech bubble), handing off (packet on the wire), done (green tick, happy eyes), waiting for you (amber pulse). A live timestamped timeline and deliverable tabs sit under the stage. Speed: 0.5×, 1×, 2×. *Reset* starts again.

## Demo mode and Live mode

**Demo mode** (default) needs no key and works offline. The run is scripted, but the content is templated on whatever topic, ticket or pitch you type, so it reads like the real thing.

**Live mode** turns every agent into a real Claude call with your own Anthropic API key:

- The coordinator returns a JSON plan. If the JSON is broken, the page repairs what it can and otherwise falls back to the standard plan.
- Each specialist is a separate call made in dependency order. Agents that do not depend on each other run at the same time (`Promise.all`).
- *Request changes* asks the coordinator which agents the feedback affects, then re-runs only those.
- The header shows a running count of API calls and tokens in/out. A typical run is 6–9 short calls.
- Model: **`claude-haiku-5-5`** by default (fast and inexpensive, so a class of learners can run it many times). **`claude-sonnet-5-5`** is selectable in the key panel for richer writing. Requests use `output_config: {effort: "low"}` to keep each call quick.
- If a call fails, the coordinator explains why in plain words (wrong key, rate limit, model not available, no connection) and offers **Run it in Demo mode**.

### How the API key is handled

- You paste the key into the key box (hub page, or 🔑 Key in any simulator). It must start with `sk-ant-`. *Test* makes one tiny call to check it; *Clear* removes it.
- The key is stored only in this browser's `localStorage` under `haiw_anthropic_key`, shared by all three simulators.
- It is sent only to `https://api.anthropic.com/v1/messages`, with the headers `x-api-key`, `anthropic-version`, `content-type` and `anthropic-dangerous-direct-browser-access: true`. There is no other server.
- **Training use only.** Anyone using the same browser can read a key saved this way. On a shared or lab PC, use a short-lived key with a low spend limit and press *Clear* when you finish.

## Run it locally

No build step and no internet needed for Demo mode. ES modules need a web server (not `file://`):

```bash
cd simulators
python3 -m http.server 8765
# open http://127.0.0.1:8765/
```

It also runs as-is on GitHub Pages.

## Files

```
simulators/
  index.html               hub: three animated team cards, how it works, key box
  social-media.html        simulator 1
  customer-support.html    simulator 2
  animation.html           simulator 3
  assets/sim.css           layout, robot states, animations (course palette, reduced-motion aware)
  assets/robots.js         SVG robot and human avatars
  assets/engine.js         shared engine: chat, stage, scheduling, packets, timeline, tabs, HITL, Claude calls, key box
  assets/teams/social.js   team, demo content, post mock-ups, Pixel's SVG visuals
  assets/teams/support.js  team, knowledge base, orders table, triage, escalation
  assets/teams/animation.js team, demo film, SVG animation player, voice-over
  screens/*.png            1366×768 screenshots for the slides
```

Layout is built for a 1366×768 projector and stacks for phones. Animations respect `prefers-reduced-motion`.

© Tertiary Infotech Academy Pte Ltd
