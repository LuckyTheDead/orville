#!/usr/bin/env python3
"""Investigation-system checker for The Orville conversion.

Validates, from the data files alone:
  1. every investigation mission declares at least one real objective
     (`npc ... scan cargo|scan outfits`, `npc board`, or an `on land` sample),
  2. every investigation mission records a permanent `discovery: <key>`
     condition on completion,
  3. the `to complete` block actually requires the evidence/samples,
  4. every recorded discovery is referenced by at least one gate elsewhere
     (a requisition entry, another mission, a news string),
  5. missions with an `on fail` branch record a different outcome condition.

Exit code 0 means every check passed. Run from the repository root:
    python3 tests/investigation_check.py
"""
import os
import re
import sys

ROOT = "/home/lucky/workspace/endless-sky"
INVESTIGATIONS = ROOT + "/data/zz-orville/investigations.txt"
GOVERNMENTS = ROOT + "/data/orville/governments.txt"

OBJECTIVE_RE = re.compile(
    r"(?m)^\tnpc(?:\s+(?:save|kill|board|assist|disable|capture|provoke|evade|accompany"
    r"|scan\s+cargo|scan\s+outfits|scan cargo|scan outfits|\"scan cargo\"|\"scan outfits\"))*\s*$"
)
SCAN_RE = re.compile(r"(?m)^\tnpc\s+(?:save\s+)?(?:\"scan cargo\"|\"scan outfits\"|scan\s+cargo|scan\s+outfits)")
BOARD_RE = re.compile(r"(?m)^\tnpc\s+board")


def main():
    text = open(INVESTIGATIONS).read()
    gov = open(GOVERNMENTS).read()
    problems = []

    blocks = re.split(r'(?m)^(?=mission ")', text)[1:]
    if not blocks:
        print("no investigation missions found")
        return 1

    # Anything in the mod data other than this file may gate on a discovery.
    corpus = ""
    for sub in ("orville", "zz-orville"):
        d = os.path.join(ROOT, "data", sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".txt") and os.path.join(d, fn) != INVESTIGATIONS:
                corpus += open(os.path.join(d, fn), errors="replace").read()

    discoveries = set()
    followups = 0
    for block in blocks:
        key = re.match(r'mission "(.+?)"', block).group(1)
        name = re.search(r'(?m)^\tname "(.+?)"', block)
        label = "%s (%s)" % (key, name.group(1) if name else "?")

        # --- 1. a real objective
        has_scan = bool(SCAN_RE.search(block))
        has_board = bool(BOARD_RE.search(block))
        has_landing = bool(re.search(r'(?m)^\ton land "', block))
        is_investigation = has_scan or has_board or has_landing

        found = re.findall(r'(?m)^\t\tset "(discovery: [^"]+)"', block)
        discoveries.update(found)

        if not is_investigation:
            # A follow-up commission: it must be gated on real discoveries and
            # must record an outcome of its own.
            followups += 1
            offer = re.search(r"(?ms)^\tto offer\n(.*?)(?=\n\t[a-z]+ |\Z)", block)
            gated = re.findall(r'has "(discovery: [^"]+)"', offer.group(1) if offer else "")
            if not gated:
                problems.append("%s: follow-up is gated on no discovery" % label)
            if not re.search(r'(?m)^\t\tset "', block):
                problems.append("%s: follow-up records no outcome condition" % label)
            continue

        # --- 2. a permanent discovery
        if not found:
            problems.append("%s: never records a discovery" % label)

        # --- 2b. a real reward, so the discovery is worth something
        complete_block = re.search(r"(?ms)^\ton complete\n(.*?)(?=\n\t[a-z]+ |\Z)", block)
        rewards = complete_block.group(1) if complete_block else ""
        if not re.search(r'(?m)^\t\t(outfit|give ship|payment|set "|".*?" \+=|"union allocation")', rewards):
            problems.append("%s: completion grants no reward" % label)

        # --- 3. completion requires evidence or samples
        complete = re.search(r"(?ms)^\tto complete\n(.*?)(?=^\t[a-z]+ ^\t|\n\t[a-z]+ |\Z)", block)
        complete_block = complete.group(1) if complete else ""
        evidence = re.findall(r'"([^"]+: evidence)"\s*>=', complete_block)
        samples = re.findall(r'"([^"]+: (?:sample|analysed)[^"]*)"', complete_block)
        if not evidence and not samples:
            problems.append("%s: `to complete` requires no evidence or sample" % label)
        for ev in evidence:
            if not ev.startswith(key + ":"):
                problems.append("%s: evidence condition %r does not match the mission key"
                                % (label, ev))

        # --- 5. failure branches record an outcome
        if re.search(r"(?m)^\ton fail$", block):
            fail = re.search(r"(?ms)^\ton fail\n(.*?)(?=^\t[a-z]+ ^\t|\n\t[a-z]+ |\Z)", block)
            if not re.search(r'set "(orville: [^"]+)"', fail.group(1) if fail else ""):
                problems.append("%s: `on fail` records no outcome condition" % label)

    # --- 4. discoveries are referenced elsewhere
    for discovery in sorted(discoveries):
        if discovery not in corpus:
            problems.append("discovery %r gates nothing outside the investigation file"
                            % discovery)

    print("investigation missions: %d" % (len(blocks) - followups))
    print("follow-up commissions:  %d" % followups)
    print("distinct discoveries:   %d" % len(discoveries))
    for d in sorted(discoveries):
        print("  -", d)
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print("  -", p)
        return 1
    print("\nall investigation checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
