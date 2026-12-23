# Production plan: Fennel kettle campaign, 60 seconds and cut-downs

campaign, 60 s. Deliverables: film 16:9 60 s; feed 4:5 15 s; vertical 9:16 15 s.

33 specialist skills selected, at most 4 loaded at once. 20 missing. Installed state taken from assumption: the list in installed.txt.

## Warnings

- no specialist records or synthesises the final voice: time a scratch read at step 08, record the final read before animation is timed to it (step 19), and enter the performer's usage rights in the ledger

## Skills

| Skill | Installed | Selected by |
|---|---|---|
| cinematic-art-direction | no | rule |
| creative-video-director | yes | rule |
| cinematic-storyboarding | yes | rule |
| visual-hook-engineering | no | rule |
| motion-graphics | yes | rule |
| kinetic-typography | yes | rule |
| cinematic-camera-movement | no | rule |
| product-visualisation | yes | rule |
| blender-python | no | rule |
| photorealistic-materials | no | rule |
| cinematic-lighting | yes | rule |
| particle-simulation | no | rule |
| volumetric-effects | no | rule |
| seamless-transitions | no | rule |
| music-supervision | yes | rule |
| audio-beat-analysis | yes | rule |
| cinematic-sound-design | no | rule |
| audio-mastering | yes | rule |
| cinematic-colour-grading | no | rule |
| ffmpeg-production | yes | rule |
| visual-quality-assurance | yes | rule |
| premium-design-critique | no | rule |
| blender-cycles-rendering | yes | rule |
| realistic-reflections | no | rule |
| cinematic-logo-reveals | no | rule |
| procedural-sound-generation | no | rule |
| commercial-music-editing | no | rule |
| brand-identity-consistency | no | rule |
| visual-storytelling | no | rule |
| commercial-copywriting | yes | rule |
| social-media-advertising | no | rule |
| multi-aspect-ratio-production | no | rule |
| render-optimisation | no | rule |

Required tools: blender, browser, ffmpeg, node, python.

## Missing skills

In order of consequence: skills that lead a step, then gate evidence, then support. To install all of them, run the director's `scripts/collection.py` (add `--dry-run` first):

```bash
python scripts/collection.py install cinematic-art-direction cinematic-camera-movement photorealistic-materials cinematic-sound-design cinematic-colour-grading premium-design-critique blender-python particle-simulation seamless-transitions render-optimisation visual-hook-engineering commercial-music-editing volumetric-effects realistic-reflections cinematic-logo-reveals procedural-sound-generation brand-identity-consistency visual-storytelling social-media-advertising multi-aspect-ratio-production
```

### cinematic-art-direction

- Affects steps: 07, 11; leads 07, 11
- Lost: A checked look specification with measured contrast and palette coverage
- Fallback: Write one page of palette, light and lens rules by hand and check every shot against it
- Install: `npx skills add cbevss/claude-cinematic-art-direction --agent claude-code --global --yes`

### cinematic-camera-movement

- Affects steps: 10, 19; leads 19
- Lost: Camera tracks with speed and judder limits checked
- Fallback: Keyframe a single eased move per shot and review it at full frame rate
- Install: `npx skills add cbevss/claude-cinematic-camera-movement --agent claude-code --global --yes`

### photorealistic-materials

- Affects steps: 17; leads 17
- Lost: Plausible PBR ranges and export mappings
- Fallback: Use Principled BSDF with metallic 0 or 1 only and roughness between 0.1 and 0.8
- Install: `npx skills add cbevss/claude-photorealistic-materials --agent claude-code --global --yes`

### cinematic-sound-design

- Affects steps: 12, 25; leads 25
- Lost: Frame-accurate effects placement and stem rendering
- Fallback: Place a few effects by hand on the edit timeline
- Install: `npx skills add cbevss/claude-cinematic-sound-design --agent claude-code --global --yes`

### cinematic-colour-grading

- Affects steps: 27; leads 27
- Lost: Scene-referred grading, LUT validation and scopes
- Fallback: Keep the render untouched apart from one checked contrast adjustment
- Install: `npx skills add cbevss/claude-cinematic-colour-grading --agent claude-code --global --yes`

### premium-design-critique

