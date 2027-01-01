# -*- coding: utf-8 -*-
"""v4.0 (owner request, 31 Dec 2026): Topics 2 and 3 run on LahLah OPC; Hermes Agent is retired.
Labels read off the app: 4.25.0 driven in an isolated data folder, 4.26.0 from its spec (sections 58-60) and our own runs.
Screens: courseware/assets/lahlah-opc/v40/. Outputs shown on the slides were made by LahLah OPC agents and sit in labs/*/outputs/."""
import os
from ccdeck import *
import ccdeck as K
from slides_2026 import tag
from slides_v34 import asset, big_number, before_after

KK = 'Topic 2 · Your first AI employee'
APP = 'LahLah OPC; labels read on 4.34.0 on 2 Jan 2027; screens captured on 4.26.0 to 4.34.0 on the sample company Kopi Kaki Co.'
def shot(n): return asset('lahlah-opc', 'v40', n)

# ====================================================================== Topic 2
def open_(D, C):
    section(D, 'Topic 2', C.TOPICS[1]['title'], C.TOPICS[1]['items'], sub='After lunch: one agent, set up by you from name to memory. One app, no command line.')
    big_number(D, 'Topic 2 · Employee #1', 'Mia', 'An employee you never briefed does generic work.',
               'This morning Mia ran on the sample company’s settings. This afternoon you open her file in LahLah OPC and set every part: '
               'a face, a brain, a soul, a rulebook, hands, know-how, a memory and a phone number. Then she builds your website and your pitch deck.')

def pack(D):
    table(D, 'The course scenario', 'The Kopi Kaki Company Pack (data/ in every lab)', ['File', 'What it is', 'Used in'],
          [('AGENTS.md', 'Who Kopi Kaki is and its rules; the agent reads it from the attached folder', 'Setup, Labs 2–5'),
           ('brand-guide.md · campaign-brief.md', 'Voice, colours, formats · product, offer, KPIs, timeline', 'Setup, Labs 2–5'),
           ('compliance-rules.md · video-qa-checklist.md', 'C1–C10 brand-safety rules · V1–V9 video checks', 'Labs 2–5'),
           ('customer-reviews.csv · competitors.csv', '60 pop-up tasting reviews · 6 fictional competitors', 'Labs 3–4'),
           ('product-catalogue.csv', 'Menu and prices', 'Setup, Labs 2–5'),
           ('mia/ · skills/ · souls/ · scene-template.html', 'Mia’s soul.md, system prompt and memory.md · the deck skill · two team souls · a video scene', 'Setup, Labs 3–5')],
          colw=[4.0, 5.6, 2.5], size=11.5)

def eleven(D):
    table(D, KK, 'One Agent, Eleven Things You Can Set', ['Part', 'What it gives Mia', 'Where you set it'],
          [('Name, role, avatar', 'Who the team sees', 'Edit Mia → Profile'),
           ('Model', 'The brain: an API key or a subscription', 'Edit Mia → AI Model'),
           ('Soul', 'Character, values, voice: soul.md', 'Edit Mia → Profile → Persona'),
           ('System prompt', 'What she does, and never does', 'Edit Mia → Profile → System prompt'),
           ('Tools', 'Her hands: planner, board, files', 'Edit Mia → Tools & Skills'),
           ('Skills', 'Written ways of working', 'Plugins → Skills'),
           ('Knowledge base', 'Texts she looks things up in', 'Edit Mia → AI Model → Knowledge base'),
           ('Her own memory', 'What she keeps about you: memory.md', 'Edit Mia → Memory'),
           ('Company Memory', 'One handbook for all 16 agents', 'Company → Company Memory'),
           ('Channel', 'Telegram, WhatsApp and five more', 'Plugins → Channels'),
           ('Learning', 'Lessons and skills from her own work', 'Company → Company Setting → Agents')],
          colw=[2.9, 4.9, 4.3], size=11.5, sub='Change any one and you have a different employee. Workforce → Agent → the pencil on Mia’s card.')
    tag(D, 'ARCH', APP)
    image(D, KK, 'Edit Mia: Her Whole File in One Editor', asset('lahlah-opc', 'v434', 'agent-profile.jpg'),
          side=[('user', 'Profile', 'Name, role, avatar, who she reports to; persona and system prompt.'),
                ('brain', 'AI Model', 'API key or subscription, for this agent only; her knowledge base.'), ('tool', 'Tools & Skills', 'Hands and know-how.'),
                ('memory', 'Memory', 'What she keeps, and the skills she learned.'), ('clock', 'Channels · Routines', 'Where she answers; what she starts alone.')],
          caption='Visit all six tabs before you change anything. Press Save at the bottom when you do.')
    tag(D, 'SCREENSHOT', APP)

