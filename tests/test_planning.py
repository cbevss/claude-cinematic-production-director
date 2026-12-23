import json

import jsonschema
import pytest

import directorlib as lib
import plan_production as pp

ROOT = lib.ROOT
ENTRIES = lib.by_name()
RULES = {r["skill"]: r["when"] for r in lib.read_json(ROOT / "references" / "selection-rules.json")["rules"]}
SCHEMA = lib.read_json(ROOT / "templates" / "brief.schema.json")
FEATURES = SCHEMA["properties"]["features"]["items"]["enum"]
BLENDER = {n for n, s in ENTRIES.items() if s["tools"].get("blender") == "required"}
MUSIC_CHAIN = {"music-supervision", "audio-beat-analysis", "commercial-music-editing", "audio-reactive-animation"}


def brief(**changes):
    value = {
        "schema": "production-brief/1", "project": {"name": "Test"}, "kind": "app-advert", "duration_seconds": 15,
        "deliverables": [{"name": "m", "aspect": "16:9", "duration_seconds": 15}],
        "product": {"type": "software"}, "picture": {"modes": ["2d"]},
        "audio": {"music": "none", "sfx": "none", "voiceover": False},
    }
    value.update(changes)
    assert pp.validate_brief(value) == []
    return value


def selected(value):
    return {s["name"] for s in pp.make_plan(value, set(ENTRIES), "test")["skills"]}


def test_rules_cover_exactly_the_catalogue():
    assert set(RULES) == set(ENTRIES)


def test_known_answer_silent_flat_advert():
    assert selected(brief()) == {
        "creative-video-director", "cinematic-storyboarding", "motion-graphics", "ui-motion-design",
        "ffmpeg-production", "visual-quality-assurance", "premium-design-critique",
    }


def test_two_dimensional_brief_never_selects_blender_even_with_every_feature():
    value = brief(features=FEATURES, audio={"music": "license", "sfx": "synthesise", "voiceover": True},
                  distribution={"paid_social": True}, brand_rules=True, duration_seconds=60,
                  deliverables=[{"name": "a", "aspect": "16:9", "duration_seconds": 60},
                                {"name": "b", "aspect": "9:16", "duration_seconds": 15}])
    assert len(BLENDER) >= 10
    assert not selected(value) & BLENDER
    assert any("physics" in w or "destruction" in w for w in pp.make_plan(value, set(), "t")["warnings"])


@pytest.mark.parametrize("name", sorted(BLENDER))
def test_blender_rules_require_3d(name):
    known = {k: True for k, v in pp.facts(brief()).items() if isinstance(v, bool)}
    known.update(features=FEATURES, kind="product-commercial", three_d=False, has_model=False)
    assert not pp.holds(RULES[name], known)


def test_no_music_means_no_music_chain():
    value = brief(features=["beat-sync", "audio-reactive"], audio={"music": "none", "sfx": "place", "voiceover": True})
    chosen = selected(value)
    assert not chosen & MUSIC_CHAIN
    assert {"cinematic-sound-design", "audio-mastering"} <= chosen


def test_silent_brief_selects_no_audio_skill():
    audio = {n for n, s in ENTRIES.items() if s["category"] == "music-and-audio"} | MUSIC_CHAIN
    assert not selected(brief(features=["beat-sync"])) & audio


def test_every_skill_is_reachable():
    everything = dict(features=FEATURES, audio={"music": "license", "sfx": "synthesise", "voiceover": True},
                      brand_rules=True, duration_seconds=60,
                      picture={"modes": ["2d", "3d", "live-footage", "screen-capture"]},
                      deliverables=[{"name": "a", "aspect": "16:9", "duration_seconds": 60},
                                    {"name": "b", "aspect": "9:16", "duration_seconds": 15}])
    seen = set()
    for kind in ("trailer", "product-commercial", "logo-sting", "brand-film"):
        for has_model in (True, False):
            for social in ({"paid_social": True}, {"organic_social": True}):
                seen |= selected(brief(kind=kind, distribution=social,
                                       product={"type": "software", "has_3d_model": has_model}, **everything))
                seen |= selected(brief(kind=kind, distribution=social,
                                       product={"type": "physical", "has_3d_model": has_model}, **everything))
    assert seen == set(ENTRIES)


