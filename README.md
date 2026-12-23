<p align="center">
  <img src="assets/banner.svg" alt="Cinematic Production Director: Run a whole commercial production by directing sixty specialist skills" width="100%">
</p>

# Cinematic Production Director

> With this skill installed, Claude can plan a video or advert from brief to delivery, choose and load only the specialist skills the job needs, say what is missing, and hand over verified files.

[![Validate](https://github.com/cbevss/claude-cinematic-production-director/actions/workflows/validate.yml/badge.svg)](https://github.com/cbevss/claude-cinematic-production-director/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/cbevss/claude-cinematic-production-director?sort=semver)](https://github.com/cbevss/claude-cinematic-production-director/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-informational)](https://agentskills.io)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-8A63D2)](https://code.claude.com/docs/en/skills)

This is the front page of the Cinematic Production Skills collection: 60 specialist skills for Claude Code, each in its own repository, and this director that coordinates them. Install one specialist and use it on its own, or install the director and let it plan which ones a production needs.

The director works to a 36-step pipeline and one constraint: Claude keeps only so much skill text in context. It knows each specialist from a one-line catalogue entry, selects with tested rules, and plans loads of at most four at a time. It works when only some of the collection is installed.

![Six second spot for a fictional desk timer: streaks behind "Too many tabs.", a cube dissolving in with a pulse, an end card](assets/previews/demo.gif)

A six second spot for the fictional Quillon timer, produced by `examples/end-to-end/run_demo.py` calling the scripts of eleven installed specialists (FFmpeg 9.1, Python 3.13.14). The GIF was written by motion-graphics `make_preview.py`.

## What it does

- Turns a `brief.json` into a phased plan across the 36 steps, with lead skill, inputs, outputs, exit check and gate.
- Selects only the skills the brief calls for; a flat 2D brief selects no Blender skill, a silent one no audio chain.
- Checks which skills are installed and states, for each missing one, the lost capability, the fallback and the install command.
- Lists, installs, checks and validates the collection, and maps missing tools to the skills they affect.
- Records which outputs the next skill can read as they are, and which a person has to carry across.
- Builds and verifies a delivery manifest with SHA-256 checksums.

### The catalogue

<!-- BEGIN:catalogue -->

### Creative Direction

| No. | Skill | What it does |
|---|---|---|
| 1 | [cinematic-art-direction](https://github.com/cbevss/claude-cinematic-art-direction) | Turns a brief into a look bible and a validated art-direction spec |
| 2 | [creative-video-director](https://github.com/cbevss/claude-creative-video-director) | Directs one video from brief to treatment with scored concepts and a frame-exact runtime budget |
| 3 | [premium-product-commercials](https://github.com/cbevss/claude-premium-product-commercials) | Plans product and software commercials with proven beat structures and hero-shot grammar |
| 4 | [cinematic-storyboarding](https://github.com/cbevss/claude-cinematic-storyboarding) | Builds shot lists and storyboards with validation, sheet rendering and timecode arithmetic |
| 5 | [visual-hook-engineering](https://github.com/cbevss/claude-visual-hook-engineering) | Designs and measures the first seconds of a video |

### Motion Design

| No. | Skill | What it does |
|---|---|---|
| 6 | [motion-graphics](https://github.com/cbevss/claude-motion-graphics) | Builds 2D motion graphics in code with Remotion or GSAP |
| 7 | [kinetic-typography](https://github.com/cbevss/claude-kinetic-typography) | Animates type that stays readable, with reading-time budgets |
| 8 | [cinematic-camera-movement](https://github.com/cbevss/claude-cinematic-camera-movement) | Designs camera moves as measurable tracks for Three.js and Blender |
| 9 | [advanced-animation-easing](https://github.com/cbevss/claude-advanced-animation-easing) | Solves easing and springs as maths and converts them between tools |
| 10 | [product-visualisation](https://github.com/cbevss/claude-product-visualisation) | Turns a 3D model into product shots in Blender or Three.js |

### 3D Production

| No. | Skill | What it does |
|---|---|---|
| 11 | [blender-python](https://github.com/cbevss/claude-blender-python) | Writes and fixes headless Blender automation |
| 12 | [photorealistic-materials](https://github.com/cbevss/claude-photorealistic-materials) | Authors physically based materials for Blender, glTF and Three.js |
| 13 | [cinematic-lighting](https://github.com/cbevss/claude-cinematic-lighting) | Lights 3D scenes with measured ratios and product rigs |
| 14 | [procedural-vfx](https://github.com/cbevss/claude-procedural-vfx) | Builds procedural effects in NumPy and Three.js |
| 15 | [particle-simulation](https://github.com/cbevss/claude-particle-simulation) | Designs deterministic particle systems |
| 16 | [volumetric-effects](https://github.com/cbevss/claude-volumetric-effects) | Adds fog, haze and light shafts in Blender or Three.js |
| 17 | [shader-development](https://github.com/cbevss/claude-shader-development) | Writes and debugs shaders for Three.js and Blender nodes |

### Transitions and Software Demonstrations

| No. | Skill | What it does |
|---|---|---|
| 18 | [seamless-transitions](https://github.com/cbevss/claude-seamless-transitions) | Designs and builds shot transitions in Remotion, GLSL and FFmpeg |
| 19 | [ui-motion-design](https://github.com/cbevss/claude-ui-motion-design) | Animates product interfaces for video |
| 20 | [software-demo-production](https://github.com/cbevss/claude-software-demo-production) | Produces software demo videos from script to rendered capture |

### Music and Audio

| No. | Skill | What it does |
|---|---|---|
| 21 | [music-supervision](https://github.com/cbevss/claude-music-supervision) | Chooses and clears music |
| 22 | [audio-beat-analysis](https://github.com/cbevss/claude-audio-beat-analysis) | Turns a track into a frame-accurate beat timeline |
| 23 | [cinematic-sound-design](https://github.com/cbevss/claude-cinematic-sound-design) | Spots, layers and places sound effects against picture |
| 24 | [audio-mastering](https://github.com/cbevss/claude-audio-mastering) | Finishes audio to loudness and true-peak targets |

### Post-Production

| No. | Skill | What it does |
|---|---|---|
| 25 | [cinematic-colour-grading](https://github.com/cbevss/claude-cinematic-colour-grading) | Grades with colour management and checks the result |
| 26 | [video-compositing](https://github.com/cbevss/claude-video-compositing) | Composites layers, mattes and render passes correctly |
| 27 | [ffmpeg-production](https://github.com/cbevss/claude-ffmpeg-production) | Encodes and verifies delivery files |
| 28 | [social-media-retention](https://github.com/cbevss/claude-social-media-retention) | Edits short-form video to hold attention |
| 29 | [visual-quality-assurance](https://github.com/cbevss/claude-visual-quality-assurance) | Runs technical QA on frames and video |
| 30 | [premium-design-critique](https://github.com/cbevss/claude-premium-design-critique) | Critiques frames and motion with measured evidence |

### Advanced Blender Development

| No. | Skill | What it does |
|---|---|---|
| 31 | [blender-cycles-rendering](https://github.com/cbevss/claude-blender-cycles-rendering) | Configures and audits Cycles renders |
| 32 | [blender-geometry-nodes](https://github.com/cbevss/claude-blender-geometry-nodes) | Writes geometry node trees in Python |
| 33 | [blender-procedural-modelling](https://github.com/cbevss/claude-blender-procedural-modelling) | Models hard-surface products from code |
| 34 | [blender-physics-simulation](https://github.com/cbevss/claude-blender-physics-simulation) | Runs rigid body, cloth and soft body physics |
| 35 | [blender-camera-rigging](https://github.com/cbevss/claude-blender-camera-rigging) | Builds camera rigs in Blender |

### Advanced Cinematography

| No. | Skill | What it does |
|---|---|---|
| 36 | [cinematic-depth-of-field](https://github.com/cbevss/claude-cinematic-depth-of-field) | Controls focus and bokeh with optical maths |
| 37 | [mechanical-animation](https://github.com/cbevss/claude-mechanical-animation) | Rigs and animates mechanisms |
| 38 | [exploded-view-animation](https://github.com/cbevss/claude-exploded-view-animation) | Plans and animates exploded views |
| 39 | [realistic-reflections](https://github.com/cbevss/claude-realistic-reflections) | Designs reflections on glossy products |
| 40 | [cinematic-motion-blur](https://github.com/cbevss/claude-cinematic-motion-blur) | Sets and fixes motion blur |

### Advanced Visual Effects

| No. | Skill | What it does |
|---|---|---|
| 41 | [procedural-texture-generation](https://github.com/cbevss/claude-procedural-texture-generation) | Generates tileable PBR textures from code |
| 42 | [advanced-glsl-shaders](https://github.com/cbevss/claude-advanced-glsl-shaders) | Builds raymarched and multi-pass shader work |
| 43 | [fluid-simulation](https://github.com/cbevss/claude-fluid-simulation) | Simulates liquid, smoke and fire |
| 44 | [destruction-simulation](https://github.com/cbevss/claude-destruction-simulation) | Stages breaking shots |
| 45 | [holographic-effects](https://github.com/cbevss/claude-holographic-effects) | Builds holograms and HUD projections |
| 46 | [electrical-energy-effects](https://github.com/cbevss/claude-electrical-energy-effects) | Creates lightning, arcs and energy beams |
| 47 | [cinematic-logo-reveals](https://github.com/cbevss/claude-cinematic-logo-reveals) | Builds logo reveals and stings from SVG |
| 48 | [3d-typography](https://github.com/cbevss/claude-3d-typography) | Builds and animates 3D text |

### Advanced Editing

| No. | Skill | What it does |
|---|---|---|
| 49 | [match-cut-transitions](https://github.com/cbevss/claude-match-cut-transitions) | Plans, aligns and verifies match cuts |
| 50 | [speed-ramping](https://github.com/cbevss/claude-speed-ramping) | Retimes footage and animation with speed curves |
| 51 | [audio-reactive-animation](https://github.com/cbevss/claude-audio-reactive-animation) | Drives animation from audio |
| 52 | [procedural-sound-generation](https://github.com/cbevss/claude-procedural-sound-generation) | Synthesises sound effects from code |
| 53 | [commercial-music-editing](https://github.com/cbevss/claude-commercial-music-editing) | Cuts music to advert lengths |
| 54 | [cinematic-trailer-editing](https://github.com/cbevss/claude-cinematic-trailer-editing) | Cuts trailers and teasers |

### Marketing and Branding

| No. | Skill | What it does |
|---|---|---|
| 55 | [brand-identity-consistency](https://github.com/cbevss/claude-brand-identity-consistency) | Enforces a brand across video work |
| 56 | [visual-storytelling](https://github.com/cbevss/claude-visual-storytelling) | Builds picture-led stories that work muted |
| 57 | [commercial-copywriting](https://github.com/cbevss/claude-commercial-copywriting) | Writes and times advert copy |
| 58 | [social-media-advertising](https://github.com/cbevss/claude-social-media-advertising) | Prepares paid social video ads |
| 59 | [multi-aspect-ratio-production](https://github.com/cbevss/claude-multi-aspect-ratio-production) | Delivers several aspect ratios from one production |
| 60 | [render-optimisation](https://github.com/cbevss/claude-render-optimisation) | Cuts and predicts render time |

<!-- END:catalogue -->

Full entries with scripts, tools, steps and hand-offs: [references/catalogue.md](references/catalogue.md).

### Capability matrix

`x` marks a capability; in the tool columns `R` is required for the main deliverable and `o` is used by part of the skill. All scripts need Python.

<!-- BEGIN:matrix -->

**Creative Direction**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cinematic-art-direction | x | x |  |  |  |  |  |  |  |  |  |  | o |  |  |
| creative-video-director | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |
| premium-product-commercials | x | x |  |  |  |  |  |  |  |  |  | o |  |  |  |
| cinematic-storyboarding |  | x |  |  |  |  |  | x |  |  |  | o |  |  |  |
| visual-hook-engineering | x |  |  |  |  |  |  |  |  | x |  | R |  |  |  |

**Motion Design**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| motion-graphics |  |  |  | x |  |  |  | x |  |  |  | o |  | R | o |
| kinetic-typography |  |  | x | x |  |  |  |  |  |  |  | o |  | R | R |
| cinematic-camera-movement |  |  |  | x | x |  |  |  |  |  |  |  | o | o | o |
| advanced-animation-easing |  |  |  | x | x |  |  |  |  |  |  |  | o | o | o |
| product-visualisation |  |  |  |  | x |  |  |  |  |  |  |  | R | o | o |

**3D Production**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blender-python |  |  |  |  | x |  |  |  |  |  | x |  | R |  |  |
| photorealistic-materials |  |  |  |  | x |  |  |  |  |  |  |  | R | o | o |
| cinematic-lighting |  |  |  |  | x |  |  |  |  |  |  |  | R |  |  |
| procedural-vfx |  |  |  | x |  | x |  |  |  |  |  | o |  | o | o |
| particle-simulation |  |  |  |  |  | x |  |  |  |  |  | o | o | o | o |
| volumetric-effects |  |  |  |  | x | x |  |  |  |  |  |  | o | o | o |
| shader-development |  |  |  | x | x |  |  |  |  |  |  |  | o | o | o |

**Transitions and Software Demonstrations**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| seamless-transitions |  |  |  |  |  |  |  | x |  |  |  | R |  | o | o |
| ui-motion-design |  |  |  | x |  |  |  |  |  |  |  | o |  | R | o |
| software-demo-production |  |  |  | x |  |  |  | x |  |  |  | R |  | R | R |

**Music and Audio**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| music-supervision |  | x |  |  |  |  | x |  |  |  |  |  |  |  |  |
| audio-beat-analysis |  |  |  |  |  |  | x | x |  |  |  | o | o |  |  |
| cinematic-sound-design |  |  |  |  |  |  | x |  |  |  |  | o |  |  |  |
| audio-mastering |  |  |  |  |  |  | x |  | x | x |  | R |  |  |  |

**Post-Production**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cinematic-colour-grading |  |  |  |  |  |  |  |  | x |  |  | o | o |  |  |
| video-compositing |  |  |  |  |  | x |  |  | x |  |  | o | o |  |  |
| ffmpeg-production |  |  |  |  |  |  |  | x | x |  |  | R |  |  |  |
| social-media-retention |  |  |  |  |  |  |  | x |  | x |  | o |  |  |  |
| visual-quality-assurance |  |  |  |  |  |  |  |  |  | x |  | R |  |  |  |
| premium-design-critique | x |  |  |  |  |  |  |  |  | x |  |  |  |  |  |

**Advanced Blender Development**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blender-cycles-rendering |  |  |  |  | x |  |  |  | x |  |  |  | R |  |  |
| blender-geometry-nodes |  |  |  |  | x |  |  |  |  |  |  |  | R |  |  |
| blender-procedural-modelling |  |  |  |  | x |  |  |  |  |  |  |  | R |  |  |
| blender-physics-simulation |  |  |  |  | x | x |  |  |  |  |  |  | R |  |  |
| blender-camera-rigging |  |  |  |  | x |  |  |  |  |  |  |  | R |  |  |

**Advanced Cinematography**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cinematic-depth-of-field |  |  |  |  | x |  |  |  |  |  |  |  | o | o | o |
| mechanical-animation |  |  |  |  | x |  |  |  |  |  |  |  | R |  |  |
| exploded-view-animation |  |  |  |  | x |  |  |  |  |  |  |  | R |  |  |
| realistic-reflections |  |  |  |  | x |  |  |  |  |  |  |  | R | o | o |
| cinematic-motion-blur |  |  |  |  | x |  |  |  | x |  |  | o | o | o |  |

**Advanced Visual Effects**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| procedural-texture-generation |  |  |  |  | x |  |  |  |  |  |  |  | o |  |  |
| advanced-glsl-shaders |  |  |  | x |  | x |  |  |  |  |  |  |  | o | o |
| fluid-simulation |  |  |  |  | x | x |  |  |  |  |  |  | R |  |  |
| destruction-simulation |  |  |  |  | x | x |  |  |  |  |  |  | R |  |  |
| holographic-effects |  |  |  |  | x | x |  |  |  |  |  | o | o | o | o |
| electrical-energy-effects |  |  |  |  |  | x |  |  |  |  |  | o | o | o | o |
| cinematic-logo-reveals |  |  |  | x | x |  |  |  |  |  |  | o | o | o | o |
| 3d-typography |  |  | x |  | x |  |  |  |  |  |  |  | R | o | o |

**Advanced Editing**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| match-cut-transitions |  |  |  |  |  |  |  | x |  |  |  | R |  |  |  |
| speed-ramping |  |  |  |  |  |  |  | x |  |  |  | R | o | o |  |
| audio-reactive-animation |  |  |  | x | x |  | x |  |  |  |  | o | o | o | o |
| procedural-sound-generation |  |  |  |  |  |  | x |  |  |  |  |  |  | o | o |
| commercial-music-editing |  |  |  |  |  |  | x | x |  |  |  | o |  |  |  |
| cinematic-trailer-editing |  | x |  |  |  |  |  | x |  |  |  | R |  |  |  |

**Marketing and Branding**

| Skill | direction | planning | copy | 2d | 3d | vfx | audio | edit | finish | qa | tools | ffmpeg | blender | node | browser |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| brand-identity-consistency |  |  | x |  |  |  |  |  |  | x |  | o | o | o |  |
| visual-storytelling | x | x |  |  |  |  |  |  |  |  |  | o |  |  |  |
| commercial-copywriting |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |
| social-media-advertising |  | x |  |  |  |  |  |  | x | x |  | R |  |  |  |
| multi-aspect-ratio-production |  |  |  |  |  |  |  | x | x |  |  | R | o | o |  |
| render-optimisation |  |  |  |  |  |  |  |  | x |  | x | o | o | o |  |

<!-- END:matrix -->

### Dependency map

Solid arrows: the second skill's script reads the first one's file as it is. Dotted arrows: audio, video or frames passed in a standard format. Every pair drawn was run here. Hand-offs that need a person to carry values across are listed in [references/dependency-map.md](references/dependency-map.md).

<!-- BEGIN:map -->

```mermaid
flowchart LR
  audio_beat_analysis["audio-beat-analysis"]
  brand_identity_consistency["brand-identity-consistency"]
  cinematic_art_direction["cinematic-art-direction"]
  cinematic_sound_design["cinematic-sound-design"]
  cinematic_storyboarding["cinematic-storyboarding"]
  cinematic_trailer_editing["cinematic-trailer-editing"]
  social_media_retention["social-media-retention"]
  software_demo_production["software-demo-production"]
  audio_beat_analysis --> cinematic_storyboarding
  audio_beat_analysis --> cinematic_trailer_editing
  audio_beat_analysis --> cinematic_sound_design
  cinematic_art_direction --> brand_identity_consistency
  software_demo_production --> social_media_retention
```

```mermaid
flowchart LR
  audio_beat_analysis["audio-beat-analysis"]
  audio_mastering["audio-mastering"]
  audio_reactive_animation["audio-reactive-animation"]
  brand_identity_consistency["brand-identity-consistency"]
  cinematic_colour_grading["cinematic-colour-grading"]
  cinematic_sound_design["cinematic-sound-design"]
  commercial_music_editing["commercial-music-editing"]
  ffmpeg_production["ffmpeg-production"]
  motion_graphics["motion-graphics"]
  photorealistic_materials["photorealistic-materials"]
  procedural_sound_generation["procedural-sound-generation"]
  procedural_texture_generation["procedural-texture-generation"]
  procedural_vfx["procedural-vfx"]
  social_media_advertising["social-media-advertising"]
  social_media_retention["social-media-retention"]
  visual_hook_engineering["visual-hook-engineering"]
  visual_quality_assurance["visual-quality-assurance"]
  commercial_music_editing -.-> audio_mastering
  procedural_sound_generation -.-> cinematic_sound_design
  cinematic_sound_design -.-> audio_mastering
  audio_mastering -.-> ffmpeg_production
  procedural_vfx -.-> cinematic_colour_grading
  cinematic_colour_grading -.-> ffmpeg_production
  ffmpeg_production -.-> visual_quality_assurance
  ffmpeg_production -.-> motion_graphics
  ffmpeg_production -.-> social_media_advertising
  ffmpeg_production -.-> visual_hook_engineering
  ffmpeg_production -.-> social_media_retention
  ffmpeg_production -.-> brand_identity_consistency
  procedural_texture_generation -.-> photorealistic_materials
  audio_beat_analysis -.-> audio_reactive_animation
```

<!-- END:map -->

### Combinations for common jobs

Smallest sets; conditional additions are in [references/recipes.md](references/recipes.md).

| Job | Skills |
|---|---|
| 2D app advert | creative-video-director, cinematic-storyboarding, motion-graphics, ui-motion-design, ffmpeg-production |
| 3D product commercial | cinematic-storyboarding, product-visualisation, photorealistic-materials, cinematic-lighting, blender-cycles-rendering, ffmpeg-production |
| Software demonstration | software-demo-production, commercial-copywriting, audio-mastering |
| Logo sting | cinematic-logo-reveals, procedural-sound-generation, ffmpeg-production |
| Social cut-downs | multi-aspect-ratio-production, social-media-advertising, ffmpeg-production |
| Trailer | cinematic-trailer-editing, audio-beat-analysis, cinematic-sound-design, audio-mastering |
| Audio-only polish | audio-mastering |

## Use cases

- A 15 second app advert that must not turn into a 3D project.
- A 30 second product commercial where models, materials, light, music and sound each need their own method.
- A campaign with a long film and vertical cut-downs, planned on a machine that has only part of the collection.
- Joining a half-finished edit and needing only finishing, QA and delivery.
- Setting up a new workstation: what to install, and what the machine still lacks.

## Install

Requires [Claude Code](https://code.claude.com/docs/en/setup). The commands use the [`skills` CLI](https://github.com/vercel-labs/skills), which needs Node.js 22.20 or newer.

Every project on this machine:

```bash
npx skills add cbevss/claude-cinematic-production-director --agent claude-code --global --yes
```

One project (run in the project root):

```bash
npx skills add cbevss/claude-cinematic-production-director --agent claude-code --yes
```

Without Node.js, clone the repository into your skills folder under the skill's name:

```bash
git clone https://github.com/cbevss/claude-cinematic-production-director.git ~/.claude/skills/cinematic-production-director
```

On Windows PowerShell use `git clone https://github.com/cbevss/claude-cinematic-production-director.git "$HOME\.claude\skills\cinematic-production-director"`. For a single project, clone into `.claude/skills/cinematic-production-director` inside it.

Start a new Claude Code session, or run `/reload-skills`, then type `/cinematic-production-director`.

To update: `npx skills update cinematic-production-director --global`. To remove: `npx skills remove cinematic-production-director --global --agent claude-code`.

### One skill, one category or the whole collection

One specialist needs nothing else:

```bash
npx skills add cbevss/claude-audio-mastering --agent claude-code --global --yes
```

For several, use the collection utility from the installed director (or a clone of this repository). Always look at the dry run first. On macOS and Linux:

```bash
D=~/.claude/skills/cinematic-production-director/scripts
python3 $D/collection.py install --category music-and-audio --dry-run
python3 $D/collection.py install --category music-and-audio
python3 $D/collection.py install --all
python3 $D/collection.py install cinematic-lighting --scope project --project .
```

On Windows PowerShell:

```powershell
$d = "$HOME\.claude\skills\cinematic-production-director\scripts"
python "$d\collection.py" install --category music-and-audio --dry-run
python "$d\collection.py" install --category music-and-audio
python "$d\collection.py" install --all
python "$d\collection.py" install cinematic-lighting --scope project --project .
```

It skips what is already there and refuses to touch a folder of the same name that is not from this collection. Without Node.js it clones with git. To update everything the CLI installed, `npx skills update --global` (this also updates other skills it manages); to remove, name the skills: `npx skills remove audio-mastering ffmpeg-production --global --agent claude-code`.

**Before installing all 61:** their names and descriptions come to about 27,000 characters. Claude Code's default skill listing budget is 1% of the context window, about 8,000 characters in a 200,000 token window, so there some descriptions will be dropped and those skills will rarely trigger on their own. They still work by name, which is how the director calls them. See [the listing budget](references/advanced-techniques.md#the-skill-listing-budget).

## Use

Claude loads the skill when a request is about a whole production or about the collection, or you type `/cinematic-production-director` followed by the job.

```text
/cinematic-production-director Plan a 30 second commercial for our desk lamp. No 3D model yet, we have a budget for one licensed track.

We need a 15 second app advert and three vertical cut-downs by Friday. Which skills do I need and what is missing?

Set up this machine for the music and audio skills and tell me what else it lacks.

The edit is locked. Take it through sound, grade, QA and delivery.

The client dropped the music and added a voice-over. Re-plan.

Check that the skills installed in this project are intact and current.

Package the final films with sources and licences and verify the folder.
```

## Example output

From `examples/advanced/plan.md`, a 60 second campaign on a partial installation (written by `scripts/plan_production.py`, shortened):

```text
33 specialist skills selected, at most 4 loaded at once. 20 missing.

## Phase: Strategy
- Load: /creative-video-director, /product-visualisation, social-media-advertising (missing), /commercial-copywriting

### cinematic-sound-design
- Affects steps: 12, 25; leads 25
- Lost: Frame-accurate effects placement and stem rendering
- Fallback: Place a few effects by hand on the edit timeline
- Install: `npx skills add cbevss/claude-cinematic-sound-design --agent claude-code --global --yes`
```

The demonstration's storyboard sheet, rendered by cinematic-storyboarding from this repository's shot list after its cuts were checked against the beat grid:

![Three storyboard panels with timeline, shot sizes and durations](assets/previews/demo-storyboard.png)

Four frames of the finished clip (tiled by the runner with FFmpeg 9.1):

![Four frames: headline over light streaks, cube dissolving in with a ring, cube, end card](assets/previews/demo-frames.png)

## Compatibility

| Item | Status |
|---|---|
| Windows 11, Python 3.13.14: all scripts and tests | Tested |
| Project-scope install with skills CLI 1.12.2 and with git | Tested |
| End-to-end demonstration, FFmpeg 9.1 | Tested |
| macOS and Linux | Documented, not tested |
| User-scope install | Documented, not tested (dry run only) |
| Plugin, claude.ai-synced and `--add-dir` skills in the installed check | Conceptual (not scanned) |

Detail: [references/compatibility.md](references/compatibility.md).

## Requirements

To use the guidance: Claude Code. Nothing else.

To run the scripts:

- Python 3.10 or newer, standard library only (tested on 3.13.14).
- Node.js 22.20 or newer, or git, to install skills.
- For the end-to-end demonstration: FFmpeg with libx264, Pillow 10.1 or newer, the eleven specialists it names and their Python packages.

The specialists have their own requirements. `collection.py doctor` reports them. Some tools they use have their own licences; Remotion, for example, needs a paid licence for larger companies, as the relevant skills explain.

## Repository structure

```text
SKILL.md                 how Claude directs a production
references/              catalogue, pipeline, selection rules, maps, procedures (data in JSON)
scripts/                 planner, collection utility, manifest, link checker, catalogue builder
templates/               brief and schema, quality gates, tracker, ledger pointer, checklists
examples/                three briefs with generated plans, and the end-to-end demonstration
tests/                   pytest suite
assets/previews/         output of the demonstration
```

To regenerate the catalogue, the generated pages and the tables on this page from a folder holding the skill checkouts (`claude-<name>/`) or installed skills (`<name>/`):

```bash
python scripts/build_catalogue.py --skills ..
python scripts/build_catalogue.py --check
```

Edit `references/curation.json`, `workflow.json`, `selection-rules.json`, `handoffs.json` or `recipes.json`; never the generated pages.

## Testing and validation

```bash
python -m pip install -r tests/requirements.txt
python scripts/validate.py
python -m pytest tests -q
```

The tests cover catalogue integrity (60 entries, addresses, no dangling references, every step and skill mapped), selection rules with known briefs, the planner and its installed-state detection, `doctor` with a controlled `PATH`, install command generation and refusal to overwrite, `validate` on good and broken skill folders, the delivery manifest, the templates against their schema, and that generated pages are current. CI runs the validator and tests on Ubuntu.

Local result for 1.0.0 on Windows 11: 80 tests passed, none skipped; the validator reported no errors.

Not covered by the tests: network installs, the online link check and the end-to-end demonstration, which were run by hand. macOS and Linux were not run.

Check the repository addresses with `python scripts/check_links.py` (needs the network). When run before this version was published, all 60 specialist addresses answered 200; the one that did not was this repository's own, which did not exist yet.

## Troubleshooting

- **A skill never triggers by itself** after a full install: its description was dropped from the listing. Use `/name`.
- **The plan calls installed skills missing:** they are in a place that is not scanned; pass `--skills-dir`.
- **Install refused:** a folder of that name exists and is not from this collection. Nothing was changed.
- **`doctor` cannot find Blender or FFmpeg:** set `BLENDER`, `FFMPEG`, `FFPROBE` or add them to `PATH`.
- **The next script rejects a file:** check the hand-off type; `manual` ones must be converted.

More in [references/troubleshooting.md](references/troubleshooting.md).

## FAQ

**Do I need all 60?** No. The plan tells you which ones a job uses; most jobs use a fraction.

**Does the director do the work of the specialists?** No. It plans, sequences, checks and hands over. Without a specialist, Claude does the basics and says what is weaker.

**Why only four at a time?** After compaction Claude Code keeps 5,000 tokens of each invoked skill within 25,000 in total. Five fit, and the director is one.

**Can I change the selection rules?** Edit `references/selection-rules.json`, run `build_catalogue.py` and the tests. For one project, use `include` and `exclude` in the brief.

**Does it send anything anywhere?** Only when you install skills or run the link checker. The installer disables the skills CLI's telemetry.

## Known limitations

- Selection is by declared facts and features; it cannot read an unstated need out of a brief.
- No specialist composes music, records the final voice-over or covers a live shoot; the plan says so when a brief needs one.
- Most creative hand-offs are manual; the collection has few shared file formats.
- Installed-state detection does not see plugin, synced or `--add-dir` skills.
- One-line purposes, tool needs and fallbacks are maintained by hand and can drift from a skill's next release.
- The demonstration is motion graphics and effects only: no 3D, no voice-over, synthetic music.
- `file` hand-offs were checked with one sample each at version 1.0.0.

## Related skills

- [creative-video-director](https://github.com/cbevss/claude-creative-video-director): the concept and treatment for one video.
- [cinematic-storyboarding](https://github.com/cbevss/claude-cinematic-storyboarding): shot lists, boards and timing arithmetic.
- [visual-quality-assurance](https://github.com/cbevss/claude-visual-quality-assurance): technical checks on frames and files.
- [premium-design-critique](https://github.com/cbevss/claude-premium-design-critique): creative review with measured evidence.
- [ffmpeg-production](https://github.com/cbevss/claude-ffmpeg-production): encoding and verification.

This repository is the hub of the Cinematic Production Skills collection; all 61 are listed above.

## Contributing

Corrections and tested improvements are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md).

If this skill saves you time, a star helps other people find it.

## License

[MIT](LICENSE). No third-party media is bundled: the previews are generated by code.
