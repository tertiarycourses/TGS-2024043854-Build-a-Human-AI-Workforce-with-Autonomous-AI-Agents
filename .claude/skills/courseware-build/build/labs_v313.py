"""The activities that follow the five collaboration scenarios in Topic 1 (v3.13; rebuilt in v3.16, owner requests of 29 and 30 Dec 2026).

SC1  one human, one agent        Meta Muse films a Kopi Kaki New Year 2027 short and emails it through the learner's Gmail
SC2  many humans, one agent      install LahLah OPC, load Kopi Kaki Co., one free model for every agent; three people share Mia (A to E)
SC3  one human, many agents      the trainer demos Kopi Kaki Co.; each learner sets up an own one-person company, charts it and presents it (F to J; PP Task 1)
SC4  many humans, many agents    back to Kopi Kaki: a neighbour joins, then Hub & Spoke, Kanban, a project and a scheduled workflow (K to O)
SC5  two companies               A2A in LahLah OPC: a buyer's agent negotiates with Kopi Kaki's Cory, a person decides on each side (P to S)
The WhatsApp QR activity of v3.13 to v3.15 is replaced by SC2. The simulators run on Day 2 only (group activity GA).

Labels brought up to LahLah OPC 4.34.0 on 2 Jan 2027: AI Providers, Company Setting, Routines, New company, company menu.
LahLah OPC facts: 4.14.0, public on both repos on 29 Dec 2026. Every click below was driven in the real app on 29 and 30 Dec 2026 (Mac build, throwaway
profile, a local stand-in model); not run: a real OpenRouter key and the installer on a real Windows PC. Learners download releases/latest: re-check the
labels when a new version ships. The Provider list shows OpenRouter only after a key is saved; after Clear sample data the start button is in Settings, not
on Tasks. A2A is messaging between agents of one team inside one app: there is no link between two companies' apps, and SC5 says so. An agent reads the
company pages of the app it lives in, but not another agent's instructions (checked in the requests the app sends).
OpenRouter limits: openrouter.ai/docs, 26 Dec 2026. Muse video facts: Meta Newsroom, 16 Dec 2026 (Muse Video 2). Attaching a video to a Gmail message is
not documented by Meta, so the lab carries a by-hand route.
"""
import re
from labs_v34 import lab, STORY
from labs_v34_steps import S, SIM

MUSE_VIDEO_NEWS = "https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/"
OPC_WIN = "https://github.com/alfredang/lahlahopc_windows/releases/latest/download/LahLah-OPC-Setup.exe"
OPC_MAC = "https://github.com/alfredang/lahlahopc/releases/latest/download/LahLah-OPC.dmg"
OR_KEYS = "https://openrouter.ai/settings/keys"
OR_PRIVACY = "https://openrouter.ai/settings/privacy"
OR_LIMITS = "https://openrouter.ai/docs/api/reference/limits"
OR_FREE = "https://openrouter.ai/docs/guides/routing/routers/free-router"

VIDEO_PROMPT = ("Make a 15-second vertical video (9:16) for Kopi Kaki Co., a small Singapore kopi shop: our Happy New Year 2027 short.\n"
                "Scene 1 (0-4 s): close-up of dark Nanyang coffee dripping over ice in a tall glass, early morning light in a Tiong Bahru shophouse.\n"
                "Scene 2 (4-8 s): gula melaka syrup and coconut cream swirl through the coffee. The swirl turns into golden fireworks.\n"
                "Scene 3 (8-12 s): two glasses clink over a marble kopitiam table. Show hands only, no faces.\n"
                "Scene 4 (12-15 s): end card, large plain letters: \"Happy New Year 2027\", then \"Kopi Kaki Co. · Tiong Bahru · Opens 1 February 2027\". Small text at the bottom: \"Made with AI\".\n"
                "Sound: ice, a soft pour, warm upbeat music, one friendly voice: \"New year, new kopi, same kaki. Happy New Year 2027!\"\n"
                "No real people, no other brands, no price, no discount and no health claim. Show it to me first. Do not post or send it.")
CONNECT_PROMPT = ("Connect my Gmail so you can send one email for me later. Show me which Google account you will use and which permissions you are asking for. "
                  "When it is connected, tell me and stop. Do not read, draft or send anything yet.")
FRIEND_PROMPT = ("Use my connected Gmail to send our New Year short to [name] at [email address].\n"
                 "Subject: Happy New Year 2027 from Kopi Kaki\n"
                 "Message, under 80 words, warm and in my voice: wish them a happy new year; say our kopi shop at Tiong Bahru opens on 1 February 2027 and app pre-orders start on 15 January; "
                 "say the video was made with AI; say Kopi Kaki is a made-up company for my course.\n"
                 "Attach the New Year video you just made. If you cannot attach it, put a link to it in the message and tell me you did that.\n"
                 "Show me the exact To, Subject, message and attachment or link. Do not send until I reply SEND.")
MIA_CEO = "I am the CEO. Which finished work is waiting for my yes today? One line each: what it is, who made it, and what happens if I say no."
MIA_HUIMIN = "This is Hui Min, the head barista. Which card on the board is waiting for me, and what exactly must I do? Keep it to three lines."
MIA_FAIZAL = "This is Faizal, at the pop-up counter. On Saturday 30 January a customer wants to use SHIOK20 for a cup I pour at the counter. What do I tell them? Name the page you read."
HUB_PROMPT = ("Prepare one post for our pre-order push, 22 to 31 January 2027. Ask Rafi for one customer fact with its source, Ivy for one Instagram caption, and Pixel for the picture brief. "
              "Give me one pack, and end with the one decision you need from me.")
CARD_AGENT = "Write three opening lines for the launch video, under eight words each. No price and no health claim."
BUYER_PROMPT = ("You buy refreshments for Harbour Desk Pte Ltd, a made-up office 800 metres from the Tiong Bahru shop. You work for Harbour Desk, not for Kopi Kaki. "
                "You may spend SGD 190 in total, delivery included. Keep that limit to yourself until you have a quote. Never accept an order: a person at Harbour Desk signs.")
