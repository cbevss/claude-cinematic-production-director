# Fundamentals

## Contents

- [The model](#the-model)
- [The brief and the facts derived from it](#the-brief-and-the-facts-derived-from-it)
- [Selection](#selection)
- [Phases and load limits](#phases-and-load-limits)
- [Installed state](#installed-state)
- [Arithmetic used in planning](#arithmetic-used-in-planning)

## The model

A production is a directed set of files. Each of the 36 steps consumes some and produces others, has one lead
skill, and ends in a check. The director owns order, selection, gates and handover. It does not repeat what a
specialist knows.

Three things are data, so they can be tested: the steps (`references/workflow.json`), the selection rules
(`references/selection-rules.json`) and the hand-offs (`references/handoffs.json`). The catalogue
(`references/catalogue.json`) is built from those and from each skill's own files.

## The brief and the facts derived from it

| Fact | True when |
|---|---|
| `two_d`, `three_d`, `live_footage`, `screen_capture`, `existing_edit` | that value is in `picture.modes` |
| `new_picture` | any of 2d, 3d, live-footage, screen-capture |
| `recut` | `existing-edit` is in `picture.modes` and `kind` is `social-cutdowns` or `trailer`: shot list, preview and creative review apply even though nothing new is shot |
| `software`, `physical`, `has_product` | `product.type` is software, physical, or not `none` |
| `has_model` | `product.has_3d_model` |
| `music` | `audio.music` is not `none` |
| `music_third_party` | music is `license` or `supplied` |
| `sfx`, `sfx_synthesise` | `audio.sfx` is not `none`; is `synthesise` |
| `audio` | music, effects or voice-over |
| `copy` | `copy.write`, or voice-over on new picture (a locked edit already has its script) |
| `paid`, `social` | paid social; paid or organic social |
| `multi_aspect` | deliverables have two or more aspect ratios |
| `long_form` | `duration_seconds` is 30 or more |
| `brand_rules` | `brand_rules` |
| `vfx` | a feature among procedural-vfx, particles, volumetrics, fluid, destruction, holographic, electrical, raymarching, custom-shaders, physics |

`duration_seconds` is the longest deliverable; the planner rejects a brief where a deliverable is longer.

## Selection

A skill is selected when all of these hold:

1. Its condition in `references/selection-rules.json` is true, or the brief lists it in `include`.
2. At least one workflow step that names it is active (not skipped, not in `steps_done`).
3. The brief does not list it in `exclude`.

Features are opt-in because a specialist that is loaded but not needed costs context and invites work nobody asked
for. A 15 second interface advert gets no lighting, simulation or grading skill unless the brief says so.

Every skill whose main deliverable needs Blender has `three_d` in its condition, so a 2D brief never selects one.
A brief with `music: none` selects none of music-supervision, audio-beat-analysis, commercial-music-editing or
audio-reactive-animation.

## Phases and load limits

The nine phases are strategy (01-04), concept and boards (05-10), pre-production (11-13), music (14-15), assets
and light (16-18), animation and graphics (19-24), finishing (25-27), review (28-31) and delivery (32-36).

Invoked skills stay in context until compaction; moving to the next phase does not unload them. Claude Code then
re-attaches them, keeping the first 5,000 tokens of each within a shared 25,000 tokens, most recent first. Five
skills fit even at the full 5,000; the director is one, so `--max-loaded` defaults to 4 and a phase needing more is
split into numbered loads in step order. The director is usually the oldest invocation and so the first dropped:
invoke it again after compaction. The 60 specialist `SKILL.md` files in version 1.0.0 are
8,100 to 13,300 characters, about 2,000 to 3,300 tokens at four characters per token (an estimate, not a
tokeniser count).

## Installed state

The planner reads `~/.claude/skills` (or `$CLAUDE_CONFIG_DIR/skills`) and every `.claude/skills` from the project
folder up to the repository root. A personal skill wins over a project skill of the same name, as in Claude Code.
A folder counts only if its frontmatter has `metadata.collection: cinematic-production-skills` and a `name` equal
to the folder. Skills delivered by plugins, `--add-dir` or claude.ai are not scanned; use `--skills-dir` or
`--assume-installed`.

## Arithmetic used in planning

| Quantity | Formula |
|---|---|
| Frames | seconds x frame rate; for 30000/1001, round once at the end |
| Frames per beat | 60 x fps / BPM (120 BPM at 25 fps is 12.5 frames, so cut on even beats or round per cut) |
| Bars in a spot | seconds x BPM / 60 / beats per bar (30 s at 112 BPM in 4/4 is 14 bars) |
| Render hours | frames x seconds per frame / 3600, plus a margin from render-optimisation's estimate |
| Listing cost | sum of name and description lengths; 60 specialists in 1.0.0 are about 27,000 characters |
