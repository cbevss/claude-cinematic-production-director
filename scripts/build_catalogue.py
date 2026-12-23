#!/usr/bin/env python3
"""Maintainer tool: rebuild the catalogue and every generated page from skill checkouts.

    python build_catalogue.py --skills ../            folders named claude-<name> side by side
    python build_catalogue.py --skills ~/.claude/skills
    python build_catalogue.py                         re-render pages from references/catalogue.json
    python build_catalogue.py --check                 fail if a generated page is out of date

With --skills, name, version, description, compatibility, scripts and Python imports are read
from each skill. Numbers, categories, one-line purposes, deliverables, tool needs and fallbacks
are kept by hand in references/curation.json.
"""
from __future__ import annotations

import argparse
import ast
import sys
import json
from pathlib import Path

import directorlib as lib
from directorlib import DirectorError
import render_pages

# import name -> distribution name, where they differ
DISTRIBUTIONS = {"PIL": "pillow", "cv2": "opencv-python-headless", "yaml": "pyyaml", "colour": "colour-science",
                 "OpenImageIO": "openimageio", "PyOpenColorIO": "opencolorio", "fontTools": "fonttools",
                 "skia": "skia-python", "pathops": "skia-pathops"}
HOST_PROVIDED = {"bpy", "bmesh", "mathutils", "gpu", "bl_math", "bpy_extras", "nodeitems_utils", "idprop", "addon_utils",
                 "OpenImageIO", "openvdb"}  # Blender ships these two
# helpers in the skills that import a module given by name
LAZY_HELPERS = {"need", "require", "import_module", "__import__"}


def find_skill(source: Path, name: str) -> Path:
    for folder in (source / f"claude-{name}", source / name):
        if (folder / "SKILL.md").is_file():
            return folder
    raise DirectorError(f"no checkout of {name} under {source} (looked for claude-{name}/ and {name}/)")


def imports_of(scripts: Path) -> list[str]:
    """Third-party distributions imported anywhere under scripts/ (including lazy imports)."""
    files = [p for p in scripts.rglob("*.py") if "__pycache__" not in p.parts and p.name != "validate.py"]
    local = {p.stem for p in files} | {p.name for p in scripts.rglob("*") if p.is_dir()}
    found = set()
    for path in files:
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"), filename=path.name)):
            if isinstance(node, ast.Import):
                names = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                names = [node.module]
            elif (isinstance(node, ast.Call) and node.args and isinstance(node.args[0], ast.Constant)
                  and isinstance(node.args[0].value, str)
                  and getattr(node.func, "id", getattr(node.func, "attr", None)) in LAZY_HELPERS
                  and node.args[0].value.split(".")[0].isidentifier()):
                names = [node.args[0].value]
            else:
                continue
            for name in names:
                top = name.split(".")[0]
                if top not in sys.stdlib_module_names and top not in local and top not in HOST_PROVIDED:
                    found.add(DISTRIBUTIONS.get(top, top))
    return sorted(found)


def derive(folder: Path) -> dict:
    meta = lib.frontmatter(folder / "SKILL.md")
    scripts = folder / "scripts"
    listed = sorted(p.relative_to(folder).as_posix() for p in scripts.rglob("*")
                    if p.is_file() and p.suffix in (".py", ".mjs", ".js", ".ps1", ".sh")
                    and p.name != "validate.py" and "__pycache__" not in p.parts) if scripts.is_dir() else []
    return {"version": meta.get("metadata", {}).get("version"), "description": meta.get("description", ""),
            "compatibility": meta.get("compatibility", ""), "scripts": listed,
            "python_packages": imports_of(scripts) if scripts.is_dir() else []}


def relations(name: str, workflow: dict, handoffs: list[dict]) -> dict:
    return {
        "steps": [s["step"] for s in workflow["steps"] if name == s["primary"] or name in s["optional"]],
        "primary_steps": [s["step"] for s in workflow["steps"] if name == s["primary"]],
        "hands_to": [{"skill": h["to"], "artefact": h["artefact"], "kind": h["kind"]}
                     for h in handoffs if h["from"] == name],
        "takes_from": [{"skill": h["from"], "artefact": h["artefact"], "kind": h["kind"]}
                       for h in handoffs if h["to"] == name],
    }


def build(source: Path | None) -> dict:
    curation = lib.read_json(lib.REFERENCES / "curation.json")
    workflow = lib.read_json(lib.REFERENCES / "workflow.json")
    handoffs = lib.read_json(lib.REFERENCES / "handoffs.json")["handoffs"]
    previous = {}
    if source is None:
        previous = {e["name"]: e for e in lib.read_json(lib.REFERENCES / "catalogue.json")["skills"]}
    skills = []
    for entry in sorted(curation["skills"], key=lambda e: e["number"]):
        name = entry["name"]
        if source is None:
            if name not in previous:
                raise DirectorError(f"{name} is new: run with --skills to read it from a checkout")
            keys = ("version", "description", "compatibility", "scripts", "python_packages")
            derived = {k: previous[name][k] for k in keys}
        else:
            derived = derive(find_skill(source, name))
        skills.append({
            "number": entry["number"], "name": name, "command": f"/{name}", "repository": lib.repo_url(name),
            "category": entry["category"], "purpose": entry["purpose"], "delivers": entry["delivers"],
            "capabilities": entry["capabilities"], "tools": entry["tools"], **derived,
            **relations(name, workflow, handoffs), "lost_without": entry["lost"], "fallback": entry["fallback"],
        })
    return {"schema": "director-catalogue/1", "hub": lib.repo_url(lib.HUB),
            "categories": curation["categories"], "skills": skills}


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--skills", type=Path, help="folder holding the skill checkouts or installed skills")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 if anything is out of date")
    args = parser.parse_args(argv)
    try:
        data = build(args.skills)
        outputs = {lib.REFERENCES / "catalogue.json": json.dumps(data, indent=1) + "\n"}
        outputs.update(render_pages.render(data))
    except (DirectorError, OSError, ValueError, KeyError, SyntaxError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 2
    stale = [p for p, text in outputs.items()
             if not p.is_file() or p.read_text(encoding="utf-8").replace("\r\n", "\n") != text]
    if args.check:
        for path in stale:
            print(f"out of date: {path.relative_to(lib.ROOT).as_posix()}")
        print(f"{len(outputs) - len(stale)} of {len(outputs)} generated files are current")
        return 1 if stale else 0
    for path in stale:
        path.write_text(outputs[path], encoding="utf-8", newline="\n")
        print(f"wrote {path.relative_to(lib.ROOT).as_posix()}")
    print(f"{len(data['skills'])} skills, {len(stale)} file(s) changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
