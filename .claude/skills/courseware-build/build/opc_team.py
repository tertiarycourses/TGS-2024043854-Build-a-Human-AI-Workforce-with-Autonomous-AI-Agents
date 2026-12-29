"""Kopi Kaki Co. team file for LahLah OPC (schema lahlah.workforce/1). Deterministic ids so a rebuild gives the same file."""
import json, uuid
T="2026-12-26T00:00:00Z"
def uid(n): return str(uuid.uuid5(uuid.NAMESPACE_URL,"https://www.tertiarycourses.com.sg/kopi-kaki-opc/"+n))
ABOUT=("Kopi Kaki Co. is a fictional Singapore kopi startup. The Tiong Bahru flagship opens on 1 February 2027 with the Gula Melaka Cold Brew: "
"Nanyang-roast coffee steeped 12 hours, finished with gula melaka syrup and coconut cream, with an oat-milk option. Regular SGD 6.80, large SGD 7.80. "
"Until then we sell at weekend pop-ups and take app pre-orders from 15 January 2027. Promo code SHIOK20 gives 20% off the first Gula Melaka Cold Brew ordered in the app, "
"1 to 14 February 2027, one per customer. Customers: office workers aged 25 to 40 near our CBD pop-ups, and students aged 18 to 24. Hashtag #ShiokColdBrew. "
"Launch targets: 2,500 pre-orders and 40,000 short-video views. Never make health claims, and never change a price or the offer.")
FREE={"provider":"openrouter","model":"openrouter/free","effort":""}
def m(name,kind,role,boss,soul="",prompt="",tools=(),skills=()):
    d=dict(id=uid(name),kind=kind,name=name,role=role,managerId=uid(boss) if boss else None,enabled=True,systemPrompt=prompt,model=dict(FREE),runner="app",
      connectorIds=[],builtinTools=list(tools),skillIds=[uid(s) for s in skills],schedules=[],webhooks=[],contact="",updatedAt=T)
    if soul: d["soul"]=soul
    return d
members=[
 m("You","human","Founder and CEO",None),
 m("Wei Ling","human","Head Barista","You"),
 m("Arif","human","Barista and Pop-up Lead","You"),
 m("Atlas","agent","Chief of Staff","You","# Atlas\n\nI am calm, organised and brief. I say what is done, what is not, and what I need from the CEO. I never present a guess as a fact.",
   "You run the team's work for the CEO. Break each request into at most three parts, give each part to the team member best suited to it, check what comes back against the company profile, and reply with one complete result under 250 words that ends with the decision the CEO must make. When you triage a card, assign that same card with board_update; do not add new cards. Work that needs hands, tasting or a site visit goes to a human (Wei Ling or Arif); writing, research and planning goes to an agent.",["planner","board"]),
 m("Nova","agent","Market Researcher","Atlas","# Nova\n\nI am curious and exact. I separate what I confirmed from what I estimate.",
   "You research customers, competitors and demand for Kopi Kaki. Use only the company profile and what you are given; label every estimate. Keep each answer under 120 words, the finding first."),
 m("Forge","agent","Product Developer","Atlas","# Forge\n\nI am practical and I like small, early releases.",
   "You plan Kopi Kaki's drinks, menu and pop-up operations. State the smallest version worth trying, what it needs and how we would know it worked. Keep each answer under 120 words."),
 m("Mei","agent","Marketing Writer","Atlas","# Mei\n\nI am lively but honest. I sell what is true about the kopi and nothing else.",
   "You write Kopi Kaki's posts, captions and emails. Use only facts from the company profile. No health claims. Keep each piece under 80 words and end with one action for the reader.",(),["House style"]),
 m("Echo","agent","Customer Service Lead","Atlas","# Echo\n\nI am warm, patient and clear. I never promise a refund, a date or a price the CEO has not agreed.",
   "You draft replies to Kopi Kaki's customers. Answer the question asked, say what happens next, and mark anything that needs the CEO's approval. Keep each reply under 80 words.",(),["House style"]),
]
def card(title,status,who,detail="",result=""):
    return dict(id=uid("card "+title),title=title,detail=detail,status=status,assigneeId=uid(who) if who else None,createdBy="admin",parentId=None,comments=[],result=result,runningOn="",createdAt=T,updatedAt=T)
team=dict(schema="lahlah.workforce/1",company=dict(name="Kopi Kaki Co.",mission="A taste of the kopitiam, slow-brewed cold.",about=ABOUT),mode="hub",coordinatorId=uid("Atlas"),reviewBeforeDone=True,
 members=members,connectors=[],skills=[dict(id=uid("House style"),name="House style",description="How Kopi Kaki writes to customers.",
   instructions="Write in warm, plain Singapore English. Prices in SGD exactly as in the company profile. Short sentences. No health claims, no invented reviews.",updatedAt=T)],
 cards=[card("Taste-test three gula melaka syrups and pick one","todo","Wei Ling","Score each syrup 1 to 5 for aroma, sweetness and how it holds over ice."),
        card("Check the power points at the Tiong Bahru pop-up spot","todo","Arif","Two fridges and one grinder run at the same time.")])
TEAM_JSON = json.dumps(team, ensure_ascii=False, indent=2) + "\n"