- Affects steps: 06, 29, 30, 31; leads 30, 31
- Lost: Measured contrast, alignment and hierarchy with a rubric
- Fallback: Review stills at phone size against a written checklist
- Install: `npx skills add cbevss/claude-premium-design-critique --agent claude-code --global --yes`

### blender-python

- Affects steps: 13, 16, 20; leads 20
- Lost: Reliable headless scripting patterns and API probing
- Fallback: Run scripts with -b and --python-exit-code 1 and check names against the API docs
- Install: `npx skills add cbevss/claude-blender-python --agent claude-code --global --yes`

### particle-simulation

- Affects steps: 21; leads 21
- Lost: Seeded, art-directed particle motion
- Fallback: Use a few hand-placed sprites, or drop the effect
- Install: `npx skills add cbevss/claude-particle-simulation --agent claude-code --global --yes`

### seamless-transitions

- Affects steps: 24; leads 24
- Lost: Correct xfade offsets and motion-matched transitions
- Fallback: Use straight cuts on beats
- Install: `npx skills add cbevss/claude-seamless-transitions --agent claude-code --global --yes`

### render-optimisation

- Affects steps: 10, 13, 28, 29, 32; leads 28
- Lost: Measured time estimates and resumable rendering
- Fallback: Time three sample frames and multiply before committing
- Install: `npx skills add cbevss/claude-render-optimisation --agent claude-code --global --yes`

### visual-hook-engineering

- Affects steps: 05, 09, 30, 31
- Lost: Measured salience and motion in the opening, and a test plan
- Fallback: Watch the first two seconds muted on a phone and name what a viewer would see
- Install: `npx skills add cbevss/claude-visual-hook-engineering --agent claude-code --global --yes`

### commercial-music-editing

- Affects steps: 14, 15, 33
- Lost: Exact-length edits that end on a final hit
- Fallback: Cut on downbeats by hand and fade out over the last bar
- Install: `npx skills add cbevss/claude-commercial-music-editing --agent claude-code --global --yes`

### volumetric-effects

- Affects steps: 18, 21
- Lost: Volume settings with known noise and render cost
- Fallback: Use a soft gradient plate or a mist pass in the composite
- Install: `npx skills add cbevss/claude-volumetric-effects --agent claude-code --global --yes`

### realistic-reflections

- Affects steps: 17, 18
- Lost: Card placement from reflection geometry
- Fallback: Use one large softbox reflection and rotate the environment
- Install: `npx skills add cbevss/claude-realistic-reflections --agent claude-code --global --yes`

### cinematic-logo-reveals

- Affects steps: 23
- Lost: SVG analysis and hit-aligned reveal timing
- Fallback: Fade and scale the logo up and hold for two seconds
- Install: `npx skills add cbevss/claude-cinematic-logo-reveals --agent claude-code --global --yes`

### procedural-sound-generation

- Affects steps: 14, 25
- Lost: Original effects with no licence dependency
- Fallback: Use effects from a library whose licence you have recorded
- Install: `npx skills add cbevss/claude-procedural-sound-generation --agent claude-code --global --yes`

### brand-identity-consistency

- Affects steps: 07, 08, 12, 23, 27, 35
- Lost: Measured colour and logo compliance
- Fallback: Sample key colours in an image editor and compare with the guide
- Install: `npx skills add cbevss/claude-brand-identity-consistency --agent claude-code --global --yes`

### visual-storytelling

- Affects steps: 05, 06, 09, 30
- Lost: Story structure checks and a silent-read protocol
- Fallback: Show the muted cut to one person and ask what happened
- Install: `npx skills add cbevss/claude-visual-storytelling --agent claude-code --global --yes`

### social-media-advertising

- Affects steps: 03, 08, 34, 35, 36
- Lost: Dated placement specifications and pre-flight
- Fallback: Read each platform's current ad specification before export
- Install: `npx skills add cbevss/claude-social-media-advertising --agent claude-code --global --yes`

### multi-aspect-ratio-production

- Affects steps: 10, 32, 34
- Lost: Subject-aware reframing and ratio verification
- Fallback: Keep action inside the central 4:5 area and crop by hand
- Install: `npx skills add cbevss/claude-multi-aspect-ratio-production --agent claude-code --global --yes`

