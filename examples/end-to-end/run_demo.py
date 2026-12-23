#!/usr/bin/env python3
"""Produce a six second spot for a fictional product by calling installed specialist skills.

Nothing from those skills is copied: each step runs a script from the skill folder found on
this machine. The artwork (three PNGs drawn with Pillow) and the input files are this
repository's own.

    python run_demo.py --out out
    python run_demo.py --out out --skills-dir path/to/skills --ffmpeg-dir path/to/ffmpeg/bin
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "scripts"))
import directorlib  # noqa: E402

REQUIRED = (
    "creative-video-director", "cinematic-storyboarding", "audio-beat-analysis",
    "procedural-sound-generation", "cinematic-sound-design", "procedural-vfx",
    "cinematic-colour-grading", "audio-mastering", "ffmpeg-production",
    "visual-quality-assurance", "motion-graphics",
)
INPUTS = ("brief.json", "shotlist.json", "recipe.json", "cues.json", "sfx-set.json", "delivery-spec.json")


class DemoError(Exception):
    pass


def locate(skills_dirs: list[Path]) -> dict[str, Path]:
    found, missing = {}, []
    for name in REQUIRED:
        home = next((d / name for d in skills_dirs if (d / name / "SKILL.md").is_file()), None)
        if home:
            found[name] = home
        else:
            missing.append(name)
    if missing:
        lines = [f"missing skill: {name}\n    install: {directorlib.install_hint(name)}" for name in missing]
        raise DemoError("\n".join(lines) + "\nSearched: " + ", ".join(str(d) for d in skills_dirs))
    return found


def draw_art(folder: Path) -> None:
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise DemoError("Pillow 10.1 or newer is required for the artwork: python -m pip install pillow")

    def text(draw, centre, value, size, fill):
        draw.text(centre, value, font=ImageFont.load_default(size=size), fill=fill, anchor="mm")

    headline = Image.new("RGBA", (900, 140), (0, 0, 0, 0))
    text(ImageDraw.Draw(headline), (450, 70), "Too many tabs.", 96, (238, 242, 250, 255))
    headline.save(folder / "headline.png")

    cube = Image.new("RGBA", (640, 640), (0, 0, 0, 0))
    d = ImageDraw.Draw(cube)
    top = [(320, 70), (560, 195), (320, 320), (80, 195)]
    left = [(80, 195), (320, 320), (320, 580), (80, 455)]
    right = [(320, 320), (560, 195), (560, 455), (320, 580)]
    d.polygon(top, fill=(255, 196, 112, 255))
    d.polygon(left, fill=(214, 122, 58, 255))
    d.polygon(right, fill=(150, 78, 46, 255))
    d.ellipse((232, 145, 408, 245), outline=(52, 30, 24, 255), width=12)
    d.line((320, 195, 320, 160), fill=(52, 30, 24, 255), width=12)
    d.line((320, 195, 366, 208), fill=(52, 30, 24, 255), width=12)
    cube.save(folder / "cube.png")

    card = Image.new("RGBA", (960, 420), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle((420, 20, 540, 140), radius=24, fill=(233, 148, 72, 255))
    text(d, (480, 245), "Quillon", 130, (250, 250, 252, 255))
    text(d, (480, 365), "Start one thing.", 60, (178, 190, 214, 255))
    card.save(folder / "endcard.png")


class Runner:
    def __init__(self, work: Path, skills: dict[str, Path], env: dict[str, str]):
        self.work, self.skills, self.env, self.log = work, skills, env, []

    def run(self, skill: str, script: str, *args: str) -> str:
        path = self.skills[skill] / "scripts" / script
        if not path.is_file():
            raise DemoError(f"{skill} is installed but has no scripts/{script}; update it: npx skills update {skill}")
        shown = " ".join(["python", f"<{skill}>/scripts/{script}", *args])
        print(f"[{len(self.log) + 1:02d}] {skill}: {script}", flush=True)
        done = subprocess.run([sys.executable, str(path), *args], cwd=self.work, env=self.env,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        self.log.append({"step": len(self.log) + 1, "skill": skill, "command": shown, "exit_code": done.returncode})
        if done.returncode:
            raise DemoError(f"{skill}/{script} exited {done.returncode}\n{(done.stdout + done.stderr)[-2000:]}")
        return done.stdout


def pipeline(r: Runner) -> None:
    r.run("creative-video-director", "brief_check.py", "brief.json")
    r.run("creative-video-director", "runtime_budget.py", "--duration", "6", "--fps", "25", "--structure", "single-beat")
    r.run("cinematic-storyboarding", "shotlist.py", "validate", "shotlist.json")
    r.run("audio-beat-analysis", "make_test_audio.py", "--kind", "music", "--bpm", "120", "--bars", "3",
          "--seed", "4", "--out", "audio/music.wav")
    r.run("audio-beat-analysis", "analyse_audio.py", "audio/music.wav", "--out", "timeline.json")
    r.run("cinematic-storyboarding", "beat_sync.py", "snap", "shotlist.json", "timeline.json",
          "--out", "shotlist.synced.json")
    r.run("cinematic-storyboarding", "storyboard_sheet.py", "shotlist.synced.json", "--out-dir", "storyboard",
          "--name", "storyboard", "--format", "png", "--width", "960")
    r.run("procedural-sound-generation", "sfx.py", "set", "sfx-set.json", "--out", "audio")
    r.run("cinematic-sound-design", "mix_layers.py", "cues.json", "--out", "mix")
    r.run("procedural-vfx", "render_recipe.py", "recipe.json", "--out", "render")
    frames = sorted((r.work / "render" / "beauty").glob("frame_*.png"))
    if len(frames) != 150:
        raise DemoError(f"expected 150 rendered frames, found {len(frames)}")
    preset = r.skills["cinematic-colour-grading"] / "templates" / "looks" / "commercial_clean.json"
    r.run("cinematic-colour-grading", "apply_grade.py", "apply", "--preset", str(preset),
          "--input-encoding", "srgb", "--output", "graded", *[f"render/beauty/{f.name}" for f in frames])
    r.log[-1]["command"] = ("python <cinematic-colour-grading>/scripts/apply_grade.py apply "
                            "--preset <cinematic-colour-grading>/templates/looks/commercial_clean.json "
                            "--input-encoding srgb --output graded render/beauty/frame_*.png")
    r.run("audio-mastering", "master.py", "mix/sfx_stem.wav", "master.wav", "--preset", "online-video",
          "--report", "master.report.json")
    graded = sorted((r.work / "graded").glob("*.png"))
    if len(graded) != 150:
        raise DemoError(f"expected 150 graded frames, found {len(graded)}")
    pattern = graded[0].name.replace("0000", "%04d")
    r.run("ffmpeg-production", "encode.py", "--preset", "web-h264", "--input", f"graded/{pattern}",
          "--input-fps", "25", "--audio", "master.wav", "--output", "quillon.mp4", "--overwrite")
    # The end card is a deliberate hold, which the skill's own commercial thresholds allow for.
    limits = r.skills["visual-quality-assurance"] / "templates" / "thresholds-commercial.json"
    r.run("visual-quality-assurance", "qa_report.py", "quillon.mp4", "--spec", "delivery-spec.json",
          "--config", str(limits), "--outdir", "qa")
    r.log[-1]["command"] = ("python <visual-quality-assurance>/scripts/qa_report.py quillon.mp4 "
                            "--spec delivery-spec.json --config "
                            "<visual-quality-assurance>/templates/thresholds-commercial.json --outdir qa")
    r.run("motion-graphics", "make_preview.py", "gif", "quillon.mp4", "quillon.gif", "--width", "480", "--fps", "10")


def contact_frames(work: Path, env: dict) -> None:
    """Four frames of the finished file, one per beat of the story, tiled for review."""
    ffmpeg = shutil.which("ffmpeg", path=env.get("PATH"))
    graph = "select='eq(n,25)+eq(n,58)+eq(n,95)+eq(n,120)',scale=470:-2,tile=2x2:padding=6:color=white"
    command = [ffmpeg, "-y", "-v", "error", "-i", str(work / "quillon.mp4"), "-vf", graph,
               "-frames:v", "1", "-update", "1", str(work / "frames.png")]
    if subprocess.run(command).returncode:
        raise DemoError("ffmpeg could not write the contact frames")


def package(work: Path) -> None:
    """Steps 35 and 36: gather the handover folder and record it with this repository's manifest script."""
    delivery = work / "delivery"
    shutil.rmtree(delivery, ignore_errors=True)
    layout = {
        "deliverables": ["quillon.mp4"],
        "sources": [*INPUTS, "headline.png", "cube.png", "endcard.png", "timeline.json", "shotlist.synced.json",
                    "master.wav"],
        "licences": [],
        "reports": ["qa/report.md", "master.report.json"],
    }
    for role, names in layout.items():
        (delivery / role).mkdir(parents=True)
        for name in names:
            shutil.copyfile(work / name, delivery / role / Path(name).name)
    (delivery / "licences" / "generated-media.md").write_text(
        "All picture and sound in this delivery is generated by code; no third-party media is included.\n",
        encoding="utf-8")
    script = HERE.parent.parent / "scripts" / "delivery_manifest.py"
    for extra in (["build", str(delivery), "--project", "Quillon six second spot",
                   "--require", "deliverables,sources,licences,reports"], ["verify", str(delivery)]):
        print(f"[delivery] delivery_manifest.py {extra[0]}", flush=True)
        if subprocess.run([sys.executable, str(script), *extra]).returncode:
            raise DemoError(f"delivery_manifest.py {extra[0]} failed")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", type=Path, default=Path("out"), help="working folder (created)")
    parser.add_argument("--skills-dir", type=Path, action="append",
                        help="folder holding installed skills; repeatable; replaces the default locations")
    parser.add_argument("--ffmpeg-dir", type=Path, help="folder holding ffmpeg and ffprobe, if not on PATH")
    parser.add_argument("--check", action="store_true", help="only check that the skills and tools are present")
    args = parser.parse_args(argv)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
    if args.ffmpeg_dir:
        env["PATH"] = str(args.ffmpeg_dir.resolve()) + os.pathsep + env.get("PATH", "")
    try:
        dirs = [d.resolve() for d in args.skills_dir] if args.skills_dir else directorlib.skill_dirs(Path.cwd())
        skills = locate(dirs)
        absent = [tool for tool in ("ffmpeg", "ffprobe") if not shutil.which(tool, path=env.get("PATH"))]
        if absent:
            raise DemoError(f"not found on PATH: {', '.join(absent)} (pass --ffmpeg-dir)")
        if args.check:
            print(f"all {len(skills)} skills and FFmpeg found")
            return 0
        work = args.out.resolve()
        (work / "audio").mkdir(parents=True, exist_ok=True)
        for name in INPUTS:
            shutil.copyfile(HERE / "inputs" / name, work / name)
        draw_art(work)
        runner = Runner(work, skills, env)
        try:
            pipeline(runner)
            contact_frames(work, env)
            package(work)
        finally:
            (work / "commands.json").write_text(json.dumps(runner.log, indent=2) + "\n", encoding="utf-8")
    except DemoError as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 2
    print(f"finished: {(args.out / 'quillon.mp4').as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
