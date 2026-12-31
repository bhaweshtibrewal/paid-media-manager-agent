<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Paid Media Manager Agent: Find out if ads can pay for you before you spend anything. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Paid Media Manager: know if ads can pay before you spend

AI paid ads manager: an AI agent skill for Claude, ChatGPT and Gemini. Works in Claude Code, Codex, Cursor and GitHub Copilot too.

<h3>Find out if ads can pay for you before you spend anything.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.5.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/paid-media-manager-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of budget_fit.py on invented figures: what a lead may cost, a verdict of only with a cap and the amount at which to stop." width="100%"></picture></p>

</div>

**Paid Media Manager Agent** is a free, open-source AI agent skill. It works out if ads can pay at your budget and click price and at what amount to stop, before you spend. It also plans and audits search, display and social ad accounts, triages disapproved ads and hands ready-to-upload files to the people who run the account. It works in any agent that loads the open Agent Skills format: Claude Code and the Claude apps, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Compared on the same days</h3>

<img align="right" src="assets/row-1.svg" alt="Compared on the same days: a captured run" width="470">

It uses only the days every source ran, so a long campaign is never set against a short one.

<br clear="all">

<h3>Says when it is too early</h3>

<img align="right" src="assets/row-2.svg" alt="Says when it is too early: a captured run" width="470">

With only a few shared days it warns you instead of naming a winner.

<br clear="all">

<h3>Not enough data is a verdict</h3>

<img align="right" src="assets/row-3.svg" alt="Not enough data is a verdict: quoted from the worked example" width="470">

You set the minimum. A topic below it stays open and is not called a loser.

<br clear="all">

**What it won't do:** email and chat tests (use the [Demand Generation Manager Agent](https://github.com/bhaweshtibrewal/demand-generation-manager-agent)), tagging links (use the [Marketing Measurement Engineer Agent](https://github.com/bhaweshtibrewal/marketing-measurement-engineer-agent)) or making the images (use the [Generative Image Director Agent](https://github.com/bhaweshtibrewal/generative-image-director-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Says if the ads can pay, before you spend

In go 500 a month, 2.10 to 6.40 a click, 300 left per customer, 1 lead in 5 buys and 4 visitors in 100 who ask. Part of a captured run of
`budget_fit.py`:

```text
$ python3 budget_fit.py --budget 500 --cpc 2.10-6.40 --profit 300 --close 20 --rate 4 --things 36
VERDICT: ONLY WITH A CAP. It pays below 2.40 a click. Set that as the maximum bid.

STOP at 180 spent with no lead at all. If leads really came at 60, that would happen 1 time in 20.
  after 300: 5 leads were due, stop at 1 or fewer
  after 480: 8 leads were due, stop at 4 or fewer

THINGS YOU CAN TEST: 2. Each ad or keyword group needs 180 before it can be judged.
36 things need 6,480. Keep the best 2.
```

The stop amount is set before the first day. "DO NOT START" is one of the answers.

- Works out from four numbers if a budget can pay, the most a lead may cost, when to stop and how many ads the money can judge, with `scripts/budget_fit.py`.
- Sets up one campaign for one person: the settings that spend money by themselves, the first negative keywords and the first four weeks.
- Maps each buyer intent to its own campaign and network, with prospecting and remarketing kept apart.
- Builds creatives as a test grid: a locked list of buyer problems, times angles, times copy versions, in every format, per market.
- Judges each creative on qualified leads joined to the sales outcome, never on clicks, against your own campaigns on the same days.
- Writes a one-page cold targeting summary in the buyer's own words, every parameter traced to a live read of the account.
- Writes keyword and negative keyword lists and checks that no negative blocks a keyword you want.
- Sorts disapproved ads by cause and fixes wording and pages before any appeal.
- Compares lead quality across sources on the same days with `scripts/lead_window.py`.
- Hands the account's operators a ready folder and never uploads audiences or customer lists.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/paid-media-manager-agent
cd paid-media-manager-agent/examples
python3 ../skills/paid-media-manager-agent/scripts/budget_fit.py --budget 500 --cpc 2.10-6.40 --profit 300 --close 20 --rate 4 --things 36 | head -16
python3 ../skills/paid-media-manager-agent/scripts/lead_window.py leads.csv
python3 ../skills/paid-media-manager-agent/scripts/lead_window.py early.csv
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/paid-media-manager-agent
```

It works as a Claude skill and a Claude Code plugin. The routes for ChatGPT, Gemini, Codex, Cursor, GitHub Copilot
and local agents are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any MCP client (Claude Code, Claude Desktop, Cursor, Codex,
Gemini CLI and more) with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
claude mcp add paid-media-manager -- npx -y bhaweshtibrewal-crew --only paid-media-manager-agent
# the whole crew
claude mcp add crew -- npx -y bhaweshtibrewal-crew
```

