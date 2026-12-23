---
name: cinematic-production-director
description: "Runs a whole video or advert production: 36-step pipeline, plan from a brief, picks only the specialist skills needed, finds missing skills and tools, installs them, sets quality gates, packages delivery. Use for an end-to-end commercial, launch film or campaign, which skills to load, or installing and checking the collection. Not for one video's creative concept (creative-video-director) or single tasks a specialist owns."
license: MIT
compatibility: "Guidance needs nothing. Scripts need Python 3.10+ (standard library). Installing needs Node.js 22.20+ (npx) or git. The end-to-end demo needs FFmpeg, Pillow and the specialist skills it names."
metadata:
  author: cbevss
  version: "1.0.0"
  collection: cinematic-production-skills
  category: master-orchestration
---

# Cinematic Production Director

Direct a production from brief to delivery by coordinating 60 specialist skills. The core principle is **context
discipline**: know what every specialist does from its one-line catalogue entry, let the plan generator choose,
and load only the skills of the phase being worked on. An invoked skill stays in context until compaction. Claude
Code then keeps the first 5,000 tokens of each, 25,000 in total, filled from the most recent, so the director plus
four specialists is the safe limit and the director, invoked first, is the first to be dropped.

## Rules for context

1. Never open another skill's files to find out what it does. Run
   `python "${CLAUDE_SKILL_DIR}/scripts/collection.py" list --keyword <word>` (or `--step N`), or read the one
   entry needed in `references/catalogue.md`.
2. Choose with `plan_production.py`, not from memory. Its rules are explicit and tested.
3. Invoke only the skills in the current load line of the plan. Finish the phase, record the outputs as files,
   then move on. The files carry the state, so a phase boundary is the place to compact or start a new session.
4. When the brief changes, edit `brief.json` and generate the plan again. Do not patch the old plan by hand; the
   script keeps it as `plan.N.md`, with its ticked boxes, and prints which skills were added or removed.
5. After compaction or in a new session, invoke this skill again, re-read `plan.md`, then invoke the current load
   line's skills.
6. Work with what is installed. A missing skill means a stated loss and a fallback, never a silent gap.

## Settle first

Read the project folder: an existing `brief.json` or `plan.md`, footage, models, brand files, licence records.
Then ask only what changes the selection or the result:

- What is it for, who watches, and is sound on?
- Length, aspect ratios and platforms of every deliverable.
- Picture: 2D, 3D, live footage, captured software, or an existing edit.
- Audio: music (none, licensed, supplied, generated), effects, voice-over. No specialist composes music, records
  the final voice or shoots footage; settle who does.
- Paid or organic distribution, written brand rules, who approves, and the date.

## Choose the approach

| Need | Do | Avoid |
|---|---|---|
| A whole production | Brief, plan, phases (this skill) | Loading every related skill at the start |
| One clear task ("master this mix") | Invoke that specialist directly | Planning 36 steps for it |
| Only the idea or treatment | creative-video-director | This skill |
| Small job matching a known shape | A recipe in `references/recipes.md` | Adding skills "in case" |
| Skills not installed | `collection.py install`, or continue with fallbacks | Pretending the capability exists |
| Unsure the machine can do it | `collection.py doctor --plan plan/plan.json` | Discovering it at final render |

## Workflow

Use `python3` where `python` is not Python 3 (most macOS and Linux systems).

1. **Brief.** Copy `templates/production-brief.json` to the project as `brief.json` and fill it (format:
   `templates/brief.schema.json`).
   Exit: `python "${CLAUDE_SKILL_DIR}/scripts/plan_production.py" brief.json --check-only` prints `brief is valid`.
2. **Plan.** `python "${CLAUDE_SKILL_DIR}/scripts/plan_production.py" brief.json --out plan/`
   Exit: `plan/plan.md` exists; read its warnings and the skipped steps and confirm both are intended.
3. **Missing skills and tools.** Show the person the missing list with what each loses. Install only with their
   agreement: `python "${CLAUDE_SKILL_DIR}/scripts/collection.py" install <skills> --dry-run`, then without
   `--dry-run`. Run `doctor --plan plan/plan.json`.
   Exit: each missing item is either installed or accepted with its fallback written in the plan notes.