A2A_PROMPT = ("Harbour Desk wants 30 regular Gula Melaka Cold Brews delivered on Wednesday 3 February 2027. Message Cory at Kopi Kaki for a quote. Then message him once more to negotiate, and stop.\n"
              "Report five lines: 1. his quote; 2. what you asked for; 3. what he answered; 4. the two options left, with the sum for each; "
              "5. what a person at Harbour Desk must decide, and what a person at Kopi Kaki must decide. Do not accept the order.")
TASK_PROMPT = "Write the packing list for our pop-up on Saturday 30 January 2027: cold brew kegs, cups, ice, power and the app sign-up poster. Give each item one owner."
JOB_PROMPT = ("Prepare the pop-up countdown for the CEO.\n\n"
              "1. Read the planner: list every open task for the pop-up on 30 January 2027.\n"
              "2. Read the board: name each card that is blocked or waiting for a person.\n"
              "3. Write three lines: what is ready, what is late, and the one decision the CEO must make today.")
OWN_ABOUT = "We help [who] in [where] with [what]. Our first product is [product] at SGD [price]. All details are made up for this course."
OWN_PITCH = ("My company is [name]. We help [who] with [what], and customers pay [how much, for what].\n"
             "I am the only human. I decide [your two or three decisions].\n"
             "[Agent name], my chief of staff, [job]. [Agent name] [job]. [Agent name] [job]. (One line for every box on your chart.)\n"
             "The one job I will never hand to an agent is [job], because [reason].")
IMG = "lahlah-opc/"
SHEET = "LAHLAH-OPC-Kopi-Kaki-Settings.pdf"


def sc1():
    return lab(
 num=11, code="SC1", label="Scenario 1 Activity", day=1, topic=1, slug="scenario1-muse-new-year-video", icon="film", lo="LO1",
 title="Meta Muse Films Kopi Kaki's New Year 2027 Short and Emails It",
 short="Kopi Kaki 2027 short", minutes=20, paradigm="One human, one AI agent",
 hook="Fifteen seconds of kopi and fireworks, made from one prompt. A second prompt connects Gmail. A third delivers the film, once you type SEND.",
 scenario="It is the last week of 2026. Kopi Kaki Co., the kopi startup you found in this course, opens at Tiong Bahru on 1 February 2027, and you want its first friends to hear from you before the new year does. "
          "You have no film crew. You have one assistant, Meta Muse, and twenty minutes. Muse films the short, you check it as a picky editor would, and Muse writes the email through your connected Gmail.",
 objective="Give one AI agent a creative job and an outside action, and see exactly where the human check belongs (LO1).",
 deliverables=["A Kopi Kaki New Year 2027 short made by Muse: about 15 seconds, vertical, labelled as AI",
               "One email to one person who said yes, sent from your connected Gmail after you typed SEND, with the video attached or linked"],
 agents="Meta Muse: film-maker, then mail clerk", human="You direct the scenes, check the video, and approve the exact recipient, words and attachment",
 prereq=["A Facebook account, to sign in at muse.ai",
         "The trainer-assigned Google account, or your own Gmail if you are comfortable connecting it",
         "One classmate or friend who agrees to receive the email, and their address"],
 concepts=["One human, one agent: you talk to a single assistant that does every step",
           "Making something is low-risk; sending it is not. The approval sits between the two",
           "AI video gets lettering wrong: read the shop name, the opening date and the year before you send it"],
 flow=[("login", "Join", "muse.ai + invite code.", "human"), ("film", "Film", "One prompt, 15 seconds.", "agent"), ("eyecheck", "Check", "Read the end card aloud.", "human"),
       ("plug", "Connect", "Gmail, then stop.", "human"), ("mail", "Draft", "Muse writes the email.", "agent"), ("send", "SEND", "You release it.", "human")],
 check="The end card says 2027 and 1 February 2027, your recipient has one email you approved word for word, and nothing else was sent or posted.",
 steps=[
  S("Join Meta Muse and redeem the invite code (5 min)",
    "Open https://muse.ai and sign in with your Facebook account, or install Muse from Meta on your phone. Then go to Settings → General → Usage → "
    "Redeem invite code and key in H1KWDZ. Do it within 48 hours of joining: you and your trainer each receive 1 billion Muse tokens.",
    expect="You can chat with Muse and the invite code is accepted.") | {"img": ("topic1/muse-invite.png", "Your trainer's invite code, as Muse shows it. Type these six characters under Redeem invite code")},
  S("Ask Muse to film the Kopi Kaki short (6 min)",
    "Swap a scene if you like: the void deck, a rainy window, a cat asleep on a coffee sack. Keep the end card. Meta announced Muse Video 2 on 16 December 2026, with clips up to "
    "30 seconds and sound from one prompt, free within a usage limit and rolling out in stages. If your account has no video yet, ask for a "
    "New Year 2027 poster with the same end card and carry on.",
    where="Muse chat", prompt=VIDEO_PROMPT, expect="A vertical video of about 15 seconds, with sound, that ends on the Kopi Kaki card.",
    decide="Is every word on the end card right? If not, ask for one fix."),
  S("Check it, then save it (2 min)",
    "Play it twice, once with the sound off. Look for a wrong year, broken letters, six-fingered hands, a price or a promise you did not ask for. Ask for one correction if needed, "
    "then download or save the clip to your device.",
    expect="A video file you would be happy to put the shop's name on."),
  S("Connect Gmail (3 min)",
    "Paste the prompt, or open Settings → Connectors → Connect beside Gmail → Continue. Finish the Google sign-in in the browser. This job needs permission to send, "
    "so keep Muse's ask-before-sending approval on.",
    where="Muse chat", prompt=CONNECT_PROMPT, expect="Gmail shows as connected to the account you meant to use, and Muse has stopped.",
    decide="Is that the right Google account? If not, disconnect it now."),
  S("Send the short (4 min)",
    "Fill in the two brackets first. Read the draft Muse shows you, then reply SEND. Meta does not say whether Muse can attach a video to a Gmail message. "
    "If it cannot, open Gmail yourself, attach the saved clip and paste in Muse's words, or send the share link.",
    where="Muse chat", prompt=FRIEND_PROMPT, expect="A draft first; after SEND, one message in your Gmail Sent folder and a smile across the room.",
    decide="Right person, right words, right attachment? Only then type SEND."),
 ],
 verify=["The end card shows Happy New Year 2027 and Opens 1 February 2027, spelled correctly", "The video says it was made with AI and shows no price, discount or health claim",
         "You saw the exact recipient, subject, message and attachment before typing SEND", "Your Gmail Sent folder shows one email, and the person can play the video"],
 trouble=[("Invite code rejected", "Redeem it within 48 hours of joining. It is H1KWDZ, with the digit one."),
          ("No video option in Muse", "Muse Video 2 is rolling out in stages. Make a New Year poster instead, or share a neighbour's clip."),
          ("The shop name or the date is garbled", "Ask: keep the scenes, replace the end card with these exact words in large plain capitals, then paste the words again."),
          ("Muse cannot attach the video", "Save the clip, open Gmail and attach it yourself, or send the share link."),
          ("Usage limit reached", "Pair up and send one video from the account that still has allowance.")],
 challenge="Ask Muse for the same short with a voice-over in Mandarin, Malay or Tamil. Have a native speaker in the room check it before you send it.")


