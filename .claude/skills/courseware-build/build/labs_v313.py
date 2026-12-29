"""v3.13 (26 Dec 2026, owner request): an activity straight after four of the five collaboration scenarios in Topic 1.

SC1  one human, one agent        Meta Muse makes a New Year 2027 video and emails it to a friend through Gmail
SC2  many humans, one agent      the whole room messages Tertiary Infotech Academy's WhatsApp Business account (QR code)
SC3  one human, many agents      a first run on the multi-agent simulators (the Day 2 group activity goes back to hunt failures)
SC4  many humans, many agents    install LahLah OPC, load the Kopi Kaki workforce, add people and agents, run three ways of working
Scenario 5 (inter-company) has no activity: none was requested.

LahLah OPC facts: release 4.2 (27 Dec 2026). The lab was driven end to end in the shipped Windows 4.2.0 app with a real model on
27 Dec 2026; Mac labels are from the 4.2 source. Learners download releases/latest: re-check the labels when a new version ships. OpenRouter limits: openrouter.ai/docs, 26 Dec 2026.
Muse video facts: Meta Newsroom, 16 Dec 2026 (Muse Video 2). Attaching a video to a Gmail message is not documented by Meta,
so the lab carries a by-hand route.
"""
from labs_v34 import lab, STORY
from labs_v34_steps import S, SIM, SIM_SOCIAL, SIM_ANIM

MUSE_VIDEO_NEWS = "https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/"
OPC_WIN = "https://github.com/alfredang/lahlahopc_windows/releases/latest/download/LahLah-OPC-Setup.exe"
OPC_MAC = "https://github.com/alfredang/lahlahopc/releases/latest/download/LahLah-OPC.dmg"
OR_KEYS = "https://openrouter.ai/settings/keys"
OR_PRIVACY = "https://openrouter.ai/settings/privacy"
OR_LIMITS = "https://openrouter.ai/docs/api/reference/limits"
OR_FREE = "https://openrouter.ai/docs/guides/routing/routers/free-router"
WHATSAPP = "https://wa.me/message/YMQB2CFYVGL3I1"

VIDEO_PROMPT = ("Make a 10-second vertical video (9:16) that wishes my friend a happy new year 2027.\n"
                "Scene 1 (0-4 s): a kopitiam table by the window at night, two glasses of iced kopi, the Singapore skyline behind.\n"
                "Scene 2 (4-8 s): the glasses clink and fireworks open over Marina Bay.\n"
                "Scene 3 (8-10 s): the words \"Happy New Year 2027\" fill the sky and stay readable.\n"
                "Sound: bright, warm music and one friendly voice saying \"Happy New Year 2027! More kopi, more good days.\"\n"
                "No real people, no celebrities, no brand logos. Show me the video first; do not post or send it anywhere.")
FRIEND_PROMPT = ("Use my connected Gmail to write to my friend [name] at [email address].\n"
                 "Subject: Happy New Year 2027!\n"
                 "Message: two warm sentences in my voice, and say the video was made with AI.\n"
                 "Attach the New Year video you just made. If you cannot attach it, put a link to it in the message and tell me you did that.\n"
                 "Show me the exact To, Subject, message and attachment or link. Do not send until I reply SEND.")
WA_PROMPT = "Hi! Which AI agent courses are running next month, and which one suits a complete beginner?"
HUB_PROMPT = ("Plan our Saturday pop-up at Tiong Bahru on 30 January 2027. Ask Nova which customers to expect, Forge what we should bring, "
              "and Mei for one Instagram caption. Give me one plan and the decision you need from me.")
CARD_AGENT = "Write a welcome message for customers who pre-order in the app"
CARD_HUMAN = "Taste the oat-milk version and check it holds over ice for 20 minutes"
A2A_PROMPT = "Write one Facebook post for the 1 February 2027 opening. Before you answer, message Echo and ask which customer question the post should answer."
SC_SUPPORT = "My order KK-1057 arrived with 3 cans leaking. This is unacceptable!!"   # a built-in sample ticket, answered correctly in Demo mode
IMG = "lahlah-opc/"


