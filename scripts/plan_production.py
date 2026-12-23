#!/usr/bin/env python3
"""Turn a production brief into a staged plan across the 36-step workflow.

    python plan_production.py brief.json --out plan/
    python plan_production.py brief.json --format json
    python plan_production.py brief.json --assume-installed all
    python plan_production.py brief.json --skills-dir path/to/skills --max-loaded 3

Selects only the skills the brief needs (references/selection-rules.json), groups them into
phases, loads at most --max-loaded of them at once, checks which are installed and explains
what each missing one costs. Exit codes: 0 plan written, 2 the brief or an argument is invalid.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import directorlib as lib
from directorlib import DirectorError
from render_pages import condition_text

# Claude Code keeps at most 25,000 tokens of invoked skills after compaction, 5,000 each.
# The director takes one of those five places, which leaves four for specialists.
DEFAULT_MAX_LOADED = 4
VFX = {"procedural-vfx", "particles", "volumetrics", "fluid", "destruction", "holographic", "electrical",
       "raymarching", "custom-shaders", "physics"}


def validate_brief(brief) -> list[str]:
    problems = lib.schema_errors(brief, lib.read_json(lib.TEMPLATES / "brief.schema.json"))
    if problems:
        return problems
    known = {s["name"] for s in lib.catalogue()}
    for key in ("include", "exclude"):
        problems += [f"brief.{key}: unknown skill {name!r}" for name in brief.get(key, []) if name not in known]
    both = sorted(set(brief.get("include", [])) & set(brief.get("exclude", [])))
    if both:
        problems.append(f"brief: both included and excluded: {', '.join(both)}")
    longest = max(d["duration_seconds"] for d in brief["deliverables"])
    if longest > brief["duration_seconds"]:
        problems.append(f"brief.duration_seconds is {brief['duration_seconds']} but a deliverable runs {longest}")
    return problems


def facts(brief: dict) -> dict:
    modes = set(brief["picture"]["modes"])
    audio = brief["audio"]
    product = brief["product"]
    social = brief.get("distribution", {})
    features = set(brief.get("features", []))
    music, sfx, voice = audio["music"] != "none", audio["sfx"] != "none", audio["voiceover"]
    return {
        "two_d": "2d" in modes, "three_d": "3d" in modes, "live_footage": "live-footage" in modes,
        "screen_capture": "screen-capture" in modes, "existing_edit": "existing-edit" in modes,
        "new_picture": bool(modes & {"2d", "3d", "live-footage", "screen-capture"}),
        # A locked edit only needs finishing; cutting it down or into a trailer needs a shot list and a review.
        "recut": "existing-edit" in modes and brief["kind"] in ("social-cutdowns", "trailer"),
        "software": product["type"] == "software", "physical": product["type"] == "physical",
        "has_product": product["type"] != "none", "has_model": bool(product.get("has_3d_model")),
        "music": music, "music_third_party": audio["music"] in ("license", "supplied"),
        "sfx": sfx, "sfx_synthesise": audio["sfx"] == "synthesise", "audio": music or sfx or voice,
        "copy": bool(brief.get("copy", {}).get("write")) or (voice and bool(modes - {"existing-edit"})),
        "paid": bool(social.get("paid_social")),
        "social": bool(social.get("paid_social") or social.get("organic_social")),
        "multi_aspect": len({d["aspect"] for d in brief["deliverables"]}) > 1,
        "long_form": brief["duration_seconds"] >= 30, "brand_rules": bool(brief.get("brand_rules")),
        "vfx": bool(features & VFX), "kind": brief["kind"], "features": sorted(features),
    }


def holds(condition, known: dict) -> bool:
    if isinstance(condition, dict):
        if "all" in condition:
            return all(holds(c, known) for c in condition["all"])
        if "any" in condition:
            return any(holds(c, known) for c in condition["any"])
        if "not" in condition:
            return not holds(condition["not"], known)
        raise DirectorError(f"unknown condition {condition}")
    if condition == "always":
        return True
    if condition.startswith("feature:"):
        return condition[8:] in known["features"]
    if condition.startswith("kind:"):
        return condition[5:] == known["kind"]
    if condition not in known or not isinstance(known[condition], bool):
        raise DirectorError(f"unknown fact {condition!r} in a condition")
    return known[condition]


def installed_names(args) -> tuple[set[str], str]:
    """Names of installed collection skills, and a path-free description of where they came from."""
    everything = {s["name"] for s in lib.catalogue()}
    if args.assume_installed is not None:
        value = args.assume_installed
        if value == "all":
            return everything, "assumption: every skill installed (--assume-installed all)"
        if value == "none":
            return set(), "assumption: no skill installed (--assume-installed none)"
        if value.startswith("@"):
            try:
                text = Path(value[1:]).read_text(encoding="utf-8-sig")
            except OSError as problem:
                raise DirectorError(f"cannot read the installed list: {problem}")
            names = [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]
            label = f"assumption: the list in {Path(value[1:]).name}"
        else:
            names, label = [n.strip() for n in value.split(",") if n.strip()], "assumption: names given on the command line"
        unknown = sorted(set(names) - everything)
        if unknown:
            raise DirectorError(f"--assume-installed names unknown skills: {', '.join(unknown)}")
        return set(names), label
    if args.skills_dir:
        missing = [str(d) for d in args.skills_dir if not d.is_dir()]
        if missing:
            raise DirectorError(f"--skills-dir does not exist: {', '.join(missing)}")
        dirs, label = args.skills_dir, "the folders given with --skills-dir"
    else:
        dirs, label = lib.skill_dirs(args.project), "the personal and project skill folders on this machine"
    return {n for n, r in lib.scan(dirs).items() if r["ours"] and n in everything}, label


def make_plan(brief: dict, installed: set[str], source: str, max_loaded: int = DEFAULT_MAX_LOADED) -> dict:
    if max_loaded < 1:
        raise DirectorError("--max-loaded must be at least 1")
    catalogue = lib.by_name()
    workflow = lib.read_json(lib.REFERENCES / "workflow.json")
    rules = {r["skill"]: r["when"] for r in lib.read_json(lib.REFERENCES / "selection-rules.json")["rules"]}
    gates = {g["phase"]: g["checks"] for g in lib.read_json(lib.TEMPLATES / "quality-gates.json")["gates"]}
    known = facts(brief)
    done = set(brief.get("steps_done", []))
    include, exclude = set(brief.get("include", [])), set(brief.get("exclude", []))

    active, skipped = [], []
    for step in workflow["steps"]:
        if step["step"] in done:
            skipped.append({"step": step["step"], "title": step["title"], "reason": "marked done in the brief"})
        elif not holds(step["when"], known):
            skipped.append({"step": step["step"], "title": step["title"], "reason": "not needed for this brief"})
        else:
            active.append(step)

    selected = {}
    for name, condition in rules.items():
        applies = holds(condition, known) and any(name == s["primary"] or name in s["optional"] for s in active)
        if (applies or name in include) and name not in exclude:
            selected[name] = "included by the brief" if name in include and not applies else "rule"

    warnings = []
    for feature in known["features"]:
        users = [n for n, c in rules.items() if f'"feature:{feature}"' in json.dumps(c)]
        if users and not set(users) & set(selected):
            needs = "; ".join(f"{n} needs {condition_text(rules[n])}" for n in users)
            warnings.append(f"feature {feature!r} selected no skill: {needs}")
    if not brief["picture"]["modes"]:
        warnings.append("picture.modes is empty, so every picture step is skipped; name the picture source "
                        "unless there is none")
    if "live-footage" in brief["picture"]["modes"]:
        warnings.append("no specialist covers the shoot: have the footage in hand before step 19, with talent and "
                        "location releases in the ledger")
    if brief["audio"]["music"] == "generate" and any(s["step"] == 14 for s in active):
        warnings.append("no specialist composes music: bring the generated track to step 14 yourself, and record the "
                        "generator's licence terms in the ledger")
    if brief["audio"]["voiceover"] and known["copy"]:
        warnings.append("no specialist records or synthesises the final voice: time a scratch read at step 08, record "
                        "the final read before animation is timed to it (step 19), and enter the performer's usage rights in the ledger")
    for name in sorted(exclude):
        if holds(rules[name], known):
            warnings.append(f"{name} is excluded although the brief calls for it: {catalogue[name]['fallback']}")

    phases = []
    for phase in workflow["phases"]:
        steps, needed = [], []
        for step in active:
            if not phase["first"] <= step["step"] <= phase["last"]:
                continue
            skills = [n for n in (step["primary"], *step["optional"]) if n in selected or n == lib.HUB]
            steps.append({"step": step["step"], "title": step["title"], "lead": skills[0] if skills else None,
                          "support": skills[1:], "inputs": step["inputs"], "outputs": step["outputs"],
                          "exit_check": step["exit_check"]})
            needed += [n for n in skills if n != lib.HUB and n not in needed]
        # An included skill whose steps are all inactive is loaded with the phase of its first step.
        for name in sorted(include):
            first = catalogue[name]["steps"][0]
            if not catalogue_is_active(catalogue[name], active) and phase["first"] <= first <= phase["last"]:
                needed.append(name)
        if not steps and not needed:
            continue
        batches = [needed[i:i + max_loaded] for i in range(0, len(needed), max_loaded)]
        checks = []
        for gate in gates.get(phase["id"], []):
            if gate["step"] not in {s["step"] for s in steps}:
                continue
            name = gate["evidence_skill"]
            if gate.get("evidence_command"):
                by = gate["evidence_command"]
            elif name and name in selected and name in installed:
                by = name
            elif name and name in selected:
                by = f"by hand ({name} is not installed)"
            else:
                by = "by hand"
            checks.append({"check": gate["check"], "evidence": by})
        phases.append({"id": phase["id"], "name": phase["name"], "batches": batches, "steps": steps, "gate": checks})

    leads = {n: [s["step"] for p in phases for s in p["steps"] if s["lead"] == n] for n in selected}
    evidence = {g["evidence_skill"] for checks in gates.values() for g in checks
                if any(s["step"] == g["step"] for s in active)}

    def priority(name):
        """Install order: skills that lead a step, then gate evidence, then support."""
        return (not leads[name], name not in evidence, catalogue[name]["number"])

    missing = [{"skill": n, "leads": leads[n], "steps": [s for s in catalogue[n]["steps"] if any(a["step"] == s for a in active)],
                "lost": catalogue[n]["lost_without"], "fallback": catalogue[n]["fallback"],
                "install": lib.install_hint(n)}
               for n in sorted(selected, key=priority) if n not in installed]
    tools: dict[str, list[str]] = {}
    for name in selected:
        tools.setdefault("python", []).append(name)
        for tool, need in catalogue[name]["tools"].items():
            if need == "required":
                tools.setdefault(tool, []).append(name)
    return {
        "schema": "production-plan/1", "project": brief["project"], "kind": brief["kind"],
        "duration_seconds": brief["duration_seconds"], "deliverables": brief["deliverables"],
        "max_loaded": max_loaded, "installed_source": source,
        "skills": [{"name": n, "installed": n in installed, "selected_by": selected[n]}
                   for n in sorted(selected, key=lambda n: catalogue[n]["number"])],
        "required_tools": {t: sorted(v) for t, v in sorted(tools.items())},
        "phases": phases, "missing": missing, "skipped_steps": skipped, "warnings": warnings,
    }


def catalogue_is_active(entry: dict, active: list[dict]) -> bool:
    return any(s["step"] in entry["steps"] for s in active)


def markdown(plan: dict) -> str:
    out = [f"# Production plan: {plan['project']['name']}", "",
           f"{plan['kind']}, {plan['duration_seconds']:g} s. Deliverables: "
           + "; ".join(f"{d['name']} {d['aspect']} {d['duration_seconds']:g} s" for d in plan["deliverables"]) + ".", "",
           f"{len(plan['skills'])} specialist skills selected, at most {plan['max_loaded']} loaded at once. "
           f"{len(plan['missing'])} missing. Installed state taken from {plan['installed_source']}.", ""]
    if plan["warnings"]:
        out += ["## Warnings", ""] + [f"- {w}" for w in plan["warnings"]] + [""]
    out += ["## Skills", "", "| Skill | Installed | Selected by |", "|---|---|---|"]
    out += [f"| {s['name']} | {'yes' if s['installed'] else 'no'} | {s['selected_by']} |" for s in plan["skills"]]
    out += ["", "Required tools: " + ", ".join(plan["required_tools"] or ["none"]) + ".", ""]
    if plan["missing"]:
        out += ["## Missing skills", "",
                "In order of consequence: skills that lead a step, then gate evidence, then support. To install all of "
                "them, run the director's `scripts/collection.py` (add `--dry-run` first):", "",
                "```bash", "python scripts/collection.py install " + " ".join(m["skill"] for m in plan["missing"]),
                "```", ""]
        for m in plan["missing"]:
            out += [f"### {m['skill']}", "",
                    f"- Affects steps: {', '.join(f'{s:02d}' for s in m['steps']) or 'none active'}"
                    + (f"; leads {', '.join(f'{s:02d}' for s in m['leads'])}" if m["leads"] else ""),
                    f"- Lost: {m['lost']}", f"- Fallback: {m['fallback']}", f"- Install: `{m['install']}`", ""]
    for phase in plan["phases"]:
        out += [f"## Phase: {phase['name']}", ""]
        for index, batch in enumerate(phase["batches"], 1):
            label = f"Load {index} of {len(phase['batches'])}" if len(phase["batches"]) > 1 else "Load"
            absent = {m["skill"] for m in plan["missing"]}
            out.append(f"- {label}: " + ", ".join(f"{n} (missing)" if n in absent else f"/{n}" for n in batch))
        if not phase["batches"]:
            out.append("- Load: no specialist; do these steps directly.")
        out.append("")
        for s in phase["steps"]:
            who = ", ".join([s["lead"], *s["support"]]) if s["lead"] else "no specialist selected"
            out += [f"- [ ] **{s['step']:02d} {s['title']}** ({who})",
                    f"  - In: {'; '.join(s['inputs'])}. Out: {'; '.join(s['outputs'])}.",
                    f"  - Exit check: {s['exit_check']}."]
        if phase["gate"]:
            out += ["", "Gate before the next phase:", ""]
            out += [f"- [ ] {c['check']} - evidence: {c['evidence']}" for c in phase["gate"]]
        out.append("")
    if plan["skipped_steps"]:
        out += ["## Skipped steps", ""]
        out += [f"- {s['step']:02d} {s['title']}: {s['reason']}" for s in plan["skipped_steps"]]
        out.append("")
    return "\n".join(out)


def keep_previous(folder: Path, plan: dict) -> str:
    """Move an earlier plan (with its ticked boxes) aside and say which skills changed."""
    page, data = folder / "plan.md", folder / "plan.json"
    if not page.is_file() or page.read_text(encoding="utf-8") == markdown(plan):
        return ""
    number = 1
    while (folder / f"plan.{number}.md").exists():
        number += 1
    page.replace(folder / f"plan.{number}.md")
    note = f"previous plan kept as plan.{number}.md"
    try:
        old = {s["name"] for s in lib.read_json(data)["skills"]}
    except (DirectorError, KeyError, TypeError):
        return note
    new = {s["name"] for s in plan["skills"]}
    return (f"{note}; skills added: {', '.join(sorted(new - old)) or 'none'}; "
            f"removed: {', '.join(sorted(old - new)) or 'none'}")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0],
                                     epilog="Brief format: templates/brief.schema.json.")
    parser.add_argument("brief", type=Path, help="production brief JSON (see templates/production-brief.json)")
    parser.add_argument("--out", type=Path, help="folder to write plan.json and plan.md into")
    parser.add_argument("--format", choices=("md", "json"), default="md", help="what to print without --out")
    parser.add_argument("--max-loaded", type=int, default=DEFAULT_MAX_LOADED,
                        help="specialist skills loaded at once (default %(default)s)")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="project folder whose skills to include")
    parser.add_argument("--skills-dir", type=Path, action="append",
                        help="look for installed skills here instead; repeatable")
    parser.add_argument("--assume-installed", metavar="all|none|a,b|@file",
                        help="do not look on disk; use this list")
    parser.add_argument("--check-only", action="store_true", help="validate the brief and exit")
    args = parser.parse_args(argv)
    try:
        brief = lib.read_json(args.brief)
        problems = validate_brief(brief)
        if problems:
            for line in problems:
                print(f"error: {line}", file=sys.stderr)
            return 2
        if args.check_only:
            print("brief is valid")
            return 0
        installed, source = installed_names(args)
        plan = make_plan(brief, installed, source, args.max_loaded)
    except DirectorError as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 2
    if args.out:
        args.out.mkdir(parents=True, exist_ok=True)
        changes = keep_previous(args.out, plan)
        (args.out / "plan.json").write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8", newline="\n")
        (args.out / "plan.md").write_text(markdown(plan), encoding="utf-8", newline="\n")
        print(f"{len(plan['skills'])} skills, {len(plan['missing'])} missing, {len(plan['phases'])} phases -> "
              f"{(args.out / 'plan.md').as_posix()}")
        if changes:
            print(changes)
    else:
        print(json.dumps(plan, indent=2) if args.format == "json" else markdown(plan))
    return 0


if __name__ == "__main__":
    sys.exit(main())
