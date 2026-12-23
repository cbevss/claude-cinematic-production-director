import json
import re
from pathlib import Path

import pytest
import yaml

import build_catalogue
import directorlib as lib

ROOT = lib.ROOT
DATA = json.loads((ROOT / "references" / "catalogue.json").read_text(encoding="utf-8"))
SKILLS = DATA["skills"]
NAMES = {s["name"] for s in SKILLS}
WORKFLOW = lib.read_json(ROOT / "references" / "workflow.json")
HANDOFFS = lib.read_json(ROOT / "references" / "handoffs.json")["handoffs"]
RECIPES = lib.read_json(ROOT / "references" / "recipes.json")["recipes"]

OWNER_STEPS = """Understand the project;Inspect the product;Research the target audience;Identify the strongest selling points;
Develop creative concepts;Evaluate creative concepts;Establish visual direction;Write advertising copy;Create a storyboard;
Produce a shot list;Research production assets;Verify asset licensing;Prepare the production environment;Source or produce music;
Analyse musical timing;Create 3D assets;Develop materials;Establish lighting;Animate cameras;Animate objects;Create visual effects;
Produce software demonstrations;Develop motion graphics;Create transitions;Produce sound design;Composite scenes;
Apply colour grading;Render previews;Inspect rendered frames;Evaluate the creative quality;Refine weak scenes;
Perform final rendering;Master the audio;Encode deliverables;Perform final quality assurance;
Deliver editable source files and finished videos"""


def test_sixty_numbered_skills():
    assert len(SKILLS) == len(NAMES) == 60
    assert [s["number"] for s in SKILLS] == list(range(1, 61))
    assert lib.HUB not in NAMES


def test_urls_commands_and_categories():
    categories = {c["id"] for c in DATA["categories"]}
    for s in SKILLS:
        assert s["repository"] == f"https://github.com/cbevss/claude-{s['name']}"
        assert s["command"] == f"/{s['name']}"
        assert s["category"] in categories
        assert s["purpose"] and s["delivers"] and s["lost_without"] and s["fallback"] and s["description"]
        assert set(s["tools"]) <= {"ffmpeg", "blender", "node", "browser"}
        assert set(s["tools"].values()) <= {"required", "optional"}


def test_no_dangling_references():
    for step in WORKFLOW["steps"]:
        assert {step["primary"], *step["optional"]} <= NAMES | {lib.HUB}, step["step"]
    for h in HANDOFFS:
        assert h["from"] in NAMES and h["to"] in NAMES, h
        assert h["kind"] in {"file", "media", "manual"} and h["checked"] in {"run", "format", "read"}
    for r in RECIPES:
        assert set(r["skills"]) | set(r["add_if_needed"]) <= NAMES, r["id"]
    for gate in lib.read_json(ROOT / "templates" / "quality-gates.json")["gates"]:
        for check in gate["checks"]:
            assert check["evidence_skill"] is None or check["evidence_skill"] in NAMES


def test_file_handoffs_were_run():
    assert all(h["checked"] == "run" for h in HANDOFFS if h["kind"] == "file")


def test_workflow_matches_the_specified_order():
    titles = [t.strip() for t in OWNER_STEPS.replace("\n", "").split(";")]
    assert [s["title"] for s in WORKFLOW["steps"]] == titles
    assert [s["step"] for s in WORKFLOW["steps"]] == list(range(1, 37))


def test_every_step_has_a_skill_and_every_skill_a_step():
    assert all(s["primary"] and s["inputs"] and s["outputs"] and s["exit_check"] for s in WORKFLOW["steps"])
    assert all(s["steps"] for s in SKILLS), [s["name"] for s in SKILLS if not s["steps"]]
    covered = [p for p in WORKFLOW["phases"] for _ in range(p["first"], p["last"] + 1)]
    assert len(covered) == 36


def test_generated_pages_are_current():
    assert build_catalogue.main(["--check"]) == 0


def test_python_packages_are_read_from_imports(tmp_path):
    scripts = tmp_path / "scripts"
    scripts.mkdir()
    (scripts / "local.py").write_text("import json\n", encoding="utf-8")
    (scripts / "a.py").write_text(
        "import os\nimport local\nimport bpy\nfrom PIL import Image\n\ndef f(need):\n"
        "    import numpy\n    cv = need('cv2', 'opencv-python-headless')\n", encoding="utf-8")
    assert build_catalogue.imports_of(scripts) == ["numpy", "opencv-python-headless", "pillow"]


def test_frontmatter_parser_agrees_with_yaml():
    text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert lib.frontmatter(ROOT / "SKILL.md") == yaml.safe_load(text.split("---")[1])


def test_no_file_that_installers_drop():
    assert not list(ROOT.rglob("metadata.json"))


def test_readme_lists_every_repository():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in NAMES:
        assert f"(https://github.com/cbevss/claude-{name})" in readme