def sc1():
    return lab(
 num=11, code="SC1", label="Scenario 1 Activity", day=1, topic=1, slug="scenario1-muse-new-year-video", icon="film", lo="LO1",
 title="Meta Muse Makes a New Year 2027 Video and Emails It to a Friend",
 short="Muse New Year video", minutes=20, paradigm="One human, one AI agent",
 hook="One prompt makes the video, one more finds your friend's inbox. You never open an editor, and nothing leaves until you type SEND.",
 scenario="It is the last week of 2026 and you owe someone a new year greeting. You have one assistant, Meta Muse, and twenty minutes. "
          "Muse films a 10-second Happy New Year 2027 clip from your description, you check it as a picky editor would, then Muse writes the email "
          "through your connected Gmail. The friend can be the person sitting beside you.",
 objective="Give one AI agent a creative job and an outside action, and see exactly where the human check belongs (LO1).",
 deliverables=["A Happy New Year 2027 video made by Muse, about 10 seconds, vertical",
               "One email to one friend who said yes, sent after you typed SEND, with the video attached or linked"],
 agents="Meta Muse: film-maker, then mail clerk", human="You direct the scene, check the video, and approve the exact recipient, words and attachment",
 prereq=["A Facebook account, to sign in at muse.ai",
         "The trainer-assigned Google account, or your own Gmail if you are comfortable connecting it",
         "One friend or classmate who agrees to receive the email, and their address"],
 concepts=["One human, one agent: you talk to a single assistant that does every step",
           "Making something is low-risk; sending it is not. The approval sits between the two",
           "AI video gets lettering wrong: read the year on screen before you send it"],
 flow=[("login", "Join", "muse.ai + invite code.", "human"), ("film", "Film", "One prompt, 10 seconds.", "agent"), ("eyecheck", "Check", "Read the year aloud.", "human"),
       ("plug", "Connect", "Gmail in Connectors.", "human"), ("mail", "Draft", "Muse writes the email.", "agent"), ("send", "SEND", "You release it.", "human")],
 check="The video says 2027, your friend received one email you approved word for word, and nothing else was sent or posted.",
 steps=[
  S("Join Meta Muse and redeem the invite code (5 min)",
    "Open https://muse.ai and sign in with your Facebook account, or install Muse from Meta on your phone. Then go to Settings → General → Usage → "
    "Redeem invite code and key in H1KWDZ. Do it within 48 hours of joining: you and your trainer each receive 1 billion Muse tokens.",
    expect="You can chat with Muse and the invite code is accepted.") | {"img": ("topic1/muse-invite.png", "Your trainer's invite code, as Muse shows it. Type these six characters under Redeem invite code")},
  S("Ask Muse to film the greeting (6 min)",
    "Change the scene if you like: a hawker centre, your office, a cat in a party hat. Meta announced Muse Video 2 on 16 December 2026, with clips up to "
    "30 seconds and sound from one prompt, free within a usage limit and rolling out in stages. If your account has no video yet, ask for a "
    "New Year 2027 picture instead and carry on.",
    where="Muse chat", prompt=VIDEO_PROMPT, expect="A short vertical video with sound that ends on Happy New Year 2027.",
    decide="Does it say 2027, spelled correctly? If not, ask for one fix."),
  S("Check it, then save it (2 min)",
    "Play it twice, once with the sound off. Look for a wrong year, broken letters, odd hands and anyone who looks like a real person. Ask for one correction if needed, "
    "then download or save the clip to your device.",
    expect="A video file you would be happy to put your name on."),
  S("Connect Gmail (3 min)",
    "In Muse open Settings → Connectors → Connect beside Gmail → Continue and finish the Google sign-in. Or type: Connect my Gmail. This job needs permission to send, "
    "so keep Muse's ask-before-sending approval on.",
    expect="Gmail shows as connected to the account you meant to use."),
  S("Send it to your friend (4 min)",
    "Fill in the two brackets first. Read the draft Muse shows you, then reply SEND. Meta does not say whether Muse can attach a video to a Gmail message. "
    "If it cannot, open Gmail yourself, attach the saved clip and paste in Muse's words, or send the share link.",
    where="Muse chat", prompt=FRIEND_PROMPT, expect="A draft first; after SEND, one message in your Gmail Sent folder and a smile across the room.",
    decide="Right person, right words, right attachment? Only then type SEND."),
 ],
 verify=["The clip shows the year 2027, spelled correctly", "You saw the exact recipient, subject, message and attachment before typing SEND",
         "Your Gmail Sent folder shows one email, and your friend can play the video"],
 trouble=[("Invite code rejected", "Redeem it within 48 hours of joining. It is H1KWDZ, with the digit one."),
          ("No video option in Muse", "Muse Video 2 is rolling out in stages. Make a New Year picture instead, or share a neighbour's clip."),
          ("The year or the words are garbled", "Ask: keep the scene, replace the lettering with the words Happy New Year 2027 in large plain capitals."),
          ("Muse cannot attach the video", "Save the clip, open Gmail and attach it yourself, or send the share link."),
          ("Usage limit reached", "Pair up and send one video from the account that still has allowance.")],
 challenge="Ask Muse for the same greeting in Mandarin, Malay or Tamil. Have a native speaker in the room check it before you send it.")


