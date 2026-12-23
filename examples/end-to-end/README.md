# End to end: a six second spot made by eleven specialist skills

**Demonstrates** steps 01 to 36 in miniature for a fictional desk timer, Quillon: brief check, beat budget, shot
list validation, a generated music bed and its beat grid, cuts snapped to it, a storyboard sheet, synthesised and
placed effects, procedural frames, a grade, mastering, encode, automated QA, preview and a verified delivery
folder. The specialists' scripts are called where they are installed; nothing is copied from them. The artwork and
the files in `inputs/` belong to this repository.

```bash
python run_demo.py --check
python run_demo.py --out out
```

If FFmpeg is not on `PATH`, add `--ffmpeg-dir <folder with ffmpeg and ffprobe>`; if the skills are elsewhere,
add `--skills-dir <folder>`. A missing skill stops the run with its install command.

Needs Pillow and the Python packages those skills use (NumPy, SciPy, soundfile, librosa, opencv-python-headless,
matplotlib).

| Step group | Script called |
|---|---|
| Brief and beats | creative-video-director `brief_check.py`, `runtime_budget.py` |
| Boards | cinematic-storyboarding `shotlist.py`, `beat_sync.py`, `storyboard_sheet.py` |
| Music | audio-beat-analysis `make_test_audio.py`, `analyse_audio.py` |
| Effects | procedural-sound-generation `sfx.py`; cinematic-sound-design `mix_layers.py` |
| Picture | procedural-vfx `render_recipe.py`; cinematic-colour-grading `apply_grade.py` |
| Finish | audio-mastering `master.py`; ffmpeg-production `encode.py` |
| QA and preview | visual-quality-assurance `qa_report.py`; motion-graphics `make_preview.py` |
| Handover | this repository's `delivery_manifest.py` |

**Result of the committed run** (`output/`): `quillon.mp4`, 640x360, 25 fps, 150 frames, measured at -14.1 LUFS
integrated and -1.1 dBTP with FFmpeg `ebur128`; QA verdict "pass with warnings" (banding on the dark gradient
behind the cube). `commands.json` lists each call; `<skill-name>` stands for that skill's installed folder.

**Status:** Tested on Windows 11 with Python 3.13.14, FFmpeg 9.1, Pillow 13.0.0 and version 1.0.0 of each skill.