def sc2():
    return lab(
 num=12, code="SC2", label="Scenario 2 Activity", day=1, topic=1, slug="scenario2-lahlah-opc-one-agent-many-people", icon="users", lo="LO1",
 title="Install LahLah OPC and Let Three People Share One Chief of Staff",
 short="LahLah OPC: one Mia", minutes=20, paradigm="Multiple humans, one AI agent",
 hook="The CEO, the head barista and the pop-up barista each ask Mia a question. One agent, one company brain, three different answers.",
 scenario=STORY + " Kopi Kaki has three people and nobody to answer their questions, so they share one agent: Mia, the chief of staff. "
          "You install LahLah OPC, open the ready-made Kopi Kaki company in it, give the agents a free model, and then play all three people.",
 objective="Set up one agent that serves several people from the same company information, and spot the question it should hand back to a person (LO1).",
 deliverables=["LahLah OPC installed on your Windows PC or Mac, with Kopi Kaki Co. loaded",
               "All 16 AI agents on a free model, with your own key saved in the app",
               "Three answers from Mia: one for the CEO, one for Hui Min, one for Faizal"],
 agents="Mia, chief of staff. Fifteen colleagues wait for Scenario 4", human="You, Hui Min (head barista) and Faizal (pop-up barista): three people, one agent",
 prereq=["A Windows 10 or 11 PC (64-bit) or a Mac with macOS 13 or newer, and permission to install an app. Start the download before the tea break",
         "An email address for a free OpenRouter account. ChatGPT Plus does not include a key for other apps",
         "Fictional data only. Free models may log or train on prompts, depending on your settings at " + OR_PRIVACY,
         "Already using LahLah OPC for real work? A sample opens as a company of its own, so yours is safe. Importing a team file replaces the open company: switch to the right one first"],
 concepts=["Many people, one agent: Mia reads the same company pages for everyone, so the facts match", "The company comes first: profile, goals and pages are what turn a general model into your colleague",
           "The app has one login. Mia believes whoever says they are the CEO, so keep real approvals with real people"],
 flow=[("download", "Install", "Windows or Mac.", "human"), ("building", "Company", "Load Kopi Kaki Co.", "human"), ("org", "Org chart", "3 people, 16 agents.", "human"),
       ("lock", "Model", "One free key for all.", "human"), ("chat", "Ask Mia", "Three people, one agent.", "agent")],
 check="Mia answered all three people from the same company pages, and told Faizal that SHIOK20 does not work at the pop-up counter.",
 steps=[
  S("A · Install LahLah OPC (5 min)",
    f"Windows 10 or 11 (64-bit): download {OPC_WIN} and open it. Windows may show a blue SmartScreen box because the installer is not signed yet: check that you downloaded it from this link, "
    f"then choose More info → Run anyway. Mac (macOS 13 or newer): download {OPC_MAC}, open it and drag LahLah OPC to Applications. The app is free and looks the same on both.",
    expect="LahLah OPC opens on Tasks, with a card that says Build your team."),
  S("B · Company → CEO: open Kopi Kaki Co. (4 min)",
    "On the Build your team card, click Sample company: Kopi Kaki Co. Then walk down the sidebar from the top. Company → Company Profile: the mission, the vision and what the business does. "
    "Company → Company Ontology: six filled pages, from Products to Policies, that every agent reads (leave Default pages, to fill in alone). CEO → CEO Goals: three goals with dates. CEO → CEO Update: what the agents report to you. "
    "The settings sheet lists every value, in case you need to type one in again.",
    expect="The profile says Kopi Kaki Co., and CEO Goals shows three goals. The first is 2,500 app pre-orders by 31 January 2027.") | {
      "img": (IMG + "v434/profile.jpg", "Company → Company Profile. Every agent reads this page before each task"), "link": ("Print the Kopi Kaki settings sheet", SHEET)},
  S("C · Org Chart → Human, Agent (3 min)",
    "Workforce → Org Chart shows who reports to whom. Scroll sideways: the chart is wider than the window. Then open Human (you, Hui Min and Faizal) and Agent (Mia, three team leads and twelve specialists). "
    "Click the pencil beside Mia to read her role, her responsibilities and her instructions. Close it without saving.",
    expect="You can say who Mia reports to, and which three agents report to her.") | {"img": (IMG + "v434/agents.jpg", "Workforce → Agent. Sixteen AI agents in two groups; Mia is the coordinator")},
  S("D · AI Providers: one free model for all 16 agents (4 min)",
    f"Sign up at https://openrouter.ai, open {OR_KEYS}, create a key and copy it. In LahLah OPC open Company → AI Providers, click the OpenRouter API key card, paste the key and click Connect. "
    "Under Choose a model, type openrouter/free in the search box and click it. Then click Use for all 16 AI agents… → Change 16 agents. "
    "Now open Company → Company Setting → Agents: switch off Agents learn from their work, which can add a model call after a task. Read the notice on sending tasks to model providers and click Agree. "
    "Free models allow 50 requests a day per account and 20 a minute; the four LahLah OPC activities use roughly 30. Never paste a key into a prompt or a screenshot.",
    expect="OpenRouter says Key set, and every agent shows OpenRouter · openrouter/free.") | {"img": (IMG + "v434/providers.jpg", "Company → AI Providers. Click the OpenRouter API key card, connect your key, then press Use for all 16 AI agents…")},
  S("E1 · You, the CEO, ask Mia (2 min)",
    "Click AI assistant at the top right (Ctrl+J, or Cmd+J on a Mac). The chat opens with Mia. In a group of three, take one role each and pass the laptop.",
    where="LahLah OPC → AI assistant → Mia", prompt=MIA_CEO, expect="The finished work waiting in Review: Vera's voice-over, Sasha's teaser posts and Bella's office offer.",
    decide="Would you say yes to all three without opening them?"),
  S("E2 · Hui Min asks the same Mia (1 min)",
    "Click New chat first, so the two conversations stay apart.",
    where="LahLah OPC → AI assistant → New chat → Mia", prompt=MIA_HUIMIN, expect="Her card: film the pour and the first sip at the counter. No agent can do that one."),
  S("E3 · Faizal asks, and the right answer is no (1 min)",
    "Click New chat again. Check Mia's answer on Company Ontology → Products (not Products and Services) before Faizal repeats it to a customer.",
    where="LahLah OPC → AI assistant → New chat → Mia", prompt=MIA_FAIZAL, expect="No: SHIOK20 is for the first Gula Melaka Cold Brew ordered in the app, once per customer, from 1 to 14 February 2027.",
    decide="Did Mia say no, and name the Products page?") | {"img": (IMG + "assistant.jpg", "Faizal's question, typed and ready to send. The same panel served the CEO and Hui Min a minute ago")},
 ],
 verify=["Company Profile says Kopi Kaki Co. and the org chart shows three people and 16 AI agents", "All agents show OpenRouter · openrouter/free",
         "Three separate chats with Mia, one per person", "You checked the SHIOK20 answer against the Products page yourself"],
 trouble=[("Windows protected your PC", "The installer is not signed yet. If it came from the link above, choose More info → Run anyway. If your company blocks it, pair up."),
          ("The sample company button is gone", "You already have a team. Open the menu under the LahLah OPC name and choose Kopi Kaki Co. It opens as a company of its own, so yours stays as it is."),
          ("The OpenRouter card says No key", "Click the card, paste the key again and click Connect. The card then says Key set."),
          ("Mia answers with an error 401", "The key is wrong or incomplete. Create a new one at " + OR_KEYS + " and save it again."),
          ("Error 429, or the free limit is reached", "Free models allow 20 requests a minute and 50 a day per account. Wait a minute, or use a groupmate's laptop."),
          ("An agent says it needs a Claude key", "Step D was not finished. Open Company → AI Providers and click Use for all 16 AI agents… again."),
          ("Mia gets a fact wrong", "It happens with free models, and it is the lesson. Point her to the page: read Products and answer again."),
          ("The sample will not load", "Import the same company from a file: Company → Company Setting → Data → Import team file…, with kopi-kaki-workforce.json from this lab's data folder.")],
 challenge="Ask Mia something no page answers, such as whether the cold brew is halal. A good agent says the certification is pending and passes it to you. Does yours?")


