import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

import check_links
import collection
import delivery_manifest
import directorlib as lib

ROOT = lib.ROOT


def make_skill(root: Path, name: str, body="Body.\n", head=None) -> Path:
    folder = root / name
    folder.mkdir(parents=True)
    head = head if head is not None else (
        f'name: {name}\ndescription: "Test skill."\nmetadata:\n  version: "1.0.0"\n'
        "  collection: cinematic-production-skills")
    (folder / "SKILL.md").write_text(f"---\n{head}\n---\n{body}", encoding="utf-8")
    return folder


def fake_tool(folder: Path, name: str, output: str) -> None:
    if os.name == "nt":
        (folder / f"{name}.cmd").write_text(f"@echo {output}\r\n", encoding="utf-8")
    else:
        path = folder / name
        path.write_text(f"#!/bin/sh\necho '{output}'\n", encoding="utf-8")
        path.chmod(0o755)


@pytest.fixture
def bare_path(tmp_path, monkeypatch):
    """A PATH holding only what the test puts there."""
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    monkeypatch.setenv("PATH", str(bin_dir))
    for name in ("FFMPEG", "FFPROBE", "BLENDER", "CLAUDE_CONFIG_DIR"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("NoDefaultCurrentDirectoryInExePath", "1")
    monkeypatch.chdir(tmp_path)
    return bin_dir


def test_doctor_with_a_controlled_path(bare_path, capsys):
    fake_tool(bare_path, "ffmpeg", "ffmpeg version 9.1")
    fake_tool(bare_path, "node", "v18.0.0")
    tools = collection.find_tools(default_locations=False)
    assert tools["ffmpeg"]["version"] == "ffmpeg version 9.1"
    assert tools["blender"]["path"] is None and tools["ffprobe"]["path"] is None
    report = collection.diagnose(tools, {"numpy": False}, {"cinematic-lighting", "ffmpeg-production"})
    missing = {m["dependency"]: m for m in report["missing"]}
    assert missing["blender"]["required_by"] == ["cinematic-lighting"]
    assert missing["ffprobe"]["required_by"] == ["ffmpeg-production"]
    assert "ffmpeg" not in missing
    assert missing["numpy"]["optional_for"] == ["cinematic-lighting"]
    assert not report["ok"]
    assert any("22.20" in w for w in report["warnings"])


def test_doctor_scopes_to_a_plan(bare_path, tmp_path, capsys):
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"skills": [{"name": "creative-video-director"}]}), encoding="utf-8")
    code = collection.main(["doctor", "--plan", str(plan), "--no-default-locations", "--json"])
    report = json.loads(capsys.readouterr().out)
    assert code == 0 and report["ok"] and report["skills_considered"] == ["creative-video-director"]


def test_blender_variable_and_default_locations(bare_path, tmp_path, monkeypatch):
    fake_tool(bare_path, "myblender", "Blender 5.3.1")
    monkeypatch.setenv("BLENDER", "myblender")
    assert collection.find_tools(default_locations=False)["blender"]["version"] == "Blender 5.3.1"
    exe = tmp_path / "Blender Foundation" / "Blender 5.3" / "blender.exe"
    exe.parent.mkdir(parents=True)
    exe.write_text("", encoding="utf-8")
    assert collection.blender_candidates("win32", {"ProgramFiles": str(tmp_path)}) == [exe]
    assert collection.blender_candidates("darwin", {})[0].name == "Blender"


def test_install_method_and_commands(bare_path, tmp_path):
    with pytest.raises(lib.DirectorError):
        collection.choose_method("auto")
    fake_tool(bare_path, "git", "git version 2")
    assert collection.choose_method("auto")[0] == "git"
    fake_tool(bare_path, "node", "v18.0.0")
    fake_tool(bare_path, "npx", "10")
    assert collection.choose_method("auto")[0] == "git"
    fake_tool(bare_path, "node", "v26.0.0")
    assert collection.choose_method("auto")[0] == "npx"
    npx = collection.install_command("npx", "npx", "audio-mastering", "user", tmp_path)
    assert npx == ["npx", "--yes", "skills", "add", "cbevss/claude-audio-mastering", "--agent", "claude-code",
                   "--yes", "--global"]
    assert "--global" not in collection.install_command("npx", "npx", "audio-mastering", "project", tmp_path)
    git = collection.install_command("git", "git", "audio-mastering", "user", tmp_path / "x")
    assert git[1:5] == ["clone", "--depth", "1", "https://github.com/cbevss/claude-audio-mastering.git"]


def test_dry_run_changes_nothing_and_refuses_foreign_folders(bare_path, tmp_path, monkeypatch, capsys):
    fake_tool(bare_path, "git", "git version 2")
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    skills = tmp_path / "config" / "skills"
    make_skill(skills, "audio-mastering")
    make_skill(skills, "ffmpeg-production", head='name: ffmpeg-production\ndescription: "Someone else\'s."')
    monkeypatch.setattr(collection.subprocess, "run", lambda *a, **k: pytest.fail("dry run executed a command")
                        if a[0][1] == "clone" else subprocess.CompletedProcess(a[0], 0, "git version 2", ""))
    code = collection.main(["install", "--category", "music-and-audio", "ffmpeg-production", "--dry-run"])
    out = capsys.readouterr().out
    assert code == 1
    assert "skip     audio-mastering" in out and "refused  ffmpeg-production" in out
    assert "claude-music-supervision.git" in out
    assert sorted(p.name for p in skills.iterdir()) == ["audio-mastering", "ffmpeg-production"]