def model(D):
    s = D.new(); header(D, s, KK + ' · Model', 'The Brain: Bring a Key, or Bring a Subscription',
                        'LahLah OPC sells no model. Company → AI Providers shows nine ways to power an agent.')
    routes = [('LEARNERS · API KEY', 'OpenRouter, Claude or OpenAI key', 'Paste the key into its card, press a model. OpenRouter’s free models allow 50 requests a day without credit.', True),
              ('TRAINER DEMO · SUBSCRIPTION', 'Claude plan or ChatGPT plan', 'Signed in through Claude Code or Codex on the same computer. Those are developer tools, so learners skip this route.', False),
              ('ONE AGENT, ITS OWN BRAIN', 'Edit Mia → AI Model', 'Powered by, Provider, Model, Effort. A careful model for research, a fast one for drafts.', False)]
    for i, (lab, t, d, hi) in enumerate(routes):
        y = 2.3 + i * 1.38
        card(s, .6, y, 5.0, 1.25, fill=CHAR if hi else WHITE)
        text(s, .85, y + .1, 4.5, .28, lab, 10.5, ACC, bold=True, autofit=False)
        text(s, .85, y + .36, 4.5, .4, t, 16, WHITE if hi else INK, bold=True, font=SERIF, minpt=11)
        text(s, .85, y + .76, 4.6, .45, d, 11, SOFT if hi else MUTED, minpt=8.5)
    picture(s, asset('lahlah-opc', 'v434', 'providers.jpg'), 5.95, 2.3, maxw=6.75, maxh=4.0)
    tip(D, s, 'Use for all 16 AI agents… → Change 16 agents moves the whole company in one step. A key is a password: paste it into its card and nowhere else.', y=6.45)
    tag(D, 'SETUP', APP + ' ; OpenRouter limits: https://openrouter.ai/docs/api-reference/limits (checked 26 Dec 2026)')

def soul(D):
    compare(D, KK + ' · Soul and system prompt', 'Two Texts Steer Her: Who She Is, and What She Does',
            ('soul.md: who are you?', 'heart', ['Warm, brief, Singapore English', 'Says what she does not know', 'Bad news first, then the fix', 'Import soul.md… / Export soul.md…', 'Lab file: mia/soul.md']),
            ('System prompt: what is your job?', 'clipboard', ['Check every price against product-catalogue.csv', 'Never send or post without the CEO’s word', 'Reports are five lines or fewer', 'Edit Mia → Profile → System prompt', 'Lab file: mia/system-prompt.md']),
            sub='Keep them apart and you can change her voice without touching her rules.',
            tipt='Export soul.md… writes the soul to a file, so the same character can move to another agent or another company.')
    tag(D, 'CONCEPT', APP)

