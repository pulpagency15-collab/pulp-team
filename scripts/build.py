#!/usr/bin/env python3
"""Writes each agent's personality, tools and shared rules into its file.
Edit standards/personality.json or standards/shared-rules.md, then run this."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "plugins" / "pulp-team"
data = json.loads((ROOT / "standards/personality.json").read_text(encoding="utf-8"))
shared = (ROOT / "standards/shared-rules.md").read_text(encoding="utf-8").strip()
START, END = "<!-- built: edit standards/, then run scripts/build.py -->", "<!-- end built -->"

# Connector servers an agent does not need are switched off to keep its context small.
SERVERS = {
    "Adobe": "Adobe", "Canva": "Canva", "Google Calendar": "Google_Calendar", "Google Docs": "Google_Docs",
    "Google Drive": "Google_Drive", "Google Sheets": "Google_Sheets", "Google Slides": "Google_Slides",
    "Netlify": "Netlify", "Notion": "Notion", "Shopify": "Shopify", "Slack": "Slack",
    "Supermetrics": "Supermetrics_Marketing_Analytics", "Zapier": "Zapier", "Claude Docs": "Claude_Docs",
    "Claude in Chrome": "claude-in-chrome",
}
ALWAYS_OFF = ["Agent", "NotebookEdit", "mcp__memory__memory_write", "mcp__memory__memory_append",
              "mcp__memory__memory_str_replace", "mcp__memory__memory_delete"]
READ_ONLY = {"socrates", "rosetta", "darwin"}


def block(agent):
    lines = [START, "## Personality (1 to 5)"]
    for trait, score in zip(data["traits"], agent["scores"]):
        lines.append(f"- {trait['name']} {score}: {trait['levels'][score - 1]}")
    names = {a["id"]: a["name"] for a in data["agents"]}
    lines.append(f"- Push back when: {agent['pushes']}")
    lines.append(f"- Your blind spot: {agent['blind']} Ask for {names[agent['balance']]}'s eye when it matters.")
    lines += ["", "**Reach for first:** skills " + ", ".join(agent["skills"]) + "; connectors "
              + ", ".join(agent["connectors"]) + ". Use others only when these can't do the job.", "", shared, END]
    return "\n".join(lines)


def build(agent):
    path = ROOT / ("agents/" + agent["file"] + ".md" if agent["file"] else "skills/manager/SKILL.md")
    text = path.read_text(encoding="utf-8")
    text = re.sub(re.escape(START) + r".*?" + re.escape(END), "", text, flags=re.S).rstrip()
    if agent["file"]:
        off = ALWAYS_OFF + (["Edit"] if agent["id"] in READ_ONLY else [])
        off += [f"mcp__{s}" for n, s in SERVERS.items() if n not in agent["connectors"]]
        text = re.sub(r"^(tools|disallowedTools):.*\n", "", text, flags=re.M)
        text = re.sub(r"^(model: .*\n)", lambda m: m[1] + "disallowedTools: " + ", ".join(off) + "\n", text, count=1, flags=re.M)
    return path, text + "\n\n" + block(agent) + "\n"


stale = []
for a in data["agents"]:
    for trait, score in zip(data["traits"], a["scores"]):
        if not trait["floor"] <= score <= 5:
            sys.exit(f"{a['name']}: {trait['name']} must be {trait['floor']} to 5")
    path, new = build(a)
    if path.read_text(encoding="utf-8") != new:
        stale.append(path.name if a["file"] else "manager")
        if "--check" not in sys.argv:
            path.write_text(new, encoding="utf-8")
if "--check" in sys.argv and stale:
    sys.exit("Out of date, run scripts/build.py: " + ", ".join(stale))
print("Updated: " + ", ".join(stale) if stale else "Everything is up to date.")
