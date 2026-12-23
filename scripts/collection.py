#!/usr/bin/env python3
"""List, install, check and validate the Cinematic Production Skills. Standard library only.

    python collection.py list --step 15
    python collection.py status
    python collection.py install audio-mastering ffmpeg-production --dry-run
    python collection.py install --category music-and-audio --scope project --project .
    python collection.py doctor --plan plan/plan.json
    python collection.py validate
    python collection.py overrides

Exit codes: 0 success, 1 a check or an install failed, 2 invalid arguments or input.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import directorlib as lib
from directorlib import DirectorError

NODE_FOR_SKILLS_CLI = (22, 20)
# distribution -> import name, where they differ
IMPORTS = {"pillow": "PIL", "opencv-python-headless": "cv2", "pyyaml": "yaml", "colour-science": "colour",
           "opencolorio": "PyOpenColorIO", "fonttools": "fontTools", "skia-pathops": "pathops"}
REFERENCED = r"(?<![\w/.-])(?:\$\{CLAUDE_SKILL_DIR\}/)?((?:references|scripts|templates|examples|assets)/[A-Za-z0-9_./-]*[A-Za-z0-9_])"


def all_names() -> list[str]:
    return [s["name"] for s in lib.catalogue()] + [lib.HUB]


def categories() -> list[str]:
    return [c["id"] for c in lib.read_json(lib.REFERENCES / "catalogue.json")["categories"]] + ["master-orchestration"]


def search_dirs(args) -> list[Path]:
    if getattr(args, "skills_dir", None):
        missing = [str(d) for d in args.skills_dir if not d.is_dir()]
        if missing:
            raise DirectorError(f"--skills-dir does not exist: {', '.join(missing)}")
        return list(args.skills_dir)
    return lib.skill_dirs(args.project)


# ------------------------------------------------------------------ list, status, overrides

def cmd_list(args) -> int:
    rows = lib.catalogue()
    if args.category:
        rows = [s for s in rows if s["category"] == args.category]
    if args.step:
        rows = [s for s in rows if args.step in s["steps"]]
    if args.keyword:
        word = args.keyword.lower()
        rows = [s for s in rows if word in " ".join(
            [s["name"], s["purpose"], s["description"], *s["delivers"]]).lower()]
    if args.json:
        print(json.dumps(rows, indent=2))
    else:
        for s in rows:
            print(f"{s['number']:>2}  {s['name']:32s} {s['purpose']}")
        print(f"{len(rows)} skill(s)")
    return 0


def listing_note(names: list[str]) -> str:
    entries = lib.by_name()
    total = sum(len(entries[n]["description"]) + len(n) for n in names if n in entries)
    return (f"Names and descriptions of the {len(names)} installed specialists are about {total:,} characters. "
            "Claude Code budgets 1% of the context window for the skill listing and drops descriptions "
            "beyond it; see `collection.py overrides`.")


def cmd_status(args) -> int:
    found = lib.scan(search_dirs(args))
    entries = lib.by_name()
    rows = []
    for name in all_names():
        record = found.get(name)
        wanted = entries.get(name, {}).get("version")
        if record is None:
            state = "not installed"
        elif not record["ours"]:
            state = "foreign folder"
        elif wanted and record["version"] != wanted:
            state = "version differs"
        else:
            state = "installed"
        rows.append({"name": name, "state": state, "installed_version": record["version"] if record else None,
                     "catalogue_version": wanted})
    if args.json:
        print(json.dumps(rows, indent=2))
        return 0
    for row in rows:
        if row["state"] != "not installed" or args.all:
            print(f"{row['name']:32s} {row['state']:16s} {row['installed_version'] or '-':8s} "
                  f"catalogue {row['catalogue_version'] or '-'}")
    here = [r["name"] for r in rows if r["state"] in ("installed", "version differs") and r["name"] != lib.HUB]
    print(f"{len(here)} of {len(entries)} specialist skills installed")
    if here:
        print(listing_note(here))
    return 0


def cmd_overrides(args) -> int:
    found = lib.scan(search_dirs(args))
    names = [s["name"] for s in lib.catalogue() if s["name"] in found and found[s["name"]]["ours"]]
    print(json.dumps({"skillOverrides": {n: "name-only" for n in names}}, indent=2))
    print(f"{len(names)} installed specialist(s). Merge this into a settings file yourself if the skill listing is "
          "over budget; nothing has been changed.", file=sys.stderr)
    return 0


# ------------------------------------------------------------------ install

def tool_version(executable: str, flag: str = "--version") -> str:
    try:
        done = subprocess.run([executable, flag], capture_output=True, text=True, errors="replace",
                              timeout=60, stdin=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    lines = (done.stdout or done.stderr).strip().splitlines()
    return lines[0].strip() if done.returncode == 0 and lines else ""


def version_tuple(text: str) -> tuple[int, ...]:
    match = re.search(r"(\d+)\.(\d+)", text)
    return (int(match.group(1)), int(match.group(2))) if match else (0, 0)


def choose_method(wanted: str) -> tuple[str, str]:
    npx, node, git = shutil.which("npx"), shutil.which("node"), shutil.which("git")
    npx_ok = bool(npx and node and version_tuple(tool_version(node)) >= NODE_FOR_SKILLS_CLI)
    if wanted in ("auto", "npx") and npx_ok:
        return "npx", npx
    if wanted == "npx":
        raise DirectorError("npx with Node.js 22.20 or newer is not available; use --method git")
    if git:
        return "git", git
    raise DirectorError("neither npx (Node.js 22.20+) nor git is on PATH; install one of them")


def install_command(method: str, executable: str, name: str, scope: str, target: Path) -> list[str]:
    if method == "npx":
        command = [executable, "--yes", "skills", "add", f"{lib.OWNER}/claude-{name}", "--agent", "claude-code", "--yes"]
        return command + (["--global"] if scope == "user" else [])
    return [executable, "clone", "--depth", "1", f"{lib.repo_url(name)}.git", str(target)]


def plan_install(args) -> list[str]:
    names = list(args.names)
    unknown = [n for n in names if n not in all_names()]
    if unknown:
        raise DirectorError(f"unknown skill(s): {', '.join(unknown)}. See `collection.py list`.")
    for category in args.category or []:
        if category not in categories():
            raise DirectorError(f"unknown category {category!r}; one of {', '.join(categories())}")
        if category == "master-orchestration":
            names.append(lib.HUB)
        names += [s["name"] for s in lib.catalogue() if s["category"] == category]
    if args.all:
        names = all_names()
    if not names:
        raise DirectorError("name at least one skill, or use --category or --all")
    return list(dict.fromkeys(names))


def cmd_install(args) -> int:
    names = plan_install(args)
    method, executable = choose_method(args.method)
    if args.scope == "project":
        if not args.project.is_dir():
            raise DirectorError(f"--project is not a folder: {args.project}")
        folder = args.project.resolve() / ".claude" / "skills"
        cwd = args.project.resolve()
    else:
        folder, cwd = lib.user_skills_dir(), None
    env = dict(os.environ, DISABLE_TELEMETRY="1")
    failed = done = present = 0
    for name in names:
        target = folder / name
        if os.path.lexists(target):
            record = lib.scan([folder]).get(name)
            if record and record["ours"]:
                update = (f"git -C \"{target}\" pull" if (target / ".git").exists() else
                          f"npx skills update {name}{' --global' if args.scope == 'user' else ''}")
                print(f"skip     {name}: already installed (version {record['version']}); update with: {update}")
                present += 1
            else:
                print(f"refused  {name}: {target} exists and is not this collection's skill; move it first")
                failed += 1
            continue
        command = install_command(method, executable, name, args.scope, target)
        shown = [Path(command[0]).stem.lower(), *command[1:]]
        line = subprocess.list2cmdline(shown) if os.name == "nt" else shlex.join(shown)
        if args.dry_run:
            print(line)
            continue
        print(f"install  {name}: {line}", flush=True)
        if method == "git":
            folder.mkdir(parents=True, exist_ok=True)
        result = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                                text=True, encoding="utf-8", errors="replace")
        if result.returncode or not (target / "SKILL.md").is_file():
            tail = (result.stdout + result.stderr).strip()[-600:]
            print(f"failed   {name}: exit {result.returncode}\n{tail}")
            failed += 1
        else:
            print(f"ok       {name}")
            done += 1
    if args.dry_run:
        print(f"dry run: {len(names) - present - failed} to install with {method}, {present} already present, "
              f"{failed} refused" + (f"; run these in {args.project}" if args.scope == "project" else ""))
    else:
        print(f"{done} installed, {present} already present, {failed} failed or refused")
    return 1 if failed else 0


# ------------------------------------------------------------------ doctor

def blender_candidates(platform: str, environ) -> list[Path]:
    """Usual install locations; newest version first."""
    if platform.startswith("win"):
        roots = [environ.get("ProgramFiles"), environ.get("ProgramFiles(x86)")]
        return [p for r in roots if r for p in sorted(
            Path(r, "Blender Foundation").glob("Blender*/blender.exe"), reverse=True)]
    if platform == "darwin":
        return [Path("/Applications/Blender.app/Contents/MacOS/Blender"),
                Path.home() / "Applications/Blender.app/Contents/MacOS/Blender"]
    return [Path("/usr/bin/blender"), Path("/usr/local/bin/blender"), Path("/snap/bin/blender"),
            Path("/var/lib/flatpak/exports/bin/org.blender.Blender")]


def browser_candidates(platform: str, environ) -> list[Path]:
    if platform.startswith("win"):
        roots = [environ.get("ProgramFiles"), environ.get("ProgramFiles(x86)"), environ.get("LOCALAPPDATA")]
        tails = ("Google/Chrome/Application/chrome.exe", "Microsoft/Edge/Application/msedge.exe",
                 "Chromium/Application/chrome.exe")
        return [Path(r, t) for t in tails for r in roots if r]
    if platform == "darwin":
        return [Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
                Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
                Path("/Applications/Chromium.app/Contents/MacOS/Chromium")]
    return [Path("/usr/bin/google-chrome"), Path("/usr/bin/chromium"), Path("/usr/bin/chromium-browser"),
            Path("/snap/bin/chromium")]


def find_tools(default_locations: bool = True, environ=None, platform: str = sys.platform) -> dict[str, dict]:
    environ = os.environ if environ is None else environ
    path = environ.get("PATH", "")

    def first(env_name: str, names: tuple[str, ...], places=()) -> str | None:
        explicit = environ.get(env_name) if env_name else None
        if explicit:
            return shutil.which(explicit, path=path)
        for name in names:
            found = shutil.which(name, path=path)
            if found:
                return found
        return next((str(p) for p in places if p.is_file()), None) if default_locations else None

    located = {
        "node": first("", ("node",)), "npx": first("", ("npx",)), "git": first("", ("git",)),
        "ffmpeg": first("FFMPEG", ("ffmpeg",)), "ffprobe": first("FFPROBE", ("ffprobe",)),
        "blender": first("BLENDER", ("blender",), blender_candidates(platform, environ)),
        "browser": first("", ("google-chrome", "chrome", "chromium", "chromium-browser", "msedge"),
                         browser_candidates(platform, environ)),
    }
    tools = {"python": {"path": sys.executable, "version": "Python " + sys.version.split()[0]}}
    for name, found in located.items():
        version = ""
        # A browser asked for --version opens a window on Windows, so only its presence is reported.
        if found and name != "browser":
            version = tool_version(found, "-version" if name in ("ffmpeg", "ffprobe") else "--version")
        tools[name] = {"path": found, "version": version}
    return tools


def find_packages(python: str, packages: list[str]) -> dict[str, bool]:
    wanted = {p: IMPORTS.get(p, p) for p in packages}
    code = ("import importlib.util, json, sys; "
            "print(json.dumps({k: importlib.util.find_spec(v) is not None for k, v in json.loads(sys.argv[1]).items()}))")
    try:
        done = subprocess.run([python, "-c", code, json.dumps(wanted)], capture_output=True, text=True, timeout=60)
        return json.loads(done.stdout)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        raise DirectorError(f"could not run {python} to look for Python packages")


def diagnose(tools: dict, packages: dict[str, bool], scope: set[str]) -> dict:
    entries = [s for s in lib.catalogue() if s["name"] in scope]
    missing = []
    for tool, info in tools.items():
        if info["path"]:
            continue
        key = "ffmpeg" if tool == "ffprobe" else tool
        item = {"dependency": tool, "kind": "tool",
                "required_by": [s["name"] for s in entries if s["tools"].get(key) == "required"],
                "optional_for": [s["name"] for s in entries if s["tools"].get(key) == "optional"]}
        if tool in ("npx", "git"):
            item["note"] = "needed to install or update skills, not to run them"
        missing.append(item)
    for package, present in sorted(packages.items()):
        if not present:
            missing.append({"dependency": package, "kind": "python package", "required_by": [],
                            "optional_for": [s["name"] for s in entries if package in s["python_packages"]]})
    warnings = []
    node = tools["node"]["version"]
    if node and version_tuple(node) < NODE_FOR_SKILLS_CLI:
        warnings.append(f"Node.js {node.lstrip('v')} is older than 22.20, which the skills CLI needs")
    if version_tuple(tools["python"]["version"]) < (3, 10):
        warnings.append("Python 3.10 or newer is needed by the specialist scripts")
    return {"tools": tools, "missing": missing, "warnings": warnings, "skills_considered": sorted(scope),
            "ok": not any(m["required_by"] for m in missing)}


def cmd_doctor(args) -> int:
    entries = lib.by_name()
    if args.plan:
        scope = {s["name"] for s in lib.read_json(args.plan).get("skills", [])}
        label = "the skills in the plan"
    elif args.all:
        scope, label = set(entries), "all 60 specialists"
    else:
        scope = {n for n, r in lib.scan(search_dirs(args)).items() if r["ours"] and n in entries}
        label = "the installed specialists"
    packages = sorted({p for n in scope if n in entries for p in entries[n]["python_packages"]})
    tools = find_tools(not args.no_default_locations)
    report = diagnose(tools, find_packages(args.python, packages), scope & set(entries))
    if args.json:
        print(json.dumps(report, indent=2))
        return 0 if report["ok"] else 1
    print(f"Dependencies for {label} ({len(report['skills_considered'])})")
    for name, info in report["tools"].items():
        print(f"  {name:8s} {'found' if info['path'] else 'MISSING':8s} {info['version'][:70]}")
    for item in report["missing"]:
        print(f"\nmissing {item['kind']}: {item['dependency']}")
        if item.get("note"):
            print(f"  {item['note']}")
        if item["required_by"]:
            print(f"  required by: {', '.join(item['required_by'])}")
        if item["optional_for"]:
            print(f"  used in part by: {', '.join(item['optional_for'])}")
    for warning in report["warnings"]:
        print(f"warning: {warning}")
    absent = [m["dependency"] for m in report["missing"] if m["kind"] == "python package"]
    if absent:
        print(f"\ninstall the packages with: {Path(args.python).stem} -m pip install {' '.join(absent)}")
    print("\nevery required tool is present" if report["ok"] else "\nrequired tools are missing")
    if absent:
        print(f"{len(absent)} Python package(s) missing: the scripts that import them will not run")
    return 0 if report["ok"] else 1


# ------------------------------------------------------------------ validate

def check_skill(folder: Path, expected: str | None) -> tuple[list[str], list[str]]:
    errors, warnings = [], []
    try:
        meta = lib.frontmatter(folder / "SKILL.md")
        body = (folder / "SKILL.md").read_text(encoding="utf-8-sig")
    except (OSError, ValueError, UnicodeDecodeError) as problem:
        return [f"SKILL.md cannot be read: {problem}"], []
    if meta.get("name") != folder.name:
        errors.append(f"name {meta.get('name')!r} does not match the folder {folder.name!r}")
    description = meta.get("description")
    if not isinstance(description, str) or not description:
        errors.append("description is missing")
    elif len(description) > 1024:
        errors.append(f"description is {len(description)} characters; the limit is 1024")
    extra = meta.get("metadata") or {}
    if extra.get("collection") != lib.COLLECTION:
        errors.append("metadata.collection is not this collection's")
    if expected and extra.get("version") != expected:
        warnings.append(f"version {extra.get('version')} differs from the catalogue's {expected}")
    for target in sorted(set(re.findall(REFERENCED, body))):
        if not (folder / target).exists():
            errors.append(f"SKILL.md names {target}, which is missing")
    for script in sorted((folder / "scripts").rglob("*.py")) if (folder / "scripts").is_dir() else []:
        try:
            ast.parse(script.read_bytes(), filename=script.name)
        except (SyntaxError, ValueError) as problem:
            errors.append(f"scripts/{script.name} does not parse: {problem}")
    return errors, warnings


def cmd_validate(args) -> int:
    entries = lib.by_name()
    found = lib.scan(search_dirs(args))
    results, foreign = [], []
    for name, record in found.items():
        if name not in entries and name != lib.HUB and not record["ours"]:
            foreign.append(name)
            continue
        errors, warnings = check_skill(record["path"], entries.get(name, {}).get("version"))
        results.append({"name": name, "errors": errors, "warnings": warnings})
    bad = [r for r in results if r["errors"]]
    if args.json:
        print(json.dumps({"checked": results, "other_skills": foreign, "ok": not bad}, indent=2))
    else:
        for r in results:
            print(f"{'FAIL' if r['errors'] else 'ok  '}  {r['name']}")
            for line in r["errors"]:
                print(f"        error: {line}")
            for line in r["warnings"]:
                print(f"        warning: {line}")
        print(f"{len(results)} collection skill(s) checked, {len(bad)} failed, "
              f"{len(foreign)} other skill(s) left alone")
    return 1 if bad else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)

    def add(name, func, help_text, locate=False):
        p = sub.add_parser(name, help=help_text, description=help_text)
        p.set_defaults(func=func)
        if locate:
            p.add_argument("--project", type=Path, default=Path.cwd(), help="project folder whose skills to include")
            p.add_argument("--skills-dir", type=Path, action="append", help="look here instead; repeatable")
        return p

    p = add("list", cmd_list, "list the specialist skills")
    p.add_argument("--category")
    p.add_argument("--step", type=int, choices=range(1, 37), metavar="1-36")
    p.add_argument("--keyword")
    p.add_argument("--json", action="store_true")
    p = add("status", cmd_status, "show installed skills and versions", locate=True)
    p.add_argument("--all", action="store_true", help="also list skills that are not installed")
    p.add_argument("--json", action="store_true")
    p = add("install", cmd_install, "install skills, categories or everything")
    p.add_argument("names", nargs="*", metavar="skill")
    p.add_argument("--category", action="append", help="repeatable")
    p.add_argument("--all", action="store_true", help="all 61 skills")
    p.add_argument("--scope", choices=("user", "project"), default="user")
    p.add_argument("--project", type=Path, default=Path.cwd(), help="project root for --scope project")
    p.add_argument("--method", choices=("auto", "npx", "git"), default="auto")
    p.add_argument("--dry-run", action="store_true", help="print the commands and change nothing")
    p = add("doctor", cmd_doctor, "detect tools and packages and map what is missing to skills", locate=True)
    p.add_argument("--plan", type=Path, help="plan.json: check only its skills")
    p.add_argument("--all", action="store_true", help="check for all 60 specialists")
    p.add_argument("--python", default=sys.executable, help="interpreter the skill scripts will run with")
    p.add_argument("--no-default-locations", action="store_true", help="search PATH and environment variables only")
    p.add_argument("--json", action="store_true")
    p = add("validate", cmd_validate, "check installed skills' frontmatter and files", locate=True)
    p.add_argument("--json", action="store_true")
    add("overrides", cmd_overrides, "print a skillOverrides block that lists specialists by name only", locate=True)
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except DirectorError as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
