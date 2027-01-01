"""
SINGLE SOURCE OF TRUTH for the "Build a Human-AI Workforce with Autonomous AI
Agents" courseware (v2.0 — Claude Code course design, use-case labs).

course_data.py (metadata, topics, schedule) + data_labs.py (the ten labs) +
mock_data.py (the Kopi Kaki Co. scenario files) drive the slide deck, Lesson
Plan, Learner Guide, labs/ folder, lab PDFs and the Lab Prompts page.
"""

# ------------------------------------------------------------------ metadata
TITLE        = "Build a Human-AI Workforce with Autonomous AI Agents"
SHORT_TITLE  = "Human-AI Workforce with Autonomous AI Agents"   # used in output filenames
COURSE_CODE  = "TGS-2024043854"
VERSION      = "v4.2"
VERSION_DATE = "2 January 2027"
ORG          = "Tertiary Infotech Academy Pte Ltd"
UEN          = "UEN: 201200696W"
TRAINER      = "Dr. Alfred Ang"
DAYS         = 2
REPO_URL     = "https://github.com/tertiarycourses/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents"
SIM_URL      = "https://tertiarycourses.github.io/TGS-2024043854-Build-a-Human-AI-Workforce-with-Autonomous-AI-Agents/simulators/"   # multi-agent simulators (public GitHub Page)
POLL_CODE    = "190243"
POLL_JOIN    = "https://alfredang.github.io/livepoll/?join=" + POLL_CODE
POLL_RESULTS = "https://alfredang.github.io/livepoll/?results=" + POLL_CODE
VOTE_CODE    = "217813"   # bonus premiere vote: Q1 best story, Q2 best video; Team A vs Team B (trainer adds teams live)
VOTE_JOIN    = "https://alfredang.github.io/livepoll/?join=" + VOTE_CODE
VOTE_RESULTS = "https://alfredang.github.io/livepoll/?results=" + VOTE_CODE
VOTE_Q1      = "Which micro-drama has the better story, in terms of hooks, escalation and twists?"
VOTE_Q2      = "Which micro-drama has the better video quality, with consistent characters and voice-over?"
COURSE_URL   = "https://www.tertiarycourses.com.sg/wsq-build-a-human-ai-workforce-with-autonomous-ai-agents.html"
SCENARIO     = "Kopi Kaki Co. — a fictional Singapore kopi startup you found, launching the Gula Melaka Cold Brew at its Tiong Bahru flagship on 1 Feb 2027 (#ShiokColdBrew)"

# ------------------------------------------------------------------ outcomes (from the Course Proposal / TSC ICT-TEM-4034-1.1)
LEARNING_OUTCOMES = [
    "LO1: Analyse AI (LLM-based) applications across a range of industries to identify their capabilities and limitations.",
    "LO2: Establish the relationship between AI algorithm/agent design and chatbot/agent efficiency.",
    "LO3: Evaluate and improve the effectiveness of AI (RAG and agent) applications in product development.",
]

