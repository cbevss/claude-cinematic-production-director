#!/usr/bin/env python3
"""Record a delivery folder (sizes and SHA-256) and verify it later or at the other end.

    python delivery_manifest.py build delivery/ --project "Name" --require deliverables,sources,licences
    python delivery_manifest.py verify delivery/

The role of a file is its top folder when that is deliverables, sources, licences or reports.
Exit codes: 0 ok, 1 a required role is empty or the folder does not match, 2 invalid input.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

import directorlib as lib
from directorlib import DirectorError

NAME = "delivery-manifest.json"
ROLES = ("deliverables", "sources", "licences", "reports")
IGNORED = {".DS_Store", "Thumbs.db", "desktop.ini"}


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            value.update(block)
    return value.hexdigest()


def inventory(folder: Path) -> list[dict]:
    rows = []
    for path in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        relative = path.relative_to(folder).as_posix()
        if not path.is_file() or path.name in IGNORED or relative == NAME:
            continue
        top = relative.split("/")[0]
        rows.append({"path": relative, "role": top if "/" in relative and top in ROLES else "other",
                     "bytes": path.stat().st_size, "sha256": digest(path)})
    return rows


def compare(recorded: list[dict], actual: list[dict]) -> list[str]:
    before = {r["path"]: r for r in recorded}
    now = {r["path"]: r for r in actual}
    problems = [f"missing: {p}" for p in sorted(before.keys() - now.keys())]
    problems += [f"not in the manifest: {p}" for p in sorted(now.keys() - before.keys())]
    problems += [f"changed: {p}" for p in sorted(before.keys() & now.keys()) if before[p]["sha256"] != now[p]["sha256"]]
    return problems


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("action", choices=("build", "verify"))
    parser.add_argument("folder", type=Path)
    parser.add_argument("--project", default="", help="project name to record (build)")
    parser.add_argument("--require", default="", help=f"roles that must have files (build): {','.join(ROLES)}")
    args = parser.parse_args(argv)
    try:
        if not args.folder.is_dir():
            raise DirectorError(f"not a folder: {args.folder}")
        target = args.folder / NAME
        if args.action == "build":
            required = [r for r in args.require.split(",") if r]
            unknown = sorted(set(required) - set(ROLES))
            if unknown:
                raise DirectorError(f"unknown role(s): {', '.join(unknown)}")
            rows = inventory(args.folder)
            empty = [r for r in required if not any(row["role"] == r for row in rows)]
            if empty or not rows:
                print(f"error: no files for: {', '.join(empty) or 'anything'}", file=sys.stderr)
                return 1
            document = {"schema": "delivery-manifest/1", "project": args.project, "files": rows}
            target.write_text(json.dumps(document, indent=2) + "\n", encoding="utf-8", newline="\n")
            print(f"{len(rows)} file(s) recorded in {NAME}")
            return 0
        problems = compare(lib.read_json(target).get("files", []), inventory(args.folder))
    except (DirectorError, OSError) as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 2
    for line in problems:
        print(line)
    print("delivery matches the manifest" if not problems else f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