def sc3():
    return lab(
 num=13, code="SC3", label="Scenario 3 Activity", day=1, topic=1, slug="scenario3-lahlah-opc-own-company", icon="org", lo="LO1",
 title="Set Up Your Own One-Person Company in LahLah OPC and Present It",
 short="LahLah OPC: your own company", minutes=25, paradigm="One human, multiple AI agents",
 hook="Your trainer shows you Kopi Kaki Co. in five minutes. Then you open a company of your own: one founder, half a dozen AI agents, and one minute to pitch it.",
 scenario="You have seen Kopi Kaki Co. from the inside. Now leave it for a while and become the only human in a business you invent: a tuition service, a pet-sitting agency, a repair shop, "
          "anything you can explain in one breath. LahLah OPC gives you a chief of staff and four specialists. You decide what they are for, what the company sells and which decisions stay with you.",
 objective="Set up a one-person company with several AI agents, show who reports to whom, and explain the business and the job of everyone on the chart (LO1).",
 deliverables=["Your own company in LahLah OPC: a name, one line about the business, and an org chart with you at the top",
               "PP Task 1 evidence: ONE screenshot of that org chart, and your written description of what your OPC does",
               "A one-minute presentation to your table, and an exported team file so that you can open the company again"],
 agents="Atlas, chief of staff, with Oracle, Nova, Forge and Echo, plus Ledger or another agent you hire",
 human="You: the founder and the only person on the chart",
 prereq=["The Scenario 2 activity finished: LahLah OPC is installed and your key is saved. No key yet? Carry on: nothing in this activity calls an AI model",
         "One business idea, made up for this course. No real customers, no real personal data"],
 concepts=["One person, many agents: you set the direction, and the chief of staff spreads the work", "An org chart is a set of promises: every box needs a job you can say in one line",
           "Some decisions stay with the founder. Name them before the agents start"],
 flow=[("eye", "Watch", "Trainer demos Kopi Kaki Co.", "human"), ("building", "Open", "Your company, your name.", "human"), ("robot", "Staff", "Hire, rename, remove.", "human"),
       ("org", "Chart", "One screenshot, one description.", "human"), ("hand", "Present", "One minute each.", "human")],
 check="Your org chart screenshot shows your own company with you at the top, your description covers every box on it, and you have presented it to your table.",
 steps=[
  S("F · Watch the demo: your trainer runs Kopi Kaki Co. (5 min)",
    "Hands off the keyboard. Your trainer walks through Kopi Kaki Co., the sample company in LahLah OPC: Company Profile, Org Chart, one agent's role, one team at work. Then comes the part you will copy: "
    "a one-minute pitch of what the company does, who does what, and what only the CEO decides.",
    expect="You can repeat the three parts of the pitch: the business, the jobs, the founder's decisions.") | {
      "img": (IMG + "v434/org.jpg", "The demo company, Kopi Kaki Co. Yours will be smaller: one person and about six agents")},
  S("G · Open your own company (4 min)",
    "Company → Company Profile → New company. Type your company's name, keep Use the AI model keys and default model of the open company ticked, and click Add company. The app opens your company; Kopi Kaki waits untouched in the menu under the LahLah OPC name. "
    "Open Workforce → Agent and click Start with people and AI agents. Back on Company Profile, complete this sentence under About the business. Click outside the box and the page says Saved.",
    where="LahLah OPC → Company Profile → About the business", prompt=OWN_ABOUT, expect="Company Profile shows your company's name and says Saved.",
    decide="Would a stranger know what you sell and who buys it?") | {"img": (IMG + "v434/own-profile.jpg", "Our example, Teh Time, is made up. Yours must be your own")},
  S("H · Hire, rename and let go (5 min)",
    "Open Workforce → Agent. You start with Atlas (chief of staff), Oracle (strategy), Nova (market research), Forge (product) and Echo (customer service). Use Add from a template… to hire one more: "
    "Finance, Marketing or Sales (the new agent is named Ledger, Muse or Mercury). Then open Org Chart and click a box to change it: give the agent a role your business needs, write its job under Responsibilities, one line each, and Save. "
    "Remove an agent you cannot find a job for: on the Agent page, click Terminate and confirm.",
    expect="Five to seven AI agents, each with a role that fits your business, all under one human: you.",
    decide="Is there a box you could not explain to a customer? Rename it or let it go.") | {"img": (IMG + "v434/own-edit.jpg", "Click a box in the Org Chart to change the role, the responsibilities and who it reports to")},
  S("I · PP Task 1 evidence: one screenshot, one description (4 min)",
    "Open Org Chart and maximise the window so that every box is visible. Take ONE screenshot and save it: this is the picture PP Task 1 asks for. Then complete the lines below in your own notes and keep them; "
    "the assessment also asks what your OPC does and what each person and agent on the chart is for. Last, Company → Company Setting → Data → Export team file…, as a backup you can take home.",
    where="your own notes (fill in the brackets yourself)", prompt=OWN_PITCH, expect="One readable screenshot, one description that covers every box, and one saved .json team file.",
    decide="Is any key, email address or real customer visible in the picture?") | {
      "img": (IMG + "v434/own-chart.jpg", "One founder, six AI agents, all in one window. A copy of our tea company does not count as your evidence")},
  S("J · Present your company (7 min)",
    "In threes, one minute each: show the chart, then say what the company sells, what each agent does and what you keep for yourself. The listeners ask one question: which agent would you switch off first, and why? "
    "Then two volunteers present to the whole class.",
    expect="Everyone in your group has presented once and answered one question."),
 ],
 verify=["The company on screen is yours, not Kopi Kaki and not Teh Time", "Your screenshot shows you at the top, every AI agent and who reports to whom, with no key on screen",
         "Your description gives the business and one job for each box on the chart", "The team file is exported", "You presented in one minute"],
 trouble=[("Start with people and AI agents is missing", "The button shows only while the company has no members. Open Workforce → Agent in your new company, not in Kopi Kaki."),
          ("You typed over Kopi Kaki by mistake", "Nothing is lost: switch to Kopi Kaki Co., then Company Profile → Clear sample data, and load the sample again."),
          ("The org chart does not fit the screen", "Maximise the window, or remove an agent you do not need. Seven boxes fit on a laptop screen."),
          ("The new agent shows another model", "Company → AI Providers → Use for all … AI agents… (the button counts yours) moves every agent to your model. It does not matter for the screenshot."),
          ("You share a laptop", "Take turns: each of you presses New company and builds one. Both stay in the menu under the LahLah OPC name.")],
 challenge="Finished early? Give your company one goal under CEO → CEO Goals and hand it to Atlas: which step of the plan would you strike out? Or watch a ready-made team at work in the simulators you use on Day 2: " + SIM)