Setup lines for other clients are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks three things (money a month, what a customer leaves, how many leads buy)
and answers with a verdict and a stop amount. It can save your answers in `.crew/paid-media-manager-agent.md`, next to `.crew/profile.md` (shared by
every crew member), after you agree. Say "reconfigure" later to change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/paid-media-manager-agent/SKILL.md`.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never invent facts, numbers or quotes.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- Planning a new search, display or social setup for an offer.
- Planning a creative test of problems, angles and formats.
- Finding which creative brought leads that sales closed.
- Writing a cold targeting summary.
- Auditing an ad account export or working out why ads were disapproved.
- Checking whether one campaign's leads beat another's on a fair window.

## Example prompts

```text
Here is our ad account export and the last month of leads with their outcomes. Audit the structure, propose negatives
and tell me whether the agency's campaigns bring better leads than ours on the same days.

Plan a creative test grid for clinic owners: three buyer problems, two angles, two copy versions, in banner, short
video and ad text. Judge it on qualified leads from our lead-quality ledger.
```

</details>

<details>
<summary><b>Use it with Claude, ChatGPT, Gemini, Codex, Cursor, GitHub Copilot and local agents</b></summary>

## Use it with

Paid Media Manager Agent is one folder in the open Agent Skills format (`skills/paid-media-manager-agent/SKILL.md`), so any agent that loads that format can use it as a skill. The routes below follow each tool's own docs. This repo's CI checks the format with the Agent Skills validator.

| Where | How to add it | Docs |
|---|---|---|
| Claude Code | Run `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install paid-media-manager-agent@bhaweshtibrewal` or copy `skills/paid-media-manager-agent/` into `~/.claude/skills/` | [Skills](https://code.claude.com/docs/en/skills) |
| Claude apps (web, desktop, mobile) | Zip `skills/paid-media-manager-agent/` and upload it as a skill, with code execution on | [Using skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) |
| Claude API | Upload the folder with the Skills API (`/v1/skills`) | [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) |
| ChatGPT (Business, Enterprise, Healthcare and Edu) | Skills, then Add, then Upload from your computer | [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| ChatGPT (other plans) | Add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file | n/a |
| Gemini app (web, Mac, mobile; 18 or over) | Upload `SKILL.md`, the folder or a `.zip` of it on the Skills page | [Skills for Gemini Apps](https://support.google.com/gemini/answer/17094296) |
| Codex (CLI, IDE extension, app) | Copy the folder into `.agents/skills/` in the repo or `~/.agents/skills/` | [Codex skills](https://learn.chatgpt.com/docs/build-skills) |
| Antigravity and Gemini CLI | Copy the folder into `.agents/skills/` in the workspace or `~/.agents/skills/` | [Antigravity skills](https://antigravity.google/docs/skills), [Gemini CLI skills](https://geminicli.com/docs/cli/skills/) |
| Cursor (now Grok Build) | Copy the folder into `.agents/skills/` or `~/.cursor/skills/` | [Skills](https://docs.grok.com/build/agents-window/skills) |
| GitHub Copilot (VS Code, CLI, cloud agent, JetBrains) | Copy the folder into `.github/skills/`, `.agents/skills/` or `~/.copilot/skills/` | [About agent skills](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Windsurf (now Devin Desktop) | Copy the folder into `.agents/skills/` or `~/.agents/skills/` | [Skills](https://docs.devin.ai/desktop/cascade/skills) |
| OpenCode, goose and other local agents | Copy the folder into `.agents/skills/` or `~/.agents/skills/`; on a local model run `ollama launch opencode` | [OpenCode skills](https://opencode.ai/docs/skills/), [goose skills](https://goose-docs.ai/docs/guides/context-engineering/using-skills), [Ollama](https://docs.ollama.com/integrations) |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions | [AGENTS.md](https://agents.md) |

One copy into the shared `.agents/skills/` folder serves Codex, Antigravity, Gemini CLI, GitHub Copilot, Devin Desktop, OpenCode and goose:

```bash
git clone https://github.com/bhaweshtibrewal/paid-media-manager-agent
mkdir -p ~/.agents/skills && cp -R paid-media-manager-agent/skills/paid-media-manager-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. The Gemini app and the Claude API give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Paid Media Manager Agent?

