# Production plan: Larkspur list app, 15 seconds

app-advert, 15 s. Deliverables: web master 16:9 15 s.

12 specialist skills selected, at most 4 loaded at once. 0 missing. Installed state taken from assumption: every skill installed (--assume-installed all).

## Skills

| Skill | Installed | Selected by |
|---|---|---|
| creative-video-director | yes | rule |
| cinematic-storyboarding | yes | rule |
| motion-graphics | yes | rule |
| ui-motion-design | yes | rule |
| music-supervision | yes | rule |
| audio-beat-analysis | yes | rule |
| audio-mastering | yes | rule |
| ffmpeg-production | yes | rule |
| visual-quality-assurance | yes | rule |
| premium-design-critique | yes | rule |
| commercial-music-editing | yes | rule |
| commercial-copywriting | yes | rule |

Required tools: ffmpeg, node, python.

## Phase: Strategy

- Load: /creative-video-director, /commercial-copywriting

- [ ] **01 Understand the project** (creative-video-director)
  - In: client request; deadline; budget. Out: production brief.
  - Exit check: The brief validates against brief.schema.json and names one objective, one audience and one approver.
- [ ] **02 Inspect the product** (creative-video-director)
  - In: production brief; product, build or 3D model. Out: product notes; asset inventory.
  - Exit check: Every claimed feature has been seen working, or is marked unverified.
- [ ] **03 Research the target audience** (creative-video-director)
  - In: production brief; platform list. Out: audience note with viewing context.
  - Exit check: The note states who watches, where, and whether sound is on.
- [ ] **04 Identify the strongest selling points** (commercial-copywriting, creative-video-director)
  - In: product notes; audience note. Out: ranked selling points with proof.
  - Exit check: One lead proposition; each point has evidence.

Gate before the next phase:

- [ ] Brief has one objective, one audience, one approver - evidence: creative-video-director
- [ ] Every claimed product feature is verified or marked unverified - evidence: by hand
- [ ] Lead selling point has evidence - evidence: commercial-copywriting

## Phase: Concept, copy and boards

- Load: /creative-video-director, /premium-design-critique, /commercial-copywriting, /cinematic-storyboarding

- [ ] **05 Develop creative concepts** (creative-video-director)
  - In: selling points. Out: at least three concepts.
  - Exit check: The concepts differ in mechanism, not only in wording.
- [ ] **06 Evaluate creative concepts** (creative-video-director, premium-design-critique)
  - In: concepts; weighted criteria. Out: scored concept table; approved concept.
  - Exit check: The winner survives a change of weights and a person has approved it.
- [ ] **07 Establish visual direction** (no specialist selected)
  - In: approved concept; brand assets. Out: art-direction spec or brand tokens.
  - Exit check: Palette, type, lens and light rules are written and checkable.
- [ ] **08 Write advertising copy** (commercial-copywriting)
  - In: approved concept; selling points. Out: voice-over script; on-screen text; call to action.
  - Exit check: Every line fits its time window and every claim is registered.
- [ ] **09 Create a storyboard** (cinematic-storyboarding)
  - In: approved concept; copy. Out: storyboard sheets.
  - Exit check: A person who has not read the concept can follow the sheets.
- [ ] **10 Produce a shot list** (cinematic-storyboarding)
  - In: storyboard. Out: shot list with durations in frames.
  - Exit check: Frame durations sum to the runtime and every shot has a technique and owner.

Gate before the next phase:

- [ ] A person approved one concept - evidence: creative-video-director
- [ ] Shot frame durations sum to the runtime - evidence: cinematic-storyboarding
- [ ] Every line of copy fits its time window - evidence: commercial-copywriting
- [ ] Look rules are written and checkable - evidence: by hand

## Phase: Pre-production

- Load: /music-supervision

- [ ] **11 Research production assets** (no specialist selected)
  - In: shot list. Out: asset list with source for each.
  - Exit check: Every asset in the shot list has a source or a build task.
- [ ] **12 Verify asset licensing** (music-supervision)
  - In: asset list. Out: licence ledger.
  - Exit check: No asset without recorded licence, term, territory and proof.
- [ ] **13 Prepare the production environment** (cinematic-production-director)
  - In: production plan. Out: doctor report; project folders.
  - Exit check: doctor shows every required tool for the selected skills; one test render succeeds.

Gate before the next phase:

- [ ] Every asset has a licence entry - evidence: music-supervision
- [ ] doctor reports no missing required tool - evidence: collection.py doctor --plan plan/plan.json
- [ ] One test render succeeds at delivery size - evidence: by hand

## Phase: Music and timing

- Load: /music-supervision, /commercial-music-editing, /audio-beat-analysis, /cinematic-storyboarding