def tools(D):
    s = D.new(); header(D, s, KK + ' · Tools', 'Tools Are the Hands: Ten Things Mia Can Do',
                        'Two she always has, two sample connectors that stay off, and six that appear when you attach a folder to the chat.')
    ts = [('calendar', 'Planner', 'tasks, appointments', 0), ('kanban', 'Board', 'Kanban cards', 0), ('store', 'Pre-order app', 'sample connector', 2), ('megaphone', 'Social scheduler', 'sample connector', 2),
          ('puzzle', 'Add a skill', 'asks you first', 0),
          ('folder', 'Files', 'read and write', 1), ('file', 'Slides', 'editable .pptx', 1), ('image', 'Picture', 'a PNG, drawn locally', 1), ('film', 'Video', 'MP4 with voice and music', 1), ('eye', 'Open', 'browser or PowerPoint', 1)]
    for i, (ic, t, d, kind) in enumerate(ts):
        r, c = divmod(i, 5); x = .6 + c * 2.46; y = 2.35 + r * 1.55; off = kind == 2
        card(s, x, y, 2.3, 1.4, fill='EDEAE3' if off else (CHAR if kind == 1 else WHITE))
        icon(s, ic, x + .2, y + .2, .48, fill=MUTED if off else (ACC if kind == 1 else TEAL))
        text(s, x + .8, y + .2, 1.45, .4, t, 14.5, MUTED if off else (WHITE if kind == 1 else INK), bold=True, font=SERIF, minpt=10)
        text(s, x + .2, y + .8, 2.0, .5, ('OFF · ' + d if off else d), 11.5, ACC_D if off else (SOFT if kind == 1 else MUTED), bold=off)
    tip(D, s, 'Principle 2, permission control: the dark tools work only inside the folder you attach, and Mia asks before she replaces a file she did not write.', y=5.7)
    tag(D, 'SETUP', APP)

def skills(D):
    image(D, KK + ' · Skills', 'Skills Are the Know-how: Three Ways to Add One', asset('lahlah-opc', 'v434', 'skills.jpg'),
          side=[('book', 'Add from library', '20 ready skills, from Research and Presentations to Proofreading.'),
                ('globe', 'Add from skills.sh…', 'Type owner/repo or paste a skills.sh link. Only the SKILL.md text is read; nothing is run.'),
                ('folder', 'Import a skill folder…', 'A skill on your computer, such as skills/kopi-pitch-deck.'),
                ('check', 'Then switch it on for Mia', 'Edit Mia → Tools & Skills. A skill nobody is given does nothing.')],
          caption='A skill gives Mia neither the tool nor the permission. Check all three.')
    tag(D, 'SCREENSHOT', APP + ' ; https://skills.sh')
    image(D, KK + ' · Skills', 'Mia Can Ask for a Skill. You Say Yes or No', shot('skill-ask.jpg'),
          side=[('chat', 'You ask in the chat', 'Add the frontend-design skill from anthropics/skills.'), ('search', 'She looks it up', 'On skills.sh and in the repository on GitHub.'),
                ('hand', 'A box asks you', 'Mia wants to add the skill frontend-design: Add skill, or No.'), ('eyecheck', 'Read it first', 'Open the skill on skills.sh. You are adding instructions to your employee.')],
          caption='The same habit as Claude Code or any agent that takes skills: read a third-party skill before you add it.')
    tag(D, 'SCREENSHOT', APP)

def memory(D):
    table(D, KK + ' · Knowledge and memory', 'Three Stores: What She Looks Up, What She Keeps, What Everyone Follows', ['Store', 'Holds', 'Who reads it', 'At Kopi Kaki'],
          [('Knowledge base', 'Texts; she sees the titles and opens one when a task needs it', 'Mia', 'product-catalogue.csv, campaign-brief.md'),
           ('Her own memory', 'Instructions, Facts, Preferences, Commitments, each dated', 'Mia', 'Reports to the CEO are five lines or fewer'),
           ('Company Memory', 'The handbook, plus a level for each project and team', 'All 16 agents, every task', 'Every public text ends with the made-up-company line')],
          colw=[2.4, 4.6, 2.2, 2.9], size=12.5, sub='A memory you can read is a memory you can audit: Principle 4, traceability.')
    tag(D, 'ARCH', APP)
    image(D, KK + ' · Memory', 'memory.md: Her Memory Is a File You Can Read', shot('memory.jpg'),
          side=[('memory', 'Four kinds', 'Instructions, Facts, Preferences, Commitments.'), ('file', 'Export memory.md…', 'A plain file: # Memory of Mia, then one line for each memory.'),
                ('pen', 'Correct it', 'Fix or delete a line in any text editor.'), ('folder', 'Import memory.md…', 'Bring it back, or give it to another agent.')],
          caption='Instructions hold what you told her to do from now on. They are never dropped to make room.')
    tag(D, 'SCREENSHOT', APP)
    hub(D, KK + ' · Company Memory', 'One Rule in the Handbook Reaches All 16 Agents', 'Company Memory\nthe handbook', [
        ('user', 'Mia', 'Chief of staff'), ('megaphone', 'Sasha’s team', 'Rafi, Lin, Farah, Ivy, Pixel'),
        ('film', 'Paco’s team', 'Vik, Sam, Vera, Remy'), ('handshake', 'Bella’s team', 'Cory, Poppy, Cara'),
        ('building', 'Project level', 'Rules for one project'), ('users', 'Team level', 'Rules for one team')],
        sub='Company → Company Memory → Add instruction. Each agent keeps its own memory; this one they share.',
        foot='Test it: add a rule, then ask two different agents for a public line. Both follow it.')
    tag(D, 'ARCH', APP)
    flow(D, KK + ' · Learning', 'An Agent That Learns from Its Own Work', [
        ('tool', 'A longer task', 'Or a correction from you.'), ('eye', 'One look back', 'What went well, what you changed.'),
        ('memory', 'A memory', 'What you will want again, saved with its date.'), ('puzzle', 'A skill', 'A way of working it will need again; 15 at most.'),
        ('eyecheck', 'You review', 'Open Skills it learned. Delete what you would not have taught.')],
        sub='Company → Company Setting → Agents → Agents learn from their work. On for the whole company, or off.',
        tipt='Learning is not approval. A skill the agent wrote for itself is still yours to read.')
    tag(D, 'ARCH', APP)