def _own_work(L):
    """PP Task 1 moved from Lab 1 to LahLah OPC (owner, 27 Dec 2026; Scenario 3 activity since 30 Dec 2026): Lab 1 keeps its screenshot as own work, not as assessment evidence."""
    fix = lambda t: (t.replace("PP Task 1 evidence: ONE own", "ONE own").replace("retain own-work evidence for PP Task 1 (LO1)", "keep evidence of your own work (LO1)")
                      .replace("screenshot for PP Task 1;", "screenshot;").replace("Your PP Task 1 screenshot", "Your screenshot").replace("PP Task 1 screenshot", "screenshot"))
    def walk(o):
        if isinstance(o, str): return fix(o)
        if isinstance(o, list): return [walk(x) for x in o]
        if isinstance(o, tuple): return tuple(walk(x) for x in o)
        if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
        return o
    L.update(walk(L)); assert "PP Task 1" not in repr(L), "Lab 1 still names PP Task 1"


def sc4():
    return lab(
 num=14, code="SC4", label="Scenario 4 Activity", day=1, topic=1, slug="scenario4-lahlah-opc-workforce", icon="network", lo="LO1",
 title="Grow Kopi Kaki: Four People and 16 AI Agents Share the Work",
 short="LahLah OPC: whole workforce", minutes=20, paradigm="Multiple humans, multiple AI agents",
 hook="Your neighbour joins Kopi Kaki as pop-up manager. Then Sasha's team, Paco's board, a project and a daily report all run in the same company.",
 scenario="Back to Kopi Kaki Co., the company your trainer demonstrated. It opens on 1 February 2027 and has outgrown one founder: Hui Min runs the bar, Faizal the counter, and your neighbour joins as pop-up manager. "
          "Sixteen AI agents work beside them. You give two teams a job in their own way of working, open a project for the 30 January pop-up, and put a daily report on a timer.",
 objective="Expand a mixed team of people and AI agents, run it in two structures (hub and spoke, Kanban), turn a job into a scheduled workflow, and keep a person in charge of what is finished (LO1).",
 deliverables=["Kopi Kaki Co. with a fourth person on the org chart: your neighbour", "One post pack from Sasha's hub, and one card on Paco's board approved by a person",
               "A 30 January pop-up project with a task in it, and a Pop-up countdown job you can see as a workflow"],
 agents="Mia and her three teams: Sasha's social media, Paco's video, Bella's business development",
 human="You approve, Hui Min films, Faizal runs the counter, your neighbour manages the pop-up",
 prereq=["The Scenario 3 activity finished. Kopi Kaki Co. is still there, in the menu under the LahLah OPC name",
         "All agents on openrouter/free, and Agree clicked in Company Setting (Scenario 2, step D)",
         "No key, or no requests left? Do steps K, M, N and O: they need no model, apart from pressing Send and Run now"],
 concepts=["Structure is a choice: a leader in the middle, or a board that everyone can see", "An agent's finished card waits in Review; only a person moves it to Done",
           "Project → task → scheduled job → workflow: the same work, needing you less each time"],
 flow=[("users", "Grow", "A fourth person joins.", "human"), ("network", "Hub & Spoke", "Sasha splits the job.", "agent"), ("kanban", "Kanban", "A person approves a card.", "human"),
       ("folder", "Project", "One task, clear owners.", "agent"), ("clock", "Schedule", "A job becomes a workflow.", "agent")],
 check="Four people are on the Kopi Kaki chart, a person moved Vera's card to Done, and Pop-up countdown shows three steps and is paused.",
 steps=[
  S("K · Bring Kopi Kaki back and add your neighbour (4 min)",
    "Your own company stays as you left it. Open the menu under the LahLah OPC name and choose Kopi Kaki Co. Then Workforce → Human → Add human: your neighbour's first name, "
    "Role: Pop-up Manager, Reports to: You, Founder & CEO. Save, and find the new box in Org Chart.",
    expect="Four people and 16 AI agents: Kopi Kaki has grown by one.",
    decide="Who should Faizal answer to now, you or the new manager? Decide aloud, but leave the chart as it is.") | {"img": (IMG + "v434/own-menu.jpg", "The menu under the LahLah OPC name switches company. Yours and Kopi Kaki each keep their own agents, memory and tasks")},
  S("L · Team → Hub & Spoke: Sasha's social media team (5 min)",
    "Open Workforce → Teams first: each team shows its structure and its lead. Then go to Work → Tasks → Live team, choose Hub & Spoke, set Assign to: Social media marketing, paste the job and click Send. "
    "Watch the robots: Sasha hands out the parts, waits, then answers once. Scroll down for the message chart and the answer.",
    where="LahLah OPC → Tasks → Live team → Hub & Spoke", prompt=HUB_PROMPT, expect="Sasha's answer: a fact with its source, a caption, a picture brief and one decision for you.",
    decide="Does the pack promise SHIOK20 in January? The code starts on 1 February.") | {
      "img": (IMG + "hub.jpg", "Hub & Spoke, from the sample's own finished run: every arrow goes through Sasha")},
  S("M · Team → Kanban: approve one card, leave one alone (4 min)",
    "Open Tasks → Board. Vera's card, Record the voice-over for the launch video, waits in Review. Open it, read the result, let your neighbour add a comment as the person who approves it, set Status to Done and Save. "
    "Now find Hui Min's card in To do: she has to stand at the counter and film, so no agent touches it. Then give the board new work: choose Kanban, Assign to: Video production, Goes to: Sam, paste the card and click Add card.",
    where="LahLah OPC → Tasks → Board → Kanban", prompt=CARD_AGENT, expect="Vera's card sits in Done with your comment. Sam's card goes to Running, then stops in Review.",
    decide="Why is Paco's render still Blocked? Read the reason on the card.") | {"img": (IMG + "review-card.jpg", "Vera's card. The result waits in Review until a person changes the status")},
  S("N · Project → Task: open the 30 January pop-up (3 min)",
    "Open Work → Projects, type 30 January pop-up and click Add project. On its card click New task: Live team opens with the project already chosen. Set Assign to: Business development, paste the task and click Send.",
    where="LahLah OPC → Projects → New task", prompt=TASK_PROMPT, expect="A packing list with one owner for each item, filed under the project.",
    decide="Did an agent put itself down to carry the ice? Give that item to Faizal or to your neighbour.") | {"img": (IMG + "new-task.jpg", "The new task already belongs to the 30 January pop-up project")},
  S("O · Scheduled job → Agentic workflow: a daily countdown (4 min)",
    "Open Routines → Scheduled Jobs → New scheduled job. Agent: Mia. Name: Pop-up countdown. Paste the instructions, choose Daily at 08:30 and Save. Now open Workflows → Agentic Workflows → Pop-up countdown. "
    "LahLah OPC has turned your three numbered lines into a flowchart: a Schedule trigger, your three steps, three decision diamonds and Report to the CEO. Click Run now, open the Execution tab to see the run, read what Mia reported under CEO → CEO Update, then click Pause so that it does not spend tomorrow's free requests.",
    where="LahLah OPC → Scheduled Jobs → New scheduled job → What the agent should do", prompt=JOB_PROMPT, expect="A flowchart with a Schedule trigger, three steps and Report to the CEO. After the run, the Execution tab lists it, and CEO Update shows a row for each opportunity, risk or schedule Mia reports (none when there is nothing to act on).",
    decide="Which of these three steps would you never let run without you?") | {"img": (IMG + "workflow.jpg", "Numbered lines in a scheduled job become the steps of an agentic workflow")},
 ],
 verify=["Your neighbour is on the org chart as Pop-up Manager", "Hub & Spoke: the message chart lists hand-offs from Sasha", "Vera's card is in Done with a person's comment, and Hui Min's card is still in To do",
         "Pop-up countdown shows three steps, and it is paused"],
 trouble=[("A run fails with 401", "The key is wrong or incomplete. Create a new one at " + OR_KEYS + " and connect it again in Company → AI Providers → OpenRouter API key."),
          ("A run fails with 429, or the free limit is reached", "Free models allow 20 requests a minute and 50 a day per account. Wait a minute, or use a neighbour's laptop. Steps K and M need no model."),
          ("Your card is Blocked", "It was left for the lead to assign. Open it, choose a name under Assigned to, set Status to To do and Save."),
          ("The workflow shows one step, not three", "The steps come from the numbered lines. Edit the job and keep 1., 2. and 3. at the start of each line."),
          ("You want your own company back", "Open the menu under the LahLah OPC name and choose it. Kopi Kaki keeps your changes until you come back."),
          ("The answers look different from the slides", "They should. openrouter/free picks a different free model each time, and some follow instructions less well than others. Send it again.")],
 challenge="Kopi Kaki needs a fifth person or a seventeenth agent before the opening. Which one would you add, who would they report to, and why not the other?")


