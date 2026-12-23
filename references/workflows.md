# Production procedures

## Contents

- [Start a new production](#start-a-new-production)
- [Join a production in progress](#join-a-production-in-progress)
- [Shoot, voice-over and generated music](#shoot-voice-over-and-generated-music)
- [Re-plan after a change](#re-plan-after-a-change)
- [Work on a partial installation](#work-on-a-partial-installation)
- [Run one phase](#run-one-phase)
- [Cut-downs and campaigns](#cut-downs-and-campaigns)
- [Hand over](#hand-over)

## Start a new production

1. Look before asking: list the project folder; note footage, models, brand files, ledgers.
2. Write `brief.json`. Put what you assumed in the plan notes and confirm only what changes selection.
3. Plan, then read the skipped steps. A wrongly skipped step is a wrong brief.
4. Run `collection.py doctor --plan plan/plan.json` before any long work.
5. Create the folders the delivery will need from day one: `sources/`, `licences/`, `reports/`, `deliverables/`.

Decision: if fewer than about three specialists would be selected, or the person asked for one task, skip the
plan and invoke the specialist.

## Join a production in progress

1. Ask what is approved. Put those numbers in `steps_done`; do not redo approved work.
2. Set `picture.modes` to what remains. A locked edit needing delivery only is `["existing-edit"]`. Add the
   features still wanted (`grade`, `captions`, `transitions`); without them those steps are skipped.
3. Plan, then verify each claimed-finished output exists and matches the brief (duration, frame rate, aspect).

## Shoot, voice-over and generated music

The 36 steps have no shooting or recording step and no specialist films, performs or composes, so the plan prints a
warning for each.

- Live footage: shoot from the shot list after step 13. Put talent and location releases in the ledger at step 12,
  and check frame rate, shutter and colour encoding of a test clip before the main shoot; the grade and any speed
  ramp depend on them.
- Voice: time a scratch read against the script at step 08 and board to it. Record the final read before step 19,
  because captions, cuts and interface moves are timed to it. Put the performer's usage (media, territory, term) in
  the ledger at step 12. Deliver the voice as its own stem to step 33.
- Generated music: bring a finished file to step 14, longer than the film so that it can be cut. Keep the
  generator's licence terms and plan tier as proof, and check that they allow advertising.

## Re-plan after a change

| Change | Edit in the brief | Then check |
|---|---|---|
| New aspect ratio or cut-down | `deliverables` | multi-aspect and social steps appear |
| Music dropped | `audio.music: none` | music chain gone; beat-timed cuts need new anchors |
| Product becomes a 3D render | add `3d` to `picture.modes` | steps 16 to 18 reappear; time the render |
| Voice-over added | `audio.voiceover: true` | copy, mastering and ducking |
| Concept rejected | remove 05-06 from `steps_done` | storyboard and shot list are stale |

The planner moves an earlier, different `plan.md` to `plan.N.md` and prints the skills added and removed. Carry over
ticks that still hold, and tell the person what changed and why.

## Work on a partial installation

The plan lists each missing skill with affected steps, loss, fallback and the install command. Present it as a
choice in the order printed: skills that lead a step, then those that provide gate evidence, then support. Install
only what is agreed. For each one declined, write the fallback next to the affected step and lower the claim you
make at sign-off: "loudness measured with FFmpeg ebur128 only" is honest; "audio mastered" is not.

A newly installed skill under `~/.claude/skills` or the project's `.claude/skills` is picked up in the running
session; if it does not appear, run `/reload-skills`.

## Run one phase

1. Read the phase block in `plan.md`.
2. Invoke the first load's skills. Do their steps in number order.
3. After each step write its output to the named file and tick it.
4. If there is a second load, finish and save the first before invoking it.
5. Pass the gate. A failed gate sends work back to the step that made the fault, not forward with a note.

Long, self-contained work (a bake, a render audit, a batch encode) can go to a subagent given the one skill it
needs and the input files. Its context is separate, so the main conversation keeps only the result.

## Cut-downs and campaigns

Plan the longest film first; board the short versions as selections from it before animating, so that framing is
protected for every aspect ratio. Put all deliverables in one brief. Re-time copy and music per length with their
own skills; do not speed up a 30 second cut to make a 15.

## Hand over

1. Copy finished files to `deliverables/`, editable sources to `sources/`, ledgers and proofs to `licences/`,
   QA and loudness reports to `reports/`.
2. `delivery_manifest.py build delivery/ --project "Name" --require deliverables,sources,licences,reports`
3. Transfer, then run `delivery_manifest.py verify` on the received copy.
4. State what is not editable (flattened plates, baked caches) and what software versions open the sources.
