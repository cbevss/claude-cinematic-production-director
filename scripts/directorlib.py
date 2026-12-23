"""Shared data loading, frontmatter parsing and skill discovery. Standard library only."""
from __future__ import annotations

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REFERENCES = ROOT / "references"
TEMPLATES = ROOT / "templates"
OWNER = "cbevss"
COLLECTION = "cinematic-production-skills"
HUB = "cinematic-production-director"


class DirectorError(Exception):
    """A problem the user can fix; the message says how."""


def read_json(path: Path) -> dict:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        raise DirectorError(f"file not found: {path}")
    except json.JSONDecodeError as problem:
        raise DirectorError(f"{path}: not valid JSON ({problem})")


def catalogue() -> list[dict]:
    return read_json(REFERENCES / "catalogue.json")["skills"]


def by_name() -> dict[str, dict]:
    return {entry["name"]: entry for entry in catalogue()}


def repo_url(name: str) -> str:
    return f"https://github.com/{OWNER}/claude-{name}"


def install_hint(name: str, scope: str = "user") -> str:
    flag = " --global" if scope == "user" else ""
    return f"npx skills add {OWNER}/claude-{name} --agent claude-code{flag} --yes"


def frontmatter(path: Path) -> dict:
    """Read the flat `key: value` frontmatter (one nested mapping) used by this collection.

    Raises ValueError when the block is missing or cannot be read.
    """
    text = Path(path).read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    match = re.match(r"---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not match:
        raise ValueError("no frontmatter block between --- lines")
    data: dict = {}
    parent = None
    for number, raw in enumerate(match.group(1).split("\n"), 2):
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        indented = raw[0] in " \t"
        key, separator, value = raw.strip().partition(":")
        if not separator or not re.fullmatch(r"[A-Za-z0-9_-]+", key):
            if indented and parent is None:
                continue  # continuation lines of a block scalar in a skill we did not write
            raise ValueError(f"line {number}: expected 'key: value'")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1].replace('\\"', '"') if value[0] == '"' else value[1:-1].replace("''", "'")
        if not indented:
            parent = None
            if value == "":
                data[key], parent = {}, key
            else:
                data[key] = value
        elif parent is not None:
            data[parent][key] = value
    return data


def user_skills_dir(environ=None) -> Path:
    environ = os.environ if environ is None else environ
    base = environ.get("CLAUDE_CONFIG_DIR")
    return (Path(base) if base else Path.home() / ".claude") / "skills"


def project_skills_dirs(start: Path) -> list[Path]:
    """.claude/skills in `start` and its parents, stopping at the repository root or the home folder."""
    found = []
    home = Path.home().resolve()
    for folder in (start.resolve(), *start.resolve().parents):
        if folder == home:
            break
        candidate = folder / ".claude" / "skills"
        if candidate.is_dir():
            found.append(candidate)
        if (folder / ".git").exists():
            break
    return found


def skill_dirs(start: Path, environ=None) -> list[Path]:
    """Personal first: Claude Code gives a personal skill precedence over a project skill of the same name."""
    return [user_skills_dir(environ), *project_skills_dirs(start)]


def scan(dirs: list[Path]) -> dict[str, dict]:
    """Every folder with a SKILL.md, first directory wins. Keys are folder names."""
    found: dict[str, dict] = {}
    for root in dirs:
        if not root.is_dir():
            continue
        for folder in sorted(root.iterdir()):
            skill = folder / "SKILL.md"
            if folder.name in found or not skill.is_file():
                continue
            record = {"path": folder, "version": None, "ours": False, "error": None}
            try:
                meta = frontmatter(skill)
                extra = meta.get("metadata") or {}
                record["version"] = extra.get("version")
                record["ours"] = extra.get("collection") == COLLECTION and meta.get("name") == folder.name
            except (OSError, ValueError, UnicodeDecodeError) as problem:
                record["error"] = str(problem)
            found[folder.name] = record
    return found


def schema_errors(value, schema: dict, path: str = "brief") -> list[str]:
    """Check the subset of JSON Schema that templates/brief.schema.json uses."""
    kinds = {"object": dict, "array": list, "string": str, "boolean": bool, "number": (int, float), "integer": int}
    kind = schema.get("type")
    if kind and (not isinstance(value, kinds[kind]) or (kind != "boolean" and isinstance(value, bool))):
        return [f"{path}: expected {kind}, got {type(value).__name__}"]
    problems = []
    if "enum" in schema and value not in schema["enum"]:
        problems.append(f"{path}: {value!r} is not one of {schema['enum']}")
    if "minimum" in schema and value < schema["minimum"]:
        problems.append(f"{path}: {value} is below {schema['minimum']}")
    if "maximum" in schema and value > schema["maximum"]:
        problems.append(f"{path}: {value} is above {schema['maximum']}")
    if "exclusiveMinimum" in schema and value <= schema["exclusiveMinimum"]:
        problems.append(f"{path}: {value} must be greater than {schema['exclusiveMinimum']}")
    if "pattern" in schema and not re.search(schema["pattern"], value):
        problems.append(f"{path}: {value!r} does not match {schema['pattern']}")
    if kind == "object":
        properties = schema.get("properties", {})
        problems += [f"{path}: missing {key!r}" for key in schema.get("required", []) if key not in value]
        for key, item in value.items():
            if key in properties:
                problems += schema_errors(item, properties[key], f"{path}.{key}")
            elif schema.get("additionalProperties") is False:
                problems.append(f"{path}: unknown key {key!r}")
    if kind == "array":
        if len(value) < schema.get("minItems", 0):
            problems.append(f"{path}: needs at least {schema['minItems']} item(s)")
        for index, item in enumerate(value):
            problems += schema_errors(item, schema.get("items", {}), f"{path}[{index}]")
    return problems