4. **Run phases in order.** For each: invoke the load line's skills, do the steps, save outputs, check each
   step's exit check, pass the gate.
   Exit: every gate line has a named piece of evidence (a report, a file, or a person's sign-off).
5. **Hand-offs.** Use `references/dependency-map.md`. `file` hand-offs are read directly by the next script;
   `manual` ones must be carried across by you, then checked.
   Exit: the consuming step's input exists and matches the producer's numbers (durations, frame rate, names).
6. **Review loop (steps 29 to 31).** Inspect, critique, fix, and re-measure the same way.
   Exit: no failing technical check; every critique item fixed or accepted in writing.
7. **Deliver (steps 34 to 36).** Assemble `deliverables/`, `sources/`, `licences/`, `reports/`, then
   `python "${CLAUDE_SKILL_DIR}/scripts/delivery_manifest.py" build delivery/ --require deliverables,sources,licences,reports`
   Exit: `delivery_manifest.py verify delivery/` reports a match on the copy that is handed over.

## The 36 steps

01 Understand the project; 02 Inspect the product; 03 Research the target audience; 04 Identify the strongest
selling points; 05 Develop creative concepts; 06 Evaluate creative concepts; 07 Establish visual direction;
08 Write advertising copy; 09 Create a storyboard; 10 Produce a shot list; 11 Research production assets;
12 Verify asset licensing; 13 Prepare the production environment; 14 Source or produce music; 15 Analyse musical
timing; 16 Create 3D assets; 17 Develop materials; 18 Establish lighting; 19 Animate cameras; 20 Animate
objects; 21 Create visual effects; 22 Produce software demonstrations; 23 Develop motion graphics; 24 Create
transitions; 25 Produce sound design; 26 Composite scenes; 27 Apply colour grading; 28 Render previews;
29 Inspect rendered frames; 30 Evaluate the creative quality; 31 Refine weak scenes; 32 Perform final
rendering; 33 Master the audio; 34 Encode deliverables; 35 Perform final quality assurance; 36 Deliver editable
source files and finished videos.

Lead skill, inputs, outputs and exit check for each: `references/pipeline.md`.

## Order rules and reasons

| Rule | Reason |
|---|---|
| Approve one concept before boarding | A board built on two concepts is thrown away twice |
| Fix duration, frame rate and aspect ratios in the brief | Every later file depends on them |
| Music and beat grid before animation | Cuts snap to beats cheaply on paper, expensively after render |
| Licences checked before assets are built on them | A track or model that cannot be used invalidates the work timed to it |
| Lock picture before effects and mastering | Every picture change moves sync points and loudness |
| Preview the whole film before any final render | Pacing faults are invisible in single shots |
| Master audio before encoding, then measure the encoded file | Lossy codecs move true peaks |
| Keep sources editable and relative-pathed | The delivery must open on another machine |

## Failure, cause, fix

| Failure | Cause | Fix |
|---|---|---|
| Claude drifts or forgets a skill's rules mid-production | Too many skills invoked; compaction dropped the older ones | Invoke per phase; after compaction re-invoke from the plan |
| A specialist never triggers on its own | 61 descriptions exceed the listing budget | Call it as `/name`; see `references/advanced-techniques.md` |
| Plan selects 3D work for a flat advert | `3d` left in `picture.modes` | Correct the brief and re-plan |
| A requested feature selected nothing | Its skill needs another condition, often 3D | Read the plan's warning, which states it, and `references/selection-rules.md` |
| Next script rejects the previous one's file | A manual hand-off treated as a file hand-off | Convert by hand per the dependency map |
| Install refused | A folder of that name is not from this collection | Inspect it; move or rename it; never overwrite |

## Acceptance criteria

- The brief validates and the plan was generated from the current brief.
- No load line has more than four specialists, and each phase's outputs were saved before the next load.
- Every active step has its exit check met; every skipped step was skipped on purpose.
- Every missing skill is listed with its loss and fallback.
- Each deliverable passes its specification after encoding, and a person has watched it with sound.
- Licence records cover every third-party asset; the delivery manifest verifies.

## Scripts

All under `python "${CLAUDE_SKILL_DIR}/scripts/..."`.

| Command | Does |
|---|---|
| `plan_production.py brief.json --out plan/` | Selects skills, builds phases, reports missing ones |
| `plan_production.py brief.json --assume-installed all` | Plans without looking at the disk |
| `collection.py list [--category C] [--step N] [--keyword K]` | Searches the catalogue |
| `collection.py status [--all]` | Installed skills and versions |
| `collection.py install NAMES [--category C] [--all] [--scope user\|project] [--dry-run]` | Installs through `npx skills add`, or `git clone` |
| `collection.py doctor [--plan plan/plan.json]` | Tools and packages, mapped to affected skills |
| `collection.py validate` | Checks installed skills' files |
| `collection.py overrides` | Prints a `skillOverrides` block (changes nothing) |
| `delivery_manifest.py build\|verify FOLDER` | Records and checks a handover folder |
| `check_links.py` | Requests all 61 repository addresses (network) |
| `build_catalogue.py --skills DIR` | Maintainer: regenerates catalogue and pages |

## Read when

| File | Open it when |
|---|---|
| `references/catalogue.md` | You need what a specialist delivers or needs |
| `references/catalogue.json` | A script or tool consumes the catalogue |
| `references/pipeline.md` | Running or explaining a step |
| `references/workflows.md` | Starting, re-planning, partial installs, handover |
| `references/fundamentals.md` | Writing a brief; how selection and budgets work |
| `references/selection-rules.md` | A skill is missing from, or unexpected in, a plan |
| `references/dependency-map.md` | Passing one skill's output to another |
| `references/capability-matrix.md` | Comparing skills or tool requirements |
| `references/recipes.md` | The job matches a common shape |
| `references/quality-control.md` | Passing a gate or signing off |
| `references/installation.md` | Installing, updating, removing |
| `references/advanced-techniques.md` | Long productions, subagents, listing budget, campaigns |
| `references/troubleshooting.md` | Something in planning or installing fails |
| `references/compatibility.md` | Asking what was tested |
| `references/sources.md` | Checking where a claim came from |
| `references/workflow.json`, `references/handoffs.json` | Editing steps or hand-offs |
| `references/selection-rules.json`, `references/recipes.json` | Editing what gets selected or a recipe |
| `references/curation.json` | Editing purposes, tool needs or fallbacks |
| `examples/basic/`, `examples/intermediate/`, `examples/advanced/` | A worked brief and its generated plan |
| `examples/end-to-end/` | Chaining real specialist scripts into a finished clip |
| `templates/production-brief.json`, `templates/project-plan.md` | Starting a project |
| `templates/shot-asset-tracker.csv`, `templates/licence-ledger.md` | Tracking shots, assets, licences |
| `templates/quality-gates.json`, `templates/final-qa-checklist.md` | Gates and final sign-off |
| `templates/delivery-manifest.example.json` | What a handover record looks like |

## Related skills

creative-video-director (the concept and treatment for one video), cinematic-storyboarding (shot lists),
visual-quality-assurance (technical checks), premium-design-critique (creative review), ffmpeg-production
(encoding). If one is not installed, say what is lost, use the fallback in its catalogue entry and continue.