## Phase: Strategy

- Load: /creative-video-director, /product-visualisation, social-media-advertising (missing), /commercial-copywriting

- [ ] **01 Understand the project** (creative-video-director)
  - In: client request; deadline; budget. Out: production brief.
  - Exit check: The brief validates against brief.schema.json and names one objective, one audience and one approver.
- [ ] **02 Inspect the product** (creative-video-director, product-visualisation)
  - In: production brief; product, build or 3D model. Out: product notes; asset inventory.
  - Exit check: Every claimed feature has been seen working, or is marked unverified.
- [ ] **03 Research the target audience** (creative-video-director, social-media-advertising)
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

- Load 1 of 3: /creative-video-director, visual-storytelling (missing), visual-hook-engineering (missing), premium-design-critique (missing)
- Load 2 of 3: cinematic-art-direction (missing), brand-identity-consistency (missing), /commercial-copywriting, social-media-advertising (missing)
- Load 3 of 3: /cinematic-storyboarding, cinematic-camera-movement (missing), multi-aspect-ratio-production (missing), render-optimisation (missing)

- [ ] **05 Develop creative concepts** (creative-video-director, visual-storytelling, visual-hook-engineering)
  - In: selling points. Out: at least three concepts.
  - Exit check: The concepts differ in mechanism, not only in wording.
- [ ] **06 Evaluate creative concepts** (creative-video-director, visual-storytelling, premium-design-critique)
  - In: concepts; weighted criteria. Out: scored concept table; approved concept.
  - Exit check: The winner survives a change of weights and a person has approved it.
- [ ] **07 Establish visual direction** (cinematic-art-direction, brand-identity-consistency)
  - In: approved concept; brand assets. Out: art-direction spec or brand tokens.
  - Exit check: Palette, type, lens and light rules are written and checkable.
- [ ] **08 Write advertising copy** (commercial-copywriting, brand-identity-consistency, social-media-advertising)
  - In: approved concept; selling points. Out: voice-over script; on-screen text; call to action.
  - Exit check: Every line fits its time window and every claim is registered.
- [ ] **09 Create a storyboard** (cinematic-storyboarding, visual-storytelling, visual-hook-engineering)
  - In: approved concept; copy. Out: storyboard sheets.
  - Exit check: A person who has not read the concept can follow the sheets.
- [ ] **10 Produce a shot list** (cinematic-storyboarding, cinematic-camera-movement, multi-aspect-ratio-production, render-optimisation)
  - In: storyboard. Out: shot list with durations in frames.
  - Exit check: Frame durations sum to the runtime and every shot has a technique and owner.

Gate before the next phase:

- [ ] A person approved one concept - evidence: creative-video-director
- [ ] Shot frame durations sum to the runtime - evidence: cinematic-storyboarding
- [ ] Every line of copy fits its time window - evidence: commercial-copywriting
- [ ] Look rules are written and checkable - evidence: by hand (cinematic-art-direction is not installed)

## Phase: Pre-production

- Load 1 of 2: cinematic-art-direction (missing), /product-visualisation, /music-supervision, cinematic-sound-design (missing)
- Load 2 of 2: brand-identity-consistency (missing), blender-python (missing), render-optimisation (missing)

- [ ] **11 Research production assets** (cinematic-art-direction, product-visualisation)
  - In: shot list. Out: asset list with source for each.
  - Exit check: Every asset in the shot list has a source or a build task.
- [ ] **12 Verify asset licensing** (music-supervision, cinematic-sound-design, brand-identity-consistency)
  - In: asset list. Out: licence ledger.
  - Exit check: No asset without recorded licence, term, territory and proof.
- [ ] **13 Prepare the production environment** (cinematic-production-director, blender-python, render-optimisation)
  - In: production plan. Out: doctor report; project folders.
  - Exit check: doctor shows every required tool for the selected skills; one test render succeeds.

Gate before the next phase:

- [ ] Every asset has a licence entry - evidence: music-supervision
- [ ] doctor reports no missing required tool - evidence: collection.py doctor --plan plan/plan.json
- [ ] One test render succeeds at delivery size - evidence: by hand

