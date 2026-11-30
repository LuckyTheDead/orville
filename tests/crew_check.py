#!/usr/bin/env python3
"""Shipboard roster data checker for The Orville conversion.

The starting roster is seeded in code (Crew.cpp, OrvilleCrew()) rather than in
data/starts.txt, so this checks that table and the contracts the rest of the mod
relies on:
  1. every department head uses one of the six known departments,
  2. names are unique and non-empty,
  3. skills are inside the 1..5 range the roster UI renders,
  4. all six departments are represented, so no department condition is dead.

Exit code 0 means every check passed. Run from the repository root:
    python3 tests/crew_check.py
"""
import os
import re
import sys

ROOT = "/home/lucky/workspace/endless-sky"
CREW_CPP = ROOT + "/source/Crew.cpp"
ROLES = {"Command", "Operations", "Science", "Engineering", "Medical", "Security"}


def main():
    text = open(CREW_CPP).read()
    block = re.search(r"(?ms)^list<CrewMember> OrvilleCrew\(\)\n\{\n(.*?)^\}\n", text)
    if not block:
        print("OrvilleCrew() table not found")
        return 1

    entries = re.findall(
        r'\{"([^"]+)",\s*\{CrewRole::(\w+),\s*(\d+)\}\}', block.group(1))
    problems = []
    seen = set()
    roles = set()
    for name, role, skill in entries:
        if not name.strip():
            problems.append("a department head has no name")
        elif name in seen:
            problems.append("duplicate crew name %r" % name)
        seen.add(name)
        if role not in ROLES:
            problems.append("%s: unknown department %r" % (name, role))
        roles.add(role)
        if not 1 <= int(skill) <= 5:
            problems.append("%s: skill %s outside 1..5" % (name, skill))

    missing = ROLES - roles
    if missing:
        problems.append("no department head for: %s" % ", ".join(sorted(missing)))

    print("department heads: %d" % len(entries))
    for name, role, skill in entries:
        print("  %-16s %-12s skill %s" % (name, role, skill))
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print("  -", p)
        return 1
    print("\nall crew data checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
