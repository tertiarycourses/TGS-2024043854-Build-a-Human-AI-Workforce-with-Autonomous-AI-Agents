# -*- coding: utf-8 -*-
"""The LahLah OPC tour (owner request, 2 Jan 2027): every row of the sidebar, explained on the sample company Kopi Kaki Co.
Order the owner gave on 2 Jan 2027 (v5.0), two chains: Company -> CEO -> Human & Agent -> LLM Models -> Teams; Projects -> Tasks -> Connectors & Skills -> Scheduled Jobs -> Agentic Workflows.
Screens: courseware/assets/lahlah-opc/v434/, LahLah OPC 4.34.0 driven in an isolated data folder on 2 Jan 2027, with no key and no account.
TOUR (bottom) is the one list of pages: the slides, the Learner Guide and the lab checklist all read it."""
from ccdeck import *
import ccdeck as K
from slides_2026 import tag
from slides_v34 import asset

APP = 'LahLah OPC 4.34.0; screens captured on 2 Jan 2027 on the sample company Kopi Kaki Co. All names and numbers are made up.'
PEACH = 'F2B79F'
def shot(n): return asset('lahlah-opc', 'v434', n + '.jpg')

def _pic(s, n, alt, x, y, w, h):
    r = picture(s, shot(n), x, y, maxw=w, maxh=h); s.shapes[-1]._element.nvPicPr.cNvPr.set('descr', alt); return r
def _image(D, *a, alt=None, **k):
    s = image(D, *a, **k)
    for sh in s.shapes:
        if sh.shape_type == 13 and sh.width > 2000000: sh._element.nvPicPr.cNvPr.set('descr', alt or a[1])
    return s
def _note(s, t): s.notes_slide.notes_text_frame.text = t

def _gif(D, k, title, sub, name, alt, foot, note, dark=False, label='WATCH'):
    """an animated visual (anim_opc.py): plays and loops in the slide show; the PDF shows the finished picture"""
    s = D.new(dark=dark); header(D, s, k, title, sub)
    picture(s, asset('future', name + '.gif'), .62, 2.28, w=12.1, h=4.0, frame=False); s.shapes[-1]._element.nvPicPr.cNvPr.set('descr', 'Animation: ' + alt)
    tip(D, s, foot, y=6.42, label=label); _note(s, 'The picture plays by itself in the slide show and loops; the PDF shows the finished picture. ' + note)
    return s

def two(D, kick, title, sub, left, right, foot):
    """left/right: (image, alt, heading, line)."""
    s = D.new(); header(D, s, kick, title, sub)
    for i, (n, alt, hd, ln) in enumerate((left, right)):
        x = .6 + i * 6.15
        _pic(s, n, alt, x, 2.4, 5.95, 3.15)
        text(s, x, 5.68, 5.95, .36, hd, 15.5, INK, bold=True, font=SERIF, minpt=12)
        text(s, x, 6.02, 5.95, .46, ln, 12, MUTED, minpt=9.5)
    tip(D, s, foot, y=6.56); return s

