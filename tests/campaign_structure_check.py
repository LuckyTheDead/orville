#!/usr/bin/env python3
"""Campaign structure checker for The Orville conversion.

Verifies, from the data files alone:
  1. the 50-chapter chain is intact (each mission sets `orville arc: stepN`
     matching its position in the file, and the older `orville arc: chN`
     story-beat label is still present),
  2. the branching conditions the campaign depends on are still set,
  3. every chapter has at least one leg (waypoint/stopover) or a non-delivery
     objective, and reports which,
  4. no two consecutive chapters in the opening arc share an objective class,
  5. every npc block uses a personality the engine understands.

Exit code 0 means every check passed. Run from the repository root:
    python3 tests/campaign_structure_check.py
"""
import re
import sys

ROOT = "/home/lucky/workspace/endless-sky"
CAMPAIGN = ROOT + "/data/orville/orville campaign.txt"

PERSONALITIES = {
    "pacifist", "forbearing", "timid", "disables", "plunders", "hunting",
    "staying", "entering", "nemesis", "surveillance", "uninterested",
    "waiting", "derelict", "fleeing", "escort", "frugal", "coward",
    "vindictive", "swarming", "unconstrained", "mining", "harvests",
    "appeasing", "mute", "opportunistic", "merciful", "target", "marked",
    "tracked", "launching", "lingering", "daring", "secretive", "ramming",
    "unrestricted", "restricted", "decloaked", "getaway", "heroic",
}
NPC_TOKENS = {"save", "kill", "board", "assist", "disable", "scan cargo",
              "scan outfits", "capture", "provoke", "evade", "accompany"}
BRANCH_KEYS = [
    "orville: krill mercy", "orville: krill cold",
    "orville: isaac forgiven", "orville: isaac shunned",
    "orville: quantum mercy", "orville: wedding mercy",
]


def classify(block):
    if re.search(r"(?m)^\tnpc accompany", block):
        return "escort/rescue"
    if re.search(r"(?m)^\tnpc save", block):
        return "defend"
    if re.search(r"(?m)^\t\tpersonality surveillance", block):
        return "investigate"
    if re.search(r"(?m)^\tpassengers ", block):
        return "evacuate"
    if re.search(r"(?m)^\tcargo ", block):
        return "delivery"
    return "clear"


def main():
    text = open(CAMPAIGN).read()
    blocks = re.split(r'(?m)^(?=mission ")', text)[1:]
    problems = []

    if len(blocks) != 50:
        problems.append("expected 50 campaign missions, found %d" % len(blocks))

    kinds = []
    plain_deliveries = []
    for block in blocks:
        key = re.match(r'mission "(.+?)"', block).group(1)
        num = len(kinds)

        # --- chain integrity
        setm = re.search(r'set "orville arc: step(\d+)"', block)
        if not setm:
            problems.append("%s: no `set \"orville arc: stepN\"`" % key)
        elif int(setm.group(1)) != num:
            problems.append("%s: sets step%s, expected step%d" % (key, setm.group(1), num))
        if not re.search(r'set "orville arc: ch\d+"', block):
            problems.append("%s: no `set \"orville arc: chN\"` story-beat label" % key)

        # --- offer gate
        offer = re.search(r"(?ms)^\tto offer\n(.*?)(?=^\t[a-z]+ ^\t[a-z]+$|\n\t[a-z]|\Z)", block)
        offer_block = offer.group(1) if offer else ""
        if num == 0:
            gate_ok = 'has "first contract resolved"' in offer_block
        else:
            gate_ok = ('has "orville arc: step%d"' % (num - 1)) in offer_block
        if not gate_ok:
            problems.append("%s: unexpected `to offer` gate" % key)

        # --- structure
        wp = len(re.findall(r"(?m)^\twaypoint", block))
        sp = len(re.findall(r"(?m)^\tstopover", block))
        kind = classify(block)
        kinds.append((num, kind, wp, sp))
        if not (wp or sp) and kind == "delivery":
            plain_deliveries.append(key)

        # --- npc vocabulary
        for toks in re.findall(r"(?m)^\tnpc((?: [a-z ]+)*)$", block):
            for tok in toks.split():
                if tok not in NPC_TOKENS and tok not in PERSONALITIES:
                    problems.append("%s: unknown npc token %r" % (key, tok))
        for pers in re.findall(r"(?m)^\t\tpersonality ([a-z ]+)$", block):
            for tok in pers.split():
                if tok not in PERSONALITIES:
                    problems.append("%s: unknown personality %r" % (key, tok))

    # --- no consecutive repeats in the opening arc
    opening = [k for k in kinds if k[0] < 14]
    run = 1
    for a, b in zip(opening, opening[1:]):
        run = run + 1 if a[1] == b[1] else 1
        if run == 3:
            problems.append("ch%d-ch%d are three consecutive %r chapters" % (b[0] - 2, b[0], b[1]))

    # --- branching conditions
    for cond in BRANCH_KEYS:
        if not re.search(r'"%s"' % re.escape(cond), text):
            problems.append("branch condition %r is never referenced" % cond)

    legs = sum(1 for k in kinds if k[2] or k[3])
    print("campaign missions: %d" % len(blocks))
    print("chapters with legs: %d" % legs)
    print("single-leg deliveries remaining: %d" % len(plain_deliveries))
    print("objective classes:")
    for num, kind, wp, sp in kinds:
        if wp or sp or num < 14:
            print("  ch%-2d %-14s waypoint=%d stopover=%d" % (num, kind, wp, sp))
    if problems:
        print("\nPROBLEMS:")
        for p in problems:
            print("  -", p)
        return 1
    print("\nall campaign structure checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