## Phase: Music and timing

- Load 1 of 2: /music-supervision, commercial-music-editing (missing), procedural-sound-generation (missing), /audio-beat-analysis
- Load 2 of 2: /cinematic-storyboarding

- [ ] **14 Source or produce music** (music-supervision, commercial-music-editing, procedural-sound-generation)
  - In: brief; shot list timing. Out: licensed or generated track at the right length.
  - Exit check: Track length matches the runtime and its ledger entry allows this use.
- [ ] **15 Analyse musical timing** (audio-beat-analysis, commercial-music-editing, cinematic-storyboarding)
  - In: music track; shot list. Out: beat timeline; beat-snapped shot list.
  - Exit check: Downbeats checked by ear at three places; cuts moved are reported.

Gate before the next phase:

- [ ] Track licence covers this use, territory and term - evidence: music-supervision
- [ ] Track length equals the runtime - evidence: by hand (commercial-music-editing is not installed)
- [ ] Downbeats checked by ear at three places - evidence: audio-beat-analysis

## Phase: Assets and light

- Load 1 of 2: /product-visualisation, blender-python (missing), photorealistic-materials (missing), realistic-reflections (missing)
- Load 2 of 2: /cinematic-lighting, volumetric-effects (missing)

- [ ] **16 Create 3D assets** (product-visualisation, blender-python)
  - In: asset list; reference dimensions. Out: models at real scale.
  - Exit check: Mesh checks pass and scale matches the reference.
- [ ] **17 Develop materials** (photorealistic-materials, realistic-reflections)
  - In: models; art-direction spec. Out: materials and textures.
  - Exit check: A test render under neutral light matches the reference.
- [ ] **18 Establish lighting** (cinematic-lighting, realistic-reflections, volumetric-effects)
  - In: materials; art-direction spec. Out: light rig per shot.
  - Exit check: Metered key-to-fill ratio and no unintended clipping.

Gate before the next phase:

- [ ] Model scale and mesh checks pass - evidence: by hand
- [ ] Materials match references under neutral light - evidence: by hand (photorealistic-materials is not installed)
- [ ] Lighting ratio metered, no unintended clipping - evidence: cinematic-lighting

## Phase: Animation and graphics

- Load 1 of 3: cinematic-camera-movement (missing), blender-python (missing), /product-visualisation, particle-simulation (missing)
- Load 2 of 3: volumetric-effects (missing), /motion-graphics, /kinetic-typography, cinematic-logo-reveals (missing)
- Load 3 of 3: brand-identity-consistency (missing), seamless-transitions (missing)

- [ ] **19 Animate cameras** (cinematic-camera-movement)
  - In: shot list; beat timeline. Out: camera animation.
  - Exit check: Screen speed within limits and the subject stays in frame.
- [ ] **20 Animate objects** (blender-python, product-visualisation)
  - In: shot list; models or layers. Out: object animation.
  - Exit check: Contacts and arrivals land on their planned frames.
- [ ] **21 Create visual effects** (particle-simulation, volumetric-effects)
  - In: shot list; plates. Out: effect elements or passes.
  - Exit check: Effects are seeded, repeatable and keep the product and text readable.
- [ ] **23 Develop motion graphics** (motion-graphics, kinetic-typography, cinematic-logo-reveals, brand-identity-consistency)
  - In: copy; art-direction spec; beat timeline. Out: graphics renders.
  - Exit check: Text is inside safe areas and holds meet reading time.
- [ ] **24 Create transitions** (seamless-transitions)
  - In: adjacent shots; beat timeline. Out: joined sequence.
  - Exit check: Each transition has a reason; lengths and offsets verified.

Gate before the next phase:

- [ ] Arrivals and contacts land on planned frames - evidence: by hand
- [ ] Text meets reading time and safe areas - evidence: motion-graphics
- [ ] Camera speed within limits - evidence: by hand (cinematic-camera-movement is not installed)

## Phase: Sound and picture finishing

- Load: cinematic-sound-design (missing), procedural-sound-generation (missing), cinematic-colour-grading (missing), brand-identity-consistency (missing)

