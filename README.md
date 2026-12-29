# Pulp team

One manager and nine specialist agents for Ramzi's work at Pulp. Keep this repo **private**: the client cards hold client rules.

## The team

| Name | Role | Model |
| :- | :- | :- |
| **Nadim** | Manager. Picks the smallest crew, briefs them, hands over one result | whichever model your chat uses |
| **Rita** | Intake. Long files, transcripts and feedback into one short list | Haiku |
| **Dalia** | Research, audits, benchmarks, due diligence | Sonnet |
| **Karim** | Strategy, pitches, proposals, campaign and venture plans | Opus |
| **Yara** | English and Arabic copy | Opus |
| **Nour** | Art direction, image prompts, designer briefs | Opus |
| **Tala** | Finished decks, carousels, Illustrator scripts, packaging | Opus |
| **Fares** | Websites, Shopify, apps, hosting, security | Sonnet |
| **Jad** | Calendars, Drive filing, scheduling, email campaigns | Sonnet |
| **Hala** | One final review before the client sees it | Sonnet |

## Install once

**Claude app (web or desktop):** open Plugins, choose **Add marketplace**, enter `pulpagency15-collab/pulp-team`, and install **pulp-team**. Turn on **Sync automatically** so changes arrive by themselves.

**Claude Code:**
```
/plugin marketplace add pulpagency15-collab/pulp-team
/plugin install pulp-team@pulp-team
```

## Use it

Start a new chat and talk to the manager:

- "Nadim, plan the February calendar for Emirates Extrusion."
- "Nadim, here's the client feedback on the EFG posts. Sort it out."
- "Ask Yara for three headline options for this post."

If Claude doesn't pick it up, type `/pulp-team:manager` first.

## Change it

Say "update the team: Yara should never use exclamation marks for Fast Access" and Claude finds the right file. Or edit it on GitHub yourself:

| To change | Edit |
| :- | :- |
| How one agent works, or its model | `plugins/pulp-team/agents/` |
| Rules for one client | `plugins/pulp-team/clients/` |
| Who does what, approvals | `plugins/pulp-team/skills/manager/SKILL.md` |

There is no version number on purpose: every commit counts as an update. `python3 scripts/check.py` checks the files, and GitHub runs it on each push.

## How it saves tokens

- **Small jobs use no agents.** Each agent starts from zero and costs its own tokens, so Nadim does short work himself.
- **Only short descriptions are always loaded.** An agent's full instructions load when it runs.
- **One client card per job,** never the whole set.
- **Work moves as files.** Agents write to disk and report back in about 200 words.
- **Cheaper models do the reading, research and filing.** Opus is kept for thinking, writing and design.
- **Revisions go back to the same agent,** which already knows the job.
- **One review, one round of fixes.**
