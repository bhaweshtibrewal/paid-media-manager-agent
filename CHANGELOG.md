# Changelog

All notable changes to Paid Media Manager Agent are listed here. Versions follow semantic versioning.

## v0.5.5

- Fixed: a saved answer from `.crew/` won over an option that you typed in its short form. Typing the start of an option now counts the same as typing it in full.

## v0.5.4

**If you write decimals with a comma, run `budget_fit.py` again: a click price of `2,10` was read as 210.**

- Fixed: a comma before one or two last digits was dropped, so the sum was a hundred times too high. The script stops now and asks for 2.10. Thousands such as 1,234 and 1,00,000 are read as before.
- Fixed: money that was exactly enough for one test could be called too little, because of how a computer rounds.
- Fixed: 2.5 leads in 100 were shown as 2% and 0.2 as 0%. The sums were right.
- New note when `--close` or `--rate` is below 1, because 0.2 means 0.2 in 100 and not 20%.

## v0.5.3

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.5.2

- The page has a new title: "Paid Media Manager: know if ads can pay before you spend". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.1

Fixes to `lead_window.py`. If your lead list has repeats, mixed spellings or your own status words, compare again: the shares could be wrong.

- Fixed: "Google" and "google" were two sources, which also cut the shared days. They are one source now.
- Fixed: a contact that was first unqualified and later qualified counted as unqualified. A contact now counts once with the best status it reached.
- Fixed: a status word that is not on the list, or an empty cell, was counted as unqualified without a word. It still is, but the words are named in a warning and the exit code is 1.
- Fixed: a last line with only commas, as Excel leaves it, stopped the comparison. It is ignored now. Rows without a source or a date are left out and named.
- Fixed: a missing file, a missing column or a wrong date is now exit 2, not 1. Semicolons, tabs and column names in capitals are read.

## v0.5.0

- New `scripts/budget_fit.py`: from the budget, the click price, the profit per customer and the share of leads that buy it works out the most a lead may cost, the break-even rate of the page, the amount at which to stop and how many ads the money can judge.
- New `references/small-budget-start.md`: one campaign for one person, the settings that spend money by themselves (each with its help page), first negative keywords and the first four weeks.
- `scripts/lead_window.py` now uses the range of days all sources ran. Before, it kept only days on which every source had a lead, so with few leads it threw most of them away. It also takes `--from` and `--to`, warns under 10 leads and names a bad date or a missing column.
- The worked example starts with one person and 500 a month. The larger account follows.
- `SKILL.md` is shorter and gives the sum before any plan.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The skill description uses more of the words people say for this job, so an agent finds it for an everyday request.
- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- `examples/`: the input files of the runs in the README, so you can repeat them.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `paid-media-manager-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