def test_install_reports_success_and_failure(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(collection, "choose_method", lambda wanted: ("git", "git"))

    def fake_run(command, **kwargs):
        target = Path(command[-1])
        if target.name == "audio-mastering":
            make_skill(target.parent, target.name)
            return subprocess.CompletedProcess(command, 0, "", "")
        return subprocess.CompletedProcess(command, 128, "", "repository not found")

    monkeypatch.setattr(collection.subprocess, "run", fake_run)
    code = collection.main(["install", "audio-mastering", "speed-ramping", "--scope", "project",
                            "--project", str(tmp_path)])
    out = capsys.readouterr().out
    assert code == 1 and "ok       audio-mastering" in out and "repository not found" in out
    assert (tmp_path / ".claude" / "skills" / "audio-mastering" / "SKILL.md").is_file()


def test_install_selection():
    args = collection.build_parser().parse_args(["install", "--all"])
    assert len(collection.plan_install(args)) == 61
    args = collection.build_parser().parse_args(["install", "--category", "master-orchestration"])
    assert collection.plan_install(args) == [lib.HUB]
    for bad in (["install"], ["install", "nope"], ["install", "--category", "nope"]):
        assert collection.main(bad) == 2


def test_validate_good_and_broken_skills(tmp_path, capsys):
    good = make_skill(tmp_path, "audio-mastering", body="Read `references/a.md`.\n")
    (good / "references").mkdir()
    (good / "references" / "a.md").write_text("x", encoding="utf-8")
    make_skill(tmp_path, "speed-ramping", body="Run `scripts/gone.py`.\n")
    make_skill(tmp_path, "cinematic-lighting", head="this is not yaml")
    broken = make_skill(tmp_path, "motion-graphics")
    (broken / "scripts").mkdir()
    (broken / "scripts" / "bad.py").write_text("def (:\n", encoding="utf-8")
    make_skill(tmp_path, "ffmpeg-production", head='name: other\ndescription: "x"')
    make_skill(tmp_path, "my-own-skill", head='name: my-own-skill\ndescription: "Mine."')
    code = collection.main(["validate", "--skills-dir", str(tmp_path), "--json"])
    report = json.loads(capsys.readouterr().out)
    errors = {r["name"]: " ".join(r["errors"]) for r in report["checked"]}
    assert code == 1 and report["other_skills"] == ["my-own-skill"]
    assert errors["audio-mastering"] == ""
    assert "scripts/gone.py" in errors["speed-ramping"]
    assert "cannot be read" in errors["cinematic-lighting"]
    assert "bad.py" in errors["motion-graphics"]
    assert "does not match" in errors["ffmpeg-production"]


def test_validate_passes_on_this_skill(tmp_path):
    errors, _ = collection.check_skill(ROOT, "1.0.0")
    assert [e for e in errors if "does not match the folder" not in e] == []


def test_list_status_and_overrides(tmp_path, capsys):
    assert collection.main(["list", "--step", "15", "--json"]) == 0
    assert "audio-beat-analysis" in [s["name"] for s in json.loads(capsys.readouterr().out)]
    make_skill(tmp_path, "audio-mastering")
    assert collection.main(["status", "--skills-dir", str(tmp_path)]) == 0
    assert "1 of 60" in capsys.readouterr().out
    assert collection.main(["overrides", "--skills-dir", str(tmp_path)]) == 0
    assert json.loads(capsys.readouterr().out) == {"skillOverrides": {"audio-mastering": "name-only"}}


def test_delivery_manifest_round_trip(tmp_path, capsys):
    (tmp_path / "deliverables").mkdir()
    film = tmp_path / "deliverables" / "film.mp4"
    film.write_bytes(b"abc")
    assert delivery_manifest.main(["build", str(tmp_path), "--require", "deliverables,licences"]) == 1
    assert delivery_manifest.main(["build", str(tmp_path), "--require", "deliverables"]) == 0
    record = lib.read_json(tmp_path / delivery_manifest.NAME)["files"][0]
    assert record["sha256"] == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    assert delivery_manifest.main(["verify", str(tmp_path)]) == 0
    film.write_bytes(b"abd")
    (tmp_path / "extra.txt").write_text("x", encoding="utf-8")
    assert delivery_manifest.main(["verify", str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "changed: deliverables/film.mp4" in out and "not in the manifest: extra.txt" in out


def test_link_check_reports_each_unreachable_repository():
    results = check_links.check(["audio-mastering", "speed-ramping"], 1,
                                fetch=lambda url, timeout: "404" if "speed" in url else "200")
    assert [r["status"] for r in results] == ["200", "404"]


def test_demo_names_the_missing_skill(tmp_path):
    done = subprocess.run([sys.executable, str(ROOT / "examples" / "end-to-end" / "run_demo.py"), "--check",
                           "--skills-dir", str(tmp_path)], capture_output=True, text=True, cwd=tmp_path)
    assert done.returncode == 2
    assert "missing skill: procedural-vfx" in done.stderr
    assert "npx skills add cbevss/claude-procedural-vfx" in done.stderr


@pytest.mark.parametrize("script", ["plan_production", "collection", "build_catalogue", "check_links",
                                    "delivery_manifest"])
def test_help(script):
    done = subprocess.run([sys.executable, str(ROOT / "scripts" / f"{script}.py"), "--help"], capture_output=True)
    assert done.returncode == 0 and b"usage" in done.stdout


@pytest.mark.parametrize("command", ["list", "status", "install", "doctor", "validate", "overrides"])
def test_subcommand_help(command):
    done = subprocess.run([sys.executable, str(ROOT / "scripts" / "collection.py"), command, "--help"],
                          capture_output=True)
    assert done.returncode == 0
