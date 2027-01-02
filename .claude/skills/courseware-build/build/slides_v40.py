# -*- coding: utf-8 -*-
"""v5.0 (owner request, 2 Jan 2027): OpenAI subscription for Topics 2 and 3, the social team as Hub & Spoke, the video team on Kanban, animated visuals.
v4.0 (owner request, 31 Dec 2026): Topics 2 and 3 run on LahLah OPC; Hermes Agent is retired.
Labels read off the app: 4.25.0 driven in an isolated data folder, 4.26.0 from its spec (sections 58-60) and our own runs.
Screens: courseware/assets/lahlah-opc/v40/. Outputs shown on the slides were made by LahLah OPC agents and sit in labs/*/outputs/."""
import os
from ccdeck import *
import ccdeck as K
from slides_2026 import tag
from slides_v34 import asset, big_number, before_after

KK = 'Topic 2 · Your first AI employee'
APP = 'LahLah OPC; labels read on 4.34.0 on 2 Jan 2027; screens captured on 4.26.0 to 4.34.0 on the sample company Kopi Kaki Co.'
PEACH_ = 'F2B79F'
def shot(n): return asset('lahlah-opc', 'v40', n)
def new(n): return asset('lahlah-opc', 'v50', n)
CODEX_WIN = 'powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"'
CODEX_MAC = 'curl -fsSL https://chatgpt.com/codex/install.sh | sh'
RUN = 'Our own run in LahLah OPC 4.34.0 on 2 Jan 2027, OpenAI subscription, GPT-6.2 Sol.'
from opc_tour import _gif

# ====================================================================== Topic 2
def open_(D, C):
    section(D, 'Topic 2', C.TOPICS[1]['title'], C.TOPICS[1]['items'], sub='After lunch: one app, one sign-in, one agent. By 6:15 pm she has built your website and your pitch deck.')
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
           ('Model', 'The brain: your ChatGPT plan, or an API key', 'Edit Mia → AI Model'),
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
                ('brain', 'AI Model', 'Subscription or API key, for this agent only; her knowledge base.'), ('tool', 'Tools & Skills', 'Hands and know-how.'),
                ('memory', 'Memory', 'What she keeps, and the skills she learned.'), ('clock', 'Channels · Routines', 'Where she answers; what she starts alone.')],
          caption='Visit all six tabs before you change anything. Press Save at the bottom when you do.')
    tag(D, 'SCREENSHOT', APP)

def model(D):
    s = D.new(); header(D, s, KK + ' · Model', 'Give Mia a Brain: Three Moves With Your ChatGPT Plan',
                        'Clicks only. One sign-in, and all 16 agents can think.')
    steps = [('1', 'Look at the OpenAI card', 'Company → AI Providers. It works through Codex, OpenAI’s own program, which your trainer has put on the laptop. “Not installed”? Raise your hand.'),
             ('2', 'Sign in with ChatGPT', 'Press Copy code, then Open the sign-in page. Sign in to ChatGPT, paste the code and agree.'),
             ('3', 'Choose GPT-6.2 Sol for everyone', 'Press the model, then Use for all 16 AI agents… and Change 16 agents.')]
    for i, (n, t, d) in enumerate(steps):
        y = 2.35 + i * 1.3
        circle(s, .6, y + .08, .58, ACC); text(s, .6, y + .08, .58, .58, n, 19, WHITE, bold=True, font=SERIF, align='c', anchor='m', autofit=False)
        text(s, 1.36, y, 4.7, .38, t, 17, INK, bold=True, font=SERIF, minpt=12); text(s, 1.36, y + .4, 4.7, .82, d, 13, MUTED, minpt=10)
    picture(s, new('use-for-all.jpg'), 6.4, 2.3, maxw=6.3, maxh=3.95); s.shapes[-1]._element.nvPicPr.cNvPr.set('descr', 'AI Providers: the question Use this for all AI agents? with the button Change 16 agents')
    tip(D, s, 'No paid ChatGPT plan? Press an API key card instead, such as OpenRouter, and paste the key your trainer gives you. Everything after this slide is the same.', y=6.48, label='PLAN B')
    tag(D, 'SETUP', APP + ' ; https://github.com/openai/codex ; https://developers.openai.com/codex/pricing (both read on 2 Jan 2027). Room setup, trainer only, before Topic 2: put Codex on each laptop, then quit LahLah OPC and open it again. Windows, in PowerShell: ' + CODEX_WIN + ' . Mac, in Terminal: ' + CODEX_MAC + ' . '
        'If ChatGPT refuses the code, look in ChatGPT under Settings, Security, for device code sign-in and switch it on; a company account may need its administrator. The OpenRouter route from the morning also works for the setup lab.')