def tour(D, topic='Topic 2', mark=None, org_task=None):
    k = topic + ' · LahLah OPC tour · '
    m = mark or (lambda *_: None)
    # ------------------------------------------------ chain 1
    m('tour')
    _gif(D, k + 'the map, part 1', 'Build a Company in Five Moves: Who We Are, Who Decides, Who Works', 'Company → CEO → Human and Agent → LLM Models → Teams. The sidebar of LahLah OPC follows the same order.', 'chain1',
         'five cards light up in turn: Company, CEO, Human and Agent, LLM Models, Teams', 'Open LahLah OPC on Kopi Kaki Co. and keep it beside the slides. Each slide that follows is one stop on this line.',
         'Say the five words with the class: company, CEO, human and agent, model, team. A model comes after the people because you choose a brain for a job, not a job for a brain. '
         'Kopi Kaki Co. in the app: three people (the founder, Hui Min, Faizal) and 16 agents.', dark=True, label='FOLLOW ALONG')
    tag(D, 'ARCH', APP)
    # ------------------------------------------------ Company
    m('tour_company')
    _image(D, k + 'Company', 'One App, as Many Companies as You Found', shot('company-menu'), alt='The company menu open under the LahLah OPC name',
           side=[('building', 'The menu under the logo', 'Switch company here. Each has its own agents, memory, tasks and board.'),
                 ('store', 'Two sample companies', 'Kopi Kaki Co. sells kopi. Drama Mama makes micro dramas. Both are made up.'),
                 ('rocket', 'Add or manage companies…', 'New company asks for a name. It can borrow the AI key you already set.')],
           caption='Clear sample data, on Company Profile, empties the sample. Your own company is separate and stays as it is.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Company', 'Company Profile: Five Boxes Every Agent Reads First', shot('profile'), alt='Company Profile page of Kopi Kaki Co.',
           side=[('flag', 'Name, mission and vision', 'Kopi Kaki: heritage kopi, an everyday joy for a new generation.'),
                 ('coins', 'Revenue model', 'Cups at the counter, pre-orders in the app, monthly office subscriptions.'),
                 ('file', 'About the business', 'What you sell, to whom, where and at what price.'),
                 ('download', 'Export and import', 'Keep the profile as a file, or start a new company from one.')],
           caption='Empty boxes give you generic agents. Ten minutes here improve every answer you get afterwards.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Company', 'Company Ontology: The Handbook Your Agents Look Things Up In', shot('ontology'), alt='Company Ontology with the Policies page open',
           side=[('book', 'Pages, not prompts', 'Customers, Suppliers, Processes, Policies, Products, Campaign. Up to 40.'),
                 ('search', 'Opened when needed', 'Each agent sees the list and opens the pages its task touches.'),
                 ('pen', 'Add page or Bring in files…', 'Write one, or drop in .txt and .md files: each becomes a page.'),
                 ('lock', 'Only you change it', 'An agent can propose a page. It cannot edit one.')],
           caption='On screen: the Policies page. Ten rules every post, script and video passes before you see it.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Company', 'Let an Agent Write the Handbook From Your Email', shot('ontology-sources'), alt='The dialog Update the Company Ontology from sources',
           side=[('inbox', 'Update from Sources…', 'Email, calendar, meeting minutes, accounting records, folders, the team’s own work.'),
                 ('eye', 'Read only', 'The agent gets tools that read and no others. Nothing is sent, changed or deleted.'),
                 ('hand', 'You accept each proposal', 'It waits under Proposals until you say yes or no.')],
           caption='The limits stand in the dialog, before you authorise: at most 60 emails, 30 documents and 40 files in one scan.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Company', 'Company Memory: Say It Once, All 16 Agents Follow It', shot('memory'), alt='Company Memory with memory rules and instructions',
           side=[('hand', 'Instructions', 'Rules for every task, such as “Nothing goes public without the CEO’s yes”.'),
                 ('memory', 'Facts, Preferences, Commitments', 'Dated, and deleted after 6 months unless you choose another time.'),
                 ('lock', 'Keep', 'A kept entry never ages out, and no agent can change it.'),
                 ('layers', 'Four levels', 'The company, each project, each team, each agent.')],
           caption='The ontology says what is true. The memory says how we behave. Put a price in the first and a rule in the second.')
    tag(D, 'SCREENSHOT', APP)
    table(D, k + 'Company', 'Company Setting: Seven Switches That Decide How Free Your Agents Are', ['Setting', 'What it does', 'Kopi Kaki’s choice'],
          [('Run agents on this Mac', 'Works the board and fires the schedules while the app is open', 'On'),
           ('May use the shell and edit files', 'Lets a subscription agent run commands on your computer without asking', 'Off'),
           ('Agents learn from their work', 'After a longer task, one look back: saves a lesson or a skill', 'On'),
           ('Coordinator', 'Who receives new work and sorts new cards', 'Mia'),
           ('A person approves finished cards', 'A finished card waits in Review for you', 'On'),
           ('Agree to send tasks', 'Nothing reaches an AI provider before you agree; you can withdraw', 'Agree once'),
           ('Incoming webhooks and A2A', 'Lets other programs on this computer give your agents work', 'Off')],
          colw=[3.6, 6.3, 2.2], size=12.5, sub='Company → Company Setting → Agents. The tabs General, Data and About hold the theme, the team file and updates.')
    tag(D, 'SETUP', APP)
    # ------------------------------------------------ CEO
    m('tour_ceo')
    _image(D, k + 'CEO', 'CEO Update: Five Lines Instead of Sixteen Conversations', shot('ceo-update'), alt='CEO Update with five entries from agents',
           side=[('trend', 'Opportunities', 'A new client, a repeat order, a tender, a quotation to chase.'),
                 ('alert', 'Risks', 'Paco could not render the video: no video tool is connected.'),
                 ('calendar', 'Schedules and Tasks', 'The morning brief, and the answers to what you asked.')],
           caption='Small things stay out of this page on purpose. The full report is one click away, under Agentic Workflows.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'CEO', 'CEO Goals: The Agent Plans, You Approve, It Acts, You Review', shot('goal-open-0'), alt='CEO Goals with the goal loop at the Review step',
           side=[('target', 'You set a goal', 'One number and one date: 2,500 app pre-orders by 31 January 2027.'),
                 ('brain', 'Mia evaluates and plans', 'She says whether it is reachable and recommends the actions.'),
                 ('hand', 'You approve or change', 'Nothing starts before this. “Keep paid social within SGD 9,000.”'),
                 ('loop', 'She acts and reports', 'Then it waits for you again, round after round, until you press Goal reached.')],
           caption='The report on this goal: 1,140 pre-orders are in, 1,360 to go, and one decision she needs from you.')
    tag(D, 'SCREENSHOT', APP)
    two(D, k + 'CEO', 'Your Diary and Your Agents’ Deadlines Sit in One Place', 'CEO Appointments lists what is next. CEO Calendar shows the month.',
        ('appointments', 'CEO Appointments, upcoming', 'CEO Appointments', 'Type “Lunch with Sam tomorrow at 1pm” and press Add. Tasks that are due appear in the same list.'),
        ('calendar', 'CEO Calendar, January 2027', 'CEO Calendar', 'Cold brew tasting on Monday, flagship visit on Wednesday, and every task on the day it is due.'),
        'With the Planner tool on, Mia reads this diary before she writes your morning brief.')
    tag(D, 'SCREENSHOT', APP)
    two(D, k + 'CEO', 'One Page Agents Never Read, and One They Use Every Day', 'CEO Notes is private thinking. The Prompt Library is your best requests, saved.',
        ('notes', 'CEO Notes with six sticky notes', 'CEO Notes: no agent reads these', 'Worries, half ideas, a price to ask for. Drag a note to move it. Nothing here reaches a model.'),
        ('prompts', 'Prompt Library with six templates', 'Prompt Library: write once, fill the blanks', 'Put {{drink}} or {{price}} where the answer changes. Press Use and the form asks you for each.'),
        'Any prompt you have typed three times belongs in the library.')
    tag(D, 'SCREENSHOT', APP)
    # ------------------------------------------------ Workforce
    m('tour_agents')
    s = D.new(); header(D, s, k + 'Workforce', 'Org Chart: Three People, Sixteen Agents, One Founder',
                        'Drag a box onto another and it reports there. Press + under a box to hire below it. Click a box to edit it.')
    _pic(s, 'org', 'Org chart of Kopi Kaki Co. with the founder, Mia, three team leads, twelve specialists and two baristas', .6, 2.4, 12.1, 2.55)
    for i, (ic, t, d) in enumerate([('user', 'You are at the top', 'An agent with no manager still reports to the CEO. There is always a person who answers.'),
                                    ('robot', 'Mia, Chief of Staff', 'The coordinator. She takes your request and hands it to Sasha, Paco or Bella.'),
                                    ('plug', 'Orange plugs are connectors', 'Rafi and Bella have the pre-order app, Sasha the scheduler. Read the chart as an access list.')]):
        x = .6 + i * 4.1; icon(s, ic, x, 5.15, .5); text(s, x + .62, 5.1, 3.35, .36, t, 15, INK, bold=True, font=SERIF, minpt=11)
        text(s, x + .62, 5.46, 3.35, .85, d, 12, MUTED, minpt=9.5)
    tip(D, s, org_task or 'Draw the chart before you hire. An agent without a box has no manager and no clear job.', y=6.5, label='PP EVIDENCE' if org_task else 'TIP')
    tag(D, 'SCREENSHOT', APP)
    two(D, k + 'Workforce', 'People and Agents Get the Same Staff Card', 'Workforce → Human and Workforce → Agent. Groups keep a long list readable.',
        ('human', 'Human page with the founder and two baristas', 'Human: you, Hui Min, Faizal', 'Agents know a person’s name and role, never the contact details. A task can go to a person too.'),
        ('agents', 'Agent page with cards for each AI agent', 'Agent: sixteen, each with a badge', 'Badge A0001 is Mia’s for good. The switch stops an agent without losing its set-up.'),
        'An agent can only do what its card allows. A person does the tasting, the filming and the signing.')
    tag(D, 'SCREENSHOT', APP)
    s = D.new(dark=True); header(D, s, k + 'Workforce', 'Hire, Onboard, Re-train, Stop, Terminate',
                                 'An agent has a working life, and you run every stage of it from its card.')
    life = [('user', 'Hire', 'Add agent, or Add from a template… Eight are ready, from Chief of Staff to Finance.'),
            ('book', 'Onboard', 'Start onboarding: it reads the profile, the ontology and the memory, then says what it understood.'),
            ('loop', 'Re-train', 'Once a month each agent reads the handbook again, changed pages first. A missed one turns red.'),
            ('pause', 'Stop', 'Switched off it takes no tasks and runs no schedules. Everything is kept.'),
            ('stop', 'Terminate', 'Memory, jobs and onboarding go with it. The app asks first and offers Stop instead.')]
    for i, (ic, t, d) in enumerate(life):
        y = 2.4 + i * .8; card(s, .6, y, 6.6, .7, fill=PANEL, shadow=False); icon(s, ic, .75, y + .12, .46)
        text(s, 1.36, y, 1.3, .7, t, 16, WHITE, bold=True, font=SERIF, anchor='m', minpt=12); text(s, 2.7, y + .03, 4.4, .64, d, 11.5, SOFT, anchor='m', minpt=9.5)
    _pic(s, 'agent-profile', 'The Profile tab of Mia with name, role, badge, responsibilities and Start onboarding', 7.55, 2.3, 5.15, 4.25)
    tag(D, 'SETUP', APP)
    table(D, k + 'Workforce', 'Open One Agent: Six Tabs Are Its Whole Personnel File', ['Tab', 'What you set', 'On Mia’s page'],
          [('Profile', 'Name, role, badge, responsibilities, who it reports to, persona (soul.md) and system prompt (instruction.md)', 'Chief of Staff, reports to you'),
           ('AI Model', 'Subscription, API key or an outside A2A agent; the model; a knowledge base; tokens used', 'OpenAI subscription, GPT-6.2 Sol'),
           ('Memory', 'Its own instructions, facts, preferences and commitments; the skills it learned', 'Use its own memory: on'),
           ('Tools & Skills', 'The allow list: each connector and skill is on, off or not there', 'Planner and Board on, two connectors off'),
           ('Channels', 'Telegram and six more chat apps; webhooks in and out', 'Not connected yet'),
           ('Routines', 'The jobs it does on its own, and when', 'Morning brief, daily at 08:00')],
          colw=[1.8, 6.9, 3.4], size=12.5, sub='Click any card or any box on the chart. Change one tab and you have a different employee.')
    tag(D, 'ARCH', APP)
    s = D.new(); header(D, s, k + 'Workforce', 'Three Tabs Decide How Good, How Wise and How Dangerous It Is', 'AI Model, Memory, Tools & Skills: the parts of an agent you will touch most.')
    for i, (n, t, d) in enumerate([('agent-model', 'AI Model: how good', 'A small model drafts; a stronger one checks and plans. Knowledge base holds the texts it looks up.'),
                                   ('agent-memory', 'Memory: how wise', 'What it keeps from its own work. You can read, correct, export or delete every line.'),
                                   ('agent-tools', 'Tools & Skills: how dangerous', 'An agent has what is on this list and switched on, and nothing else. Start with less.')]):
        x = .6 + i * 4.1; _pic(s, n, t, x + .15, 2.35, 3.6, 3.0)
        text(s, x, 5.5, 3.9, .36, t, 15, INK, bold=True, font=SERIF, align='c', minpt=11); text(s, x, 5.86, 3.9, .7, d, 11.5, MUTED, align='c', minpt=9.5)
    tag(D, 'SCREENSHOT', APP)
    # ------------------------------------------------ LLM models
    m('tour_models')
    _gif(D, k + 'LLM Models', 'One ChatGPT Sign-In Gives All 16 Agents a Brain', 'Topics 2 and 3 run on an OpenAI subscription: the ChatGPT plan you already use, through OpenAI’s own program, Codex.', 'signin',
         'a person signs in with ChatGPT, Codex keeps the sign-in, and sixteen agents light up one after another', 'No plan? An API key from your trainer drives the same agents. Only the card you press is different.',
         'The point of this slide: the sign-in stays between the learner and OpenAI. LahLah OPC starts Codex and never reads, stores or shows the sign-in. Work counts towards the plan’s usage limits; a long video run uses more than a website. '
         'Learners without a paid ChatGPT plan use the API key route in the setup lab.', dark=True)
    tag(D, 'ARCH', APP + ' ; https://developers.openai.com/codex/pricing')
    _image(D, k + 'LLM Models', 'AI Providers: Nine Cards, and the One We Press', asset('lahlah-opc', 'v50', 'openai-sub.jpg'), alt='AI Providers with OpenAI subscription selected and signed in with ChatGPT',
           side=[('check', 'OpenAI subscription', 'Your ChatGPT plan, through Codex. Green dot: Signed in with ChatGPT.'),
                 ('cpu', 'Choose a model', 'We press GPT-6.2 Sol. It becomes the default for new agents; one agent can have its own.'),
                 ('lock', 'Or an API key', 'Claude, OpenAI, OpenRouter and five more. You pay for what you use, and the key stays encrypted.')],
           caption='Company → AI Providers. Nothing is sent to a provider before you agree to it once.')
    tag(D, 'SCREENSHOT', APP)
    # ------------------------------------------------ Teams
    m('tour_teams')
    _image(D, k + 'Teams', 'Teams: The Org Chart Already Made Three. Add Your Own', shot('teams'), alt='Teams page with five teams and their structures',
           side=[('org', 'From the org chart', 'Social media marketing, Video production, Business development: a manager and everyone below.'),
                 ('users', 'Your team', 'Create team: a name, at least two members, a structure, a lead.'),
                 ('chat', 'Chat', 'Opens a room with the whole team. The lead answers and hands out the parts.')],
           caption='One agent can sit in two teams. Move a box on the chart and the team changes with it.')
    tag(D, 'SCREENSHOT', APP)
    s = D.new(); header(D, s, k + 'Teams', 'Three Ways to Organise a Team, and When Each One Wins', 'The three buttons on a team’s card, and above every task.')
    modes = [('network', 'Hub & Spoke', 'Sasha · social media', 'One lead splits the job, sends the parts out and writes one answer.', 'Pick it for a post, a report, a plan: one brief, one result.', 'The lead is the bottleneck.'),
             ('kanban', 'Kanban', 'Paco · video', 'The job becomes cards. Each card moves from To do to Review to Done.', 'Pick it for a video or a website: stages, with your approval between them.', 'Slower to start, easy to see where it is stuck.'),
             ('chat', 'A2A', 'Bella · offices', 'Any agent can write to any other, and ask back. It speaks the open Agent2Agent protocol.', 'Pick it for a deal between two sides, or an agent made with other software.', 'Hardest to follow: read the Execution page.')]
    for i, (ic, t, who, how, when, cost) in enumerate(modes):
        x = .6 + i * 4.1; dk = i == 1; card(s, x, 2.35, 3.9, 4.0, fill=CHAR if dk else WHITE); icon(s, ic, x + .25, 2.58, .62)
        text(s, x + 1.02, 2.5, 2.75, .45, t, 20, WHITE if dk else INK, bold=True, font=SERIF, autofit=False); text(s, x + 1.02, 2.95, 2.75, .3, who.upper(), 10.5, ACC, bold=True, autofit=False)
        text(s, x + .25, 3.45, 3.4, .95, how, 13.5, WHITE if dk else INK, minpt=11)
        text(s, x + .25, 4.45, 3.4, .95, when, 13, SOFT if dk else MUTED, minpt=10.5); text(s, x + .25, 5.5, 3.4, .7, cost, 12.5, PEACH if dk else ACC_D, bold=True, minpt=10)
    tip(D, s, 'You can change the structure for one task without changing the team: press another button before you send.', y=6.52)
    tag(D, 'ARCH', APP + ' ; A2A: https://github.com/a2aproject/A2A')
    # ------------------------------------------------ Work
    m('tour_work')
    _gif(D, k + 'the map, part 2', 'Then the Work Flows: From One Goal to a Job That Runs Itself', 'Projects → Tasks → Connectors and Skills → Scheduled Jobs → Agentic Workflows.', 'chain2',
         'five cards light up in turn: Projects, Tasks, Connectors and Skills, Scheduled Jobs, Agentic Workflows', 'Name one job you do every Monday. By the fifth card an agent starts it, and you still say yes at the end.',
         'Part 1 built the company; part 2 is a working day in it. The last box in the workflow is orange on purpose: Your yes. Automate the start of the work, never the approval.', label='THINK')
    tag(D, 'ARCH', APP)
    _image(D, k + 'Projects', 'Projects: Every Piece of Work Serves a Goal, or It Should Not Exist', shot('project'), alt='The project Launch video with its goal, tasks and memory',
           side=[('target', 'Goal it serves', 'Launch video serves “40,000 short-video views by 14 February”.'),
                 ('check', 'About says when it is done', '“Remy’s checklist passes, the CEO approves, it is posted on 1 February.”'),
                 ('list', 'Its own tasks', 'Each one shows where it is on the board.'),
                 ('memory', 'Its own memory', 'Rules and facts that only this project’s agents read.')],
           caption='Kopi Kaki has seven projects. When one is finished, press Archive: its memory is kept.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Tasks', 'Tasks: One Sentence In, Assigned to Anyone', shot('tasks'), alt='Tasks page with 29 open tasks',
           side=[('edit', 'Type it at the bottom', '“Prepare the launch poster by Friday” fills in the date for you.'),
                 ('users', 'Assign to…', 'A team, one agent, or a person. Faizal books the pop-up; Sasha’s team writes.'),
                 ('eye', 'Executions', 'How often agents worked on it, and how the last run ended.')],
           caption='The five buttons at the top show the same work in five ways: Tasks, Live team, Board, Execution, History.')
    tag(D, 'SCREENSHOT', APP)
    two(D, k + 'Work', 'Watch It Happen, or Walk Past the Board', 'Live team draws who is talking to whom. Board shows what is stuck.',
        ('task-open', 'One task open, with the hub and spoke picture of who worked on it', 'Inside one task', 'Sasha asked Rafi, Ivy, Farah, Lin and Pixel, and answered after nine minutes. Every message is listed.'),
        ('board', 'Kanban board with six columns', 'Board', 'Triage, To do, Running, Blocked, Review, Done. “Render the launch video” is blocked; three cards wait for you.'),
        'Review is your column. Nothing leaves it until a person presses the button.')
    tag(D, 'SCREENSHOT', APP)
    two(D, k + 'Work', 'Every Step Is Written Down, Including the Failures', 'Execution is the log. History is the story. Archive keeps what is closed.',
        ('execution', 'Execution page with seven runs and their steps', 'Execution', 'Seven runs: who, when, how long, which step. The red one says what went wrong, in words.'),
        ('history', 'History page with the last seven tasks', 'History', 'The last tasks with their answers. Open one to read it, or press Show its log.'),
        'When an agent surprises you, do not ask it why. Open Execution and read what it did.')
    tag(D, 'SCREENSHOT', APP)
    # ------------------------------------------------ Plugins
    m('tour_plugins')
    _image(D, k + 'Connectors', 'Connectors: The Hands That Reach Other Software', shot('connectors'), alt='Connectors page with two company connectors and ready-made ones',
           side=[('plug', 'Ready to connect', 'Gmail, Google Drive, Microsoft 365, Notion, Canva and many more, by group.'),
                 ('server', 'Add your own', 'Any service with an MCP address, or a program on this computer.'),
                 ('hand', 'It asks before it acts', 'Anything that sends, changes or deletes waits for your yes.'),
                 ('shield', 'Given per agent', 'Connected for the company is not connected for everyone. Switch it on agent by agent.')],
           caption='Kopi Kaki’s Pre-order app and Social scheduler are made-up addresses, so they stay off.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Skills', 'Skills: How We Do Things Here, Written Down Once', shot('skills'), alt='Skills page with four company skills',
           side=[('puzzle', 'Four of its own', 'Brand voice, compliance audit, 20-second script, office quote.'),
                 ('book', 'Add from library', '20 ready-made ones, from research to proofreading.'),
                 ('globe', 'Add from skills.sh…', 'Type owner/repo. Only the text is read; nothing in it is run.'),
                 ('brain', 'Learned skills', 'Agents write their own after a job. A lock stops them changing one.')],
           caption='A connector gives an agent a hand. A skill teaches the hand what to do. Most jobs need both.')
    tag(D, 'SCREENSHOT', APP + ' ; https://skills.sh')
    # ------------------------------------------------ Routines, workflows
    m('tour_routines')
    _image(D, k + 'Scheduled Jobs', 'Scheduled Jobs: Work That Starts While You Sleep', shot('new-job'), alt='The form for a new scheduled job',
           side=[('user', 'Agent', 'Who does it. Kopi Kaki ships with three: Mia, Paco and Sasha.'),
                 ('pen', 'What the agent should do', 'A full brief, as if you were not there. You will not be.'),
                 ('clock', 'Every…, Daily, Weekly, Cron', 'Morning brief: daily at 08:00.'),
                 ('megaphone', 'What it tells me', 'Everything, or only what you must act on.')],
           caption='The app must be open or in the menu bar, on a computer that is awake. The sample’s jobs arrive switched off.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'Agentic Workflows', 'Agentic Workflows: The Job Drawn Out, With Its Way to Fail', shot('workflow-open'), alt='The workflow Weekly launch video as a flow chart',
           side=[('route', 'Trigger, steps, report', 'The app draws each scheduled job as a flow you can check.'),
                 ('alert', 'Red boxes on the right', 'What happens when a step cannot run, and how to fix it.'),
                 ('gear', 'Two built in', 'Agent onboarding, and the monthly Ontology re-training.')],
           caption='The red cross marks the step where the last run stopped. The Execution tab says why, in words.')
    tag(D, 'SCREENSHOT', APP)
    # ------------------------------------------------ Reach: channels and the AI assistant
    m('tour_reach')
    _image(D, k + 'Channels', 'Channels: Your Staff, in Your Pocket', shot('channels'), alt='Channels page with seven chat services',
           side=[('send', 'Telegram', 'Every agent gets its own bot, so each one is a separate chat.'),
                 ('phone', 'WhatsApp, Discord, Slack, Matrix, Mattermost, Signal', 'One linked chat that the agents you choose share.'),
                 ('lock', 'They answer only you', 'Same memory, same tools, and the same question before they send or delete.')],
           caption='The computer at home must be awake with LahLah OPC open. Your phone is the remote control, not the office.')
    tag(D, 'SCREENSHOT', APP)
    _image(D, k + 'AI assistant', 'The Panel on Every Page: Ask Mia, or a Whole Team', shot('assistant'), alt='The AI assistant panel open beside the org chart',
           side=[('users', 'Who answers', 'One agent, a team, or a new group chat that you put together.'),
                 ('folder', 'Round + button', 'Attach files or a folder. Agents read and write inside that folder only.'),
                 ('sparkles', 'Starters', '“What needs me today?” is a good first question every morning.')],
           caption='Load Kopi Kaki and its working folder is in the menu: Sample folder: kopi-kaki.')
    tag(D, 'SCREENSHOT', APP)
    # ------------------------------------------------ all together
    m('tour_end')
    s = D.new(dark=True); header(D, s, k + 'all together', 'Follow One Goal Through the Whole App', '“Reach 2,500 app pre-orders by 31 January 2027” touches every part you have just seen.')
    steps = [('target', 'CEO Goals', 'You set the number and the date.'), ('brain', 'Mia', 'Reads the profile, the ontology and the memory, then plans.'),
             ('hand', 'You', 'Approve the plan: paid social stays within SGD 9,000.'), ('folder', 'Projects', 'Four projects serve the goal, each with its tasks.'),
             ('users', 'Teams', 'Sasha’s hub writes, Paco’s board films, Bella’s team sells to offices.'), ('plug', 'Skills and connectors', 'Brand voice in, app figures out.'),
             ('clock', 'Scheduled Jobs', 'The morning brief counts pre-orders every day at 08:00.'), ('megaphone', 'CEO Update', '1,140 in. One decision waits for you.')]
    for i, (ic, t, d) in enumerate(steps):
        r, c = divmod(i, 4); x = .6 + c * 3.08; y = 2.45 + r * 1.95; you = t in ('You', 'CEO Goals', 'CEO Update')
        card(s, x, y, 2.78, 1.7, fill=ACC_D if you else PANEL, shadow=False); icon(s, ic, x + .18, y + .18, .48, fill=WHITE if you else ACC, glyph=ACC_D if you else WHITE)
        text(s, x + .78, y + .14, 1.9, .56, t, 15, WHITE, bold=True, font=SERIF, anchor='m', minpt=11); text(s, x + .18, y + .82, 2.45, .8, d, 12, LIGHT if you else SOFT, minpt=9.5)
        if c < 3: text(s, x + 2.78, y + .62, .3, .4, '→', 18, PEACH, bold=True, align='c', anchor='m', autofit=False)
    tip(D, s, 'Orange is you. You start the loop, approve in the middle and decide at the end. The agents do the rest.', y=6.45, label='READ IT')
    tag(D, 'ARCH', APP)