def test_locked_edit_gets_the_finishing_it_asks_for():
    value = brief(picture={"modes": ["existing-edit"]}, product={"type": "none"}, features=["grade", "captions"],
                  audio={"music": "none", "sfx": "place", "voiceover": False})
    plan = pp.make_plan(value, set(ENTRIES), "t")
    assert {s["name"] for s in plan["skills"]} == {
        "cinematic-colour-grading", "kinetic-typography", "cinematic-sound-design", "audio-mastering",
        "ffmpeg-production", "visual-quality-assurance"}
    assert plan["warnings"] == []


def test_cutdowns_of_an_existing_edit_are_boarded_and_reviewed():
    value = brief(kind="social-cutdowns", picture={"modes": ["existing-edit"]}, distribution={"paid_social": True},
                  deliverables=[{"name": "a", "aspect": "9:16", "duration_seconds": 15},
                                {"name": "b", "aspect": "1:1", "duration_seconds": 6}])
    plan = pp.make_plan(value, set(ENTRIES), "t")
    assert {10, 28, 30, 31} <= {s["step"] for p in plan["phases"] for s in p["steps"]}
    assert {"multi-aspect-ratio-production", "visual-hook-engineering", "premium-design-critique"} <= {
        s["name"] for s in plan["skills"]}


def test_gates_only_cover_active_steps():
    checks = {c["check"]: c["evidence"] for p in pp.make_plan(brief(), set(ENTRIES), "t")["phases"] for c in p["gate"]}
    assert "Camera speed within limits" not in checks and "Shots match on scopes" not in checks
    assert checks["Delivery manifest verifies"] == "delivery_manifest.py verify"


def test_warnings_name_what_no_specialist_does():
    value = brief(audio={"music": "generate", "sfx": "none", "voiceover": True}, features=["fluid"])
    text = " ".join(pp.make_plan(value, set(), "t")["warnings"])
    assert "composes music" in text and "final voice" in text
    assert "fluid-simulation needs `three_d` and `feature:fluid`" in text
    filmed = pp.make_plan(brief(picture={"modes": ["live-footage"]}), set(), "t")
    assert any("covers the shoot" in w for w in filmed["warnings"])
    empty = pp.make_plan(brief(picture={"modes": []}), set(), "t")
    assert any("picture.modes is empty" in w for w in empty["warnings"])


def test_missing_skills_are_ordered_by_consequence():
    missing = pp.make_plan(brief(), set(), "t")["missing"]
    leading = [bool(m["leads"]) for m in missing]
    assert leading == sorted(leading, reverse=True) and any(leading)


def test_replanning_keeps_the_earlier_plan(tmp_path, capsys):
    path, out = tmp_path / "brief.json", tmp_path / "plan"
    path.write_text(json.dumps(brief()), encoding="utf-8")
    args = [str(path), "--assume-installed", "all", "--out", str(out)]
    assert pp.main(args) == 0 and pp.main(args) == 0
    assert not (out / "plan.1.md").exists()
    ticked = (out / "plan.md").read_text(encoding="utf-8").replace("- [ ]", "- [x]", 1)
    (out / "plan.md").write_text(ticked, encoding="utf-8")
    path.write_text(json.dumps(brief(audio={"music": "license", "sfx": "none", "voiceover": False})), encoding="utf-8")
    capsys.readouterr()
    assert pp.main(args) == 0
    printed = capsys.readouterr().out
    assert (out / "plan.1.md").read_text(encoding="utf-8") == ticked
    assert "added: audio-beat-analysis" in printed and "removed: none" in printed


def test_audio_polish_of_a_locked_edit_is_small():
    value = brief(kind="audio-polish", picture={"modes": ["existing-edit"]}, product={"type": "none"},
                  audio={"music": "none", "sfx": "none", "voiceover": True})
    assert selected(value) == {"audio-mastering", "ffmpeg-production", "visual-quality-assurance"}


def test_phases_respect_the_load_limit():
    value = brief(features=FEATURES, picture={"modes": ["2d", "3d"]})
    for limit in (1, 4):
        plan = pp.make_plan(value, set(), "t", limit)
        batches = [b for p in plan["phases"] for b in p["batches"]]
        assert batches and max(len(b) for b in batches) <= limit
        loaded = {n for b in batches for n in b}
        assert loaded == {s["name"] for s in plan["skills"]}
    with pytest.raises(lib.DirectorError):
        pp.make_plan(value, set(), "t", 0)