def channel(D):
    image(D, KK + ' · Channel', 'A Phone Number for Mia: Telegram in Four Moves', shot('telegram.jpg'),
          side=[('phone', '1 · Connect', 'Plugins → Channels → Telegram → Connect, choose Mia.'), ('chat', '2 · BotFather', 'In Telegram send /newbot; name the bot.'),
                ('shield', '3 · Token', 'Paste the token into LahLah OPC and nowhere else.'), ('lock', '4 · Pairing code', '8 characters, good for 15 minutes. Send it to your bot.')],
          caption='Seven channels: Telegram, WhatsApp, Discord, Slack, Matrix, Mattermost and Signal. One bot for each agent; LahLah OPC must be running.')
    tag(D, 'SCREENSHOT', APP + ' ; https://core.telegram.org/bots/features#botfather')

def chat(D):
    image(D, KK + ' · Chat', 'The Chat: Attach a Folder, Get Files Back, Open Them in One Click', shot('attach.jpg'),
          side=[('users', 'Who answers', 'The menu lists 16 agents, your teams and New group chat….'), ('folder', 'Round + → Folder…', 'Mia reads and writes inside that folder only.'),
                ('file', 'Chips', 'Every file she saves is a chip under her answer; a picture shows as a thumbnail.'), ('eye', 'Open it', 'Press the chip or say Open the website for me: browser, PowerPoint or your video player.')],
          caption='No folder attached, no file tools. That is deliberate.')
    tag(D, 'SCREENSHOT', APP)

def website(D):
    image(D, 'Topic 2 · Activity 2 · Single agent', 'What One Agent Built: The Kopi Kaki Website', shot('out-site.jpg'),
          caption='One agent, one UX skill from skills.sh, one brief. Made by Mia in LahLah OPC and saved in labs/lab02…/outputs/website. Your version will differ; check every fact.')
    tag(D, 'EVIDENCE', 'Our own run of Activity 2 in LahLah OPC 4.26.0, 31 Dec 2026 (Claude subscription, trainer route). The file is labs/lab02-kopi-kaki-website/outputs/website/index.html.')