- [ ] **14 Source or produce music** (music-supervision, commercial-music-editing)
  - In: brief; shot list timing. Out: licensed or generated track at the right length.
  - Exit check: Track length matches the runtime and its ledger entry allows this use.
- [ ] **15 Analyse musical timing** (audio-beat-analysis, commercial-music-editing, cinematic-storyboarding)
  - In: music track; shot list. Out: beat timeline; beat-snapped shot list.
  - Exit check: Downbeats checked by ear at three places; cuts moved are reported.

Gate before the next phase:

- [ ] Track licence covers this use, territory and term - evidence: music-supervision
- [ ] Track length equals the runtime - evidence: commercial-music-editing
- [ ] Downbeats checked by ear at three places - evidence: audio-beat-analysis

## Phase: Animation and graphics

- Load: /ui-motion-design, /motion-graphics

- [ ] **22 Produce software demonstrations** (ui-motion-design)
  - In: product build or UI design; demo script. Out: captured or rebuilt UI footage.
  - Exit check: Every on-screen action matches the product and text is legible at delivery size.
- [ ] **23 Develop motion graphics** (motion-graphics, ui-motion-design)
  - In: copy; art-direction spec; beat timeline. Out: graphics renders.
  - Exit check: Text is inside safe areas and holds meet reading time.

Gate before the next phase:

- [ ] Text meets reading time and safe areas - evidence: motion-graphics
- [ ] Demonstrated actions match the real product - evidence: by hand

## Phase: Preview and review

- Load: /ffmpeg-production, /cinematic-storyboarding, /visual-quality-assurance, /premium-design-critique

- [ ] **28 Render previews** (ffmpeg-production, cinematic-storyboarding)
  - In: shots; audio. Out: preview edit.
  - Exit check: A full-length preview plays with the right duration.
- [ ] **29 Inspect rendered frames** (visual-quality-assurance, premium-design-critique)
  - In: preview edit. Out: defect list.
  - Exit check: No black, frozen, missing or flickering frames unexplained.
- [ ] **30 Evaluate the creative quality** (premium-design-critique)
  - In: preview edit; brief. Out: scored critique.
  - Exit check: Scores meet the bar set in the brief; the opening reads muted.
- [ ] **31 Refine weak scenes** (premium-design-critique)
  - In: scored critique. Out: revised shots.
  - Exit check: Every fix is re-measured against the version criticised.

Gate before the next phase:

- [ ] No unexplained black, frozen, missing or flickering frames - evidence: visual-quality-assurance
- [ ] Opening reads with sound off - evidence: by hand
- [ ] Every critique item fixed or accepted in writing - evidence: premium-design-critique

## Phase: Final render and delivery

- Load 1 of 2: /motion-graphics, /audio-mastering, /commercial-music-editing, /ffmpeg-production
- Load 2 of 2: /visual-quality-assurance

- [ ] **32 Perform final rendering** (motion-graphics)
  - In: approved preview. Out: final frames.
  - Exit check: Every frame present at final size and settings.
- [ ] **33 Master the audio** (audio-mastering, commercial-music-editing)
  - In: stems. Out: mastered mix.
  - Exit check: Integrated loudness and true peak within the delivery target.
- [ ] **34 Encode deliverables** (ffmpeg-production)
  - In: final frames; mastered mix. Out: deliverable files.
  - Exit check: Each file verified against its specification.
- [ ] **35 Perform final quality assurance** (visual-quality-assurance, audio-mastering)
  - In: deliverable files; specifications. Out: signed QA report.
  - Exit check: All automated checks pass and a person has watched every file with sound.
- [ ] **36 Deliver editable source files and finished videos** (cinematic-production-director, ffmpeg-production)
  - In: deliverables; sources; ledger. Out: delivery package with manifest.
  - Exit check: delivery_manifest.py verify passes on the handed-over folder.

Gate before the next phase:

- [ ] Loudness and true peak within target after encoding - evidence: audio-mastering
- [ ] Each file passes its delivery specification - evidence: ffmpeg-production
- [ ] A person watched every file from start to end with sound - evidence: by hand
- [ ] Delivery manifest verifies - evidence: delivery_manifest.py verify

## Skipped steps

- 16 Create 3D assets: not needed for this brief
- 17 Develop materials: not needed for this brief
- 18 Establish lighting: not needed for this brief
- 19 Animate cameras: not needed for this brief
- 20 Animate objects: not needed for this brief
- 21 Create visual effects: not needed for this brief
- 24 Create transitions: not needed for this brief
- 25 Produce sound design: not needed for this brief
- 26 Composite scenes: not needed for this brief
- 27 Apply colour grading: not needed for this brief