- [ ] **25 Produce sound design** (cinematic-sound-design, procedural-sound-generation)
  - In: locked picture or shot list. Out: effects stems.
  - Exit check: Sync within one frame and no masked key effect.
- [ ] **27 Apply colour grading** (cinematic-colour-grading, brand-identity-consistency)
  - In: composited shots; art-direction spec. Out: graded frames.
  - Exit check: Shots match on scopes and brand colours are within tolerance.

Gate before the next phase:

- [ ] Effects sync within one frame - evidence: by hand (cinematic-sound-design is not installed)
- [ ] Shots match on scopes - evidence: by hand (cinematic-colour-grading is not installed)

## Phase: Preview and review

- Load 1 of 2: render-optimisation (missing), /blender-cycles-rendering, /ffmpeg-production, /cinematic-storyboarding
- Load 2 of 2: /visual-quality-assurance, premium-design-critique (missing), visual-hook-engineering (missing), visual-storytelling (missing)

- [ ] **28 Render previews** (render-optimisation, blender-cycles-rendering, ffmpeg-production, cinematic-storyboarding)
  - In: shots; audio. Out: preview edit.
  - Exit check: A full-length preview plays with the right duration.
- [ ] **29 Inspect rendered frames** (visual-quality-assurance, premium-design-critique, blender-cycles-rendering, render-optimisation)
  - In: preview edit. Out: defect list.
  - Exit check: No black, frozen, missing or flickering frames unexplained.
- [ ] **30 Evaluate the creative quality** (premium-design-critique, visual-hook-engineering, visual-storytelling)
  - In: preview edit; brief. Out: scored critique.
  - Exit check: Scores meet the bar set in the brief; the opening reads muted.
- [ ] **31 Refine weak scenes** (premium-design-critique, visual-hook-engineering)
  - In: scored critique. Out: revised shots.
  - Exit check: Every fix is re-measured against the version criticised.

Gate before the next phase:

- [ ] No unexplained black, frozen, missing or flickering frames - evidence: visual-quality-assurance
- [ ] Opening reads with sound off - evidence: by hand (visual-hook-engineering is not installed)
- [ ] Every critique item fixed or accepted in writing - evidence: by hand (premium-design-critique is not installed)

## Phase: Final render and delivery

- Load 1 of 3: /blender-cycles-rendering, render-optimisation (missing), multi-aspect-ratio-production (missing), /motion-graphics
- Load 2 of 3: /audio-mastering, commercial-music-editing (missing), /ffmpeg-production, social-media-advertising (missing)
- Load 3 of 3: /visual-quality-assurance, brand-identity-consistency (missing)

- [ ] **32 Perform final rendering** (blender-cycles-rendering, render-optimisation, multi-aspect-ratio-production, motion-graphics)
  - In: approved preview. Out: final frames.
  - Exit check: Every frame present at final size and settings.
- [ ] **33 Master the audio** (audio-mastering, commercial-music-editing)
  - In: stems. Out: mastered mix.
  - Exit check: Integrated loudness and true peak within the delivery target.
- [ ] **34 Encode deliverables** (ffmpeg-production, social-media-advertising, multi-aspect-ratio-production)
  - In: final frames; mastered mix. Out: deliverable files.
  - Exit check: Each file verified against its specification.
- [ ] **35 Perform final quality assurance** (visual-quality-assurance, audio-mastering, social-media-advertising, brand-identity-consistency)
  - In: deliverable files; specifications. Out: signed QA report.
  - Exit check: All automated checks pass and a person has watched every file with sound.
- [ ] **36 Deliver editable source files and finished videos** (cinematic-production-director, ffmpeg-production, social-media-advertising)
  - In: deliverables; sources; ledger. Out: delivery package with manifest.
  - Exit check: delivery_manifest.py verify passes on the handed-over folder.

Gate before the next phase:

- [ ] Loudness and true peak within target after encoding - evidence: audio-mastering
- [ ] Each file passes its delivery specification - evidence: ffmpeg-production
- [ ] A person watched every file from start to end with sound - evidence: by hand
- [ ] Delivery manifest verifies - evidence: delivery_manifest.py verify

## Skipped steps

- 22 Produce software demonstrations: not needed for this brief
- 26 Composite scenes: not needed for this brief