def deck(D, T2S):
    flow(D, 'Topic 2 · Activity 3 · Single agent', 'A Pitch Deck Is a Decision Story', [
        ('alert', 'Problem', 'Singapore office workers want kopi that tastes like home, cold.'), ('coffee', 'Product', 'Gula Melaka Cold Brew · SGD 6.80 · from 1 Feb.'),
        ('star', 'Proof', '60 pop-up tasting reviews: average rating, top themes.'), ('map', 'Plan', '#ShiokColdBrew · 15 Jan–14 Feb · KPIs and budget.'),
        ('target', 'Ask', 'What you need from the bank, and what it buys.')],
        sub='The kopi-pitch-deck skill gives Mia this order; the slides tool gives her an editable .pptx with speaker notes.',
        tipt='PP Task 2: TWO screenshots, your website in the browser and your deck in PowerPoint, both made with LahLah OPC.')
    tag(D, 'CONCEPT', 'Course design; kopi-pitch-deck SKILL.md')
    image(D, 'Topic 2 · Activity 3 · Single agent', 'What One Agent Built: The Kopi Kaki Pitch Deck', shot('out-deck.jpg'),
          caption='Written by Mia with the slides tool. Text and pictures, no charts: a number that matters goes on the slide as a large figure with its source.')
    tag(D, 'EVIDENCE', 'Our own run of Activity 3 in LahLah OPC 4.26.0, 31 Dec 2026. The file is labs/lab03-kopi-kaki-pitch-deck/outputs/deck/kopi-kaki-pitch.pptx.')
    T2S['Separate Content Errors from Layout Errors']('Topic 2 · Activity 3')

# ====================================================================== Topic 3
def group_chats(D):
    before_after(D, 'Topic 3 · Group chats', 'From One Chat to a Room of Agents',
                 'Yesterday you briefed one agent. Today you brief a lead, and the lead briefs the team.',
                 ('Yesterday', 'You and Mia', ['One agent, one voice, one context window.', 'Right for the website and the deck.', 'Every extra job waits its turn.']),
                 ('Today', 'You, a lead and five specialists', ['The lead hands each part to a teammate.', 'Each agent answers in a bubble of its own.', 'The lead writes one final answer; you decide.']),
                 tipt='Each agent keeps its own soul, model, skills and memory. The Company Memory is the one thing they share.')
    tag(D, 'CONCEPT', APP)
    image(D, 'Topic 3 · Group chats', 'New Group Chat: Name It, Tick the Agents, Pick the Lead', shot('group-new.jpg'),
          side=[('chat', 'AI assistant', 'Open the menu that says who answers.'), ('users', 'New group chat…', 'Name, Agents (at least two), Lead, Start chat.'),
                ('building', 'It is a team', 'Saved as a Hub & Spoke team on the Teams page.'), ('kanban', 'Chat or board?', 'A chat talks its way to a result; a board shows the stages and the approvals.')],
          caption='A team you already have opens the same way: Workforce → Teams → Chat.')
    tag(D, 'SCREENSHOT', APP)

def social_team(D):
    s = D.new(); header(D, s, 'Topic 3 · Activity 4', 'Meet the Kopi Social Team: Six Agents, One Group Chat',
                        'Sasha leads. Each agent has a role it cannot misread, and two get a soul from you. You have the final word.')
    team = [('megaphone', 'Sasha', 'Lead', 'Reads your brief, hands out the parts, writes the final answer.'),
            ('search', 'Rafi', 'Market Researcher', 'Angles and facts, each with its source file. Goes first.'),
            ('linkedin', 'Lin', 'LinkedIn Writer', 'The founder story for investors and catering buyers.'),
            ('users', 'Farah', 'Facebook Writer', 'Neighbours, pop-up dates and the 1 Feb opening.'),
            ('image', 'Ivy', 'Instagram Writer', 'The scroll-stopping hook, caption and hashtags.'),
            ('sparkles', 'Pixel', 'Image Creator', 'Draws one picture for each post, in that network’s size.')]
    for i, (ic, n, ttl, d) in enumerate(team):
        r, c = divmod(i, 3); x = .6 + c * 4.1; y = 2.35 + r * 1.85; lead = i == 0
        card(s, x, y, 3.9, 1.7, fill=CHAR if lead else WHITE)
        icon(s, ic, x + .25, y + .25, .58)
        text(s, x + 1.05, y + .16, 2.7, .45, n, 20, WHITE if lead else INK, bold=True, font=SERIF, autofit=False)
        text(s, x + 1.05, y + .62, 2.7, .3, ttl.upper(), 10.5, ACC, bold=True, autofit=False)
        text(s, x + .25, y + 1.0, 3.45, .65, d, 12, SOFT if lead else MUTED, minpt=9)
    tip(D, s, 'You: APPROVE, EDIT or REJECT every post. Nothing is posted: the Social scheduler connector stays off.', y=6.2)
    tag(D, 'CONCEPT', 'Course design; the six agents ship in the sample company; souls in labs/lab04-social-media-marketing-team/data/souls/')

