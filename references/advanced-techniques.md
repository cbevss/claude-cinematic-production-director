# Advanced techniques

## Contents

- [The skill listing budget](#the-skill-listing-budget)
- [Carry state in files](#carry-state-in-files)
- [Delegate by skill](#delegate-by-skill)
- [Gate on evidence](#gate-on-evidence)
- [Manual hand-offs without drift](#manual-hand-offs-without-drift)
- [Budget the render before promising the date](#budget-the-render-before-promising-the-date)

## The skill listing budget

Claude Code puts every skill's name, and as many descriptions as fit, into context. The budget defaults to 1% of
the context window (`skillListingBudgetFraction`); over budget it drops descriptions starting with the least
invoked skills, and `SLASH_COMMAND_TOOL_CHAR_BUDGET` sets a fixed character count instead. The 60 specialist
names and descriptions are about 27,000 characters. At four characters per token (an estimate), 1% is about 8,000
characters in a 200,000 token window and 40,000 in a 1,000,000 token window, shared with every other skill.

So a full installation in a 200,000 token window means some specialists will not be chosen automatically. Options, best first:

1. Let the director choose: the plan names each skill and you call it as `/name`. Listing the specialists by
   name only costs little and loses nothing the plan needs. `collection.py overrides` prints the
   `skillOverrides` block; merge it into settings only if the person agrees.
2. Install per project, only what the plan needs.
3. Raise `skillListingBudgetFraction` and accept the context cost on every turn.

`/context` shows the listing's size after the budget is applied; `/doctor` estimates it.

## Carry state in files

Treat the brief, plan, shot list, beat timeline, ledger and reports as the memory of the production. Every number
a later step needs (frame rate, duration, loudness target, palette) lives in one of them. A fresh session can then
resume from `plan.md` alone.

## Delegate by skill

A subagent with one specialist and a file list is cheaper than loading that specialist into the director's
context: render audits, batch exports, licence checks. Give it the inputs, the output path and the exit check.
Do not delegate creative decisions that need the conversation's history.

## Gate on evidence

A gate is passed by a file or a named person, never by a recollection. Prefer the measuring script of the owning
skill. When it is not installed, record the weaker substitute by name (`references/quality-control.md`).

Automated findings need reading. In the end-to-end demonstration the frame scan first flagged the tips of
animated light streaks as fireflies; the streaks were thickened and the scan re-run. The deliberate end-card hold
was covered by the QA skill's commercial thresholds file, not by switching the freeze check off.

## Manual hand-offs without drift

Most creative hand-offs are manual. Copy numbers, not descriptions: beat times, frame durations, hex values,
loudness targets. After copying, run the consumer's validator, then compare one value at each end by eye.

## Budget the render before promising the date

At step 10 you know the frame count. Render three representative frames (lightest, typical, heaviest), multiply,
and compare with the time left. render-optimisation owns the method; without it, multiply by the slowest frame.