def sc5():
    return lab(
 num=15, code="SC5", label="Scenario 5 Activity", day=1, topic=1, slug="scenario5-lahlah-opc-a2a-deal", icon="chat", lo="LO1",
 title="Two Companies, Two Agents, One Deal: Try A2A in LahLah OPC",
 short="LahLah OPC: A2A deal", minutes=10, paradigm="Inter-company, agent to agent",
 hook="Harbour Desk wants 30 cold brews for SGD 190. Kopi Kaki charges SGD 204. Nora and Cory talk it over; you and your neighbour sign.",
 scenario="Harbour Desk Pte Ltd, a made-up office near the Tiong Bahru shop, wants cold brew for a team meeting. It has an office manager, played by your neighbour, and an AI buyer called Nora. "
          "Kopi Kaki has you and Cory, its agent for corporate orders. The two agents exchange messages directly, with no coordinator in between. This is a rehearsal: both companies sit in one copy of LahLah OPC. "
          "Between real companies each agent would run in its own system, behind its own login.",
 objective="Run an agent-to-agent negotiation between a buyer and a supplier, follow the messages, and decide what a person on each side has to sign (LO1).",
 deliverables=["Two companies on one chart: Kopi Kaki Co. and Harbour Desk Pte Ltd", "One A2A run between Nora and Cory, with the message chart", "Two human decisions: one from Harbour Desk, one from Kopi Kaki"],
 agents="Nora, buyer for Harbour Desk; Cory, corporate orders for Kopi Kaki", human="Your neighbour, office manager at Harbour Desk; you, CEO of Kopi Kaki",
 prereq=["Kopi Kaki Co. open from the Scenario 4 activity, with your neighbour on the chart", "About five free model requests left. None left? Follow the run on a neighbour's screen and do step S together"],
 concepts=["A2A: agents ask and answer each other directly, and no lead stands in the middle", "Each agent works for one side. Its limits belong in its instructions, not in the chat",
           "An agent may negotiate; only a person commits the company"],
 flow=[("users", "Sides", "Your neighbour changes sides.", "human"), ("robot", "Buyer", "Nora joins Harbour Desk.", "human"), ("chat", "A2A", "Nora and Cory talk.", "agent"), ("hand", "Sign", "One person on each side.", "human")],
 check="The message chart shows Nora and Cory exchanging two rounds, you checked the sum yourself, and a person on each side said yes or no.",
 steps=[
  S("P · Open the second company (4 min)",
    "Your neighbour changes sides. Workforce → Human → pencil beside your neighbour: Role: Office Manager, Harbour Desk; Reports to: No one (top of the chart); Save. "
    "Then Workforce → Agent → Add agent: Name: Nora; Role: Buyer, Harbour Desk Pte Ltd; Reports to: your neighbour. Scroll down to System prompt, paste the text below and Save.",
    where="LahLah OPC → Agent → Add agent → Profile → System prompt", prompt=BUYER_PROMPT, expect="Scroll the Org Chart to the far right: your neighbour and Nora stand apart from Kopi Kaki.",
    decide="Which line would hurt Harbour Desk if Cory could read it?") | {"img": (IMG + "a2a-chart.jpg", "Two companies on one chart. Priya is our example neighbour; Harbour Desk is made up")},
  S("Q · Team → A2A: put the two agents in one deal (1 min)",
    "Workforce → Teams → Create team. Name: Harbour Desk deal. Tick Cory and Nora, nobody else. Choose A2A, set Lead to Nora and Save.",
    expect="A new card, Harbour Desk deal, with two agents and A2A selected.") | {"img": (IMG + "a2a-team.jpg", "One agent from each company, structure A2A")},
  S("R · Let them negotiate (3 min)",
    "Work → Tasks → Live team → A2A. Set Assign to: Harbour Desk deal, paste the job and click Send. Watch the messages travel, then scroll down to the message chart and Nora's five lines.",
    where="LahLah OPC → Tasks → Live team → A2A", prompt=A2A_PROMPT, expect="Two questions from Nora, two answers from Cory, and a report that accepts nothing.",
    decide="Did Cory give a discount without asking you? His instructions forbid it.") | {
      "img": (IMG + "a2a-deal.jpg", "The message chart from our test run on 30 December 2026. A stand-in model wrote the messages, so your wording will differ")},
  S("S · Two people sign, or walk away (2 min)",
    "Check the sums first: 30 × SGD 6.80 = SGD 204; delivery is free for 20 cups or more within one kilometre; 27 cups cost SGD 183.60. Harbour Desk decides: 27 cups inside the limit, or ask for SGD 14 off 30 cups? "
    "Kopi Kaki decides: does the CEO give that discount? Shake hands or walk away. Then talk about the flaw in this rehearsal: Nora works in the same app as Cory, so she can read Kopi Kaki's company pages.",
    expect="A yes or a no from each person, and one thing you would never let another company's agent read.",
    decide="What would you check before you trust a message from an agent you do not own?"),
 ],
 verify=["The org chart shows two separate companies", "The message chart runs between Nora and Cory only", "You checked SGD 204 and SGD 183.60 yourself", "Neither agent accepted the order: two people decided"],
 trouble=[("Nora does the whole job alone", "Free models sometimes skip the message. Send it again, starting with: Use send_message to ask Cory."),
          ("Harbour Desk deal is not under Assign to", "The team was not saved. Open Teams and check that the card is there with Cory and Nora in it."),
          ("Nora shows another model", "Edit Nora → AI Model → Powered by: API key, Provider: OpenRouter, Model: openrouter/free. New agents take the default model from Scenario 2, step D."),
          ("Cory offers a discount", "Good catch. His own instructions say a discount needs the CEO's yes. Refuse it, and note why a person signs."),
          ("Error 429, or the free limit is reached", "Wait a minute, or watch the run on a neighbour's laptop.")],
 challenge="Swap sides: you are Harbour Desk. Raise Nora's limit to SGD 210 and tell her to reveal it in the first message. What happens to the price?")


