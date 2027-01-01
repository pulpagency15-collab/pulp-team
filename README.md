# Pulp team

One manager, twelve specialists and a process analyst for Ramzi's work at Pulp. This repo is **public** (Ramzi's decision, 30 December 2026), so never add passwords, prices, contact details or unreleased client plans.

## The team

| Name | Role | Model |
| :- | :- | :- |
| **Jobs** | Manager. Picks the smallest crew, briefs them, hands over one result | whichever model your chat uses |
| **Rosetta** | Intake. Long files, transcripts and feedback into one short list | Haiku |
| **Darwin** | Research, audits, benchmarks, due diligence | Sonnet |
| **Hannibal** | Strategy, pitches, proposals, campaign and venture plans | Opus or Fable |
| **Ogilvy** | Paid ads, landing pages, funnels, testing | Opus or Fable |
| **Shakespeare** | English and Arabic copy | Opus or Fable |
| **Michelangelo** | Art direction, brand guidelines, designer briefs | Opus or Fable |
| **Kubrick** | Photography, image prompts, film, video editing, animation | Opus or Fable |
| **Stradivari** | Finished decks, carousels, Illustrator scripts, packaging | Opus or Fable |
| **Turing** | Websites, Shopify, apps, hosting, security | Opus or Fable |
| **Ford** | Calendars, Drive filing, scheduling, email campaigns | Sonnet |
| **Nightingale** | Client reports: checked numbers and what they mean | Sonnet |
| **Socrates** | One final review before the client sees it | Sonnet |
| **Drucker** | Studies how the team worked and proposes fixes | Sonnet |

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

- **Several pieces or a new look?** The brief gate runs first: you see one finished sample, or three routes for a new look, before the rest is built. You answer approve, change or reject. Type `/pulp-team:brief-gate` to use it without the team.
- **You know who you need?** Ask by name: "Ask Shakespeare for three headline options for this post." It uses fewer tokens than a full crew.
- **Several steps?** Ask Jobs and let him choose.
- **Revisions:** stay in the same chat, so the same agent carries on.
- **Approvals:** say exactly what you approve: "Schedule posts 3 and 4 on LinkedIn." Agents stop and ask before images, posting, spending, deleting or live sites.
- **Small things:** a quick question needs no agent.

## Change it

Say "update the team: Shakespeare should never use exclamation marks for Fast Access" and Claude finds the right file. Or edit it on GitHub yourself:

| To change | Edit |
| :- | :- |
| How one agent works, or its model | `plugins/pulp-team/agents/` |
| Lessons from past work | `plugins/pulp-team/playbooks/` |
| Personality sliders, skills, connectors | `plugins/pulp-team/standards/personality.json` |
| Rules every agent shares | `plugins/pulp-team/standards/shared-rules.md` |
| What comes to Ramzi and what doesn't | `plugins/pulp-team/standards/decisions.md` |
| Design grids and the guideline gate | `plugins/pulp-team/standards/design.md` |
| Rules for one client | `plugins/pulp-team/clients/` |
| Who does what, approvals | `plugins/pulp-team/skills/manager/SKILL.md` |

After changing the sliders or shared rules, run `python3 scripts/build.py`: it writes them into every agent file. Finished jobs are logged in `projects/`, and the feedback the playbooks came from is in `evidence/`.

There is no version number on purpose: every commit counts as an update. `python3 scripts/check.py` checks the files, and GitHub runs it on each push.

## How it saves tokens

- **Small jobs use no agents.** Each agent starts from zero and costs its own tokens, so Jobs does short work himself.
- **Only short descriptions are always loaded.** An agent's full instructions load when it runs.
- **One client card and one playbook per agent,** never the whole set.
- **Work moves as files.** Agents write to disk and report back in about 200 words.
- **Cheaper models do the reading, research and filing.** Opus handles thinking, writing, design and web, and Fable steps in only for complex jobs.
- **Revisions go back to the same agent,** which already knows the job.
- **One review, one round of fixes.**
