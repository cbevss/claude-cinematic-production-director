#!/usr/bin/env python3
"""Request every repository URL in the catalogue and report the unreachable ones. Needs the network.

    python check_links.py
    python check_links.py --only audio-mastering,ffmpeg-production --timeout 30

Exit codes: 0 every address answered 200, 1 at least one did not, 2 invalid arguments.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import sys
import urllib.error
import urllib.request

import directorlib as lib


def fetch_status(url: str, timeout: float) -> str:
    request = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "link-check"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return str(response.status)
    except urllib.error.HTTPError as problem:
        return str(problem.code)
    except (urllib.error.URLError, OSError) as problem:
        return f"unreachable ({getattr(problem, 'reason', problem)})"


def check(names: list[str], timeout: float, fetch=fetch_status) -> list[dict]:
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        states = pool.map(lambda n: fetch(lib.repo_url(n), timeout), names)
        return [{"name": n, "url": lib.repo_url(n), "status": s} for n, s in zip(names, states)]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--only", help="comma-separated skill names")
    parser.add_argument("--timeout", type=float, default=20)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    known = [s["name"] for s in lib.catalogue()] + [lib.HUB]
    names = [n.strip() for n in args.only.split(",")] if args.only else known
    unknown = sorted(set(names) - set(known))
    if unknown:
        parser.error(f"unknown skill(s): {', '.join(unknown)}")
    results = check(names, args.timeout)
    bad = [r for r in results if r["status"] != "200"]
    if args.json:
        print(json.dumps(results, indent=2))
    else:
        for r in bad:
            print(f"UNREACHABLE  {r['name']}: {r['status']}  {r['url']}")
        print(f"{len(results) - len(bad)} of {len(results)} repository addresses answered 200")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
