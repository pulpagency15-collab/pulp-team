# Pulp team

One manager and nine specialist agents for Ramzi's work at Pulp. Keep this repo **private**: the client cards hold client rules.

## The team

| Name | Role | Model |
| :- | :- | :- |
| **Jobs** | Manager. Picks the smallest crew, briefs them, hands over one result | whichever model your chat uses |
| **Rosetta** | Intake. Long files, transcripts and feedback into one short list | Haiku |
| **Darwin** | Research, audits, benchmarks, due diligence | Sonnet |
| **Bin Walid** | Strategy, pitches, proposals, campaign and venture plans | Opus |
| **Gibran** | English and Arabic copy | Opus |
| **Michelangelo** | Art direction, image prompts, designer briefs | Opus |
| **Stradivari** | Finished decks, carousels, Illustrator scripts, packaging | Opus |
| **Lovelace** | Websites, Shopify, apps, hosting, security | Sonnet |
| **Escoffier** | Calendars, Drive filing, scheduling, email campaigns | Sonnet |
| **Socrates** | One final review before the client sees it | Sonnet |

## Install once

**Claude app (web or desktop):** open Plugins, choose **Add marketplace**, enter `pulpagency15-collab/pulp-team`, and install **pulp-team**. Turn on **Sync automatically** so changes arrive by themselves.

**Claude Code:**
```
/plugin marketplace add pulpagency15-collab/pulp-team
/plugin install pulp-team@pulp-team
```

## Use it

Start a new chat for each job and talk to Jobs. If Claude doesn't pick it up, type `/pulp-team:manager` first.

A good request has the client, the result you want, the material, and what is already decided:

> "Jobs, turn the attached call notes into a change list for the EFG January posts, then rewrite the captions that changed. Keep the approved headlines."

- **You know who you need?** Ask by name: "Ask Gibran for three headline options for this post." It uses fewer tokens than a full crew.
- **Several steps?** Ask Jobs and let him choose.
- **Revisions:** stay in the same chat, so the same agent carries on.
- **Approvals:** say exactly what you approve: "Schedule posts 3 and 4 on LinkedIn." Agents stop and ask before images, posting, spending, deleting or live sites.
- **Small things:** a quick question needs no agent.

## Change it

Say "update the team: Gibran should never use exclamation marks for Fast Access" and Claude finds the right file. Or edit it on GitHub yourself:

| To change | Edit |
| :- | :- |
| How one agent works, or its model | `plugins/pulp-team/agents/` |
| Rules for one client | `plugins/pulp-team/clients/` |
| Who does what, approvals | `plugins/pulp-team/skills/manager/SKILL.md` |

There is no version number on purpose: every commit counts as an update. `python3 scripts/check.py` checks the files, and GitHub runs it on each push.

## How it saves tokens

- **Small jobs use no agents.** Each agent starts from zero and costs its own tokens, so Jobs does short work himself.
- **Only short descriptions are always loaded.** An agent's full instructions load when it runs.
- **One client card per job,** never the whole set.
- **Work moves as files.** Agents write to disk and report back in about 200 words.
- **Cheaper models do the reading, research and filing.** Opus is kept for thinking, writing and design.
- **Revisions go back to the same agent,** which already knows the job.
- **One review, one round of fixes.**