def social_result(D):
    image(D, 'Topic 3 · Activity 4', 'One Brief, Six Agents: Watch the Hand-offs', shot('group-chat.jpg'),
          side=[('search', 'Rafi first', 'research.md: every fact with its source file.'), ('pen', 'Three writers', 'LinkedIn, Facebook and Instagram, each in its own voice.'),
                ('image', 'Pixel', 'Three pictures, one for each post, drawn on your laptop.'), ('megaphone', 'Sasha', 'One answer, and the one decision she needs from you.')],
          caption='A line under the chat says who is working. Each bubble carries the agent’s avatar and name.')
    tag(D, 'SCREENSHOT', APP)
    image(D, 'Topic 3 · Activity 4', 'What the Team Shipped: Three Posts, Three Pictures', shot('out-post.jpg'),
          caption='Text by Lin, Farah and Ivy, pictures by Pixel, all made in LahLah OPC and saved in labs/lab04…/outputs/social. PP Task 3, screenshot A, is your own post: the picture and its caption.')
    tag(D, 'EVIDENCE', 'Our own run of Activity 4 in LahLah OPC 4.27.0, 31 Dec 2026. Files: labs/lab04-social-media-marketing-team/outputs/social/.')

def video_tool(D):
    cards(D, 'Topic 3 · Activity 5', 'The Video Tool: Scenes In, an MP4 Out', [
        ('Scenes are pages', 'Each scene is a page of text, shapes and your own pictures, held for 1 to 15 seconds.', 'file'),
        ('Made on your laptop', 'No video service is called. Pictures from the web are refused, so every image is one you own.', 'lock'),
        ('What comes out', 'An MP4, 1080 × 1920 by default, 30 frames a second, 90 seconds at most, with a slow zoom and a fade.', 'film'),
        ('Voice and music', 'Your computer’s own voice says each scene’s line. The music is calm, upbeat or none. No voice service is called.', 'chat'),
        ('Run it in the chat', 'File tools need an attached folder, so the team works in its chat. The board holds the plan.', 'chat'),
        ('You watch the exact file', 'A new render replaces the old one. Approve only what you watched to the end.', 'eyecheck')],
        cols=3, sub='Paco, the producer, turns the script you approved into scenes and renders them.')
    tag(D, 'ARCH', APP)

def video_team(D):
    s = D.new(); header(D, s, 'Topic 3 · Activity 5', 'Your Production Line: Five Agents, Two Human Gates',
                        'Research → script and voice-over → YOU approve → scenes and render → independent review → YOU approve the exact file.')
    steps = [('search', 'Vik', 'Claim | source | quote', False), ('pen', 'Sam', '4 scenes · 20 s', False), ('chat', 'Vera', 'Voice-over: 10 words a scene', False),
             ('user', 'You', 'Approve the script', True), ('film', 'Paco', 'Scenes → launch.mp4', False), ('eyecheck', 'Remy', 'V1–V9 in review.md', False), ('user', 'You', 'Approve the file you watched', True)]
    w = 1.58; gap = .14
    for i, (ic, t, d, human) in enumerate(steps):
        x = .6 + i * (w + gap)
        card(s, x, 2.6, w, 2.7, fill=ACC_D if human else WHITE)
        icon(s, ic, x + .5, 2.85, .56, fill=WHITE if human else ACC, glyph=ACC_D if human else WHITE)
        text(s, x + .1, 3.6, w - .2, .45, t, 14.5, WHITE if human else INK, bold=True, font=SERIF, align='c', minpt=10)
        text(s, x + .1, 4.1, w - .2, 1.0, d, 11.5, LIGHT if human else MUTED, align='c', minpt=9)
        if i < len(steps) - 1: line(s, x + w + .01, 3.95, x + w + gap - .01, 3.95, ACC, 1.5, arrow=True)
    text(s, .6, 5.6, 12.1, .7, 'Remy did not make the video, so Remy checks it. Your approval belongs to the file you watched: change one scene and it needs a new look.', 14, MUTED, minpt=11)
    tag(D, 'ARCH', APP)