# ------------------------------------------------------------------ topics
TOPICS = [
 dict(num=1,code="01",weighting="30%",title="Human–AI Collaboration & Always-On AI Agents",short="Landscape & Always-On",items=["Brief AI history and what agentic AI is", "Under the hood: the model in a harness, tools, skills and the agentic loop; humans decide", "Five collaboration scenarios, each tried on the spot: a Kopi Kaki New Year 2027 short made by Muse, then LahLah OPC with one shared agent, your own one-person company (PP Task 1), Kopi Kaki's teams of people and agents, and an A2A deal between two companies", "Inside Scenario 1, the Big Six always-on agents: Meta Muse, OpenAI Dots, Claude Duet, Gemini Spark, Grok Bot and Manus Cue", "Where this is heading, animated: agents take the routine, one person runs a company of agents, agents carry staff passes, policies become code", "Business use cases and AI for Science", "Activity 1 · Meta Muse checks your schedule and drafts your email"]),
 dict(num=2,code="02",weighting="35%",title="LahLah OPC Agent — Your First AI Employee: Model, Soul, Tools, Skills, Memory & Channels",short="LahLah OPC Agent",items=["LahLah OPC from top to bottom: every menu explained on Kopi Kaki Co.", "One AI agent, part by part: make Mia yours, from her name to her system prompt", "Her model: your own API key, or a subscription in the trainer demo", "Her tools, skills, knowledge base, memory and Telegram channel", "Activity 2 · One agent + a UX skill build the Kopi Kaki website and open it in your browser (PP Task 2)", "Activity 3 · One agent + the slides tool and a deck skill build the Kopi Kaki PPT (PP Task 2)"]),
 dict(num=3,code="03",weighting="35%",title="LahLah OPC Teams — Group Chats, Kanban & Scheduled Jobs for Marketing and Video",short="LahLah OPC Teams",items=["Multiple agents: hub-and-spoke, task decomposition and subagents", "Four ways an AI team fails: wrong split, misread intent, wrong agent, wrong context", "Group activity: three multi-agent simulators, then a live poll", "Activity 4 · Six agents write the posts and draw a picture for each (PP Task 3)", "Activity 5 · The video team researches, scripts, renders and audits the launch video (PP Task 3)", "Activity 6 · A scheduled job drafts next week’s posts, behind your approval", "Five principles of AI security"]),
]
BONUS = dict(num=4,code="B",title="Bonus (optional) — Micro-Drama: a 4 to 7 Episode Series with Meta Muse",short="Bonus · Micro-drama",items=["Every episode: hook, build-up, twist", "Storyboard: the series in one table", "Character set: one face, every clip", "One video prompt per episode", "Demo: Uncle Tan's biggest dream", "Story B: film a job changing hands", "Premiere: two votes, live"])
DAY_THEMES = {1:"Human–AI overview → five collaboration scenarios tried on the spot → always-on assistant → one LahLah OPC agent made yours: model, soul, tools, skills, memory and a channel (Activities 1–3)",2:"LahLah OPC teams: a group chat for the launch posts, a video team and a scheduled job (Activities 4–6), AI security, optional micro-drama bonus (Meta Muse), then assessment"}
CONTACT_TIME_NOTE = "9:30 am–6:30 pm both days. 16 scheduled course hours excluding lunch include 13 hours instruction/practice, 1 hour tea breaks and 2 hours assessment. Tea is included in the scheduled LU allocations; this is not a claim of 14 net instructional hours."

# ------------------------------------------------------------------ learning units (approved CP TPG-2024060313, TSC ICT-TEM-4034-1.1)
# LU durations and K/A are fixed by the CP: LU1 5 h, LU2 5 h, LU3 4 h (+ 2 h assessment) = 16 h.
LUS = [
    dict(lu="LU1", hours=5, codes=["K1", "K6", "A1", "A3"], lo=0,
         title="Foundations of autonomous AI agents and single-agent LLM applications",
         covers="Topic 1 history, harness, five collaboration scenarios, each with a short activity (Muse short; LahLah OPC with one shared agent, the learner’s own one-person company, mixed teams, an A2A deal) and the Big Six always-on agents + Activity 1 always-on assistant + Topic 2 Part A: every menu of LahLah OPC explained on Kopi Kaki Co., what an AI agent is, then one LahLah OPC agent made yours: name, avatar, model (API key or subscription), soul.md and system prompt"),
    dict(lu="LU2", hours=5, codes=["K4", "K5", "A2", "A6"], lo=1,
         title="Agent and multi-agent design for efficiency, with humans in the loop",
         covers="Topic 2 Parts B–C: tools vs skills, skills from skills.sh, the knowledge base, memory.md and the shared Company Memory, learning from its work, a Telegram channel, the company folder in chat + Activities 2–3 (single-agent website and PPT) + Topic 3 multi-agent design, four failure modes, the simulator group activity, group chats + Activity 4 social media team"),
    dict(lu="LU3", hours=4, codes=["K2", "K3", "A4", "A5"], lo=2,
         title="Evaluate and improve the effectiveness of an AI-agent workforce in product development",
         covers="Activity 5 video team (researcher source checks, independent review and human approval), Activity 6 scheduled content job, five principles of AI security, evaluation metrics and the optional micro-drama bonus (Meta Muse)"),
]