# ---------------------------------------------------------------- the same tour as text (Learner Guide, lab checklist)
# (group, page, what it is, at Kopi Kaki, try this)
TOUR = [
    ('Company', 'Company menu', 'Switch between companies, open a sample, or add your own. Each company has its own agents, memory, tasks and board.', 'Kopi Kaki Co. and Drama Mama are the two samples.', 'Open the menu under the LahLah OPC name and read the list.'),
    ('Company', 'Company Profile', 'Company name, mission, vision, revenue model and about the business. Every agent reads it before each task.', 'Heritage kopi for a new generation; cups, app pre-orders and office subscriptions.', 'Read the five boxes. Find the price of the cold brew.'),
    ('Company', 'Company Ontology', 'The handbook in pages, up to 40. Agents see the list and open the pages a task touches. Only you change a page; an agent can only propose.', 'Customers, Suppliers, Processes, Policies, Products and Campaign.', 'Open Policies and read the ten rules.'),
    ('Company', 'Company Memory', 'How everyone behaves: instructions, facts, preferences and commitments, for the company, each project, each team and each agent. Keep protects an entry.', '“Nothing goes public without the CEO’s yes.”', 'Find the three instructions every agent follows.'),
    ('Company', 'Company Setting', 'How free the agents are: run on this computer, shell access, learning, coordinator, a person approves finished cards, webhooks, A2A. Also the theme, the team file and updates.', 'A person approves finished cards: on. Shell access: off.', 'Check that both are set that way.'),
    ('CEO', 'CEO Update', 'Opportunities, risks, schedules and answers from the agents, in one short list.', 'One problem: Paco has no video tool.', 'Open the line in red and read the reason.'),
    ('CEO', 'CEO Goals', 'The loop: goal, evaluate and plan, approve, act, review. It waits for you in every round.', '2,500 app pre-orders by 31 January 2027.', 'Open the first goal and find what Mia needs from you.'),
    ('CEO', 'CEO Appointments and CEO Calendar', 'Your diary as a list and as a month, with the tasks that are due.', 'A cold brew tasting with Hui Min and Faizal.', 'Add “Call the bank tomorrow at 3pm”.'),
    ('CEO', 'CEO Notes', 'Sticky notes for yourself. No agent reads them.', 'A worry about the Saturday pop-up.', 'Write one note and drag it.'),
    ('CEO', 'Prompt Library', 'Your best requests as templates, with {{blanks}} the form asks you to fill.', 'Six templates, such as Launch Post for a Drink.', 'Press Use on one and fill in the blanks.'),
    ('Workforce', 'Org Chart', 'Who reports to whom. Drag a box to move it, press + to hire below it, click it to edit.', 'The founder, 16 agents and two baristas.', 'Find the path from Pixel up to you.'),
    ('Workforce', 'Human', 'The people. Agents know a name and a role, not the contact details.', 'You, Hui Min and Faizal.', 'Open Faizal’s card and read the responsibilities.'),
    ('Workforce', 'Agent', 'One card for each agent: badge ID, model, manager, a switch to stop it, and Terminate. Opening it shows six tabs: Profile, AI Model, Memory, Tools & Skills, Channels and Routines.', 'Mia is A0001, Chief of Staff and coordinator.', 'Open Mia and visit all six tabs. Close without saving.'),
    ('LLM Models', 'AI Providers', 'What powers the agents: a subscription or an API key, nine cards, then a model. Use for all 16 AI agents… moves the whole company to your choice.', 'In Topics 2 and 3: OpenAI subscription, GPT-6.2 Sol. The sample arrives on Claude Haiku 5.5.', 'Press the OpenAI subscription card and read what it says: Not installed, Not signed in or Signed in with ChatGPT.'),
    ('Teams', 'Teams', 'Groups that work on one task together, as Hub & Spoke, Kanban or A2A, with a lead.', 'Sasha’s hub, Paco’s board, Bella’s A2A team.', 'Say which structure each team uses, and why.'),
    ('Work', 'Projects', 'A piece of work that serves one goal, with its tasks, its own memory and a clear “done when”.', 'Seven projects, from the website to the pop-ups.', 'Open Launch video and read when it is done.'),
    ('Work', 'Tasks', 'All the work in five views: Tasks, Live team, Board, Execution and History. Assign a task to a team, an agent or a person.', '29 open tasks; one card is blocked.', 'Open the Board and find the blocked card.'),
    ('Work', 'Archive', 'What you have closed, kept for reference.', 'Empty on the first day.', 'Look for it under Work.'),
    ('Connectors and Skills', 'Connectors', 'Other software your agents can use, through MCP. Anything that sends, changes or deletes waits for your yes. Given agent by agent.', 'Pre-order app and Social scheduler, both off.', 'Name one connector your own business would need.'),
    ('Connectors and Skills', 'Skills', 'Written ways of working you give to an agent: your own, from the library, from skills.sh or from a folder.', 'kopi-brand-voice and three more.', 'Open kopi-brand-voice and read its instructions.'),
    ('Scheduled Jobs', 'Scheduled Jobs', 'A job an agent starts by itself: every few minutes, daily, weekly or by a cron line. The app must be open.', 'Morning brief, daily at 08:00, switched off.', 'Open New scheduled job, read the form, cancel.'),
    ('Agentic Workflows', 'Agentic Workflows', 'Each scheduled job drawn as steps, with what goes wrong and every run. Agent onboarding and the monthly re-training are built in.', 'Weekly launch video: a red cross on the step where the last run stopped.', 'Open it, press Execution and read the reason.'),
    ('Channels', 'Channels', 'Chat with your agents from Telegram, WhatsApp, Discord, Slack, Matrix, Mattermost or Signal. They answer only you.', 'None connected.', 'Read what Telegram does that the others do not.'),
    ('Every page', 'AI assistant', 'The panel on the right: ask one agent, a team or a group chat, and attach a folder to get files back.', 'Ask Mia “What needs me today?”', 'Open the + menu and find Sample folder: kopi-kaki.'),
]