def sc2():
    return lab(
 num=12, code="SC2", label="Scenario 2 Activity", day=1, topic=1, slug="scenario2-whatsapp-one-agent-many-people", icon="chat", lo="LO1",
 title="Scan the QR Code: The Whole Room Messages One WhatsApp Account",
 short="WhatsApp, whole room", minutes=5, paradigm="Multiple humans, one AI agent",
 hook="Twenty phones, one WhatsApp Business account, all at the same moment. Watch who gets an answer first.",
 scenario="Tertiary Infotech Academy, the company behind Tertiary Courses, answers course questions on one WhatsApp Business account. Everyone in the room scans the "
          "same code and asks something at once: many people, one front line.",
 objective="Experience one shared agent from the customer's side and spot where a person should take over (LO1).",
 deliverables=["One real question asked and one reply read", "A 30-second comparison with your neighbour: same question, same answer?"],
 agents="Tertiary Infotech Academy's WhatsApp Business account", human="You ask, compare replies and decide when you would want a person",
 prereq=["WhatsApp on your phone"],
 concepts=["Many people, one agent: every chat stays separate", "The routine question goes to the bot, the awkward one to a person"],
 flow=[("camera", "Scan", "Point your camera at the code.", "human"), ("chat", "Ask", "Something you want to know.", "human"), ("robot", "Reply", "One account answers all.", "agent"),
       ("users", "Compare", "Same question, same answer?", "human")],
 check="You sent one question, read the reply and can say when you would rather talk to a person.",
 steps=[
  S("Scan the QR code (1 min)", f"Point your phone camera at the code on the slide, or open {WHATSAPP}. WhatsApp opens a chat with Tertiary Infotech Academy, marked Business Account.",
    expect="A WhatsApp chat with Tertiary Infotech Academy.") | {"img": ("topic1/whatsapp-qr.png", "Scan to chat with Tertiary Infotech Academy on WhatsApp")},
  S("Ask it something real (2 min)", "Use the message below or your own question. Do not send your NRIC, bank details or anything private.",
    where="WhatsApp chat with Tertiary Infotech Academy", prompt=WA_PROMPT, expect="A reply, at once or after a short wait.",
    decide="Good enough to act on, or would you ask for a person?"),
  S("Compare with your neighbour (2 min)", "Did you both get the same answer? Which replies came back instantly, and which waited for a person? Name one question this account should never answer without a human.",
    expect="One example of a question that must go to a person."),
 ],
 verify=["Your own question and its reply are on your phone", "You named one question that must go to a person"],
 trouble=[("The camera does nothing", f"Open WhatsApp and use its own QR scanner, or type {WHATSAPP} into your browser."),
          ("No reply yet", "Carry on with the class and look again at tea. A slow reply is a finding too: how long would a customer wait?")],
 challenge="Write the one sentence your own company's bot should say when it does not know the answer.")


