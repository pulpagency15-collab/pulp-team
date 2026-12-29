---
name: update-team
description: Change Ramzi's agent team in its GitHub repo. Use when he wants to add, edit, rename or remove an agent, save a standing rule or correction, or update a client card.
---
# Update the team

Installed copies are read-only in effect: edits there are lost at the next update. Change the GitHub repo.

1. **Find the right file.** One rule lives in one place.
   - True for one client: `plugins/pulp-team/clients/<client>.md`
   - True for one kind of work: `plugins/pulp-team/agents/<name>.md`
   - About who does what, approvals or crews: `plugins/pulp-team/skills/manager/SKILL.md`
2. **Get the repo.** Attach or clone it if you can. If not, edit the file on github.com in Ramzi's browser, or give him the finished file text to paste.
3. **Edit small.** Replace the outdated line instead of adding a second one that contradicts it. Write the rule as an instruction, with a reason only when the rule looks odd without it.
4. **Keep it lean.** Agent files under 600 words, client cards under 450, agent descriptions under 45 words. If a file is full, cut the oldest or narrowest rule and tell Ramzi which.
5. **Check it.** Run `python3 scripts/check.py`.
6. **Show him the change** as before and after lines, then commit once he agrees, with a message that says what changed.
7. **Tell him to refresh** the marketplace in Claude and start a new chat.

**New agent:** add one only when a job keeps coming back, no current agent fits, and it needs its own rules, tools or model. Otherwise add a rule to an existing agent. Copy the shape of an existing file, then add a row to the manager's table.

**Never store** passwords, API keys, tokens, prices, salaries, personal phone numbers, or private details about people.