Paid Media Manager Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It works out if ads can pay at your budget and click price and at what amount to stop, before you spend. It also plans and audits search, display and social ad accounts, triages disapproved ads and hands ready-to-upload files to the people who run the account.

### Is Paid Media Manager Agent a Claude skill?

Yes. Paid Media Manager Agent is a Claude skill in the open Agent Skills format: Claude Code, the Claude apps and the Claude API all load `SKILL.md` folders. It also installs as a Claude Code plugin from the crew marketplace.

### Does Paid Media Manager Agent work with ChatGPT and Gemini?

Yes. ChatGPT Business, Enterprise, Healthcare and Edu workspaces can upload it as a skill. The Gemini app (web, Mac and mobile, signed in, 18 or over) takes a `SKILL.md`, folder or `.zip` upload. On other ChatGPT plans, add `SKILL.md` to a Project (or as a skill where your plan has them) and ask it to follow the file. Every route is under [Use it with](#use-it-with).

### Does Paid Media Manager Agent work with Codex, Cursor, GitHub Copilot or Gemini CLI?

Yes. Each of them loads Agent Skills folders, per its own docs. Copy `skills/paid-media-manager-agent/` into `.agents/skills/` in your project, or into `~/.agents/skills/` for every project. Cursor is now called Grok Build, and Gemini CLI is being replaced by Antigravity, which reads the same folder. Any other coding agent can follow `AGENTS.md`.

### Can Paid Media Manager Agent run with a local model?

Yes, through a local agent that loads skills, such as OpenCode or goose. Copy the folder into `~/.agents/skills/`, then start the agent on a local model, for example with `ollama launch opencode`.

### How is Paid Media Manager Agent installed?

Run `npx skills add bhaweshtibrewal/paid-media-manager-agent`. The other routes are under [Install](#install): the Claude Code plugin marketplace, a manual copy or `AGENTS.md`.

### Is Paid Media Manager Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install paid-media-manager-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/paid-media-manager-agent
/plugin install paid-media-manager-agent@paid-media-manager-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/paid-media-manager-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/paid-media-manager-agent
cp -R paid-media-manager-agent/skills/paid-media-manager-agent ~/.claude/skills/
```

For one project only, copy into `<project>/.claude/skills/` instead.

### 5. Codex, Gemini CLI, Cursor, Copilot and other agents

Copy `skills/paid-media-manager-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The route for each
tool is under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/paid-media-manager-agent/SKILL.md  the workflow (Agent Skills format)
AGENTS.md                         the same workflow for other agents
skills/paid-media-manager-agent/references/   small budget start, structure, creative grid, disapprovals, hand-off pack, worked examples
skills/paid-media-manager-agent/scripts/lead_window.py   same-window lead quality compare
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/paid-media-manager-agent/scripts/budget_fit.py   break-even, stop amount and how many ads to test
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/paid-media-manager-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/paid-media-manager-agent/issues/new?template=agent-got-it-wrong.yml&agent=Paid%20Media%20Manager%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/paid-media-manager-agent/edit/main/skills/paid-media-manager-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Paid Media Manager Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)
