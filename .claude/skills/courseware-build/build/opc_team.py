"""Kopi Kaki Co. in LahLah OPC. The app ships the company as a built-in sample; data_opc/kopi-kaki-workforce.json is the same team, exported from
LahLah OPC 4.14.0 (29 Dec 2026) with every agent on openrouter/free, as the import file for a device where the sample will not load.
The tables below feed the settings sheet (PDF in both lab folders) and the Learner Guide, so they can never disagree with the file."""
import json, os
_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_opc", "kopi-kaki-workforce.json")
TEAM_JSON = open(_F, encoding="utf-8").read()
TEAM = json.loads(TEAM_JSON)
M = TEAM["members"]; _N = {m["id"]: m["name"] for m in M}
HUMANS = [m for m in M if m["kind"] == "human"]; AGENTS = [m for m in M if m["kind"] == "agent"]
MODE = {"hub": "Hub & Spoke", "kanban": "Kanban", "a2a": "A2A"}
def page(title): return next(o["text"] for o in TEAM["ontology"] if o["title"] == title)
def _resp(m): return "; ".join(x.lstrip("- ").strip() for x in (m.get("responsibilities") or "").split("\n") if x.strip())

COMPANY = [("Company name", TEAM["company"]["name"]), ("Mission", TEAM["company"]["mission"]), ("Vision", TEAM["company"]["vision"]), ("About the business", TEAM["company"]["about"])]
MEMBERS = [(m["name"], "Human" if m["kind"] == "human" else "AI agent", m["role"], _N.get(m["managerId"], "Top of the chart"), m.get("department") or "", _resp(m)) for m in M]
TEAMS = [("Everyone", MODE[TEAM["mode"]], _N[TEAM["coordinatorId"]], "The whole company")] + [
    (t["name"], MODE[t["mode"]], _N[t["leadId"]], ", ".join(m["name"] for m in M if m.get("department") == t["name"] and m["id"] != t["leadId"])) for t in TEAM["teams"]]
GOALS = [g["name"] for g in TEAM["goals"]]
PROJECTS = [(p["name"], p.get("goal", ""), p.get("about", "")) for p in TEAM["projects"]]
CARDS = [(c["title"], {"todo": "To do"}.get(c["status"], c["status"].capitalize()), _N.get(c["assigneeId"], "")) for c in TEAM["cards"]]
_JOB_AT = {"Morning brief": "08:00", "Weekly social posts": "09:00", "Weekly launch video": "10:00"}
JOBS = [(s["name"], m["name"], "Off" if not s["enabled"] else "On") for m in M for s in m["schedules"]]
assert len(M) == 19 and len(AGENTS) == 16 and all(j[2] == "Off" for j in JOBS) and all(m["model"]["model"] == "openrouter/free" for m in AGENTS)
SETTINGS = [
    ("AI Providers → OpenRouter API key", "Your own free OpenRouter key", "Paste, then Connect. The card changes to Key set. Never write the key on paper or in a prompt"),
    ("AI Providers → Choose a model", "openrouter/free", "Type it in the search box and click it"),
    ("AI Providers → Use for all 16 AI agents…", "Change 16 agents", "Every agent then shows OpenRouter · openrouter/free"),
    ("Company Setting → Agents → Run agents", "On", "Reads “on this PC” in Windows and “on this Mac” on a Mac"),
    ("Company Setting → Agents → A person approves finished cards", "On", "A finished card waits for a person"),
    ("Company Setting → Agents → Agents learn from their work", "Off", "It can add one more model call after a task; you have 50 free ones a day"),
    ("Company Setting → Agents → the notice about sending tasks to model providers", "Agree", "Read the notice first. Use made-up data only"),
]
