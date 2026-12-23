# Quality control

## Contents

- [Evidence by gate](#evidence-by-gate)
- [Thresholds](#thresholds)
- [Checking the director's own work](#checking-the-directors-own-work)

## Evidence by gate

| Gate | Check | Evidence | Produced by |
|---|---|---|---|
| Strategy | Brief complete | checker output | creative-video-director `brief_check.py` |
| Concept | Frames sum to runtime | validator output | cinematic-storyboarding `shotlist.py validate` |
| Concept | Copy fits | timing check | commercial-copywriting `vo_timing.py`, `super_check.py` |
| Concept | Look is checkable | spec validation | cinematic-art-direction `validate_spec.py` |
| Pre-production | Licences cover use | ledger check | music-supervision `ledger.py` |
| Pre-production | Machine ready | doctor report | `collection.py doctor --plan` |
| Music | Grid correct | ears at three downbeats; timeline plot | audio-beat-analysis `visualise_timeline.py` |
| Assets | Models sound | mesh or glTF report | blender-procedural-modelling, product-visualisation `gltf_inspect.py` |
| Assets | Lighting | meter readings | cinematic-lighting `meter_scene.py`, `read_frame.py` |
| Animation | Text readable, in safe area | checks | kinetic-typography `reading_time.py`, motion-graphics `layout.py` |
| Finishing | Sync | offset measurement | cinematic-sound-design `sync_offset.py` |
| Finishing | Shots match | scopes | cinematic-colour-grading `scopes.py` |
| Review | Picture defects | QA report | visual-quality-assurance `qa_report.py` |
| Review | Creative | scored critique | premium-design-critique `critique_report.py` |
| Delivery | Loudness | QC report on encoded file | audio-mastering `qc.py` |
| Delivery | Specification | verification | ffmpeg-production `verify_output.py`, social-media-advertising `preflight.py` |
| Delivery | Complete handover | manifest verify | `delivery_manifest.py verify` |

`templates/quality-gates.json` holds the gate lines the planner prints.

## Thresholds

Take every number from the deliverable's written specification first. Where none exists:

| Item | Working value | Note |
|---|---|---|
| Duration | exact frame count | `frames = seconds x fps` |
| Audio/video duration difference | at most 0.1 s | value used in the demonstration spec |
| Broadcast loudness (EBU R 128) | -23 LUFS integrated | the recipient's specification governs tolerance and peak |
| Online loudness (house value) | -14 LUFS, -1 dBTP | audio-mastering's `online-video` preset; not a platform requirement |
| Flashing | no more than three large-area flashes in one second | screening only, not certification |

## Checking the director's own work

- `plan_production.py brief.json --check-only` on the current brief.
- The plan's skill table holds nothing you cannot justify from the brief.
- No load line has more than four skills.
- Warnings are each resolved or accepted.
- Every file claimed in the handover exists and `verify` passes.