def video_result(D):
    """The launch video our own LahLah OPC run produced, embedded as an MP4 that plays on click (pptx-youtube-video skill)."""
    from pptx.util import Inches
    from pptx_online_video import set_video_timing
    image(D, 'Topic 3 · Activity 5', 'The Video Team at Work in One Chat', shot('video-chat.jpg'),
          side=[('search', 'Vik', 'research.md, with exact quotes.'), ('pen', 'Sam', 'script.md: you approve it.'),
                ('film', 'Paco', 'launch.mp4, a chip you can open.'), ('eyecheck', 'Remy', 'review.md: V1 to V9.')],
          caption='Workforce → Teams → Video production → Chat, with your kopi-kaki folder attached.')
    tag(D, 'SCREENSHOT', APP)
    s = D.new(); header(D, s, 'Topic 3 · Activity 5', 'What the Team Shipped: 20 Seconds with Voice and Music, Zero Editing Software',
                        'Research, script, voice-over, scenes and render, all by agents. Click the clip to play it. You approved twice and never opened an editor.')
    mov = s.shapes.add_movie(asset('video', 'kopi-kaki-v40-launch.mp4'), Inches(1.3), Inches(2.3), Inches(2.25), Inches(4.0),
                             poster_frame_image=asset('video', 'kopi-kaki-v40-launch-poster.jpg'), mime_type='video/mp4')
    mov.name = 'Kopi Kaki launch video made in LahLah OPC (MP4)'
    set_video_timing(s)
    notes = [('01', 'Four scenes, five seconds each', 'The cup, how it is made, the two prices, and an end card with the date. Seven words or fewer on screen.'),
             ('02', 'Every claim has a source', 'SGD 6.80 and 1 February 2027 come from the company files, quoted in research.md.'),
             ('▶', 'A voice and music, made on the laptop', 'Vera wrote the lines; the computer’s own voice says them. PP Task 3, screenshot B, is your own video playing in a media player.')]
    for i, (num, head, body) in enumerate(notes):
        y = 2.35 + i * 1.32
        circle(s, 5.2, y, .55, ACC)
        text(s, 5.2, y, .55, .55, num, 15, WHITE, bold=True, align='c', anchor='m', autofit=False)
        text(s, 5.95, y - .05, 6.7, .4, head, 17, INK, bold=True, font=SERIF, minpt=12)
        text(s, 5.95, y + .38, 6.7, .8, body, 13, MUTED, minpt=10)
    tag(D, 'EVIDENCE', 'Our own run of Activity 5 in LahLah OPC 4.27.0, 31 Dec 2026. The file is labs/lab05-video-production-team/outputs/video/launch.mp4.')

def jobs(D):
    image(D, 'Topic 3 · Activity 6', 'A Scheduled Job: An Agent, a Task, a Time, and How Loud It Is', asset('lahlah-opc', 'v434', 'new-job.jpg'),
          side=[('user', 'Agent', 'Sasha, the social lead.'), ('pen', 'What the agent should do', 'Draft next week’s three posts from the campaign brief.'),
                ('clock', 'Every…', 'Weekly, Monday, at 09:00.'), ('megaphone', 'What it tells me', 'Only what I must act on. It lands in CEO → CEO Update.')],
          caption='The form as it opens: change Agent to Sasha, choose Weekly and set the time. Every run is recorded step by step under Workflows → Agentic Workflows → Execution.')
    tag(D, 'SCREENSHOT', APP)
    rows(D, 'Topic 3 · Activity 6', 'Automate the Start of the Work, Never the Approval', [
        ('clock', 'The job starts without you', 'Monday 09:00: three drafts are waiting when you open your laptop. LahLah OPC must be running.'),
        ('hand', 'The drafts wait for you', 'APPROVE, EDIT or REJECT each one, as in Activity 4. Nothing is posted.'),
        ('file', 'A run has no folder', 'A scheduled run reports text and saves no files. Files are made in a chat, with a folder attached.'),
        ('alert', 'Switch off what nobody reads', 'An unread report still spends model calls. Off stops a job without deleting it.')], dark=True)
    tag(D, 'CONCEPT', APP)