def _note(s, t): s.notes_slide.notes_text_frame.text = t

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
    _gif(D, 'Topic 2 · Single agent', 'One Agent, Two Products: Your Website and Your Pitch Deck', 'Activities 2 and 3. Mia works alone: the same agent, the same folder, two different skills.', 'solo',
         'a brief, a skill and a folder go to Mia, who makes a website and a pitch deck; a person checks both', 'Mia can hand work to a colleague. The prompt says “Work alone”, because one voice is what a website needs.',
         'Topic 2 is the single-agent half of the course. In Topic 3 the same company works as two teams, so learners can compare. Without the words “Work alone” Mia, a chief of staff, delegates parts of the job: it happened in our first run.')
    tag(D, 'CONCEPT', 'Course design; ' + RUN)
    image(D, 'Topic 2 · Activity 2 · Single agent', 'What One Agent Built: The Kopi Kaki Website', new('out-site.jpg'),
          caption='One agent, one UX skill from skills.sh, one brief. Made by Mia in LahLah OPC and saved in labs/lab02…/outputs/website. Your version will differ; check every fact.')
    tag(D, 'EVIDENCE', RUN + ' The file is labs/lab02-kopi-kaki-website/outputs/website/index.html.')

def deck(D, T2S):
    flow(D, 'Topic 2 · Activity 3 · Single agent', 'A Pitch Deck Is a Decision Story', [
        ('alert', 'Problem', 'Singapore office workers want kopi that tastes like home, cold.'), ('coffee', 'Product', 'Gula Melaka Cold Brew · SGD 6.80 · from 1 Feb.'),
        ('star', 'Proof', '60 pop-up tasting reviews: average rating, top themes.'), ('map', 'Plan', '#ShiokColdBrew · 15 Jan–14 Feb · KPIs and budget.'),
        ('target', 'Ask', 'What you need from the bank, and what it buys.')],
        sub='The kopi-pitch-deck skill gives Mia this order; the slides tool gives her an editable .pptx with speaker notes.',
        tipt='PP Task 2: TWO screenshots, your website in the browser and your deck in PowerPoint, both made with LahLah OPC.')
    tag(D, 'CONCEPT', 'Course design; kopi-pitch-deck SKILL.md')
    image(D, 'Topic 2 · Activity 3 · Single agent', 'What One Agent Built: The Kopi Kaki Pitch Deck', new('out-deck.jpg'),
          caption='Written by Mia with the slides tool. She drew the charts first with the picture tool; every number has its source in the speaker notes.')
    tag(D, 'EVIDENCE', RUN + ' The file is labs/lab03-kopi-kaki-pitch-deck/outputs/deck/kopi-kaki-pitch.pptx.')
    T2S['Separate Content Errors from Layout Errors']('Topic 2 · Activity 3')

# ====================================================================== Topic 3
def group_chats(D):
    table(D, 'Topic 3 · Two teams, two shapes', 'Social Media Runs as a Hub. Video Runs on a Board', ['', 'Hub & Spoke: the social media team', 'Kanban: the video team'],
          [('You give work to', 'One agent, Sasha, in one message', 'The board, one card for each stage'),
           ('Who decides who works', 'Sasha hands the parts out', 'Paco assigns each new card'),
           ('What moves', 'Messages: out to five agents, back to one', 'Cards: To do, Running, Review, Done'),
           ('Where you say yes', 'Once, at the end: three posts', 'After every stage, before the next one starts'),
           ('Choose it when', 'Parts can be made side by side', 'Each stage needs the one before it'),
           ('What goes wrong', 'The lead does all the work itself', 'A card waits in Review and nobody looks')],
          colw=[2.5, 4.8, 4.8], size=13, sub='Same app, same 16 agents, same OpenAI subscription. Only the shape of the team is different.')
    tag(D, 'ARCH', APP)
    _gif(D, 'Topic 3 · Hub & Spoke', 'Sasha’s Hub: One Brief In, Five Agents Out, One Answer Back', 'The social media team. You write to the lead and to nobody else.', 'hub',
         'a brief goes to Sasha in the centre; dashed lines go out to Rafi, Lin, Farah, Ivy and Pixel, and turn green as their answers return', 'Three writers work at the same time, but not before Rafi: a good lead knows what can run side by side.',
         'Trace one message with your finger. Ask: what happens if Sasha misreads the brief? All five spokes get it wrong, which is the price of a hub. Order on the slide is the order of Activity 4: research, three writers, pictures, one answer.', dark=True)
    tag(D, 'ARCH', APP)
    image(D, 'Topic 3 · Hub & Spoke', 'New Group Chat: Name It, Tick the Agents, Pick the Lead', shot('group-new.jpg'),
          side=[('chat', 'AI assistant', 'Open the menu that says who answers.'), ('users', 'New group chat…', 'Name, Agents (at least two), Lead, Start chat.'),
                ('network', 'It is a hub', 'Saved as a Hub & Spoke team on the Teams page.'), ('eye', 'Watch it live', 'Work → Tasks → Live team draws who is working.')],
          caption='A team you already have opens the same way: Workforce → Teams → Chat.')
    tag(D, 'SCREENSHOT', APP)