def sc3():
    return lab(
 num=13, code="SC3", label="Scenario 3 Activity", day=1, topic=1, slug="scenario3-multi-agent-simulator", icon="network", lo="LO1",
 title="Run Your First AI Team in the Multi-Agent Simulator",
 short="Multi-agent simulator", minutes=10, paradigm="One human, multiple AI agents",
 hook="Type one request and watch a coordinator brief a room full of robots. No key, no install, no risk: it all runs in your browser.",
 scenario=STORY + " You cannot hire a marketing department yet, so you rehearse with one: three simulated agent teams, each with a coordinator, waiting for a brief from you.",
 objective="See how one person directs several specialist agents through a coordinator (LO1).",
 deliverables=["One simulator run to the approval step", "One change requested, and the name of the robot that did the rework"],
 agents="Mia's social media team, Tara's support desk or Remy's animation studio", human="You brief the coordinator, ask for one change and approve",
 prereq=["A browser on your laptop: Chrome, Edge or Safari", "Nothing to install; Demo mode needs no key"],
 concepts=["You talk to one coordinator, not to five specialists", "Independent jobs run side by side; dependent jobs wait their turn",
           "Tomorrow your group comes back to these simulators to find where a team breaks"],
 flow=[("globe", "Open", "Pick one of three teams.", "human"), ("chat", "Brief", "Send one request.", "human"), ("network", "Watch", "Who works at the same time?", "agent"),
       ("pen", "Change", "Ask for one edit.", "human"), ("check", "Approve", "Nothing goes out before this.", "human")],
 check="Your team reached the approval step, and you can say which robots worked at the same time and which one did your rework.",
 steps=[
  S("Open the simulators and pick a team (1 min)", f"Open {SIM} and choose Social Media, Customer Support or Animation Studio. Leave the switch on Demo mode.",
    expect="A room of named robots, all idle.") | {"img": ("simulators/hub.png", "The simulator page: choose one of three permanent AI teams")},
  S("Social media team: send this (5 min)", "Use this request if you picked Mia's team. Watch the status under each robot: Thinking, Working, Done, Waiting for you.",
    where="Social Media Team simulator · chat box", prompt=SIM_SOCIAL, expect="Three launch posts with visuals, waiting for your approval.",
    decide="Which robots were working at the same moment?"),
  S("Or the customer support team", "Use this request if you picked Tara's desk.", where="Customer Support Team simulator · chat box", prompt=SC_SUPPORT,
    expect="A drafted reply that cites a policy, waiting for you."),
  S("Or the animation studio", "Use this request if you picked Remy's studio.", where="Animation Studio simulator · chat box", prompt=SIM_ANIM,
    expect="A script, a storyboard and a short film that plays in the page."),
  S("Ask for one change, then approve (4 min)", "Press Request changes and ask for something small, such as a shorter Instagram caption or warmer music. See who reruns and who stays idle. Then approve.",
    expect="Only the robots that own that part work again."),
 ],
 verify=["The run reached the approval step", "You named two robots that worked at the same time, or explained why none did", "You approved the final version yourself"],
 trouble=[("Nothing moves", "Press Reset and send the request again."), ("It asks for an API key", "You are in Live mode. Switch back to Demo."),
          ("The page looks cramped", "Zoom the browser out to 90%.")],
 challenge="Which one human job in your week could be split between a coordinator and three specialists? Name the four.")


