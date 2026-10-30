#!/usr/bin/env python3
"""Validate data/competitions.csv — the estate competition registry.

Schema gate: exact header, unique kebab-case slugs, enum membership, and
URL presence (empty URL allowed only for dormant rows). Stdlib only.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "competitions.csv"

HEADER = ["slug", "name", "url", "category", "identity", "cadence", "status", "priority", "notes"]
CATEGORIES = {"chess", "bot-game", "rl-sim", "algo", "golf", "ctf", "quant", "data", "science", "robotics", "academic", "hub", "dormant"}
IDENTITIES = {"handle", "kyc"}
STATUSES = {"todo", "active", "joined", "dormant"}
PRIORITIES = {"p1", "p2", "p3", ""}
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def main() -> int:
    errors: list[str] = []

    with CSV_PATH.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != HEADER:
            errors.append(f"header mismatch: {reader.fieldnames!r} != {HEADER!r}")
            print("\n".join(errors))
            return 1
        rows = list(reader)

    seen: dict[str, int] = {}
    counts: dict[str, int] = {}

    for lineno, row in enumerate(rows, start=2):
        slug = row["slug"].strip()
        where = f"line {lineno} ({slug or '???'})"

        if not SLUG_RE.match(slug):
            errors.append(f"{where}: bad slug {slug!r}")
        if slug in seen:
            errors.append(f"{where}: duplicate slug (first at line {seen[slug]})")
        seen.setdefault(slug, lineno)

        if row["category"] not in CATEGORIES:
            errors.append(f"{where}: bad category {row['category']!r}")
        if row["identity"] not in IDENTITIES:
            errors.append(f"{where}: bad identity {row['identity']!r}")
        if row["status"] not in STATUSES:
            errors.append(f"{where}: bad status {row['status']!r}")
        if row["priority"] not in PRIORITIES:
            errors.append(f"{where}: bad priority {row['priority']!r}")
        if not row["url"].startswith(("http://", "https://")) and row["status"] != "dormant":
            errors.append(f"{where}: non-dormant row needs an http(s) url, got {row['url']!r}")
        if row["status"] == "dormant" and row["priority"]:
            errors.append(f"{where}: dormant row must have empty priority")
        if not row["cadence"].strip():
            errors.append(f"{where}: empty cadence")
        if not row["name"].strip():
            errors.append(f"{where}: empty name")

        counts[row["status"]] = counts.get(row["status"], 0) + 1
        counts["cat:" + row["category"]] = counts.get("cat:" + row["category"], 0) + 1

    if errors:
        print(f"FAIL — {len(errors)} error(s):")
        print("\n".join(f"  - {e}" for e in errors))
        return 1

    print(f"OK — {len(rows)} competitions validated")
    for key in ("todo", "active", "joined", "dormant"):
        print(f"  {key:8} {counts.get(key, 0)}")
    chess = counts.get("cat:chess", 0)
    p1 = sum(1 for r in rows if r["priority"] == "p1")
    print(f"  chess circuit: {chess} · priority-1: {p1}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