def social_team(D):
    s = D.new(); header(D, s, 'Topic 3 · Activity 4', 'Meet the Kopi Social Team: Sasha’s Hub and Five Spokes',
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
    s = D.new(); header(D, s, 'Topic 3 · Activity 4 · Hub & Spoke', 'The Real Thing: Our Social Team at Work in LahLah OPC', 'Work → Tasks → Live team. A recording of one run, played faster: 2 minutes 40 seconds of work.')
    picture(s, asset('future', 'live-hub.gif'), .66, 2.3, maxw=7.2, maxh=4.1); s.shapes[-1]._element.nvPicPr.cNvPr.set('descr', 'Recording of Live team: Sasha in the centre, orange dashed lines to the agents at work, green lines when they have answered')
    for i, (ic, t, d) in enumerate([('search', 'Rafi first', 'The line from Sasha to Rafi turns orange: he is working, and the writers wait.'), ('pen', 'Then the writers', 'Lin, Farah and Ivy write from his research.'),
                                    ('image', 'Pixel', 'Draws the pictures when the words exist.'), ('check', 'Green means back', 'Every line turns green, and Sasha writes one answer for you.')]):
        y = 2.3 + i * 1.03; icon(s, ic, 8.25, y, .5); text(s, 8.9, y - .05, 3.85, .36, t, 15.5, INK, bold=True, font=SERIF, minpt=12); text(s, 8.9, y + .31, 3.85, .66, d, 12.5, MUTED, minpt=10)
    tip(D, s, 'Keep Live team open beside the chat while your own team works. If one agent never lights up, the lead kept the work for itself.', y=6.5, label='WATCH')
    _note(s, 'The recording plays by itself and loops; the PDF shows the finished picture. The bubble beside an agent names what it is doing.')
    tag(D, 'SCREENSHOT', RUN)
    image(D, 'Topic 3 · Activity 4', 'What the Team Shipped: Three Posts, Three Pictures', new('out-post.jpg'),
          caption='Text by Lin, Farah and Ivy, pictures by Pixel, all made in LahLah OPC and saved in labs/lab04…/outputs/social. PP Task 3, screenshot A, is your own post: the picture and its caption.')
    tag(D, 'EVIDENCE', RUN + ' Files: labs/lab04-social-media-marketing-team/outputs/social/.')

def video_tool(D):
    _gif(D, 'Topic 3 · Kanban', 'Paco’s Board: Six Columns, and You at the Right-Hand End', 'The video team. Each stage is a card, and a card cannot reach Done without you.', 'kanban',
         'cards for the claims table, the script and the voice-over move from Triage to Done; Remy sends the script back once', 'Orange columns are yours. An agent can bring a card to Review; only a person moves it to Done.',
         'Stop at SEND BACK: a good board makes a mistake cheap, because it is caught before the video is rendered. In our own run Remy sent the script back for eight words on a screen that allows seven. '
         'The setting behind this is Company → Company Setting → Agents → A person approves finished cards.')
    tag(D, 'ARCH', APP)
    cards(D, 'Topic 3 · Activity 5', 'The Video Tool: Scenes In, an MP4 Out', [
        ('Scenes are pages', 'Each scene is a page of text, shapes and your own pictures, held for 1 to 15 seconds.', 'file'),
        ('Made on your laptop', 'No video service is called. Pictures from the web are refused, so every image is one you own.', 'lock'),
        ('What comes out', 'An MP4, 1080 × 1920 by default, 30 frames a second, 90 seconds at most, with a slow zoom and a fade.', 'film'),
        ('Voice and music', 'Your computer’s own voice says each scene’s line. The music is calm, upbeat or none. No voice service is called.', 'chat'),
        ('Plan on the board, render in the chat', 'A card holds words. Files need an attached folder, so Paco renders in the team’s chat.', 'kanban'),
        ('You watch the exact file', 'A new render replaces the old one. Approve only what you watched to the end.', 'eyecheck')],
        cols=3, sub='Paco, the producer, turns the script you approved into scenes and renders them.')
    tag(D, 'ARCH', APP)

def video_team(D):
    s = D.new(); header(D, s, 'Topic 3 · Activity 5 · Kanban', 'Your Production Line: Four Cards, Then One Render',
                        'Every card ends with the same sentence: put the result in a comment on this card. That comment is how the work is handed on.')
    steps = [('search', 'Card 1 · Vik', 'Claims table', 'Eight facts, each with its page', False), ('pen', 'Card 2 · Sam', 'Script', '4 scenes, 20 seconds', False), ('chat', 'Card 3 · Vera', 'Voice-over', '10 words a scene', False),
             ('eyecheck', 'Card 4 · Remy', 'Review', 'READY or SEND BACK', False), ('film', 'Chat · Paco', 'Render', 'launch.mp4, with the folder', False), ('user', 'You', 'Approve', 'the file you watched', True)]
    w = 1.87; gap = .175
    for i, (ic, t, h, d, human) in enumerate(steps):
        x = .6 + i * (w + gap); card(s, x, 2.45, w, 2.55, fill=ACC_D if human else (CHAR if i == 4 else WHITE)); lt = human or i == 4
        icon(s, ic, x + w / 2 - .29, 2.63, .58, fill=WHITE if human else ACC, glyph=ACC_D if human else WHITE)
        text(s, x + .08, 3.28, w - .16, .3, t.upper(), 10.5, WHITE if human else ACC, bold=True, align='c', autofit=False)
        text(s, x + .08, 3.56, w - .16, .44, h, 17, WHITE if lt else INK, bold=True, font=SERIF, align='c', minpt=12)
        text(s, x + .1, 4.05, w - .2, .85, d, 12.5, LIGHT if lt else MUTED, align='c', minpt=10)
        if i < 5: line(s, x + w + .01, 3.72, x + w + gap - .01, 3.72, ACC, 1.8, arrow=True)
    card(s, .6, 5.2, 8.0, .62, fill='FBE9E1', shadow=False); icon(s, 'hand', .74, 5.28, .46, fill=ACC_D)
    text(s, 1.34, 5.2, 7.2, .62, 'After each of the four cards: read it in Review, then drag it to Done. Only then add the next card.', 13.5, INK, bold=True, anchor='m', minpt=11)
    text(s, 8.85, 5.2, 3.85, .62, 'Remy wrote none of it, so Remy checks it.', 13.5, MUTED, anchor='m', minpt=11)
    tip(D, s, 'The first line of a card is its title on the board. Start with a name you will recognise, such as “Script for the 20-second launch video”.', y=6.1)
    tag(D, 'ARCH', APP)

def video_result(D):
    """The board at work, then the launch video our own LahLah OPC run produced, embedded as an MP4 that plays on click (pptx-youtube-video skill)."""
    from pptx.util import Inches
    from pptx_online_video import set_video_timing
    s = D.new(); header(D, s, 'Topic 3 · Activity 5 · Kanban', 'The Real Thing: Our Video Team’s Cards Cross the Board', 'Work → Tasks, with Kanban pressed. The four cards of Activity 5, photographed as they moved.')
    picture(s, asset('future', 'live-board.gif'), .66, 2.3, maxw=7.6, maxh=4.1); s.shapes[-1]._element.nvPicPr.cNvPr.set('descr', 'Recording of the Kanban board: each card moves from Triage to To do, Running, Review and Done')
    for i, (ic, t, d) in enumerate([('edit', 'Add card', 'Assign to: Video production. Goes to: Let Paco assign it. Project: Launch video.'), ('clock', 'Under a minute, mostly', 'Three of our cards took 31 to 52 seconds. One waited five minutes for Paco. Never add it twice.'),
                                    ('chat', 'Open the card', 'The result is a comment at the bottom. Read it before you move the card.'), ('hand', 'Drag it to Done', 'That is your signature for this stage.')]):
        y = 2.3 + i * 1.03; icon(s, ic, 8.6, y, .5); text(s, 9.22, y - .05, 3.5, .36, t, 15.5, INK, bold=True, font=SERIF, minpt=12); text(s, 9.22, y + .31, 3.5, .68, d, 12, MUTED, minpt=10)
    tip(D, s, 'The sample company’s own cards are on the board too. Yours have “20-second” or “Review before we render” in the title.', y=6.5)
    _note(s, 'The recording plays by itself and loops; the PDF shows the finished picture.')
    tag(D, 'SCREENSHOT', RUN)
    s = D.new(); header(D, s, 'Topic 3 · Activity 5', 'What the Team Shipped: 20 Seconds, No Editing Software',
                        'Agents did every stage; a person approved each card. Click the clip to play it.')
    mov = s.shapes.add_movie(asset('video', 'kopi-kaki-v50-launch.mp4'), Inches(1.3), Inches(2.3), Inches(2.25), Inches(4.0),
                             poster_frame_image=asset('video', 'kopi-kaki-v50-launch-poster.jpg'), mime_type='video/mp4')
    mov.name = 'Kopi Kaki launch video made in LahLah OPC (MP4)'
    set_video_timing(s)
    notes = [('01', 'Four scenes, five seconds each', 'The cup, how it is made, the price, and an end card with the date. Seven words or fewer on screen until the end card.'),
             ('02', 'Every claim has a source', 'SGD 6.80, 12 hours and 1 February 2027 come from the company’s own pages, listed on Vik’s card.'),
             ('▶', 'A voice and music, made on the laptop', 'Vera wrote the lines; the computer’s own voice says them. PP Task 3, screenshot B, is your own video playing in a media player.')]
    for i, (num, head, body) in enumerate(notes):
        y = 2.35 + i * 1.32
        circle(s, 5.2, y, .55, ACC)
        text(s, 5.2, y, .55, .55, num, 15, WHITE, bold=True, align='c', anchor='m', autofit=False)
        text(s, 5.95, y - .05, 6.7, .4, head, 17, INK, bold=True, font=SERIF, minpt=12)
        text(s, 5.95, y + .38, 6.7, .8, body, 13, MUTED, minpt=10)
    tag(D, 'EVIDENCE', RUN + ' The file is labs/lab05-video-production-team/outputs/video/launch.mp4.')

def jobs(D):
    image(D, 'Topic 3 · Activity 6', 'A Scheduled Job: An Agent, a Task, a Time, and How Loud It Is', new('job-form.jpg'),
          side=[('user', 'Agent', 'Sasha, the social lead.'), ('pen', 'What the agent should do', 'Draft next week’s three posts from the campaign brief.'),
                ('clock', 'Weekly, Mon, 9:00', 'Weekly opens with five days pressed. Leave Mon and press the others off.'), ('megaphone', 'What it tells me', 'Only what I must act on. It lands in CEO → CEO Update.')],
          caption='Our own job. Every run is recorded step by step under Workflows → Agentic Workflows → Execution.')
    tag(D, 'SCREENSHOT', RUN)
    image(D, 'Topic 3 · Activity 6', 'Monday, 9:02: One Row Waits for Your Yes', new('ceo-update.jpg'), sub='CEO → CEO Update → Schedules. Sasha’s report from our own test run, which took 2 minutes 4 seconds.',
          side=[('calendar', 'One row, one decision', '“Approve or change the three drafts for next week today.” Press it, and the drafts open on the right.'),
                ('pen', 'The line that puts it here', 'The report begins with CEO: schedule: and your decision. Without that line the page stays empty.'),
                ('eye', 'She checked the calendar', 'Next week lies before the campaign, so she said so and proposed 15 January for the posts.')],
          caption='Nothing was posted. You read, you change a word or say yes, and the posts go out by your hand.')
    tag(D, 'SCREENSHOT', RUN)
    rows(D, 'Topic 3 · Activity 6', 'Automate the Start of the Work, Never the Approval', [
        ('clock', 'The job starts without you', 'Monday 09:00: three drafts are waiting when you open your laptop. LahLah OPC must be running.'),
        ('hand', 'The drafts wait for you', 'APPROVE, EDIT or REJECT each one, as in Activity 4. Nothing is posted.'),
        ('file', 'A run has no folder', 'A scheduled run reports text and saves no files. Files are made in a chat, with a folder attached.'),
        ('alert', 'Switch off what nobody reads', 'An unread report still spends model calls. Off stops a job without deleting it.')], dark=True)
    tag(D, 'CONCEPT', APP)