# which screen goes with which group in the Learner Guide
LG_IMG = {'Company': [('profile', 'Company → Company Profile: the five boxes every agent reads first'), ('ontology', 'Company → Company Ontology: the Policies page of Kopi Kaki Co.'), ('memory', 'Company → Company Memory: memory rules, then the instructions every agent follows')],
          'CEO': [('ceo-update', 'CEO → CEO Update: what needs you, in a few lines'), ('goal-open-0', 'CEO → CEO Goals: the loop waits at Review for the founder')],
          'Workforce': [('org', 'Workforce → Org Chart: the founder, two baristas and 16 AI agents'), ('agent-profile', 'One agent, six tabs: the Profile tab of Mia')],
          'LLM Models': [('v50/openai-sub', 'Company → AI Providers: OpenAI subscription, signed in with ChatGPT; then choose a model')],
          'Teams': [('teams', 'Workforce → Teams: a structure and a lead for each team')],
          'Work': [('project', 'Work → Projects: Launch video, the goal it serves, its tasks and its own memory'), ('board', 'Work → Tasks → Board: the Review column waits for a person')],
          'Connectors and Skills': [('connectors', 'Plugins → Connectors: ready-made connectors, by group'), ('skills', 'Plugins → Skills: four company skills and three ways to add more')],
          'Scheduled Jobs': [('new-job', 'Routines → Scheduled Jobs: the form for a new job')],
          'Agentic Workflows': [('workflow-open', 'Workflows → Agentic Workflows: Weekly launch video, with the step that failed in red')],
          'Channels': [('channels', 'Plugins → Channels: seven chat apps')],
          'Every page': [('assistant', 'The AI assistant panel, open beside the Org Chart')]}