def test_steps_done_include_and_exclude():
    value = brief(steps_done=list(range(1, 11)), include=["audio-mastering"], exclude=["motion-graphics"])
    plan = pp.make_plan(value, set(ENTRIES), "t")
    names = {s["name"] for s in plan["skills"]}
    assert "audio-mastering" in names and "motion-graphics" not in names
    assert "cinematic-storyboarding" in names  # still used by step 28
    assert {s["step"] for s in plan["skipped_steps"] if "done" in s["reason"]} == set(range(1, 11))
    assert any("audio-mastering" in b for p in plan["phases"] for b in p["batches"])
    assert any("motion-graphics is excluded" in w for w in plan["warnings"])


def test_missing_skills_are_explained():
    plan = pp.make_plan(brief(), {"ffmpeg-production"}, "t")
    missing = {m["skill"]: m for m in plan["missing"]}
    assert "ffmpeg-production" not in missing
    entry = missing["motion-graphics"]
    assert entry["lost"] and entry["fallback"] and entry["steps"]
    assert entry["install"] == "npx skills add cbevss/claude-motion-graphics --agent claude-code --global --yes"
    text = pp.markdown(plan)
    assert entry["install"] in text and "motion-graphics (missing)" in text
    assert "visual-quality-assurance is not installed" in text


@pytest.mark.parametrize("change, message", [
    ({"kind": "opera"}, "not one of"),
    ({"surprise": 1}, "unknown key"),
    ({"include": ["not-a-skill"]}, "unknown skill"),
    ({"duration_seconds": 5}, "deliverable runs"),
    ({"features": ["explosions"]}, "not one of"),
])
def test_invalid_briefs_are_rejected(change, message):
    value = brief()
    value.update(change)
    assert any(message in p for p in pp.validate_brief(value))


@pytest.mark.parametrize("path", ["templates/production-brief.json", "examples/basic/brief.json",
                                  "examples/intermediate/brief.json", "examples/advanced/brief.json"])
def test_briefs_match_the_schema_in_both_validators(path):
    value = lib.read_json(ROOT / path)
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    jsonschema.validate(value, SCHEMA)
    assert pp.validate_brief(value) == []


@pytest.mark.parametrize("folder, installed", [("basic", "all"), ("intermediate", "all"),
                                               ("advanced", "@installed.txt")])
def test_committed_example_plans_are_what_the_planner_writes(folder, installed, tmp_path, monkeypatch):
    monkeypatch.chdir(ROOT / "examples" / folder)
    assert pp.main(["brief.json", "--assume-installed", installed, "--out", str(tmp_path)]) == 0
    for name in ("plan.md", "plan.json"):
        assert (tmp_path / name).read_text(encoding="utf-8") == (ROOT / "examples" / folder / name).read_text(encoding="utf-8")


def make_skill(root, name, ours=True):
    folder = root / name
    folder.mkdir(parents=True)
    extra = 'metadata:\n  version: "1.0.0"\n  collection: cinematic-production-skills\n' if ours else ""
    (folder / "SKILL.md").write_text(f'---\nname: {name}\ndescription: "Test."\n{extra}---\nBody.\n', encoding="utf-8")
    return folder


def test_installed_detection_reads_personal_and_project_folders(tmp_path, monkeypatch, capsys):
    make_skill(tmp_path / "config" / "skills", "motion-graphics")
    make_skill(tmp_path / "project" / ".claude" / "skills", "ffmpeg-production")
    make_skill(tmp_path / "project" / ".claude" / "skills", "audio-mastering", ours=False)
    (tmp_path / "project" / ".git").mkdir()
    nested = tmp_path / "project" / "a" / "b"
    nested.mkdir(parents=True)
    monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
    path = tmp_path / "brief.json"
    path.write_text(json.dumps(brief()), encoding="utf-8")
    assert pp.main([str(path), "--project", str(nested), "--format", "json"]) == 0
    plan = json.loads(capsys.readouterr().out)
    assert {s["name"] for s in plan["skills"] if s["installed"]} == {"motion-graphics", "ffmpeg-production"}


def test_cli_errors_exit_two(tmp_path, capsys):
    path = tmp_path / "brief.json"
    path.write_text("{}", encoding="utf-8")
    assert pp.main([str(path)]) == 2
    path.write_text(json.dumps(brief()), encoding="utf-8")
    assert pp.main([str(path), "--skills-dir", str(tmp_path / "nowhere")]) == 2
    assert pp.main([str(path), "--assume-installed", "nope"]) == 2
    assert "nope" in capsys.readouterr().err