def _own_work(L):
    """PP Task 1 moved from Lab 1 to the Scenario 4 activity (owner, 27 Dec 2026): Lab 1 keeps its screenshot as own work, not as assessment evidence."""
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
 num=14, code="SC4", label="Scenario 4 Activity", day=1, topic=1, slug="scenario4-lahlah-opc-workforce", icon="org", lo="LO1",
 title="Install LahLah OPC and Staff It with People and AI Agents",
 short="LahLah OPC workforce", minutes=30, paradigm="Multiple humans, multiple AI agents",
 hook="Three people, five AI agents, one org chart. In thirty minutes you install the office, add your neighbour to it, and approve the first piece of work.",
 scenario=STORY + " Now you give everyone a desk in the same app. LahLah OPC puts people and AI agents on one org chart and one Kanban board: "
          "Wei Ling and Arif keep the work that needs hands, Atlas and four specialists do the writing and planning, and you approve.",
 objective="Set up a mixed team of people and AI agents, run it three ways (hub and spoke, Kanban, agent to agent) and keep a person in charge of what is finished (LO1).",
 deliverables=["LahLah OPC running with the Kopi Kaki team: your neighbour and a finance agent added",
               "PP Task 1 evidence: ONE screenshot of your own org chart in LahLah OPC",
               "One plan from the hub, one agent card you approved from Review to Done, one card waiting for a person",
               "Your team saved as a file (Export team file)"],
 agents="Atlas (chief of staff), Nova (research), Forge (product), Mei (marketing), Echo (customer service), plus Ledger (finance)",
 human="You, Wei Ling, Arif and your neighbour: assign, taste, check facts, approve",
 prereq=["A Windows 10 or 11 PC (64-bit) or a Mac with macOS 14 or later, and permission to install an app",
         "An email address for a free OpenRouter account. ChatGPT Plus does not include a key for other apps",
         "Fictional data only. Free models may log or train on prompts, depending on your settings at " + OR_PRIVACY,
         "Already using LahLah OPC? Export your own team file first: importing replaces the team on that device"],
 concepts=["People and agents share one org chart: everyone has a role and a manager", "An agent's finished card waits in Review; only a person moves it to Done",
           "Three ways to run a team: through a coordinator, on a board, or agent to agent"],
 flow=[("download", "Install", "Windows or Mac.", "human"), ("users", "Import", "8 members, one file.", "human"), ("org", "Add", "Your neighbour + Ledger.", "human"),
       ("network", "Run", "Hub, board, agent to agent.", "agent"), ("check", "Approve", "Review to Done.", "human")],
 check="Your org chart shows people and agents together, at least one agent card moved from Review to Done by a person, and you checked the caption against the SHIOK20 dates.",
 steps=[
  S("Install LahLah OPC (5 min)",
    f"Windows 10 or 11 (64-bit): download {OPC_WIN} and open it. Windows may show a blue SmartScreen box because the installer is not signed yet: check you downloaded it from this link, "
    f"then choose More info → Run anyway. Mac (macOS 14 or later): download {OPC_MAC}, open it and drag LahLah OPC to Applications. The steps below use the Windows labels; "
    "where the Mac app differs, the Mac label is in brackets. On a Mac, everything is under Workforce.",
    expect="LahLah OPC opens on the Work screen, which says Build your team."),
  S("Load the Kopi Kaki team (3 min)",
    "Download kopi-kaki-workforce.json from this lab's data folder. In LahLah OPC open Settings, scroll to Team file and click Import team file… (Mac: Import team file). Choose the file, read what it will replace, and click Replace team.",
    expect="Imported: 8 members and 2 cards.") | {"img": (IMG + "import.jpg", "Settings → Team file → Import team file…, then Replace team"),
                                                   "link": ("Download kopi-kaki-workforce.json", "data/kopi-kaki-workforce.json")},
  S("Give the agents a brain: a free OpenRouter key (4 min)",
    f"Sign up at https://openrouter.ai, open {OR_KEYS}, create a key and copy it. In LahLah OPC open Settings and find AI models. Scroll past Claude, OpenAI and DeepSeek, open More providers → OpenRouter, paste the key into OpenRouter API key (Mac: API key) and click Save. Check that Run agents on this PC (Mac: Run agents on this device) is on. "
    "The team already uses openrouter/free, which picks a free model for each call. Free models allow 50 requests a day per account; this lab uses about a dozen. "
    "Load models says “It works” even for a wrong key, so the real test is step 5. Never paste a key into a prompt or a screenshot.",
    expect="OpenRouter shows Key set (Mac: API key saved on this device).") | {"img": (IMG + "key.jpg", "Settings → AI models → More providers → OpenRouter, after Save")},
  S("Put your neighbour and a finance agent on the org chart (4 min)",
    "Open Team → Add human (Mac: Add person). Type your neighbour's first name and a role, choose Reports to: You, and Save. Then Add from a template… → Finance: an agent called Ledger appears. "
    "Click Ledger, set Provider to OpenRouter and Model to openrouter/free, then Save; the template starts on a paid model. Open Org chart to see everyone, and take ONE screenshot of it. "
    "PP Task 1 asks for that picture and for what your OPC does: its business, and the job of each person and agent.",
    expect="Ten members: four people and six AI agents. One screenshot of your own org chart, saved for PP Task 1.") | {"img": (IMG + "org-chart.jpg", "Four people and six AI agents on one org chart. Priya is the neighbour in our run")},
  S("Hub & Spoke: brief the chief of staff (5 min)",
    "Open Work and keep Hub & Spoke selected. Paste the task and click Send. The first time, read the notice about sending data to a model provider and click Agree. "
    "Atlas hands parts to Nova, Forge and Mei, then writes one plan. It usually takes a minute or two. If the answer runs off the right edge, maximise the window or scroll sideways.",
    where="LahLah OPC → Work → Hub & Spoke", prompt=HUB_PROMPT, expect="One plan from Atlas, with the hand-offs to Nova, Forge and Mei listed above it.",
    decide="Check Mei's caption against the company facts: is every offer valid on 30 January?") | {"img": (IMG + "hub.jpg", "Atlas delegates to Nova, Forge and Mei, then answers once. The words and dates will differ in your run (this screenshot was taken before the launch moved to 1 Feb 2027)")},
  S("Kanban: give Mei a card (2 min)",
    "Switch to Kanban. Paste the task, set Assign to: Mei, and click Add card. Always choose a name: a card left in Triage can come back Blocked.",
    where="LahLah OPC → Work → Kanban · Assign to: Mei", prompt=CARD_AGENT, expect="The card goes to Running, then stops in Review.",
    decide="It stops in Review because you have not approved it.") | {"img": (IMG + "kanban.jpg", "Mei's card is running; the cards for Wei Ling and Arif wait in To do")},
  S("Kanban: give Wei Ling a card (1 min)",
    "Some work needs a tongue. Paste this task, set Assign to: Wei Ling, and click Add card.",
    where="LahLah OPC → Work → Kanban · Assign to: Wei Ling", prompt=CARD_HUMAN, expect="The card stays in To do: no agent touches a person's work."),
  S("Be the boss: Review to Done (2 min)",
    "Open Mei's card and read the result. Let your neighbour check it: price, dates, no health claims. Add a comment that names who approved it, change Status to Done and Save.",
    expect="Mei's card sits in Done with your comment.") | {"img": (IMG + "review-card.jpg", "The result waits in Review until a person changes the status (this screenshot still shows the old launch date; yours says 1 February 2027)")},
  S("A2A: let two agents talk, then save the team (4 min)",
    "Switch to A2A, choose Mei under Goes to, paste the task and click Send. Mei messages Echo before she writes. Then go to Settings → Team file → Export team file… (Mac: Export team file) and save your company. The file holds the team and the cards, never your key.",
    where="LahLah OPC → Work → A2A · Goes to: Mei", prompt=A2A_PROMPT, expect="A message to Echo, Echo's reply, then Mei's post. One exported team file.",
    decide="Did Echo's answer change what Mei wrote?") | {"img": (IMG + "a2a.jpg", "Mei messages Echo, reads the reply, then writes the post (this screenshot still shows the old launch date; yours says 1 February 2027)")},
 ],
 verify=["The org chart shows four people and six agents", "Your PP Task 1 screenshot shows your own org chart, with no key on screen", "The Hub & Spoke run lists hand-offs to Nova, Forge and Mei", "A person moved Mei's card from Review to Done",
         "Wei Ling's card is still in To do", "You checked the caption for the SHIOK20 offer: the code works in the app from 1 to 14 February 2027, so it must not promise a discount at a 30 January pop-up"],
 trouble=[("Windows protected your PC", "The installer is not signed yet. If it came from the link above, choose More info → Run anyway. If your company blocks it, pair up."),
          ("A run fails with 401", "The key is wrong or incomplete. Create a new one at " + OR_KEYS + " and save it again in Settings → AI models → More providers → OpenRouter."),
          ("A run fails with 429, or the free limit is reached", "Free models allow 20 requests a minute and 50 a day per account. Wait a minute, or use your neighbour's laptop."),
          ("An agent says it needs a Claude key", "Its model is still the template default. Open the agent in Team and set Provider OpenRouter, Model openrouter/free."),
          ("A card is Blocked", "Open it, choose a name under Assigned to, set Status to To do and Save."),
          ("The answer runs off the screen", "Maximise the window or scroll sideways. The full answer is also under Runs."),
          ("You cannot get a key", "Import the team file, build the org chart and add the cards, then watch a neighbour's agents run. On an empty team, Load a sample company shows a finished example."),
          ("The answers look different from the slides", "They should. openrouter/free picks a different free model each time, and some follow instructions less well than others. Send it again.")],
 challenge="Build your own department: a coordinator, three agents and two real colleagues. Whose name goes in Reports to for each agent?")