# ------------------------------------------------------------------ schedule (9:30–18:30, 8 training hours/day)
# (start, end, minutes, kind, text, LU)  kind: admin/topic/activity/lab/break/lunch/assess/recap
SCHEDULE = {
 1: [
  ("9:30", "9:50", 20, "admin", "Welcome, attendance, outcomes and official SWDA AI subscription redemption steps", "LU1"),
  ("9:50", "10:15", 25, "topic", "Topic 1 (Part A) — AI history (rule-based, machine learning, neural networks, LLM); OpenClaw to hosted agents; what agentic AI is; under the hood (brain-and-body analogy, the agentic loop); humans decide; assistant vs digital worker", "LU1"),
  ("10:15", "10:55", 40, "activity", "Scenario 1, one human and one agent — the Big Six always-on agents compared, then one briefing slide each with a setup video: Meta Muse, OpenAI Dots, Claude Duet, Gemini Spark, Grok Bot, Manus Cue (20 min); activity: Meta Muse films the Kopi Kaki New Year 2027 short and emails it through a connected Gmail (20 min)", "LU1"),
  ("10:55", "11:10", 15, "break", "Tea break (included in scheduled LU time)", "LU1"),
  ("11:10", "12:00", 50, "activity", "Scenarios 2 and 3 — many humans, one agent: install LahLah OPC, open Kopi Kaki Co. and let three people share Mia, the chief of staff (steps A to E, 20 min), then the scenario slides and an animated look at the agents in our own office (5 min); one human, many agents: the trainer demonstrates Kopi Kaki Co. in LahLah OPC, then each learner sets up a one-person company with its org chart, describes it and presents it (steps F to J, 25 min; PP Task 1)", "LU1"),
  ("12:00", "12:40", 40, "activity", "Scenarios 4 and 5 — many humans, many agents: a fourth person joins Kopi Kaki in LahLah OPC, then a Hub & Spoke team, a Kanban board, a project and task, and a scheduled job that becomes a workflow (steps K to O, 20 min); inter-company: an A2A deal between a buyer’s agent and Kopi Kaki’s agent, signed by a person on each side (steps P to S, 10 min); introducing the two scenarios and sharing answers (10 min)", "LU1"),
  ("12:40", "12:55", 15, "topic", "Topic 1 (Part B) — business use cases, AI for Science, humanoid elderly care; where this is heading, in four animated visuals (agents take the routine, the AI-native one-person company, agent identity and access, policies as code)", "LU1"),
  ("12:55", "13:25", 30, "lab", "Lab 1: Activity 1 — 1A add Google Calendar to Meta Muse; 1B speak prompts with Wispr Flow; Kopi Kaki schedule check and email draft", "LU1"),
  ("13:25", "13:30", 5, "activity", "Activity 1 checkpoint and results review — source accuracy, approval controls, limits and actual stop state", "LU1"),
  ("13:30", "14:30", 60, "lunch", "Lunch break", ""),
  ("14:30", "15:30", 60, "topic", "Topic 2 (Part A) — a guided tour of LahLah OPC on Kopi Kaki Co.: Company → CEO → AI agents → teams, projects → tasks → routines, connectors, skills and channels (25 min, about 50 seconds a page with the app open); then Setup lab part 1 (35 min, with the slides on what an AI agent is and the eleven things you can set shown at the step they explain): open Mia’s file in LahLah OPC and set her name and avatar, model (API key; subscriptions in the trainer demo), soul.md and system prompt", "LU1"),
  ("15:30", "16:00", 30, "topic", "Topic 2 (Part B) — tools vs skills; Setup lab part 2: Mia’s tools, skills from the library and from skills.sh, and her knowledge base", "LU2"),
  ("16:00", "16:15", 15, "break", "Tea break (included in scheduled LU time)", "LU2"),
  ("16:15", "16:45", 30, "topic", "Topic 2 (Part C) — memory and reach; Setup lab part 3: Mia’s memory.md, the Company Memory every agent shares, learning from her own work, a Telegram channel, and a chat with the company folder attached", "LU2"),
  ("16:45", "17:30", 45, "lab", "Lab 2: Activity 2 — single agent: Mia adds a UX skill from skills.sh, builds the Kopi Kaki website and opens it in your browser (PP Task 2, screenshot A)", "LU2"),
  ("17:30", "18:15", 45, "lab", "Lab 3: Activity 3 — single agent: the slides tool + a deck skill build a professional Kopi Kaki PPT, opened from the chat (PP Task 2, screenshot B)", "LU2"),
  ("18:15", "18:30", 15, "recap", "Day 1 recap, Q&A and PM digital attendance", "LU2"),
 ],
 2: [
  ("9:30", "9:45", 15, "recap", "Day 1 recap and AM attendance", "LU2"),
  ("9:45", "10:10", 25, "topic", "Topic 3 (Part A) — introduction to multiple agents (each with its own tools, skills, model, instructions and context window); hub-and-spoke, task decomposition and subagents; four ways a multi-agent team fails (wrong split, misread intent, wrong assignment, wrong context)", "LU2"),
  ("10:10", "10:40", 30, "activity", "Group activity — trainer demo of the social media simulator, then three groups run the social media, customer support and animation simulators, spot the failure points and report back; live poll on human–AI teams by the end of 2027", "LU2"),
  ("10:40", "11:30", 50, "lab", "Lab 4: Activity 4 — a group chat of six LahLah OPC agents (a lead, a researcher, LinkedIn, Facebook and Instagram writers, an image creator) writes the launch posts and draws a picture for each; you approve each (PP Task 3, screenshot A)", "LU2"),
  ("11:30", "11:45", 15, "break", "Tea break (included in scheduled LU time)", "LU3"),
  ("11:45", "12:30", 45, "lab", "Lab 5: Activity 5A — the video team in one chat, with its Kanban board as the plan; researcher source checks and script", "LU3"),
  ("12:30", "13:30", 60, "lunch", "Lunch break", ""),
  ("13:30", "14:35", 65, "lab", "Lab 5: Activity 5B — the team renders the launch video, an independent agent audits it, and you approve the exact file (PP Task 3, screenshot B)", "LU3"),
  ("14:35", "15:00", 25, "lab", "Lab 6: Activity 6 — a scheduled job drafts next week’s social posts into CEO Update; you approve before anything is used", "LU3"),
  ("15:00", "15:15", 15, "break", "Tea break (included in scheduled LU time)", "LU3"),
  ("15:15", "15:40", 25, "topic", "Topic 3 (Part B) — five principles of AI security; RAG vs a standard LLM; four metrics to evaluate and improve the team", "LU3"),
  ("15:40", "16:00", 20, "topic", "Bonus (optional) — micro-drama with Meta Muse: hook, build-up and twist; storyboard, character set and episode prompts; trainer demo of the old man's biggest dream; Story B, a job redesign on film; premiere vote on best story and best video (live poll) (filming self-paced after class)", "LU3"),
  ("16:00", "16:15", 15, "recap", "Course recap, practice questions and Q&A", "LU3"),
  ("16:15", "16:30", 15, "assess", "Briefing for Assessment", "LU3"),
  ("16:30", "17:30", 60, "assess", "Written Assessment (WA) — 1 hour, open book; TRAQOM survey and assessment attendance first", "ASSESS"),
  ("17:30", "18:30", 60, "assess", "Practical Performance (PP) — 1 hour, open book; submit answers on the LMS and take PM attendance", "ASSESS"),
 ],
}

ASSESSMENT = dict(
    written="Written Assessment (WA) — Short-Answer Questions (SAQ), 1 hour, open book.",
    practical="Practical Performance (PP) — three tasks plus written analysis, 1 hour, open book. Task 1: ONE screenshot of the learner’s own LahLah OPC org chart, with a description of what their OPC does (Scenario 3 Activity). Task 2: TWO screenshots — the website and the professional PPT a single LahLah OPC agent made (Activities 2 and 3). Task 3: TWO screenshots — the social media post and the video the LahLah OPC teams made (Activities 4 and 5).",
    note="A minimum of 75% attendance is required to be eligible for assessment and funding.",
)