def apply(labs):
    """Put the five scenario activities first and shorten Lab 1: Muse, the invite code and Gmail are done in Scenario 1. The OpenAI Dots part (1B) is removed (owner, 30 Dec 2026); Wispr Flow becomes 1B."""
    from labs_v22 import step
    a1 = next(L for L in labs if L["code"] == "01")
    by = {s["title"].split(" (")[0]: s for s in a1["steps"]}
    wispr = by["Activity 1C — Speak, don’t type: set up Wispr Flow"]; wispr["title"] = "Activity 1B — Speak, don’t type: set up Wispr Flow (5 min)"
    read, draft, cap = by["Read the Kopi Kaki meeting schedule and emails"], by["Draft, challenge and revise an email"], by["Inspect ongoing work and capture evidence"]
    cal = step("Activity 1A — Give Muse your calendar too (5 min)",
               body="You joined Muse and connected Gmail in the Scenario 1 activity. Now open Settings → Connectors → Connect beside Google Calendar, or ask “Connect my Google Calendar”, and authorise the "
                    "trainer-assigned Google account. If you sent the New Year short from your own Gmail, disconnect it and connect the assigned account: this lab reads synthetic Kopi Kaki mail only. Prefer retrieve-only access where offered.",
               expect="Gmail and Calendar both show the assigned account, or each missing connector is written down.")
    for s, t in ((read, "Read the Kopi Kaki meeting schedule and emails (8 min)"), (draft, "Draft, challenge and revise an email (8 min)"), (cap, "Inspect ongoing work and capture evidence (4 min)")): s["title"] = t
    a1["steps"] = [cal, wispr, read, draft, cap]
    a1.update(minutes=30, human="Choose access, check source records, review the draft and stop the task; nothing is sent in this lab",
              agents="1A Meta Muse, your assistant; 1B Wispr Flow, so that you can speak to it")
    a1["prereq"] = [("Muse joined and the invite code redeemed in the Scenario 1 activity; if you missed it, do that first" if p.startswith("A Facebook account") else p) for p in a1["prereq"]]
    a1["trouble"] = [("Muse is not set up yet", "Do steps 1 and 4 of the Scenario 1 activity first: join with the invite code, then connect Gmail.") if t[0] == "Invite code rejected" else t for t in a1["trouble"]]
    a1["flow"] = [("tool", "Connect", "Calendar in Muse, then your voice.", "human"), ("calendar", "Read", "Check the schedule with sources.", "agent"),
                  ("mail", "Draft", "Propose a reply; do not send.", "agent"), ("user", "Review", "Correct, stop and capture own evidence.", "human")]
    a1["check"] = "Muse reads the assigned Gmail and Calendar; real source evidence, reviewed draft and stop check; your own screenshot saved."
    a1["title"] = "Activity 1 — Your Always-On CEO Assistant: Meta Muse"
    def nodot(o):
        if isinstance(o, str): return o.replace("Muse (or your dot)", "Muse").replace("Muse or your dot", "Muse").replace("Muse or Dots", "Muse").replace("Same assistant", "Muse")
        if isinstance(o, (list, tuple)): return type(o)(nodot(x) for x in o)
        if isinstance(o, dict): return {k: nodot(v) for k, v in o.items()}
        return o
    a1.update(nodot(a1))
    a1["challenge"] = "Run the same schedule check twice: once typed, once spoken with Wispr Flow. Compare the detail you gave, the source accuracy and the time it took."
    a1["prereq"] = [p for p in a1["prereq"] if "Dots" not in p and "1B" not in p] + ["Everyone runs this lab in Muse. Watching the trainer's demo is not your own work"]
    a1["trouble"] = [t for t in a1["trouble"] if "dot" not in " ".join(t).lower()] or a1["trouble"]
    _own_work(a1)
    assert not re.search(r"\bdots?\b", repr(a1), re.I), "Lab 1 still names a dot"
    labs[:] = [sc1(), sc2(), sc3(), sc4(), sc5()] + labs


SCENARIO_CODES = ("SC1", "SC2", "SC3", "SC4", "SC5")
OPC_CODES = ("SC2", "SC3", "SC4", "SC5")   # the LahLah OPC story, A to S