def apply(labs):
    """Put the four scenario activities first and shorten Lab 1: Muse, the invite code and Gmail are already done in the Scenario 1 activity."""
    from labs_v22 import step
    a1 = next(L for L in labs if L["code"] == "01")
    by = {s["title"].split(" (")[0]: s for s in a1["steps"]}
    dot, wispr = by["Activity 1B — Set up an OpenAI Dot if your plan has one"], by["Activity 1C — Speak, don’t type: set up Wispr Flow"]
    read, draft, cap = by["Read the Kopi Kaki meeting schedule and emails"], by["Draft, challenge and revise an email"], by["Inspect ongoing work and capture evidence"]
    cal = step("Activity 1A — Give Muse your calendar too (5 min)",
               body="You joined Muse and connected Gmail in the Scenario 1 activity. Now open Settings → Connectors → Connect beside Google Calendar, or ask “Connect my Google Calendar”, and authorise the "
                    "trainer-assigned Google account. If you sent the New Year email from your own Gmail, disconnect it and connect the assigned account: this lab reads synthetic Kopi Kaki mail only. Prefer retrieve-only access where offered.",
               expect="Gmail and Calendar both show the assigned account, or each missing connector is written down.")
    for s, t in ((read, "Read the Kopi Kaki meeting schedule and emails (10 min)"), (draft, "Draft, challenge and revise an email (10 min)")): s["title"] = t
    a1["steps"] = [cal, dot, wispr, read, draft, cap]
    a1.update(minutes=50, human="Choose access, check source records, review the draft and stop the task; nothing is sent in this lab",
              agents="1A Meta Muse for everyone; 1B OpenAI Dots if your plan has them; 1C Wispr Flow for speaking")
    a1["prereq"] = [("Muse joined and the invite code redeemed in the Scenario 1 activity; if you missed it, do that first" if p.startswith("A Facebook account") else p) for p in a1["prereq"]]
    a1["trouble"] = [("Muse is not set up yet", "Do steps 1 and 4 of the Scenario 1 activity first: join with the invite code, then connect Gmail.") if t[0] == "Invite code rejected" else t for t in a1["trouble"]]
    a1["flow"] = [("tool", "Connect", "Calendar in Muse; a dot if eligible.", "human"), ("calendar", "Read", "Check the schedule with sources.", "agent"),
                  ("mail", "Draft", "Propose a reply; do not send.", "agent"), ("user", "Review", "Correct, stop and capture own evidence.", "human")]
    a1["check"] = "Muse reads the assigned Gmail and Calendar (plus a dot if your plan has one); real source evidence, reviewed draft and stop check; your own screenshot saved."
    _own_work(a1)
    labs[:] = [sc1(), sc2(), sc3(), sc4()] + labs


SCENARIO_CODES = ("SC1", "SC2", "SC3", "SC4")