LG_LEAD = {'Company': 'Start here. These pages say who the company is; an agent that has not read them gives you answers that would fit any business.',
           'CEO': 'These pages are for you, the one human in charge. Agents report into them and wait here for your decisions.',
           'Workforce': 'People and AI agents stand on one chart. Hire, brief, pause and let go from here.',
           'Work': 'A goal becomes projects, a project becomes tasks, and every task leaves a record.',
           'LLM Models': 'An agent without a model is a job description. Here you give all sixteen a brain, in one step.',
           'Teams': 'One agent does one job. A team needs a shape: who leads, who talks to whom, and where you approve.',
           'Connectors and Skills': 'A connector gives an agent a hand. A skill teaches the hand what to do.',
           'Scheduled Jobs': 'A routine is a task with a clock. The agent starts it; you still approve what it makes.',
           'Agentic Workflows': 'The same routine as a drawing, so that you can check the steps before you trust it.',
           'Channels': 'The same agents, from your phone.',
           'Every page': 'The panel on the right of every page is where most of your day happens.'}

def lg(ns, number):
    """Learner Guide section: every row of the sidebar, in the order of the slides."""
    import os
    h2, h3, p, table, img = (ns[k] for k in ('h2', 'h3', 'p', 'table', 'img'))
    h2(f'{number} LahLah OPC from top to bottom: every menu explained')
    p('Two lines explain the whole app. You build the company: Company → CEO → Human and Agent → LLM Models → Teams. Then the work flows: Projects → Tasks → Connectors and Skills → Scheduled Jobs → Agentic Workflows. '
      'Keep the app open on the sample company Kopi Kaki Co. and do the small job in the last column of each table. The screens were captured in version 4.34.0 on 2 January 2027; all names and numbers in them are made up.')
    for n, cap in (('chain1', 'Part 1, build the company: company, CEO, human and agent, LLM models, teams'), ('chain2', 'Part 2, let the work flow: projects, tasks, connectors and skills, scheduled jobs, agentic workflows')):
        img(asset('future', n + '.png'), cap, 6.3)
    groups = []
    for g in (t[0] for t in TOUR):
        if g not in groups: groups.append(g)
    for g in groups:
        h3(g if g != 'Every page' else 'The AI assistant'); p(LG_LEAD[g])
        table(['Page', 'What it is for', 'At Kopi Kaki', 'Try it now'], [t[1:] for t in TOUR if t[0] == g], [1.2, 1.75, 1.45, 1.4])
        for n, cap in LG_IMG[g]:
            f = asset('lahlah-opc', n + '.jpg') if '/' in n else shot(n); assert os.path.exists(f), f
            img(f, cap, 6.3 if n == 'org' else 3.4 if n in ('agent-profile', 'new-job') else 5.0)
    h3('One goal through the whole app')
    p('You write the goal “Reach 2,500 app pre-orders by 31 January 2027” in CEO Goals. Mia reads the Company Profile, the Company Ontology and the Company Memory, and proposes a plan. You approve it and add a limit: paid social stays within SGD 9,000. '
      'Four projects serve the goal, and their tasks go to Sasha’s, Paco’s and Bella’s teams. Skills give the posts their voice; a connector would bring in the figures of the app. Scheduled Jobs count the pre-orders every morning, and CEO Update tells you that 1,140 are in and that one decision waits for you.')
    table(['Three ways to organise a team', 'How the work travels', 'Pick it for', 'The price'], [
        ('Hub & Spoke', 'A lead splits the job, sends the parts out and writes one answer', 'A post, a report, a plan', 'The lead is the bottleneck'),
        ('Kanban', 'Cards move from To do to Review to Done', 'A video or a website, with your approval between the stages', 'Slower to start'),
        ('A2A (agent to agent)', 'Any agent can write to any other and ask back', 'A deal between two sides, or an agent made with other software', 'Hardest to follow: read the Execution page')])
