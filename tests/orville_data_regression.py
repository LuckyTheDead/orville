#!/usr/bin/env python3
"""Focused regressions for Orville mission flow, routing, and display names."""
from pathlib import Path
import collections
from difflib import SequenceMatcher
import math
import re
import shlex
import unittest

ROOT = Path(__file__).resolve().parents[1]
CANON_PLANETS = {
    "Earth", "Moclus", "Xelaya", "Kaylon", "Calivon", "Retepsia", "Navidia",
    "Them", "Lak'vai", "Epsilon 2", "Kastra 4", "Tarazed 3", "Anhkana",
    "Midgard Prime", "Union Point", "Sanctuary", "Dorahl", "Chak'tal", "Alibar",
    # The Sol system's own bodies are canon in this setting and deliberately
    # display under their real names. They must not be read as "unnamed"
    # merely because the player-facing value equals the engine key -- that
    # equation is exactly what a bulk rename pass used to overwrite them.
    "Luna", "Mars", "Jupiter",
}


def indent(line: str) -> int:
    return len(line) - len(line.lstrip("\t"))


def apply_root_link_directive(links, tokens):
    """Model UniverseObjects' bidirectional root-level link/unlink directives."""
    if len(tokens) < 3 or tokens[0] not in {"link", "unlink"}:
        return
    source, target = tokens[1:3]
    if tokens[0] == "link":
        links.setdefault(source, set()).add(target)
        links.setdefault(target, set()).add(source)
    else:
        links.get(source, set()).discard(target)
        links.get(target, set()).discard(source)


def effective_system_links():
    """Apply system link and add-link directives in data-file load order."""
    links = {}
    for path in sorted((ROOT / "data").rglob("*.txt")):
        active_system = None
        cleared_links = False
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            level = indent(raw)
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            if level == 0:
                active_system = tokens[1] if tokens[0] == "system" and len(tokens) > 1 else None
                cleared_links = False
                if active_system is not None:
                    links.setdefault(active_system, set())
                else:
                    apply_root_link_directive(links, tokens)
            elif level == 1 and active_system is not None:
                if tokens[0] == "link" and len(tokens) > 1:
                    if not cleared_links:
                        links[active_system].clear()
                        cleared_links = True
                    links[active_system].add(tokens[1])
                elif tokens[:2] == ["add", "link"] and len(tokens) > 2:
                    links[active_system].add(tokens[2])
                elif tokens[:2] == ["remove", "link"] and len(tokens) > 2:
                    links[active_system].discard(tokens[2])
    return links


def effective_system_positions():
    """Read the final positions of system keys from sorted data files."""
    positions = {}
    for path in sorted((ROOT / "data").rglob("*.txt")):
        active_system = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            level = indent(raw)
            if level == 0:
                active_system = tokens[1] if tokens[0] == "system" and len(tokens) > 1 else None
            elif level == 1 and active_system is not None and tokens[0] == "pos" and len(tokens) > 2:
                try:
                    positions[active_system] = (float(tokens[1]), float(tokens[2]))
                except ValueError:
                    continue
    return positions


def mod_link_asymmetries(links, mod_systems):
    """Return every one-way edge touching a mod-defined system."""
    return sorted(
        (source, target)
        for source, targets in links.items()
        for target in targets
        if (source in mod_systems or target in mod_systems)
        and source not in links.get(target, set())
    )


def mod_link_distance_violations(links, positions, mod_systems, maximum=100.0):
    """Return out-of-range links touching mod systems, including stock endpoints."""
    edges = {
        tuple(sorted((source, target)))
        for source in mod_systems
        for target in links.get(source, set())
    }
    violations = []
    for source, target in sorted(edges):
        if source not in positions or target not in positions:
            violations.append(f"{source} <-> {target}: missing system position")
            continue
        distance = math.dist(positions[source], positions[target])
        if distance > maximum:
            violations.append(f"{source} <-> {target}: {distance:.2f}")
    return violations


def effective_display_names(kind: str):
    """Read final display-name fallbacks for a top-level data object type."""
    names = {}
    for path in sorted((ROOT / "data").rglob("*.txt")):
        active = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            level = indent(raw)
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            if level == 0:
                active = tokens[1] if tokens[0] == kind and len(tokens) > 1 else None
                if active is not None:
                    names.setdefault(active, active)
            elif level == 1 and active is not None and tokens[0] == "display name" and len(tokens) > 1:
                names[active] = tokens[1]
    return names


def effective_allocations():
    """Map each government key to the exchange/allocation resources it declares.

    A government's `economy` block is replaced wholesale by the last file that
    defines one (Government.cpp:160), so the last `allocation name` wins -- which
    is exactly the merge the engine performs.
    """
    allocations = {}
    for path in sorted((ROOT / "data").rglob("*.txt")):
        active = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            level = indent(raw)
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            if level == 0:
                active = tokens[1] if tokens[0] == "government" and len(tokens) > 1 else None
                if active is not None:
                    allocations.setdefault(active, set())
            elif level >= 2 and active is not None and tokens[0] == "allocation" and len(tokens) > 2 \
                    and tokens[1] == "name":
                allocations[active].add(tokens[2])
    return allocations


def government_owners():
    """Count the systems and planets each government key is the government of.

    Both `system` and `planet` blocks may carry a `government` child; a planet
    without one inherits its system's. Only explicit declarations are counted
    here, which is enough to prove a key is reachable.
    """
    counts = collections.Counter()
    for path in sorted((ROOT / "data").rglob("*.txt")):
        active = None
        kind = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            level = indent(raw)
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            if level == 0:
                kind = tokens[0] if tokens[0] in ("system", "planet") and len(tokens) > 1 else None
                active = kind
            elif level == 1 and active is not None and tokens[0] == "government" and len(tokens) > 1:
                counts[tokens[1]] += 1
                active = None
    return counts


def effective_planet_wormhole_links():
    """Read final planet-to-wormhole assignments in data-file load order."""
    planet_wormholes = {}
    for path in sorted((ROOT / "data").rglob("*.txt")):
        active_planet = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            level = indent(raw)
            if level == 0:
                active_planet = tokens[1] if tokens[0] == "planet" and len(tokens) > 1 else None
            elif level == 1 and active_planet is not None and tokens[0] == "wormhole" and len(tokens) > 1:
                planet_wormholes[active_planet] = tokens[1]
    return planet_wormholes


def effective_planet_display_names():
    """Mirror Planet::DisplayName(), which delegates wormhole planets."""
    names = effective_display_names("planet")
    wormhole_names = effective_display_names("wormhole")
    for planet, wormhole in effective_planet_wormhole_links().items():
        names[planet] = wormhole_names.get(wormhole, wormhole)
    return names


def stock_definition_keys(path: Path, kind: str):
    keys = set()
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        text = raw.strip()
        if not text or text.startswith("#"):
            continue
        try:
            tokens = shlex.split(text, comments=True)
        except ValueError:
            continue
        if not raw.startswith("\t") and len(tokens) > 1 and tokens[0] == kind:
            keys.add(tokens[1])
    return keys


def effective_government_hails():
    """Resolve each government key's four hail states in data-file load order.

    Returns {key: {state: phrase name}} plus the effective `language` per key.
    A later block may clear a state with `remove <state>`; a bare
    `remove language` clears the language so the ship will actually hail.
    """
    hails = collections.defaultdict(dict)
    languages = {}
    active = None
    kind = None
    for path in sorted((ROOT / "data").rglob("*.txt")):
        if path.name.endswith(".backup"):
            continue
        active = None
        kind = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            level = indent(raw)
            if level == 0:
                kind = tokens[0]
                active = tokens[1] if kind == "government" and len(tokens) > 1 else None
                continue
            if level != 1 or not active or kind != "government":
                continue
            remove = tokens[0] == "remove"
            add = tokens[0] == "add"
            key = tokens[1] if (remove or add) else tokens[0]
            value = tokens[2] if (remove or add) and len(tokens) > 2 else (
                tokens[1] if not (remove or add) and len(tokens) > 1 else None)
            if key in HAIL_STATES or key in BRIBE_HAIL_STATES:
                if remove and value is None:
                    hails[active].pop(key, None)
                elif value:
                    hails[active][key] = value
            elif key == "language":
                if remove and value is None:
                    languages[active] = ""
                elif value:
                    languages[active] = value
    return hails, languages


def fleet_owning_governments():
    """Which government keys appear in a fleet block's `government` child.

    A key that puts ships in space is hailable even if it owns no world, so
    the hail-voice guards have to cover it too.
    """
    keys = set()
    for path in sorted((ROOT / "data").rglob("*.txt")):
        if path.name.endswith(".backup"):
            continue
        active = None
        kind = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            level = indent(raw)
            if level == 0:
                kind = tokens[0]
                active = tokens[1] if kind in ("fleet", "government") and len(tokens) > 1 else None
                continue
            if level == 1 and kind == "fleet" and active and tokens[0] == "government" and len(tokens) > 1:
                keys.add(tokens[1])
                active = None
    return keys


def effective_bribe_fractions():
    """Resolve each government key's `bribe` fraction in data-file load order.

    HailPanel::SetBribe() multiplies this by the fleet value; a zero fraction
    means the government cannot be bribed at all and the acceptance branch of
    HailPanel::KeyDown is unreachable for it.
    """
    fractions = {}
    active = None
    kind = None
    for path in sorted((ROOT / "data").rglob("*.txt")):
        if path.name.endswith(".backup"):
            continue
        active = None
        kind = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            text = raw.strip()
            if not text or text.startswith("#"):
                continue
            try:
                tokens = shlex.split(text, comments=True)
            except ValueError:
                continue
            if not tokens:
                continue
            level = indent(raw)
            if level == 0:
                kind = tokens[0]
                active = tokens[1] if kind == "government" and len(tokens) > 1 else None
                continue
            if level != 1 or not active or kind != "government":
                continue
            remove = tokens[0] == "remove"
            add = tokens[0] == "add"
            key = tokens[1] if (remove or add) else tokens[0]
            has_value = len(tokens) > (2 if (remove or add) else 1)
            value = tokens[2] if (remove or add) and has_value else (
                tokens[1] if not (remove or add) and has_value else None)
            if key != "bribe":
                continue
            if remove and value is None:
                fractions[active] = 0.
            elif value is not None:
                try:
                    fractions[active] = float(value)
                except ValueError:
                    pass
    return fractions


def phrase_source_files():
    """Map every phrase name to the data files that define it."""
    sources = collections.defaultdict(set)
    for path in sorted((ROOT / "data").rglob("*.txt")):
        if path.name.endswith(".backup"):
            continue
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if not raw.startswith("phrase "):
                continue
            try:
                tokens = shlex.split(raw.strip(), comments=True)
            except ValueError:
                continue
            if len(tokens) > 1:
                sources[tokens[1]].add(path)
    return sources


HAIL_STATES = (
    "friendly hail", "hostile hail",
    "friendly disabled hail", "hostile disabled hail",
)

BRIBE_HAIL_STATES = (
    "ship bribe acceptance hail", "ship bribe rejection hail",
    "planet bribe acceptance hail", "planet bribe rejection hail",
)

# Display names that are still stock Endless Sky words. A key showing one of
# these was never re-themed, so its stock hail voice is correct for what it is
# and the Orville-voice guards correctly skip it.
STOCK_DISPLAY_NAMES = {
    "???", "Aberrant", "Author", "Derelict", "Escort (Betraying)",
    "Hai (Unfettered)", "Heliarch", "Indigenous Lifeform", "Independent",
    "Korath", "Magic Asteroid", "Merchant", "Neutral", "Parrot", "Pirate",
    "Quarg", "Remnant", "Scar's Legion", "Syndicate", "Test Dummy",
    "Uninhabited", "Wormhole Alpha",
}


def mission_blocks(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith('mission "')]
    for n, start in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(lines)
        yield lines[start].split('"', 2)[1], lines[start:end]


def offer_recap(lines):
    """Return the narration line immediately before the first choice."""
    for index, line in enumerate(lines):
        if line.strip() != "choice":
            continue
        for previous in range(index - 1, -1, -1):
            candidate = lines[previous].strip()
            if candidate.startswith("`") and not candidate.startswith("`\t"):
                return candidate[1:-1]
            if candidate.startswith((
                    "label ", "action", "goto ", "branch ", "has ", "set ")):
                continue
            if candidate:
                break
        return None
    return None


class OrvilleDataRegression(unittest.TestCase):
    def test_diplomacy_mission_fields_stay_inside_each_mission(self):
        path = ROOT / "data/zz-orville/diplomacy missions.txt"
        root_headers = {
            "job", "to offer", "source", "destination", "on offer", "on visit",
            "on complete", "repeat", "deadline", "npc", "landing", "non-blocking",
        }
        root_prefixes = ("name ", "description ", "cargo ", "passengers ")
        for mission, block in mission_blocks(path):
            for line in block[1:]:
                text = line.strip()
                if not text or line.lstrip().startswith("#"):
                    continue
                is_root = text in root_headers or text.startswith(root_prefixes)
                expected_level = 1 if is_root else 2
                self.assertEqual(
                    indent(line), expected_level,
                    f"{mission}: wrong nesting for {text!r}",
                )

    def test_early_mission_distances_are_nested_in_destination_filters(self):
        path = ROOT / "data/zz-orville/early missions.txt"
        expected = {"Union Colonist Lift", "Union Relay Run"}
        seen = set()
        for name, block in mission_blocks(path):
            if name not in expected:
                continue
            section = None
            distances = []
            for line in block[1:]:
                if indent(line) == 1:
                    section = line.strip()
                elif line.strip().startswith("distance "):
                    distances.append((section, indent(line), line.strip()))
            self.assertEqual(len(distances), 1, f"{name}: expected one destination range")
            self.assertEqual(
                distances[0][:2], ("destination", 2),
                f"{name}: distance must be a child of destination",
            )
            seen.add(name)
        self.assertEqual(seen, expected)

    def test_job_briefs_keep_their_scenes_and_memorial_gate(self):
        """Job boards must stay declarative and the memorial must wait.

        The Union job boards still opened briefs on Carry/Get/Deliver and
        carried unicode em dashes in dialogue.  The memorial commission was
        also offered before the first Krill border raid whose dead it names.
        Keep the job prose scene-first, keep em dashes out of player-visible
        job text, and keep the memorial behind the raid that produced it.
        """
        files = (
            "data/orville/jobs.txt",
            "data/orville/encounters_storytelling.txt",
            "data/zz-orville/union jobs.txt",
            "data/zz-orville/early missions.txt",
            "data/zz-orville/investigations.txt",
            "data/zz-orville/diplomacy missions.txt",
        )
        verbs = {
            "take", "carry", "bring", "haul", "deliver", "survey",
            "recover", "escort", "transport",
        }
        commands = {
            "ask", "begin", "choose", "close", "decide", "end", "find",
            "fly", "follow", "get", "give", "go", "guard", "head", "hold",
            "keep", "land", "leave", "let", "make", "meet", "move", "open",
            "protect", "put", "reach", "read", "return", "send", "show",
            "speak", "stand", "stop", "tell", "turn", "wait", "watch",
        }
        order = re.compile(
            r"(?:^|[.!?;]\s+)(?:" + "|".join(sorted(verbs)) + r")\b"
            r"[^.]{0,140}<destination>",
            re.IGNORECASE,
        )
        imperative = re.compile(
            r"(?:^|[.!?;]\s+)(?:" + "|".join(sorted(verbs)) + r")\s+"
            r"(?:the|a|an|her|him|them|it|its|this|that|these|those|"
            r"my|our|your|their)\b",
            re.IGNORECASE,
        )
        em_dashes = []
        orders = []
        for relative in files:
            path = ROOT / relative
            for number, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), 1
            ):
                if "\u2014" in line:
                    em_dashes.append(f"{relative}:{number}")
                match = re.match(r'^\s*description "(.*)"\s*$', line)
                if not match:
                    continue
                description = match.group(1)
                words = description.split()
                if words and words[0].rstrip(",:.").lower() in verbs:
                    orders.append(f"{relative}:{number}: opens {words[0]!r}")
                if imperative.search(description) or order.search(description):
                    orders.append(f"{relative}:{number}: transport order")
                for sentence in re.split(r'(?<=[.!?;])\s+', description):
                    sentence_words = sentence.split()
                    if sentence_words and sentence_words[0].strip('"`').lower() in commands:
                        orders.append(
                            f"{relative}:{number}: command {sentence[:60]!r}"
                        )
        self.assertEqual(
            em_dashes, [],
            "player-visible job text must not use unicode em dashes: "
            + "; ".join(em_dashes),
        )
        self.assertEqual(
            orders, [],
            "job briefs must state the situation, not issue orders: "
            + "; ".join(orders),
        )

        blocks = {
            name: "\n".join(lines)
            for name, lines in mission_blocks(ROOT / "data/zz-orville/union jobs.txt")
        }
        memorial = blocks["Union Memorial Detail"]
        self.assertIn('has "event: Krill border raid"', memorial)
        self.assertLess(
            memorial.index('has "event: Krill border raid"'),
            memorial.index("random < 25"),
            "the memorial must wait for the raid it commemorates",
        )

        descriptions = []
        for relative in (
            "data/zz-orville/union jobs.txt",
            "data/zz-orville/early missions.txt",
            "data/zz-orville/investigations.txt",
            "data/zz-orville/diplomacy missions.txt",
        ):
            for line in (ROOT / relative).read_text(encoding="utf-8").splitlines():
                match = re.match(r'^\s*description "(.*)"\s*$', line)
                if match:
                    descriptions.append((relative, match.group(1)))
        counts = collections.Counter()
        for _, description in descriptions:
            words = re.findall(r"[A-Za-z0-9'<>-]+", description.lower())
            for start in range(len(words) - 5):
                counts[" ".join(words[start:start + 6])] += 1
        repeated = {
            phrase: count for phrase, count in counts.items() if count > 2
        }
        self.assertEqual(
            repeated, {},
            "job briefs repeat a six-word signature phrase: "
            + ", ".join(
                f"{phrase!r}={count}"
                for phrase, count in sorted(repeated.items())
            ),
        )

    def test_expansion_outer_world_descriptions_belong_to_planets(self):
        path = ROOT / "data/zz-orville/orville expansion.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        system_descriptions = []
        in_system = False
        for line in lines:
            if indent(line) == 0:
                in_system = line.startswith("system ")
            elif in_system and indent(line) == 1 and line.strip().startswith("description "):
                system_descriptions.append(line.strip())
        self.assertEqual(
            system_descriptions, [],
            "system-level description is ignored; attach prose to its planet block",
        )

        expected_planets = {
            "Epsilon Reach V", "Jintann Prime V", "Jintann Gate V", "Gendel 3 V",
            "Union Point V", "Tarazed Reach V", "Lak'vai V",
        }
        for planet in expected_planets:
            start = next(
                i for i, line in enumerate(lines)
                if not indent(line) and line == f'planet "{planet}"'
            )
            end = next(
                (i for i in range(start + 1, len(lines))
                 if not indent(lines[i]) and (lines[i].startswith("planet ") or lines[i].startswith("system "))),
                len(lines),
            )
            block = lines[start:end]
            self.assertTrue(
                any(indent(line) == 1 and line.strip().startswith("description ") for line in block),
                f"{planet}: moved system description must appear on its planet",
            )

    def test_race_arc_decline_fail_actions_are_mission_children(self):
        path = ROOT / "data/orville/race arcs.txt"
        offenders = [
            (number, line.strip())
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1)
            if line.strip() in {"on decline", "on fail"} and indent(line) != 1
        ]
        self.assertEqual(offenders, [], "decline/fail actions must belong to their mission")

    def test_kaylon_arc_offer_choices_are_not_template_prompts(self):
        """The post-war arc must not return to the Ask-what/duplicate-accept block.

        The first pass gave most missions an accept, an "Ask what..." explain
        branch, a second accept and a decline.  The arc now uses one
        accept/decline decision per mission, with the explanation folded into
        the scene.  Keep the template prompts and duplicate accepts out.
        """
        text = (ROOT / "data/orville/kaylon arc.txt").read_text(encoding="utf-8")
        offenders = []
        for match in re.finditer(
                r'(?ms)^mission "([^"]+)"\n(.*?)(?=^mission "|\Z)', text):
            key, block = match.group(1), match.group(2)
            offer = re.search(r'(?ms)^\ton offer\n(.*?)(?=^\ton complete\n)', block)
            if offer is None:
                continue
            options = re.findall(
                r'(?m)^\t{4}`\t"([^"]*)"`\n\t{5}(accept|decline|goto \S+)$',
                offer.group(1),
            )
            asks = [option for option, _ in options
                    if re.match(r'^(?:Ask what|Ask Isaac what)\b', option)]
            accepts = [option for option, target in options if target == "accept"]
            if asks:
                offenders.append(f"{key}: template prompt {asks[0]!r}")
            if len(accepts) > 1:
                offenders.append(f"{key}: {len(accepts)} accept options")
        self.assertEqual(
            offenders, [],
            "Kaylon arc choices must stay scene-specific: " + "; ".join(offenders),
        )

    def test_race_arc_offer_choices_are_not_template_prompts(self):
        """The race arcs must not return to the accept/explain/decline block.

        The 57 remaining question options all jumped to a shared ``label
        explain`` that restated the scene and then accepted.  The explanation
        now sits in the narration, and each arc ends its offer on one
        accept/decline decision.  The 16 two-stage openers keep their separate
        mercy/survey choice.
        """
        text = (ROOT / "data/orville/race arcs.txt").read_text(encoding="utf-8")
        offenders = []
        for match in re.finditer(
                r'(?ms)^mission "([^"]+)"\n(.*?)(?=^mission "|\Z)', text):
            key, block = match.group(1), match.group(2)
            if "goto explain" in block or "label explain" in block:
                offenders.append(f"{key}: explain template remains")
                continue
            offer = re.search(r'(?ms)^\ton offer\n(.*?)(?=^\ton complete\n)', block)
            if offer is None:
                continue
            options = re.findall(
                r'(?m)^\t{4}`\t"([^"]*)"`\n\t{5}(accept|decline|goto \S+)$',
                offer.group(1),
            )
            accepts = [option for option, target in options if target == "accept"]
            declines = [
                option for option, target in options
                if target == "decline" or target.endswith("_declined")
            ]
            if len(accepts) != 1 or len(declines) != 1:
                offenders.append(
                    f"{key}: {len(accepts)} accept / {len(declines)} decline options"
                )
        self.assertEqual(
            offenders, [],
            "race-arc choices must stay scene-specific: " + "; ".join(offenders),
        )

    def test_race_arc_offer_recaps_do_not_restate_the_brief(self):
        """The line before each choice must add a decision, not repeat the brief.

        Every race-arc offer ends its narration with a recap line immediately
        before the accept/decline choice.  A rewrite pass found thirteen that
        restated the description almost clause for clause.  Each now frames the
        cost of the decision instead.  Keep the near-restatements out.
        """
        path = ROOT / "data/orville/race arcs.txt"
        offenders = []
        comparisons = 0
        for key, lines in mission_blocks(path):
            text = "\n".join(lines)
            description = re.search(r'(?m)^\tdescription "(.*)"$', text)
            recap = offer_recap(lines)
            if description is None or recap is None:
                continue
            comparisons += 1
            ratio = SequenceMatcher(
                None, description.group(1).lower(), recap.lower(),
            ).ratio()
            if ratio >= 0.5:
                offenders.append(f"{key}: {ratio:.2f}")
        self.assertEqual(comparisons, 100, "race arcs should have 100 recaps")
        self.assertEqual(
            offenders, [],
            "race-arc offer recaps restate the brief: " + "; ".join(offenders),
        )

    def test_kaylon_arc_offer_recaps_do_not_restate_the_brief(self):
        """The post-war arc's choice recaps must add a decision, not a summary.

        Three coalition missions restated the terms already given in the
        description and dialogue.  Each now frames the choice -- the four
        doctrine drafts, the Council's signatures, the covenant's asymmetry.
        """
        path = ROOT / "data/orville/kaylon arc.txt"
        offenders = []
        comparisons = 0
        for key, lines in mission_blocks(path):
            text = "\n".join(lines)
            description = re.search(r'(?m)^\tdescription "(.*)"$', text)
            recap = offer_recap(lines)
            if description is None or recap is None:
                continue
            comparisons += 1
            ratio = SequenceMatcher(
                None, description.group(1).lower(), recap.lower(),
            ).ratio()
            if ratio >= 0.5:
                offenders.append(f"{key}: {ratio:.2f}")
        self.assertEqual(comparisons, 30, "kaylon arc should have 30 recaps")
        self.assertEqual(
            offenders, [],
            "kaylon offer recaps restate the brief: " + "; ".join(offenders),
        )

    def test_race_arc_logs_name_their_own_race(self):
        """A completion log must not drift into another arc's race.

        The Navidian migration-map log once ended by naming Nyxian ruins.
        A log may mention other races in passing only if it also names the
        race whose arc it belongs to; Union missions are exempt because
        Union is the frame for all of them.
        """
        races = {
            "Moclan", "Krill", "Calivon", "Retepsian", "Xelayan", "Thetan",
            "Navidian", "Hemblicite", "Regorian", "Dorahlian", "Nyxian",
            "Eldorian", "Frizzian", "Sargun", "Janisi",
        }
        path = ROOT / "data/orville/race arcs.txt"
        offenders = []
        for key, lines in mission_blocks(path):
            prefix = key.split()[0]
            if prefix == "Union":
                continue
            log = next(
                (line for line in lines if line.startswith("\t\tlog ")), None
            )
            if log is None:
                continue
            text = log.strip()
            own = prefix in text
            others = [race for race in races if race != prefix and race in text]
            if others and not own:
                offenders.append(
                    f"{key}: names {', '.join(sorted(others))} but not {prefix}"
                )
        self.assertEqual(
            offenders, [],
            "race-arc logs must keep their own race in view: "
            + "; ".join(offenders),
        )

    def test_race_arc_openers_do_not_share_a_ride_frame(self):
        """The nine opener missions must not all use "X rides with you".

        The opener voice pass gave each species its own scene, but the ready
        line still repeated the same frame in nine missions.  Keep that line
        from becoming a shared template again.
        """
        path = ROOT / "data/orville/race arcs.txt"
        text = path.read_text(encoding="utf-8")
        count = len(re.findall(r"\brides? with you\b", text, re.IGNORECASE))
        self.assertLessEqual(
            count, 2,
            f"race-arc openers reuse the ride frame {count} times",
        )

    def test_race_arc_dialogue_does_not_share_a_three_mission_frame(self):
        """Round 199: eight survey branches all began "The survey logs...".

        The survey choice in each arc opened with the same formula, then
        named a local detail.  Each branch now has its own cadence, and the
        only six-word frames left in race-arc dialogue belong to two missions:
        the Moclan legal formula and the Eldorian listening motif.  Keep any
        other six-word run from spreading to three missions.
        """
        path = ROOT / "data/orville/race arcs.txt"
        frames = collections.defaultdict(set)
        for key, lines in mission_blocks(path):
            for line in lines:
                text = line.strip()
                if not (text.startswith("`") and text.endswith("`")):
                    continue
                body = text[1:-1]
                if body.startswith("\t"):
                    continue
                words = re.findall(r"[a-z0-9']+", body.lower())
                for index in range(len(words) - 5):
                    frames[" ".join(words[index:index + 6])].add(key)
        shared = sorted(
            (frame, sorted(keys))
            for frame, keys in frames.items()
            if len(keys) >= 3
        )
        self.assertEqual(
            shared, [],
            "three or more race-arc missions share a six-word frame: "
            + "; ".join(f"{frame!r}={keys}" for frame, keys in shared[:5]),
        )

    def test_campaign_dialogue_does_not_share_a_three_mission_frame(self):
        """Round 200: three recaps repeated Isaac's commission status.

        The Domino aftermath, provisional membership and finale scenes all
        stated that Isaac was never officially recommissioned, and the three
        quartermaster milestones all used the same "entered in your service
        record" sentence.  Each now says the same canon fact in its own scene
        voice: Isaac returned his provisional commission, serves as a
        civilian, and the Union never restored it.  Keep any six-word frame
        from returning in three campaign or quartermaster missions.
        """
        frames = collections.defaultdict(set)
        for relative in (
            "data/orville/orville campaign.txt",
            "data/orville/quartermaster.txt",
        ):
            for key, lines in mission_blocks(ROOT / relative):
                for line in lines:
                    text = line.strip()
                    if not (text.startswith("`") and text.endswith("`")):
                        continue
                    body = text[1:-1]
                    if body.startswith("\t"):
                        continue
                    words = re.findall(r"[a-z0-9']+", body.lower())
                    for index in range(len(words) - 5):
                        frames[" ".join(words[index:index + 6])].add(key)
        shared = sorted(
            (frame, sorted(keys))
            for frame, keys in frames.items()
            if len(keys) >= 3
        )
        self.assertEqual(
            shared, [],
            "three or more campaign/quartermaster missions share a frame: "
            + "; ".join(f"{frame!r}={keys}" for frame, keys in shared[:5]),
        )

    def test_union_requisition_descriptions_do_not_share_a_three_item_frame(self):
        """Round 201: forty-two requisition items used one Council formula.

        Fourteen ship and outfit descriptions opened with "Issued by Union
        Council requisition ...", and most quartermaster notes repeated the
        same "allocated for" construction.  Each item now describes the hull
        or outfit's actual job, and the discovery-gated scanners no longer
        share one release clause.  Keep any six-word frame out of three
        requisition descriptions.
        """
        path = ROOT / "data/orville/governments.txt"
        descriptions = []
        for line in path.read_text(encoding="utf-8").splitlines():
            match = re.match(r'^\s*description "(.*)"\s*$', line)
            if match:
                descriptions.append(match.group(1))
        self.assertEqual(
            len(descriptions), 42,
            "Union requisition item count changed",
        )
        frames = collections.defaultdict(set)
        for index, body in enumerate(descriptions):
            words = re.findall(r"[a-z0-9']+", body.lower())
            for start in range(len(words) - 5):
                frames[" ".join(words[start:start + 6])].add(index)
        shared = sorted(
            (frame, sorted(keys))
            for frame, keys in frames.items()
            if len(keys) >= 3
        )
        self.assertEqual(
            shared, [],
            "three or more requisition descriptions share a frame: "
            + "; ".join(f"{frame!r}={keys}" for frame, keys in shared[:5]),
        )

    def test_escort_join_dialogs_vary_their_openers(self):
        """The npc-join scene must not open with "The ..." in every mission.

        The race arcs had thirty of thirty-one join dialogs starting with
        "The", and the Kaylon arc five of eight.  The scenes now open on a
        place, an object, a count or a name.  Keep the stack of identical
        openers out.
        """
        checks = (
            ("data/orville/race arcs.txt", 31, 20),
            ("data/orville/kaylon arc.txt", 8, 5),
        )
        for relative, expected, minimum_distinct in checks:
            dialogs = []
            for key, lines in mission_blocks(ROOT / relative):
                for line in lines:
                    match = re.match(r'^\t+dialog `(.*)`$', line)
                    if match:
                        dialogs.append((key, match.group(1)))
            self.assertEqual(
                len(dialogs), expected,
                f"{relative} should still have {expected} join dialogs",
            )
            openers = collections.Counter(
                body.split()[0] for _, body in dialogs
            )
            most_common = openers.most_common(1)[0]
            self.assertLessEqual(
                most_common[1], 5,
                f"{relative} join dialogs repeat {most_common[0]!r} "
                f"{most_common[1]} times",
            )
            self.assertGreaterEqual(
                len(openers), minimum_distinct,
                f"{relative} join dialogs use only {len(openers)} openers",
            )

    def test_race_arc_logs_do_not_return_to_transport_openers(self):
        """The 100 logs must not collapse back onto a transport-verb formula.

        The first voice pass varied the bodies but left 79 logs opening with
        Carried/Took/Brought/Delivered.  A second pass replaced those openings
        with time, place, consequence and number constructions, then drifted
        into inverted absolute clauses.  A third pass made every log lead with
        its subject or the fact that changed.  Keep the old formula out and
        keep the first-word distribution from collapsing onto one word again.
        """
        path = ROOT / "data/orville/race arcs.txt"
        logs = []
        for key, lines in mission_blocks(path):
            log = next(
                (line.strip()[5:-1] for line in lines
                 if line.startswith("\t\tlog ")),
                None,
            )
            if log:
                logs.append((key, log))
        self.assertEqual(len(logs), 100, "race arcs should still have 100 logs")

        transport = {"Carried", "Took", "Brought", "Delivered"}
        offenders = [
            f"{key}: {log.split()[0]}"
            for key, log in logs if log.split()[0] in transport
        ]
        self.assertLessEqual(
            len(offenders), 5,
            "race-arc logs returned to transport openings: "
            + "; ".join(offenders),
        )
        openers = collections.Counter(log.split()[0] for _, log in logs)
        most_common = openers.most_common(1)[0]
        self.assertLessEqual(
            most_common[1], 12,
            f"race-arc logs lean too hard on {most_common[0]!r}: {most_common[1]}",
        )
        self.assertGreaterEqual(
            len(openers), 25,
            f"race-arc log openers are not varied enough: {len(openers)} first words",
        )

    def test_race_arc_logs_do_not_return_to_inverted_absolute_openers(self):
        """A log should start with its subject, not a dangling modifier.

        The second voice pass removed transport verbs by fronting time, place
        and consequence clauses.  Twenty-eight logs then opened with a bare
        absolute phrase ("Margins already full, ...") or a participial phrase
        before the subject arrived.  That is a new template in the same slot.
        These are the first clauses that were removed; a log now names its
        actor or the fact that changed before any comma.
        """
        path = ROOT / "data/orville/race arcs.txt"
        banned = {
            "Margins already full",
            "Original plan in hand",
            "In the wrong form",
            "Before the rain",
            "Wrapped in cloth",
            "Sites still unnamed",
            "Shaft already sealed",
            "Papers in order",
            "Still listening",
            "Count already running",
            "Eleven years behind it",
            "While the signal counted the asking",
            "Lower doors still closed",
            "Map already marked",
            "After the bandages were counted",
            "Ink still wet",
            "Price already named",
            "Foreman's count running",
            "Billet already waiting",
            "Hull count attached",
            "At the master's chosen heat",
            "Settlement still half-built",
            "In name only",
            "Billet still hot",
            "Still warm",
            "On their own terms",
            "Older than the Dorahlian and still unexplained",
            "No conditions beyond the fight",
        }
        offenders = []
        for key, lines in mission_blocks(path):
            log = next(
                (line.strip()[5:-1] for line in lines
                 if line.startswith("\t\tlog ")),
                None,
            )
            if not log or "," not in log:
                continue
            first_clause = log.split(",", 1)[0].strip()
            if first_clause in banned:
                offenders.append(f"{key}: {first_clause}")
        self.assertEqual(
            offenders, [],
            "race-arc logs returned to inverted absolute openers: "
            + "; ".join(offenders),
        )

    def test_kaylon_arc_logs_do_not_return_to_transport_openers(self):
        """The 30 post-war logs must not collapse onto Delivered/Brought.

        The first pass varied the scenes but left sixteen of thirty opening
        with a transport verb.  The rewrite leads with the fact that changed
        -- silence, names, shelter, error -- and keeps the first-word
        distribution varied.
        """
        path = ROOT / "data/orville/kaylon arc.txt"
        logs = []
        for key, lines in mission_blocks(path):
            log = next(
                (line.strip()[5:-1] for line in lines
                 if line.startswith("\t\tlog ")),
                None,
            )
            if log:
                logs.append((key, log))
        self.assertEqual(len(logs), 30, "kaylon arc should still have 30 logs")

        transport = {"Carried", "Took", "Brought", "Delivered"}
        offenders = [
            f"{key}: {log.split()[0]}"
            for key, log in logs if log.split()[0] in transport
        ]
        self.assertLessEqual(
            len(offenders), 2,
            "Kaylon logs returned to transport openings: "
            + "; ".join(offenders),
        )
        openers = collections.Counter(log.split()[0] for _, log in logs)
        most_common = openers.most_common(1)[0]
        self.assertLessEqual(
            most_common[1], 4,
            f"Kaylon logs lean too hard on {most_common[0]!r}: {most_common[1]}",
        )
        self.assertGreaterEqual(
            len(openers), 18,
            f"Kaylon log openers are not varied enough: {len(openers)} first words",
        )

    def test_mission_descriptions_do_not_use_transport_orders(self):
        """Mission briefs must state the stake, not bark a courier order.

        The 100 race-arc and 30 Kaylon descriptions used to open with a
        Take/Carry/Bring/Survey imperative, and 32 campaign plus eight
        encounter descriptions closed on a second-sentence version of the
        same formula.  A full pass replaced those with declarative scene
        pitches.  A later pass also varied the surviving travel formulas
        (``must reach``, ``travels to``, ``is bound for``).  Keep both the
        opening and the mid-paragraph order out, including lowercase orders
        after a semicolon, and do not let the briefs settle back on one
        travel phrase.
        """
        verbs = {
            "take", "carry", "bring", "haul", "deliver", "survey",
            "recover", "escort", "transport",
        }
        order = re.compile(
            r"(?:^|[.!?;]\s+)(?:" + "|".join(sorted(verbs)) + r")\b"
            r"[^.]{0,140}<destination>",
            re.IGNORECASE,
        )
        imperative = re.compile(
            r"(?:^|[.!?;]\s+)(?:" + "|".join(sorted(verbs)) + r")\s+"
            r"(?:the|a|an|her|him|them|it|its|this|that|these|those|"
            r"my|our|your|their)\b",
            re.IGNORECASE,
        )
        offenders = []
        for name in (
            "kaylon arc.txt", "orville campaign.txt", "race arcs.txt",
            "encounters_storytelling.txt", "kaylon campaign.txt",
            "quartermaster.txt", "jobs.txt",
        ):
            path = ROOT / "data/orville" / name
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                match = re.match(r'^\s*description "(.*)"\s*$', line)
                if not match:
                    continue
                desc = match.group(1)
                words = desc.split()
                if words and words[0].rstrip(",:.").lower() in verbs:
                    offenders.append(f"{name}:{number}: opens {words[0]!r}")
                if imperative.search(desc):
                    offenders.append(f"{name}:{number}: imperative order")
                elif order.search(desc):
                    offenders.append(f"{name}:{number}: transport order")
        self.assertEqual(
            offenders, [],
            "mission descriptions must state the situation, not use a "
            "transport imperative: " + "; ".join(offenders),
        )

        travel_formulas = (
            "must reach", "travels to", "travel to", "is bound for",
            "are bound for", "heads for", "sets course for", "makes for",
            "is due at", "are due at", "will meet", "is waiting at",
            "are waiting at", "is expected at", "are expected at",
            "arrives at", "arrive at", "comes to", "come to", "goes to",
            "go to", "will be received", "is wanted at",
            "has an appointment at", "summoned to",
        )
        formula_counts = collections.Counter()
        for name in ("kaylon arc.txt", "race arcs.txt"):
            path = ROOT / "data/orville" / name
            for line in path.read_text(encoding="utf-8").splitlines():
                match = re.match(r'^\s*description "(.*)"\s*$', line)
                if not match:
                    continue
                for formula in travel_formulas:
                    if formula in match.group(1):
                        formula_counts[formula] += 1
        overused = {
            formula: count for formula, count in formula_counts.items()
            if count > 3
        }
        self.assertEqual(
            overused, {},
            "race-arc and Kaylon briefs must not settle back on one travel "
            "formula: "
            + ", ".join(f"{formula}={count}" for formula, count in sorted(overused.items())),
        )

    def test_mission_briefs_do_not_repeat_a_signature_phrase(self):
        """A six-word phrase must not become the shared closer for briefs.

        Two motifs had spread across otherwise separate missions: "the Union
        has never heard of" in three race-arc briefs, and "the survey kit is
        bound for" in three encounter briefs.  Each brief now ends on its own
        image.  Keep any six-word run from appearing in more than two briefs.
        """
        descriptions = []
        for relative in (
            "data/orville/race arcs.txt",
            "data/orville/kaylon arc.txt",
            "data/orville/orville campaign.txt",
            "data/orville/encounters_storytelling.txt",
            "data/orville/kaylon campaign.txt",
            "data/orville/quartermaster.txt",
            "data/orville/jobs.txt",
        ):
            for line in (ROOT / relative).read_text(encoding="utf-8").splitlines():
                match = re.match(r'^\s*description "(.*)"\s*$', line)
                if match:
                    descriptions.append((relative, match.group(1)))
        self.assertGreaterEqual(len(descriptions), 190)
        counts = collections.Counter()
        for _, description in descriptions:
            words = re.findall(r"[A-Za-z0-9'<>-]+", description.lower())
            for start in range(len(words) - 5):
                counts[" ".join(words[start:start + 6])] += 1
        offenders = {
            phrase: count for phrase, count in counts.items() if count > 2
        }
        self.assertEqual(
            offenders, {},
            "mission briefs repeat a six-word signature phrase: "
            + ", ".join(
                f"{phrase!r}={count}"
                for phrase, count in sorted(offenders.items())
            ),
        )

    def test_mission_briefs_do_not_open_on_bare_imperatives(self):
        """A brief must not start a sentence with a bare command.

        The transport-order guard caught Take/Carry/Bring, but six briefs
        still opened sentences with Get, Put, Fly, Return, Hold or Follow.
        Those now state the stake instead.  Keep other command verbs from
        becoming the next template.
        """
        commands = {
            "ask", "begin", "choose", "close", "decide", "end", "find",
            "fly", "follow", "get", "give", "go", "guard", "head", "hold",
            "keep", "land", "leave", "let", "make", "meet", "move", "open",
            "protect", "put", "reach", "read", "return", "send", "show",
            "speak", "stand", "stop", "tell", "turn", "wait", "watch",
        }
        offenders = []
        for relative in (
            "data/orville/race arcs.txt",
            "data/orville/kaylon arc.txt",
            "data/orville/orville campaign.txt",
            "data/orville/encounters_storytelling.txt",
            "data/orville/kaylon campaign.txt",
            "data/orville/quartermaster.txt",
            "data/orville/jobs.txt",
        ):
            for number, line in enumerate(
                (ROOT / relative).read_text(encoding="utf-8").splitlines(), 1
            ):
                match = re.match(r'^\s*description "(.*)"\s*$', line)
                if not match:
                    continue
                for sentence in re.split(r'(?<=[.!?;])\s+', match.group(1)):
                    words = sentence.split()
                    if words and words[0].strip('"`').lower() in commands:
                        offenders.append(
                            f"{relative}:{number}: {sentence[:80]!r}"
                        )
        self.assertEqual(
            offenders, [],
            "mission briefs must state the situation, not open a sentence "
            "with a command: " + "; ".join(offenders),
        )

    def test_campaign_offer_choices_are_not_template_prompts(self):
        """The campaign must not return to the accept/question/decline block.

        The last template batch folded each explanation into the scene and
        left one accept/decline decision per mission.  The 32 affected
        missions plus New Horizons 33 (whose label was ``cp_explain``) are
        pinned here; the harder structural rules stay in
        campaign_structure_check.py.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        text = path.read_text(encoding="utf-8")
        self.assertNotRegex(
            text, r"(?m)^\t+(?:goto|label) \w*explain\b",
            "campaign still contains an explain-template branch",
        )

        templated = {
            "Orville Kaylon Signal 5", "Orville Border Fire 2",
            "Orville Kaylon Signal 3", "Orville Kaylon Signal 4",
            "Orville Border Fire 1", "Orville New Horizons 31",
            "Orville First Contact 6", "Orville New Horizons 32",
            "Orville First Contact 7", "Orville First Contact 8",
            "Orville Krill War 9", "Orville Krill War 10",
            "Orville Krill War 11", "Orville Moclan Crisis 12",
            "Orville Moclan Crisis 13", "Orville Moclan Crisis 14",
            "Orville Coalition 18", "Orville Coalition 19",
            "Orville Aftermath 21", "Orville Aftermath 22",
            "Orville Aftermath 23", "Orville Aftermath 24",
            "Orville Aftermath 25", "Orville Aftermath 26",
            "Orville New Horizons 27", "Orville Kaylon Invasion 15",
            "Orville Kaylon Invasion 16", "Orville Kaylon Invasion 17",
            "Orville New Horizons 29", "Orville Resolution 20",
            "Orville New Horizons 30", "Orville New Horizons 34",
            "Orville New Horizons 33",
        }
        blocks = {key: lines for key, lines in mission_blocks(path)}
        for key in sorted(templated):
            self.assertIn(key, blocks, f"missing campaign mission {key}")
            lines = blocks[key]
            choice_blocks = []
            i = 0
            while i < len(lines):
                if lines[i].strip() != "choice":
                    i += 1
                    continue
                choice_indent = indent(lines[i])
                options = []
                j = i + 1
                while j < len(lines):
                    line = lines[j]
                    if line.strip() and indent(line) <= choice_indent:
                        break
                    if re.match(r"^\t+`\t\".*\"`$", line):
                        action = None
                        k = j + 1
                        while k < len(lines):
                            nxt = lines[k]
                            if not nxt.strip():
                                k += 1
                                continue
                            if indent(nxt) <= choice_indent:
                                break
                            if re.match(r"^\t+`\t\".*\"`$", nxt):
                                break
                            if nxt.strip() in {"accept", "decline"} or nxt.strip().startswith("goto "):
                                action = nxt.strip()
                            k += 1
                        options.append(action)
                    j += 1
                choice_blocks.append(options)
                i = j

            accept_blocks = [opts for opts in choice_blocks if "accept" in opts]
            with self.subTest(mission=key):
                self.assertEqual(
                    len(accept_blocks), 1,
                    f"{key} must have exactly one accepting choice block",
                )
                final = accept_blocks[0]
                self.assertEqual(
                    len(final), 2,
                    f"{key} must end on one accept/decline pair, not {final}",
                )
                self.assertEqual(
                    final[0], "accept",
                    f"{key} must keep accept before decline: {final}",
                )
                self.assertTrue(
                    final[1] == "decline"
                    or (final[1].startswith("goto ") and "declined" in final[1]),
                    f"{key} must offer a decline or decline branch after accept: {final}",
                )

    def test_s3_midseason_episodes_keep_canon(self):
        """Lasting Impressions, Twice in a Lifetime and From Unknown Graves.

        Lasting Impressions is Laura Huggins's 2015 time capsule and Gordon's
        simulator romance, not a generic holodeck addiction. Twice in a
        Lifetime is the Aronov accident, the 2025 rescue, Laura and Edward,
        and the family the timeline erases. From Unknown Graves is the Janisi
        delegation, Villka and Timmis, K-1's flashback, and Isaac's temporary
        emotion upgrade, with Claire refusing the memory wipe.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        checks = {
            "Orville Episode: Lasting Impressions": (
                ("name \"Lasting Impressions\"", "time capsule",
                 "Laura Huggins", "Greg", "That's All I've Got to Say",
                 "cigarettes", "2015"),
                ("The Perfect Woman", "holographic simulation",
                 "three days", "program that agreed with everything"),
            ),
            "Gordon: Twice in a Lifetime": (
                ("name \"Twice in a Lifetime\"", "Aronov device",
                 "Laura Huggins", "Edward", "2025", "O-ville",
                 "temporal law"),
                ("Ten Years Too Late", "temporal disturbance strands",
                 "The rescue window is short",
                 "four centuries behind the fleet"),
            ),
            "Orville Aftermath 26": (
                ("name \"From Unknown Graves\"", "Janisi", "Situla 4",
                 "Villka", "Timmis", "K-1", "emotion", "memory"),
                ("seminar party", "Timmis, the Kaylon they pulled out of the dark",
                 "Claire and Isaac are finding their way back"),
            ),
        }
        for mission, (required, forbidden) in checks.items():
            self.assertIn(mission, blocks)
            block = blocks[mission]
            for marker in required:
                with self.subTest(mission=mission, marker=marker):
                    self.assertIn(marker, block)
            for contradiction in forbidden:
                with self.subTest(mission=mission, contradiction=contradiction):
                    self.assertNotIn(contradiction, block)

    def test_s3_early_episodes_keep_canon(self):
        """Shadow Realms, Mortality Paradox, Gently Falling Rain and Topa.

        The four chapters between Electric Sheep and Twice in a Lifetime had
        drifted into a Sanctuary recognition hearing, a Kaylon-origin lecture,
        an Anhkana study tour and a Topa courier errand. They must keep the
        Kalarr Expanse spores, Dinal's Kandarian illusion, Teleya's election
        and Anaya, and Topa's Kimbok33 and Heveena surgery.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        checks = {
            "Orville Aftermath 22": (
                ("name \"Shadow Realms\"", "Paul Christie", "K.T.Z.",
                 "Kalarr Expanse", "spores", "Talla", "virus",
                 "not forever"),
                ("Sanctuary II", "recognition hearing", "Sanctuary charter",
                 "Moclan hardliners"),
            ),
            "Orville Aftermath 23": (
                ("name \"Mortality Paradox\"", "Narran 1", "Randall",
                 "Dinal", "Kandar", "projector", "Lake Ruell",
                 "fifty thousand years"),
                ("Builders left no ruins", "Vandicon built the first Kaylon",
                 "Kaylon unlike the others", "xeno-team"),
            ),
            "Orville Aftermath 24": (
                ("name \"Gently Falling Rain\"", "Dalakos", "Korin",
                 "Anaya", "Directive 21", "Alcuzan",
                 "gently falling rain"),
                ("Shadow Realm", "shadow realms", "Anhkana study team",
                 "By 2423"),
            ),
            "Orville Aftermath 25": (
                ("name \"A Tale of Two Topas\"", "Kimbok33",
                 "Gomaskah488", "Heveena", "Nature Boy",
                 "I wish you were never born", "captain's chair"),
                ("envoy", "flat diamond", "cleft", "I do not share",
                 "ridge broken into spots"),
            ),
        }
        for mission, (required, forbidden) in checks.items():
            self.assertIn(mission, blocks)
            block = blocks[mission]
            for marker in required:
                with self.subTest(mission=mission, marker=marker):
                    self.assertIn(marker, block)
            for contradiction in forbidden:
                with self.subTest(mission=mission, contradiction=contradiction):
                    self.assertNotIn(contradiction, block)

    def test_orville_dialogue_does_not_reuse_long_lines_across_missions(self):
        """A long spoken line must not be copy-pasted into another mission.

        *Battle of Xelaya* repeated the whole *Quantum Weapon* briefing, and
        Domino repeated Isaac's Bernstein line verbatim.  Cross-mission
        callbacks should be rewritten, not cloned.
        """
        files = (
            "data/orville/orville campaign.txt",
            "data/orville/kaylon arc.txt",
            "data/orville/race arcs.txt",
            "data/orville/encounters_storytelling.txt",
        )
        offenders = []
        for relative in files:
            seen = {}
            for key, lines in mission_blocks(ROOT / relative):
                for line in lines:
                    text = line.strip()
                    if not (text.startswith("`") and text.endswith("`")):
                        continue
                    if text.startswith("`\t"):
                        continue
                    body = text[1:-1]
                    if len(body) < 80:
                        continue
                    previous = seen.get(body)
                    if previous is not None and previous != key:
                        offenders.append(
                            f"{relative}: {previous} / {key}: {body[:60]}"
                        )
                    seen[body] = key
        self.assertEqual(
            offenders, [],
            "long dialogue was reused across missions: " + "; ".join(offenders),
        )

    def test_kaylon_npc_fleets_are_siblings_of_system_filters(self):
        for relative in ("data/orville/kaylon arc.txt", "data/orville/kaylon campaign.txt"):
            path = ROOT / relative
            for mission, block in mission_blocks(path):
                for index, line in enumerate(block):
                    if line.strip() != "npc" or indent(line) != 1:
                        continue
                    end = next(
                        (j for j in range(index + 1, len(block)) if block[j].strip() and indent(block[j]) <= 1),
                        len(block),
                    )
                    for child in block[index + 1:end]:
                        if child.strip().startswith("fleet "):
                            self.assertEqual(
                                indent(child), 2,
                                f"{relative}:{mission}: fleet belongs directly under npc, not system",
                            )

    def test_station_question_has_a_real_response_and_finishes_the_mission(self):
        path = ROOT / "data/orville/intro missions.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        start = next(i for i, line in enumerate(lines) if line == 'mission "intro: union"')
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("mission ")), len(lines))
        block = lines[start:end]
        label_index = next(i for i, line in enumerate(block) if line.strip() == "label study")
        label_level = indent(block[label_index])
        response_index = next(i for i in range(label_index + 1, len(block)) if block[i].strip())
        self.assertEqual(
            indent(block[response_index]), label_level,
            "label text must be a sibling of the label so Conversation::Load sees it",
        )
        self.assertEqual(block[response_index].lstrip("\t")[0], "`")
        self.assertTrue(
            any(indent(line) == label_level + 1 and line.strip() == "accept" for line in block[response_index + 1:]),
            "the answer branch must accept the delivery mission after the response",
        )
        destination = "\n".join(block)
        self.assertIn('\tdestination\n\t\tsystem "Aldebaran"\n\t\tplanet "Ada"', destination)
        planets = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        ada = re.search(r'(?ms)^planet "Ada"\n(.*?)(?=^planet |\Z)', planets)
        if ada is None:
            self.fail("intro destination planet Ada must be defined")
        self.assertIn('"display name" "Epsilon 2"', ada.group(1))

    def test_job_board_payment_descriptions_have_live_completion_actions(self):
        path = ROOT / "data/orville/jobs.txt"
        for name, block in mission_blocks(path):
            body = block[1:]
            parent = None
            for line in body:
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                level = indent(line)
                self.assertGreater(level, 0, f'{name}: mission data escaped its block at {line.strip()!r}')
                text = line.strip()
                if level == 1:
                    parent = text if text in {
                        "source", "destination", "npc", "to offer", "on visit", "on complete"
                    } else None
                elif parent is not None:
                    self.assertEqual(
                        level, 2,
                        f'{name}: {text!r} must be nested under {parent!r}',
                    )
            descriptions = [line for line in body if re.match(r"\t+description\b", line)]
            if not any("<payment>" in line for line in descriptions):
                continue
            completion = next((i for i, line in enumerate(body) if line.strip() == "on complete"), None)
            if completion is None:
                self.fail(f"{name}: payment placeholder has no completion action")
            self.assertEqual(indent(body[completion]), 1, f"{name}: on complete must be inside the mission")
            payment_action = False
            for line in body[completion + 1:]:
                if line.strip() and indent(line) <= 1 and not line.lstrip().startswith("#"):
                    break
                if re.match(r"\t{2,}payment(?:\s|$)", line):
                    payment_action = True
            self.assertTrue(payment_action, f"{name}: <payment> has no nested payment action")

    def test_plural_payment_token_is_not_left_in_data(self):
        offenders = []
        for path in (ROOT / "data").rglob("*.txt"):
            if "<payments>" in path.read_text(encoding="utf-8", errors="replace"):
                offenders.append(str(path.relative_to(ROOT)))
        self.assertEqual(offenders, [], "literal <payments> is not a valid mission substitution")

    def test_late_link_repairs_preserve_midgard_core_routes(self):
        links = effective_system_links()
        nearby_routes = {"Alpha Hydri", "Deep Region", "Sanctuary"}
        missing = nearby_routes - links.get("Midgard System", set())
        self.assertEqual(
            missing, set(),
            "late hyperspace repairs must preserve Midgard System's original nearby routes",
        )

    def test_mod_system_routes_are_bidirectional(self):
        links = effective_system_links()
        mod_files = (
            "data/orville/systems.txt",
            "data/orville/race systems.txt",
            "data/zz-orville/orville expansion.txt",
        )
        mod_systems = set()
        for relative in mod_files:
            for line in (ROOT / relative).read_text(encoding="utf-8").splitlines():
                if line.startswith("system "):
                    mod_systems.add(shlex.split(line)[1])
        missing = mod_link_asymmetries(links, mod_systems)
        self.assertEqual(missing, [], "every Orville hyperspace route must have a return link")

    def test_every_mod_system_is_reachable_from_midgard(self):
        links = effective_system_links()
        mod_files = (
            "data/orville/systems.txt",
            "data/orville/race systems.txt",
            "data/zz-orville/orville expansion.txt",
        )
        mod_systems = set()
        for relative in mod_files:
            for line in (ROOT / relative).read_text(encoding="utf-8").splitlines():
                if line.startswith("system "):
                    mod_systems.add(shlex.split(line)[1])
        reachable = {"Midgard System"}
        pending = ["Midgard System"]
        while pending:
            current = pending.pop()
            for neighbor in links.get(current, set()):
                if neighbor not in reachable:
                    reachable.add(neighbor)
                    pending.append(neighbor)
        self.assertEqual(
            mod_systems - reachable, set(),
            "all Orville systems must be routable from the player start",
        )

    def test_root_link_nodes_create_bidirectional_edges(self):
        links = {}
        apply_root_link_directive(links, ["link", "Alpha", "Zulu"])
        self.assertEqual(links, {"Alpha": {"Zulu"}, "Zulu": {"Alpha"}})

    def test_root_unlink_nodes_remove_both_directions(self):
        links = {"Alpha": {"Zulu"}, "Zulu": {"Alpha"}}
        apply_root_link_directive(links, ["unlink", "Alpha", "Zulu"])
        self.assertEqual(links, {"Alpha": set(), "Zulu": set()})

    def test_link_symmetry_audit_includes_stock_origin_edges(self):
        links = {"Alpha Stock": {"Zulu Mod"}}
        self.assertEqual(
            mod_link_asymmetries(links, {"Zulu Mod"}),
            [("Alpha Stock", "Zulu Mod")],
        )

    def test_hyperspace_distance_audit_includes_lexically_earlier_stock_targets(self):
        links = {"Zulu Mod": {"Alpha Stock"}}
        positions = {"Zulu Mod": (0.0, 0.0), "Alpha Stock": (101.0, 0.0)}
        violations = mod_link_distance_violations(links, positions, {"Zulu Mod"})
        self.assertEqual(violations, ["Alpha Stock <-> Zulu Mod: 101.00"])

    def test_mod_hyperspace_links_fit_jump_drive_range(self):
        links = effective_system_links()
        positions = effective_system_positions()
        mod_files = (
            "data/orville/systems.txt",
            "data/orville/race systems.txt",
            "data/zz-orville/orville expansion.txt",
        )
        mod_systems = set()
        for relative in mod_files:
            for line in (ROOT / relative).read_text(encoding="utf-8").splitlines():
                if line.startswith("system "):
                    mod_systems.add(shlex.split(line)[1])
        violations = mod_link_distance_violations(links, positions, mod_systems)
        self.assertEqual(violations, [], "all Orville-linked systems should be within 100 map units")

    def test_noncanon_stock_planets_do_not_fall_back_to_stock_keys(self):
        # Some stock planets are defined outside map planets.txt (e.g. wormholes
        # and faction bases). Include every non-Orville data directory so those
        # player-visible keys cannot escape the display-name audit.
        mod_roots = (ROOT / "data/orville", ROOT / "data/zz-orville")
        stock = set()
        for path in sorted((ROOT / "data").rglob("*.txt")):
            if any(path.is_relative_to(mod_root) for mod_root in mod_roots):
                continue
            stock.update(stock_definition_keys(path, "planet"))
        displays = effective_planet_display_names()
        leaked = sorted(key for key in stock - CANON_PLANETS if displays.get(key, key) == key)
        self.assertEqual(leaked, [], "every non-canon stock planet needs an Orville display name")

    def test_legacy_stock_planet_labels_use_orville_aliases(self):
        displays = effective_planet_display_names()
        expected = {
            "Beyond Patir North Entrance": "Northern Passage Entry",
            "Beyond Patir North Exit": "Northern Passage Exit",
            "Chanai Structure": "Unidentified Structure",
            "Scar's Hideout": "Unregistered Raider Anchorage",
            "The Eye": "Wormhole Nexus",
        }
        for key, value in expected.items():
            with self.subTest(planet=key):
                self.assertEqual(displays.get(key), value)

    def test_wormhole_planet_display_names_match_underlying_planet_aliases(self):
        planet_names = effective_display_names("planet")
        wormhole_names = effective_display_names("wormhole")
        links = effective_planet_wormhole_links()
        mismatches = sorted(
            (
                planet,
                wormhole,
                planet_names.get(planet, planet),
                wormhole_names.get(wormhole, wormhole),
            )
            for planet, wormhole in links.items()
            if planet_names.get(planet, planet) != wormhole_names.get(wormhole, wormhole)
        )
        self.assertEqual(
            mismatches, [],
            "wormhole planets must display their Orville planet aliases, not stock wormhole keys",
        )

    def test_every_orville_planet_has_a_display_name(self):
        # Round 179: 115 planets in data/orville/planets.txt carried no
        # "display name", so the map and the planet card showed the raw engine
        # key ("Midgard System II", "Successor Houses IV a", "Tzenketh IV a").
        # Keys stay byte-identical; only the player-visible value is required.
        displays = effective_planet_display_names()
        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        keys = re.findall(r'(?m)^planet "([^"]+)"', text)
        self.assertGreater(len(keys), 700, "orville planet count changed unexpectedly")
        unnamed = sorted(
            key for key in keys
            if key not in CANON_PLANETS and displays.get(key, key) == key
        )
        self.assertEqual(
            unnamed, [],
            "every Orville planet needs a display name, not a raw engine key",
        )

        # Round 179: two systems both displayed "Calivon" and three planet
        # pairs shared a value, which reads as two worlds with one name.
        values = collections.Counter(displays[key] for key in keys)
        duplicates = sorted(value for value, count in values.items() if count > 1)
        self.assertEqual(
            duplicates, [],
            "no two Orville planets may share a display name",
        )

    def test_every_orville_planet_key_has_a_display_name(self):
        """Round 185: the Round 179 guard only read data/orville/planets.txt.

        Eighty-seven planets defined elsewhere under data/orville/ and
        data/zz-orville/ still carried no "display name" line: the whole
        generated expansion tier (Epsilon Reach, Jintann Prime/Gate, Gendel 3,
        Union Point, Tarazed Reach, Lak'vai, Kastra Reach), the Anhkana border
        march, the race homeworlds (Kael, Gothar, Them Hold, Bender, Botwin,
        Tzenketh Prime, Tandoga Prime, Successor Seat, Calivon Reach), the
        faction-outfitter worlds (Calivon Prime, Dakeel II, Kamalid II,
        Alibar II, Retepsia II, Otranta II, Meridian), and Earth and Xelaya.
        The map and the planet card showed the raw key for all of them.

        The check is "a mod block declares a display name", not "the value
        differs from the key": Earth's intended display is "Earth", so a
        value-based test would flag a correct entry.
        """
        mod_files = sorted((ROOT / "data/orville").rglob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        declared = set()
        keys = set()
        for path in mod_files:
            if path.name.endswith(".backup"):
                continue
            text = path.read_text(encoding="utf-8")
            keys.update(re.findall(r'(?m)^planet "([^"]+)"', text))
            for block in re.split(r'(?m)^(?=planet ")', text)[1:]:
                key = re.match(r'planet "([^"]+)"', block).group(1)
                if re.search(r'(?m)^\t"display name" "[^"]+"', block):
                    declared.add(key)
        self.assertGreater(len(keys), 800, "orville planet count changed unexpectedly")
        unnamed = sorted(keys - declared)
        self.assertEqual(
            unnamed, [],
            "every Orville planet key needs a display name, not a raw engine key",
        )

        # One value per world: a shared label reads as two worlds with one name.
        displays = effective_planet_display_names()
        values = collections.Counter(displays[key] for key in keys)
        duplicates = sorted(value for value, count in values.items() if count > 1)
        self.assertEqual(
            duplicates, [],
            "no two Orville planets may share a display name",
        )

    def test_every_orville_system_has_a_display_name(self):
        """Round 185: 59 systems under data/orville/ and data/zz-orville/ had
        no "display name" line, so the jump overlay and the map labelled them
        with the raw key ("Midgard System", "Deep Space", "Frontier Zone",
        "Orville Space", "Otranta", "Ekos", "Velos", "Kaylon", "Calivon",
        "Retepsia", "Kamalid", "Alibar", "Sanctuary", "Dakeel", "Anhkana",
        "Kael", "Goth", "Them", "Xelaya", "Calivon Reach", and every expansion
        system).

        A handful of stock keys are deliberately reused as Union space and
        already carry a display name from
        data/zz-orville/system governments.txt; the requirement is that some
        mod block declares one, not that the value differs from the key.
        """
        mod_files = sorted((ROOT / "data/orville").rglob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        declared = set()
        keys = set()
        for path in mod_files:
            if path.name.endswith(".backup"):
                continue
            text = path.read_text(encoding="utf-8")
            keys.update(re.findall(r'(?m)^system "([^"]+)"', text))
            for block in re.split(r'(?m)^(?=system ")', text)[1:]:
                key = re.match(r'system "([^"]+)"', block).group(1)
                if re.search(r'(?m)^\t"display name" "[^"]+"', block):
                    declared.add(key)
        self.assertGreater(len(keys), 60, "orville system count changed unexpectedly")
        unnamed = sorted(keys - declared)
        self.assertEqual(
            unnamed, [],
            "every Orville system key needs a display name, not a raw engine key",
        )

        displays = effective_display_names("system")
        values = collections.Counter(displays[key] for key in keys)
        duplicates = sorted(value for value, count in values.items() if count > 1)
        self.assertEqual(
            duplicates, [],
            "no two Orville systems may share a display name",
        )

    def test_renamed_wormhole_key_is_not_repeated_in_planet_prose(self):
        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        block = re.search(
            r'(?ms)^planet "Successor Wormhole"\n(.*?)(?=^planet |\Z)', text
        )
        self.assertIsNotNone(block, "the wormhole's planet block must remain addressable by its key")
        if block is not None:
            self.assertNotIn("Successor Wormhole", block.group(1))

        # Round 168: no templated stock filler may return to planet spaceports.
        self.assertNotIn(
            "fused regolith", text,
            "spaceports must be distinct, in-voice prose, not a shared template",
        )
        spaceports = [
            line.strip() for line in text.splitlines()
            if line.strip().startswith("spaceport ")
        ]
        self.assertEqual(
            len(spaceports), len(set(spaceports)),
            "no two planet spaceports may share identical text",
        )

        # Round 169: the same must hold for planet descriptions.
        descriptions = [
            line.strip() for line in text.splitlines()
            if line.strip().startswith("description `")
        ]
        for phrase in ("Ice sheets hundreds of meter", "Ice sheets hundreds of metre",
                       "canyons that remember water", "grey lakes that freeze again"):
            self.assertNotIn(phrase, text, f"templated description phrase survived: {phrase}")
        self.assertEqual(
            len(descriptions), len(set(descriptions)),
            "no two planet descriptions may share identical text",
        )

        # Round 170: the remaining generated skeleton families were rewritten;
        # ban their openers and any new first-six-word template family of 4+.
        prose_lines = [
            line.strip().split("`", 1)[1].lstrip('"')
            for line in text.splitlines()
            if line.strip().startswith(("spaceport `", "description `"))
        ]
        for phrase in (
            "Dunes of rust-coloured sand march", "Dunes run to every horizon",
            "The spaceport is a temporary structure", "The spaceport is quiet and cool",
            "The spaceport is a place of", "The sky is a black vault",
            "Lighted pads, working cranes", "The spaceport is a model of",
            "The fuelling rigs never rest", "An ancient moon, airless",
            "Two shifts, one pad", "The spaceport is precise to the centimetre",
            "The spaceport is grown rather than built",
            "The spaceport is decorated with the genealogies",
            "The spaceport is built into the wall", "The authority logs every arrival",
            "Small, dark and frozen", "Loads go one way, stories the other",
            "Cramped, busy and calm", "Berths are scarce, ships are patient",
            "A practical port that has grown", "A brisk commercial port that moves",
            "A ball of rock and water-ice",
        ):
            self.assertFalse(
                any(body.startswith(phrase) for body in prose_lines),
                f"templated planet prose opener survived: {phrase}",
            )

        skeletons = collections.Counter()
        for prose_file in ("data/orville/planets.txt", "data/orville/race systems.txt",
                           "data/orville/systems.txt"):
            for line in (ROOT / prose_file).read_text(encoding="utf-8").splitlines():
                s = line.strip()
                if not (s.startswith("description `") or s.startswith("spaceport `")):
                    continue
                body = s.split("`", 1)[1].rsplit("`", 1)[0].strip('"')
                words = re.findall(r"[A-Za-z']+", body.lower())
                if len(words) >= 6:
                    skeletons[" ".join(words[:6])] += 1
        # Round 171: finish the category — no first-six-word skeleton may
        # reach 3 lines across the three prose files either.
        worst = skeletons.most_common(1)
        self.assertLess(
            worst[0][1] if worst else 0, 3,
            "planet prose must not collapse into a 3+ line template family: %s" % (worst[:1],),
        )

        # Round 176: canned lore sentences reused verbatim across many worlds
        # are filler; no full sentence (25+ chars) may repeat 5+ times across
        # the three prose files. each world's lore sentence must be its own.
        sentence_counts = collections.Counter()
        for prose_file in ("data/orville/planets.txt", "data/orville/race systems.txt",
                           "data/orville/systems.txt"):
            for line in (ROOT / prose_file).read_text(encoding="utf-8").splitlines():
                m = re.match(r'^\s*(description|spaceport)\s+`(.*)`\s*$', line)
                if not m:
                    continue
                for part in re.split(r'(?<=[.!?])\s+', m.group(2)):
                    part = part.strip()
                    if len(part) >= 25:
                        sentence_counts[part] += 1
        repeated = [(s, c) for s, c in sentence_counts.items() if c >= 5]
        self.assertEqual(
            repeated, [], "canned prose sentence reused 5+ times: %s" % (repeated[:3],),
        )

        # Round 177: the 5+ threshold still left 45 families at 3-4 uses. No
        # full sentence (25+ chars) may now repeat 3+ times across the prose
        # files — every world's lore sentence must be its own.
        # Round 178: the 3+ threshold still left 69 families at exactly twice.
        # No full sentence (25+ chars) may now repeat 2+ times across the prose
        # files — every world's lore sentence must be entirely its own.
        repeated2 = [(s, c) for s, c in sentence_counts.items() if c >= 2]
        self.assertEqual(
            repeated2, [], "canned prose sentence reused 2+ times: %s" % (repeated2[:3],),
        )

        # Round 172: a canonised display name must not be contradicted by the
        # prose lead in the same planet block. Walk planets.txt with explicit
        # top-level scoping so a renamed key cannot leak back in as a lead.
        displays = effective_planet_display_names()
        active_key = None
        stale = []
        for raw in text.splitlines():
            header = re.match(r'^planet "([^"]+)"', raw)
            if header:
                active_key = header.group(1)
                continue
            if raw and not raw.startswith(("\t", " ", "#")):
                active_key = None
                continue
            match = re.match(r'^\s*(description|spaceport) `(.+)`\s*$', raw)
            if not match or active_key is None:
                continue
            display = displays.get(active_key, active_key)
            if display == active_key:
                continue
            body = match.group(2)
            for old in (active_key, re.split(r"[\s'’]", active_key)[0]):
                if not old or old.lower() in display.lower():
                    continue
                if re.match(r'^' + re.escape(old), body, re.IGNORECASE):
                    stale.append((active_key, display, match.group(1), body[:48]))
                    break
        self.assertEqual(
            stale, [],
            "planet prose must open with the effective display name, not the stock key",
        )

        # Round 174: mission descriptions must not fall back on the generic
        # "Carry the ... to <destination>." fetch-quest closer; each mission
        # states its own in-character stake instead (keys/logs untouched).
        generic_closer = re.compile(
            r'^\s*description "[^"]*Carry (?:the|a|an) [^.]{0,60} to <destination>\.\s*"\s*$'
        )
        templated = []
        for name in (
            "kaylon arc.txt", "orville campaign.txt", "race arcs.txt",
            "encounters_storytelling.txt", "kaylon campaign.txt",
            "quartermaster.txt", "jobs.txt",
        ):
            path = ROOT / "data/orville" / name
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if generic_closer.match(line):
                    templated.append(f"{name}:{number}")
        self.assertEqual(
            templated, [],
            "mission descriptions must close on an in-character beat, not the generic carry-to token",
        )
        # Round 175: no mission description may open with the bare imperative
        # "Carry ..." receipt that replaced a scene in the stock renderer.
        receipt_openers = []
        for name in (
            "kaylon arc.txt", "orville campaign.txt", "race arcs.txt",
            "encounters_storytelling.txt", "kaylon campaign.txt",
            "quartermaster.txt", "jobs.txt",
        ):
            path = ROOT / "data/orville" / name
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if re.match(r'^\s*description "Carry\b', line):
                    receipt_openers.append(f"{name}:{number}")
        self.assertEqual(
            receipt_openers, [],
            "mission descriptions must open on the situation, not a Carry imperative",
        )
        # Round 177: the last shared dialogue frames in race arcs -- seven
        # "The warning is about ..." explain payoffs, three "The envoy has come
        # to ask ..." payoffs and two editorial survey-contact leads. Each is
        # now voiced from its own mission; keep the templates from returning.
        arc = (ROOT / "data/orville/race arcs.txt").read_text(encoding="utf-8")
        templates = {
            "The warning is about the Kaylon": r'^\t\t\t`The warning is about\b',
            "The warning is about what the Nyxian": r'^\t\t\t`The warning is about what\b',
            "The envoy has come to ask": r'^\t\t\t`The envoy has come to ask\b',
            "editorial survey-contact lead": r'^\tdescription "Union survey contact \(',
        }
        offenders = []
        for label, pattern in templates.items():
            for number, line in enumerate(arc.splitlines(), 1):
                if re.match(pattern, line):
                    offenders.append(f"{label} at line {number}")
        self.assertEqual(
            offenders, [],
            "race-arc payoffs must be voiced per species, not from a shared frame: "
            + "; ".join(offenders),
        )

    def test_exposed_legacy_faction_labels_use_orville_display_names(self):
        displays = effective_display_names("government")
        expected = {
            "Builder": "Kaylon Builders",
            "Scar's Legion": "Unregistered Raiders",
            "Scar's Legion (Killable)": "Unregistered Raiders",
        }
        for key, value in expected.items():
            with self.subTest(government=key):
                self.assertEqual(displays.get(key), value)

    def test_gelatin_is_removed_from_faction_labels_and_trade_data(self):
        mod_files = list((ROOT / "data/orville").rglob("*.txt")) + list(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        offenders = [str(path.relative_to(ROOT)) for path in mod_files if "Gelatin" in path.read_text(encoding="utf-8")]
        self.assertEqual(offenders, [], "obsolete Gelatin references must not leak into faction data")
        self.assertNotIn("Gelatin", effective_display_names("government"))

    def test_hemblicite_and_janisi_trading_use_their_real_government_keys(self):
        path = ROOT / "data/zz-orville/zzz exchange economies.txt"
        text = path.read_text(encoding="utf-8")
        for key, model, allocation in (
            ("Bunrodea", "market", "Hemblicite exchange"),
            ("Korath", "state-controlled", "Janisi exchange"),
        ):
            with self.subTest(government=key):
                match = re.search(
                    rf'(?ms)^government "{re.escape(key)}"\n(.*?)(?=^government |\Z)',
                    text,
                )
                self.assertIsNotNone(match, f"{key} must own its exchange economy")
                self.assertIn(f'economy "{model}"', match.group(1))
                self.assertIn(f'allocation name "{allocation}"', match.group(1))

    def test_exchange_economies_are_wired_to_real_government_keys(self):
        """Round 182: an exchange block must name a key that actually exists.

        `Set<T>::Get` (Set.h:31) returns &data[name], so a root-level
        `government "X"` creates an empty Government for X whether or not X is
        defined anywhere else, and Government::Load stamps trueName from the
        node (Government.cpp:152) -- so the parser stays silent. But no planet,
        fleet or mission resolves to a phantom key, so the allocation it
        declares is never earned and never spent. Eight blocks (Bruidian,
        Kamalid, Alibar, Chak'tal, Dakeeli, Raider, Retepsian, Retepsian
        Science) named a species DISPLAY name instead of the key carrying it.
        """
        exchange = ROOT / "data/zz-orville/zzz exchange economies.txt"
        # A key defined only inside the exchange file is a phantom by definition.
        phantom_only = set()
        for line in exchange.read_text(encoding="utf-8").splitlines():
            m = re.match(r'^government "([^"]+)"', line)
            if m:
                phantom_only.add(m.group(1))
        defined_elsewhere = set()
        for path in sorted(ROOT.glob("data/**/*.txt")):
            if path == exchange:
                continue
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(r'^government "([^"]+)"', line)
                if m:
                    defined_elsewhere.add(m.group(1))
        phantoms = sorted(phantom_only - defined_elsewhere)
        self.assertEqual(
            phantoms, [],
            "exchange economies must name real government keys, not display names: "
            + ", ".join(phantoms),
        )

        # The retired allocation names must not come back as orphans either.
        # "Crildari exchange" was renamed to "Kamalid exchange" (same key, canon
        # display); "Bruidian exchange" stays live on Kor Efret/Drak.
        text = exchange.read_text(encoding="utf-8")
        self.assertNotIn('allocation name "Crildari exchange"', text)

    def test_no_location_filter_names_a_phantom_government(self):
        """Round 182: a news/mission location filter on a phantom key never matches.

        LocationFilter::Matches compares the planet's government pointer against
        the set it holds (LocationFilter.cpp:360). A filter naming a key that no
        planet uses can therefore never fire, and the news item carrying it is
        silently dead -- `unn extra retepsian exchange` was exactly that.
        """
        defined = set()
        for path in sorted(ROOT.glob("data/**/*.txt")):
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                m = re.match(r'^government "([^"]+)"', line)
                if m:
                    defined.add(m.group(1))
        offenders = []
        for path in sorted(ROOT.glob("data/**/*.txt")):
            in_location = False
            depth = 0
            for number, line in enumerate(
                path.read_text(encoding="utf-8", errors="replace").splitlines(), 1
            ):
                text = line.strip()
                if not text or text.startswith("#"):
                    continue
                level = indent(line)
                if level == 0:
                    in_location = False
                    continue
                if text == "location":
                    in_location, depth = True, level
                    continue
                if in_location and level <= depth:
                    in_location = False
                if in_location:
                    m = re.match(r'^"?government"? "([^"]+)"', text)
                    if m and m.group(1) not in defined:
                        offenders.append(f"{path.relative_to(ROOT)}:{number}: {m.group(1)}")
        self.assertEqual(
            offenders, [],
            "location filters must name a government key some planet actually uses: "
            + "; ".join(offenders),
        )

    def test_every_government_owning_a_system_or_planet_has_an_exchange(self):
        """Round 183: the inverse of the phantom-key defect.

        Round 182 removed blocks naming keys that owned nothing. The opposite
        defect was larger and survived it: 33 keys that DO own systems or
        planets declared no `allocation name` anywhere, so
        `EconomyPolicy::TradesWithPlayer()` (Economy.h:123) was false at every
        one of their ports -- TradingPanel refused sales and purchases,
        Outfitter/Shipyard priced against a zero balance, and `Mission::Do`
        (Mission.cpp:1374) skipped `Earn()`, so serving those governments paid
        nothing. A reachable government with no resource is a dead market.
        """
        allocations = effective_allocations()
        owners = government_owners()
        # Stock bodies with no economy at all: uninhabited space, the derelict
        # asteroid, and the wormhole marker. They own no port that trades.
        exempt = {"Uninhabited", "Magic Asteroid", "Wormhole Alpha"}
        offenders = [
            f"{key} ({count} systems/planets)"
            for key, count in sorted(owners.items(), key=lambda item: -item[1])
            if key not in exempt and not allocations.get(key)
        ]
        self.assertEqual(
            offenders, [],
            "governments that own systems or planets must declare an exchange "
            "resource, or their ports never trade: " + "; ".join(offenders),
        )

    def test_one_exchange_resource_per_display_name(self):
        """Round 183: a species' balance must not be split across two conditions.

        Three display names were each served by two resources (Bruidian by
        "Bruidian exchange" and "Vyrmeid exchange", Krill Theocracy by "Krill
        exchange" and "Planetary Union Corporate exchange", Olix by "Olix
        exchange" and "Incipias exchange"), so a captain who served one key of a
        species could not spend the balance earned serving another.
        """
        displays = effective_display_names("government")
        allocations = effective_allocations()
        by_display = collections.defaultdict(set)
        for key, resources in allocations.items():
            if resources:
                by_display[displays.get(key, key)].update(resources)
        offenders = [
            f"{display}: {', '.join(sorted(resources))}"
            for display, resources in sorted(by_display.items())
            if len(resources) > 1
        ]
        self.assertEqual(
            offenders, [],
            "one display name must map to exactly one exchange resource: "
            + "; ".join(offenders),
        )

    def test_rethemed_governments_use_the_species_shown_in_their_systems(self):
        displays = effective_display_names("government")
        expected = {
            "Bunrodea": "Hemblicite",
            "Bunrodea (Erabu)": "Hemblicite Forgeholds",
            "Bunrodea (Guard)": "Hemblicite Guard",
            "Bunrodea (Megasa)": "Hemblicite Keepers",
            "Korath": "Janisi",
            "Korath (Civilian)": "Janisi Civilian",
            "Korath Nanobots": "Janisi Nanobots",
        }
        for key, value in expected.items():
            with self.subTest(government=key):
                self.assertEqual(displays.get(key), value)

        # Round 173: no player-visible display name in the mod may carry a
        # stock-franchise noun. Engine keys are deliberately unchanged; only
        # the values are swept, so this cannot orphan a reference.
        banned = re.compile(
            r"\b(?:Nettle|Orchid|Ophrys|Sestor|Mereti|Arach|Heliarch|Kimek|"
            r"Saryd|Wanderer|Successor|Coalition|Hai|Korath|Pug|Goth|Silurian|"
            r"Bender|Tzenketh|Motilali|Moritali|Crildari|Quarg|Navarian|"
            r"Meridian|Orfan|Botwin|Tandoga|Kael\w*)\b", re.IGNORECASE,
        )
        offenders = []
        for mod_root in ("data/orville", "data/zz-orville"):
            for path in sorted((ROOT / mod_root).glob("*.txt")):
                for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    match = re.match(r'^\s*"display name" "([^"]*)"', line)
                    if match and banned.search(match.group(1)):
                        offenders.append(f"{path.name}:{number}: {match.group(1)}")
        self.assertEqual(offenders, [], "stock-franchise nouns survived in display names")

    def test_choice_flags_are_read_somewhere(self):
        """Every choice flag set in the mod -- campaign `orville: *` outcomes
        and the dated incident events' faction outcomes -- must be read by a
        later branch/condition, or the choice has no consequence."""
        mod_files = list((ROOT / "data/orville").rglob("*.txt")) + list(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        set_flags, read_flags = set(), set()
        for path in mod_files:
            text = path.read_text(encoding="utf-8")
            flag_re = r'((?:orville:|krill conflict:|moclan schism:|moclan standing:|calivon incident:|calivon standing:|crildari conflict:|calivon artifact:|union standing:) [^"]+)'
            set_flags.update(re.findall(r'set "' + flag_re + r'"', text))
            # Flag reads are `has`/`if`/`not` conditions, including the condition
            # child under a `branch` node.
            read_flags.update(re.findall(r'(?:if|not|has) "' + flag_re + r'"', text))
        unread = sorted(set_flags - read_flags)
        self.assertEqual(unread, [], f"choice flags set but never read: {unread}")

        # A callback that echoes an earlier choice must open *after* the
        # scene it comments on. A conversation that starts on a branch/label
        # shows the echo before the scene exists; worse, a branch that jumps
        # back to a label above itself loops forever and skips every later
        # condition. Scan every mod conversation: the first node must be
        # narrative, not a condition/callback node.
        for path in mod_files:
            text = path.read_text(encoding="utf-8")
            for match in re.finditer(r"(?m)^(\s*)conversation\s*$", text):
                level = len(match.group(1))
                for node in text[match.end():].splitlines():
                    stripped = node.strip()
                    if not stripped:
                        continue
                    if len(node) - len(node.lstrip("\t")) <= level:
                        break
                    if stripped.startswith("`"):
                        break  # narrative opener reached
                    self.assertNotRegex(
                        stripped,
                        r"^(branch|label|has|if|not|or|and|set|action|goto)\b",
                        f"{path.relative_to(ROOT)}: conversation opens on a "
                        f"consequence callback before the scene: {stripped}",
                    )

        # Narrative pacing: a consequence callback may only echo a beat the
        # player has already played. Campaign labels (`orville arc: <name>`)
        # are set on mission completion; a branch reading one in an earlier
        # step is always false and silently collapses to its default. Round
        # 166 relocated three such forward echoes; keep the audit permanent.
        campaign_lines = (ROOT / "data/orville/orville campaign.txt").read_text(
            encoding="utf-8").splitlines()
        starts = [i for i, line in enumerate(campaign_lines)
                  if line.startswith('mission "')]
        spans = list(zip(starts, starts[1:] + [len(campaign_lines)]))

        def step_for(a, b):
            for line in campaign_lines[a:b]:
                m = re.search(r'set "orville arc: step(\d+)"', line)
                if m:
                    return int(m.group(1))
            return None

        label_set_steps = {}
        for a, b in spans:
            step = step_for(a, b)
            for line in campaign_lines[a:b]:
                for name in re.findall(r'set "(orville arc: [^"]+)"', line):
                    label_set_steps.setdefault(name, set()).add(step)
        for i, line in enumerate(campaign_lines):
            if not line.strip().startswith("branch ") or i + 1 >= len(campaign_lines):
                continue
            read = re.search(r'has "(orville arc: [^"]+)"', campaign_lines[i + 1])
            if not read:
                continue
            source = next((step_for(a, b) for a, b in spans if a <= i < b), None)
            set_steps = {s for s in label_set_steps.get(read.group(1), set())
                         if s is not None}
            if source is not None and set_steps and min(set_steps) > source:
                self.fail(
                    f"orville campaign.txt:{i + 1}: step {source} echoes "
                    f"{read.group(1)!r}, set only at step(s) {sorted(set_steps)}"
                )

        # The final "accept" option of a chapter is the captain's voice. The
        # "I'll take/carry the ..." opener is logistics filler: it reads
        # identically on dozens of unrelated episodes and erases the scene
        # that came before it, even when a second clause follows. Every such
        # opener was rewritten in Round 165; ban the whole template so it
        # cannot creep back in through a generated option.
        for path in mod_files:
            text = path.read_text(encoding="utf-8")
            for lineno, line in enumerate(text.splitlines(), 1):
                m = re.match(r'^\t{4}`\t"([^"]+)"`$', line)
                if not m:
                    continue
                option = m.group(1)
                if re.match(r"^I'll (?:take|carry|fly the)\b", option):
                    self.fail(
                        f"{path.relative_to(ROOT)}:{lineno}: mechanical accept "
                        f"option instead of an in-character one: {option!r}"
                    )

    def test_jobs_award_service_not_just_credits(self):
        """In the Union's post-scarcity economy credits buy almost nothing, so
        a job that pays only <payment> is dead content. Every job with a
        payment must also award reputation or allocation on completion."""
        offenders = []
        for path in sorted((ROOT / "data/orville").glob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").glob("*.txt")
        ):
            text = path.read_text(encoding="utf-8")
            for m in re.finditer(r'mission "([^"]+)"(.*?)(?=\nmission "|\Z)', text, re.S):
                name, body = m.group(1), m.group(2)
                # Only the job board: a `job` (or `repeat`) mission that pays.
                if not re.search(r'^\t(?:job|repeat)$', body, re.M):
                    continue
                if not re.search(r'payment \d+', body):
                    continue
                oc = re.search(r'on complete\n((?:\t+[^\n]*\n)+)', body)
                if not oc:
                    continue
                if not re.search(r'"(?:reputation: \w+|union allocation)" \+=', oc.group(1)):
                    offenders.append(f"{path.name}: {name}")
        self.assertEqual(offenders, [], "jobs paying credits but no service: " + "; ".join(offenders))

    def test_reputation_gates_are_reachable(self):
        """No requisition may demand more standing than the rank it requires.

        Rank thresholds live in data/orville/ranks.txt (30/60/90/150/200 for
        ranks 1-5). A requisition gated on both a rank and a reputation value
        must never ask for more reputation than that rank already proves, or
        the entry is permanently unreachable -- the bug that locked the
        cruisers behind 120/100 standing while Commander required 150.
        """
        ranks = (ROOT / "data/orville/ranks.txt").read_text(encoding="utf-8")
        # rank number -> reputation required to hold it
        rank_rep = {}
        blocks = re.split(r'\nmission "', ranks)
        for block in blocks:
            rank = re.search(r'"union rank" == (\d+)', block)
            rep = re.search(r'"reputation: Republic" >= (\d+)', block)
            if rank and rep:
                rank_rep[int(rank.group(1))] = int(rep.group(1))
        self.assertTrue(rank_rep, "no rank thresholds found in ranks.txt")

        gov = (ROOT / "data/orville/governments.txt").read_text(encoding="utf-8")
        offenders = []
        # Walk each requisition entry's requires block.
        for entry in re.split(r'\n\t\t\t(?:ship|outfit|supplies) "', gov)[1:]:
            name = entry.split('"')[0]
            req = re.search(r'requires\n((?:\t+[^\n]*\n)+)', entry)
            if not req:
                continue
            body = req.group(1)
            rank = re.search(r'"union rank" >= (\d+)', body)
            rep = re.search(r'"reputation: Republic" >= (\d+)', body)
            if not (rank and rep):
                continue
            need_rank, need_rep = int(rank.group(1)), int(rep.group(1))
            proven = rank_rep.get(need_rank)
            if proven is not None and need_rep > proven:
                offenders.append(
                    f"{name}: rank {need_rank} proves {proven} standing, "
                    f"but entry demands {need_rep}"
                )
        self.assertEqual(offenders, [], "unreachable reputation gates: " + "; ".join(offenders))

    def test_reputation_is_bounded(self):
        """The Union's service ladder must be capped, or reputation can be
        farmed past the highest rank the Council awards. Bounds may live in
        data/orville/governments.txt or in a zz-orville mechanics override."""
        sources = [(ROOT / "data/orville/governments.txt")]
        sources += sorted((ROOT / "data/zz-orville").glob("*.txt"))
        for key in ("Republic", "Republic (Friendly)"):
            found = False
            for path in sources:
                text = path.read_text(encoding="utf-8")
                block = re.search(
                    r'government "%s"\n((?:[ \t]+[^\n]*\n|[ \t]*\n)*)' % re.escape(key), text
                )
                if block and re.search(
                    r'reputation\s*\n(?:[ \t]+[^\n]*\n)*?[ \t]+max \d+', block.group(1)
                ):
                    found = True
                    break
            self.assertTrue(
                found,
                f"government {key} has no reputation max anywhere; "
                "standing can be farmed past the rank ladder",
            )

    def test_campaign_chapters_open_with_a_scene_not_a_callback(self):
        """Round 180: the pacing rule that a chapter must open on narrative.

        A conversation whose first body node is `branch`/`has`/`label` shows a
        consequence echo before the scene it comments on exists. This walks
        every campaign conversation and asserts the first node is a backtick
        line, and that no chapter's opening beat is a bare callback.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        starts = [i for i, l in enumerate(lines) if l.startswith('mission "')]
        spans = list(zip(starts, starts[1:] + [len(lines)]))
        self.assertEqual(len(spans), 50, "campaign must hold 50 chapters")
        for a, b in spans:
            block = lines[a:b]
            name = next(
                (re.match(r'\tname "(.+?)"', l).group(1)
                 for l in block if l.startswith('\tname "')),
                "<unnamed>",
            )
            try:
                ci = block.index("\t\tconversation")
            except ValueError:
                self.fail(f"{name}: no conversation block")
            body = [l for l in block[ci + 1:] if l.strip()]
            self.assertTrue(body, f"{name}: empty conversation")
            self.assertTrue(
                body[0].strip().startswith("`"),
                f"{name}: conversation opens on a consequence callback "
                f"before the scene: {body[0].strip()!r}",
            )

    def test_outfit_display_names_are_unique_per_key(self):
        """Round 181: one display name per outfit key, and no shared values.

        `data/zz-orville/outfit display names.txt` sorts last, so its blocks
        silently won 66 keys that `data/orville/faction names.txt` and
        `data/orville/outfits.txt` already named -- the earlier, faction-correct
        names were dead. A second copy is not a second opinion: it is a shadow
        that hides the name the item's origin actually calls for.
        """
        seen = {}
        mod_files = sorted((ROOT / "data/orville").rglob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        for path in mod_files:
            active = None
            for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
                text = raw.strip()
                if not text or text.startswith("#"):
                    continue
                level = indent(raw)
                try:
                    tokens = shlex.split(text, comments=True)
                except ValueError:
                    continue
                if not tokens:
                    continue
                if level == 0:
                    active = tokens[1] if tokens[0] == "outfit" and len(tokens) > 1 else None
                elif level == 1 and active and tokens[0] == "display name" and len(tokens) > 1:
                    seen.setdefault(active, []).append(
                        (str(path.relative_to(ROOT)), tokens[1])
                    )
        conflicts = {
            key: values
            for key, values in seen.items()
            if len({value for _, value in values}) > 1
        }
        self.assertEqual(
            conflicts, {},
            "an outfit key must carry one display name, not one per file: "
            + "; ".join(f"{key} -> {values}" for key, values in sorted(conflicts.items())),
        )
        by_value = {}
        for key, values in seen.items():
            for _, value in values:
                by_value.setdefault(value, []).append(key)
        shared = {value: keys for value, keys in by_value.items() if len(keys) > 1}
        self.assertEqual(
            shared, {},
            "two outfit keys must not share one display name: "
            + "; ".join(f"{value!r} -> {keys}" for value, keys in sorted(shared.items())),
        )

    def test_every_mission_cargo_is_a_defined_commodity(self):
        """Round 181: no mission may carry a cargo name the game cannot price.

        Nine episode cargoes (`Union Temporal Survey`, `Ceasefire Terms`, ...)
        were referenced by `cargo` lines but never defined as commodities, so
        Mission::Instantiate left them as raw special-cargo labels. Worse, the
        same code path indexes `commodity->items` unconditionally -- a defined
        commodity with no synonym children is a segfault inside
        PlayerInfo::Land, which `--parse-assets` cannot see.
        """
        defined = {}
        for path in sorted((ROOT / "data").rglob("*.txt")):
            active_trade = False
            current = None
            for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
                text = raw.strip()
                if not text or text.startswith("#"):
                    continue
                level = indent(raw)
                try:
                    tokens = shlex.split(text, comments=True)
                except ValueError:
                    continue
                if not tokens:
                    continue
                if level == 0:
                    active_trade = tokens[0] == "trade"
                    current = None
                    continue
                if not active_trade:
                    continue
                if level == 1 and tokens[0] == "commodity" and len(tokens) > 1:
                    current = tokens[1]
                    defined.setdefault(current, [0, len(tokens) >= 4])
                elif level == 2 and current and tokens[0] != "replicable":
                    defined[current][0] += 1
        used = set()
        undefined = []
        for path in sorted((ROOT / "data/orville").rglob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").rglob("*.txt")
        ):
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                m = re.match(r'\t*cargo "([^"]+)"', line)
                if m:
                    used.add(m.group(1))
                    if m.group(1) not in defined:
                        undefined.append(f"{path.name}:{number} {m.group(1)}")
        self.assertEqual(
            undefined, [],
            "every mission cargo must be a defined commodity: " + "; ".join(undefined),
        )
        childless = sorted(
            name
            for name, (children, _priced) in defined.items()
            if children == 0 and name in used
        )
        self.assertEqual(
            childless, [],
            "a commodity with no synonym children crashes PlayerInfo::Land: "
            + ", ".join(childless),
        )

    def test_race_arc_mission_names_are_unique(self):
        """Two missions with the same `name` are indistinguishable on the job
        board: the player sees two identical rows and cannot tell the Thetan
        contract from the Sargun one. Keys stay unique by construction; the
        display name is the only handle the player gets.

        Swept across every mod mission tier, not just the race arcs: the
        original defect was 50 of 106 race-arc missions sharing 17 names
        (7x "The Warning"), and a cross-tier collision with the Moclan
        tribunal story survived the first pass.
        """
        seen = collections.Counter()
        owners = collections.defaultdict(list)
        for path in sorted((ROOT / "data/orville").glob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").glob("*.txt")
        ):
            if path.name.endswith(".backup"):
                continue
            text = path.read_text(encoding="utf-8")
            for block in re.split(r'(?m)^(?=mission ")', text)[1:]:
                key_match = re.match(r'mission "(.+?)"', block)
                name = re.search(r'(?m)^\tname "(.+?)"', block)
                if not (key_match and name):
                    continue
                seen[name.group(1)] += 1
                owners[name.group(1)].append(f"{path.name}:{key_match.group(1)}")
        dupes = {n: owners[n] for n, c in seen.items() if c > 1}
        if dupes:
            self.fail(
                "missions share a display name: "
                + "; ".join(f"{n!r} -> {', '.join(v)}" for n, v in sorted(dupes.items()))
            )
        # The race-arc tier alone is 17 races x 6 chapters + 4 survey codas; a
        # collapse to a handful of names means a template was pasted over it.
        self.assertGreaterEqual(len(seen), 150, f"only {len(seen)} distinct mission names")

    def test_mission_cargo_matches_its_source_faction(self):
        """Round 180: a faction's stores must not ride a foreign courier.

        `Home: Xelaya Visit` shipped `Kaylon Mission Supplies` on a Xelayan
        home visit. The Union courier run is allowed to carry another
        faction's stores, but stores named for a faction must belong to the
        government the mission is sourced on.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        text = path.read_text(encoding="utf-8")
        blocks = re.split(r'(?m)^(?=mission ")', text)[1:]
        gov_to_good = {
            "Republic": "Union", "Krill": "Krill", "Moclan": "Moclan",
            "Kaylon": "Kaylon", "Coalition": "Xelayan",
            "Wanderer": "Retepsian", "Successor": "Calivon",
        }
        # Round 181: the same rule now covers the standalone encounter file,
        # where `Rescue: Krill Captive Transport` shipped Union stores on a
        # Krill distress call.
        for path in sorted((ROOT / "data/orville").glob("*.txt")):
            if path.name.endswith(".backup"):
                continue
            text = path.read_text(encoding="utf-8")
            for block in re.split(r'(?m)^(?=mission ")', text)[1:]:
                key = re.match(r'mission "(.+?)"', block).group(1)
                name = re.search(r'(?m)^\tname "(.+?)"', block)
                cargo = re.search(r'(?m)^\tcargo "([^"]+?) Mission Supplies"', block)
                src = re.search(r'(?ms)^\tsource\n(.*?)(?=^\t[a-z]|\Z)', block)
                if not (cargo and src):
                    continue
                gov = re.search(r'government "([^"]+)"', src.group(1))
                if not gov:
                    continue
                expected = gov_to_good.get(gov.group(1))
                # A Union courier may carry any faction's stores; a faction
                # planet may only carry its own.
                if gov.group(1) == "Republic" or expected is None:
                    continue
                if cargo.group(1) != expected:
                    self.fail(
                        f"{path.name} {name.group(1) if name else key}: source "
                        f"government {gov.group(1)!r} carries {cargo.group(1)!r} "
                        f"stores; expected {expected!r}"
                    )


    def test_moclan_hails_speak_canon_moclus_not_the_removed_fanon(self):
        """Round 187: the Moclan hail tier still spoke the register the canon
        bible deleted -- "ritual purity", "calculated sacrifice", "specimens",
        "decontamination", "the ritual of termination". That is the inverted
        Moclus (a Hegemony of ritual sacrifice) the conversion was supposed to
        have removed, and it is player-facing text on every Moclan contact.

        Canon Moclus (bible section 5): an industrialised planet under a
        Minister of Internal Affairs, public courts, eggs and the 21-day
        gestation, kodashik/gomaskah, ja'loja once a year, latchkum, an
        inorganic diet, nicotine as the acknowledged weakness, and correction
        by rehabilitation with no prisons.

        The guard reads only the `moclan` phrase blocks, so the Calivon zoo
        register ("specimens", "keepers", "collection") is untouched.
        """
        files = [
            ROOT / "data/orville/hails.txt",
            ROOT / "data/orville/hails bribes.txt",
        ]
        fanon = re.compile(
            r"ritual|sacrific|specimen|decontaminat|purif|the moclus's",
            re.IGNORECASE,
        )
        blocks = []
        for path in files:
            text = path.read_text(encoding="utf-8")
            for block in re.split(r"(?m)^(?=phrase \")", text)[1:]:
                name = re.match(r'phrase "([^"]+)"', block).group(1)
                if "moclan" in name:
                    blocks.append((path.name, name, block))
        self.assertGreaterEqual(
            len(blocks), 9, "the Moclan hail tier lost blocks unexpectedly"
        )

        offenders = []
        for filename, name, block in blocks:
            for line in block.splitlines():
                stripped = line.strip()
                # Only quoted `word` lines are player-facing; comments and the
                # phrase header are not, and the final block runs to EOF.
                if not stripped.startswith('"'):
                    continue
                if fanon.search(stripped):
                    offenders.append(f"{filename} phrase {name!r}: {stripped}")
        self.assertEqual(
            offenders, [], "Moclan hails must speak canon Moclus, not the fanon"
        )

        # The canon texture must actually be present, not merely absent of fanon.
        joined = " ".join(block for _, _, block in blocks)
        for anchor in ("court", "Moclus"):
            self.assertIn(
                anchor.lower(), joined.lower(),
                "the Moclan hails lost their canon anchor",
            )

    def test_no_system_shares_a_display_name_with_its_planet(self):
        """Round 186: the map, the jump overlay and the planet card all label a
        world by `System::DisplayName()` / `Planet::DisplayName()`. When a star
        and a planet in the SAME system carry the same value, the player sees
        one name for two objects: the jump overlay says "Midgard" for the star
        while the landing card says "Midgard" for the garden colony below it.

        Eight systems had drifted onto their own planet's label (Midgard
        System/Midgard Prime, Deep Region/Deep Region Prime, Deep Space/
        Mainsail Prime, Gendel 3/Gendel 3, Orville Space/Orville World,
        Bender/Bender, Orfan Tribes/Orfan Drift, Meridian Collective/Ef Osch).
        Round 185's guards only checked "a display name exists" and "no two
        planets share a value" -- neither looks across object kinds, and
        neither looks inside one system.

        Keys are untouched: only the star's player-facing value moved.
        """
        systems = effective_display_names("system")
        planets = effective_planet_display_names()

        # Which system each planet orbits, from every `object "<planet>"` node.
        orbit = collections.defaultdict(set)
        for path in sorted((ROOT / "data").rglob("*.txt")):
            if path.name.endswith(".backup"):
                continue
            current = None
            for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
                text = raw.strip()
                if not text or text.startswith("#"):
                    continue
                level = indent(raw)
                try:
                    tokens = shlex.split(text, comments=True)
                except ValueError:
                    continue
                if not tokens:
                    continue
                if level == 0:
                    current = tokens[1] if tokens[0] == "system" and len(tokens) > 1 else None
                elif level >= 1 and current and tokens[0] == "object" and len(tokens) > 1:
                    orbit[tokens[1]].add(current)

        collisions = []
        for planet, planet_name in planets.items():
            for system in orbit.get(planet, ()):
                if systems.get(system, system) == planet_name:
                    collisions.append(
                        f"system {system!r} and planet {planet!r} both display "
                        f"{planet_name!r}"
                    )
        self.assertEqual(
            sorted(collisions), [],
            "a star and its own planet must not share a display name",
        )

    def test_no_star_shares_a_display_name_with_any_planet(self):
        """Round 187: Round 186's guard only looks *inside* one system, so a
        star that had drifted onto a planet's label in a DIFFERENT system
        passed it. `Mirfak` displayed "Lorea" while the Janisi smelting world
        `Sessiliki Far` (in Kor Tar'bei) also displayed "Lorea": the jump
        overlay named the star after a world two jumps away.

        The map, the jump overlay and the planet card are three separate
        surfaces reading one flat namespace, so the check is global across
        kinds: no system value may equal any planet value.
        """
        systems = effective_display_names("system")
        planets = effective_planet_display_names()

        planet_values = collections.defaultdict(list)
        for key, value in planets.items():
            planet_values[value].append(key)

        collisions = sorted(
            f"system {key!r} displays {value!r}, already used by planet(s) "
            f"{', '.join(sorted(planet_values[value]))}"
            for key, value in systems.items()
            if value in planet_values
        )
        self.assertEqual(
            collisions, [],
            "a star and a planet anywhere on the map must not share a name",
        )

    # Worlds the conversion must never rename: the Sol system's own bodies are
    # the cradle of the setting, and Earth's job board still runs contracts to
    # them by name ("Transport farmers to Mars", "Transport tourists to Luna").
    SOL_CORE_WORLDS = {
        "Earth": "Earth",
        "Luna": "Luna",
        "Mars": "Mars",
        "Jupiter": "Jupiter",
    }

    def test_sol_core_worlds_keep_their_names_and_their_prose(self):
        """Round 188: a bulk "name every unnamed planet" pass walked
        `data/orville/planets.txt` and treated *any* planet whose display
        equalled its key as unnamed. Earth's own neighbours fell in: Luna
        became "Lene", Mars "Leta", Jupiter "Lise", and their descriptions
        were replaced with generated filler -- Mars read as an agricultural
        world with a cruiser line, Jupiter as a world that "has never been
        settled". The planet card, the map and the existing
        `destination "Mars"` / `destination "Luna"` job contracts then named
        two different places, and nothing in the parser or the structure
        checker can see it: the keys are stable and every reference resolves.

        The guard pins the player-facing value AND requires each block to
        still carry prose, so the tier cannot be emptied to satisfy it.
        """
        planets = effective_planet_display_names()
        for key, value in self.SOL_CORE_WORLDS.items():
            self.assertEqual(
                planets.get(key), value,
                f"the Sol system's {key} must display {value!r}",
            )

        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        for key, value in self.SOL_CORE_WORLDS.items():
            block = re.search(
                r'(?ms)^planet "%s"\n((?:\t[^\n]*\n)*)' % re.escape(key), text
            )
            self.assertIsNotNone(block, f"planet {key!r} must stay addressable")
            body = block.group(1)
            self.assertIn(
                f'"display name" "{value}"', body,
                f"{key}'s display line must read {value!r}",
            )
            self.assertRegex(
                body, r'(?m)^\tdescription `[^`]{80,}`',
                f"{key} must keep real prose, not a name-only stub",
            )
            # The generated filler this round removed must not come back.
            for filler in (
                "never been settled",
                "built around a deep natural harbour",
                "cruiser line",
                "old quarters",
            ):
                self.assertNotIn(
                    filler, body,
                    f"{key} carries generated filler prose ({filler!r})",
                )

    def test_union_core_systems_do_not_use_invented_catalog_syllables(self):
        """Round 188: twenty-nine Union core systems carried display names that
        were neither canon nor derived from their own prose -- `Pelane`,
        `Heseth`, `Aerar`, `Jasath`, `Zehath`, `Briane`, `Rinora`, `Gorald`,
        `Joror`, `Hesis`, `Sarek`, `Dorik`, `Briora`, `Dorea`, `Veyora`,
        `Selolan`, `Goreth`, `Delesh`, `Torande`, `Darnax`, `Wesande`,
        `Tovuri`, `Veleon`, `Kesira`, `Rhoeth`, `Ireyra`, `Torun`, `Wesun`.
        Each is a two-syllable invention applied to a star with no
        relationship to its neighbours, so the map reads as a random name
        generator rather than a place.

        The guard is deliberately narrow: it names the thirty keys and their
        replacement values, so a future pass that legitimately renames one of
        them must update this test in the same change. Keys are untouched --
        only the player-facing value moved.
        """
        expected = {
            "Acamar": "Nepadew", "Achernar": "Tarkas", "Al Dhanab": "Boseman",
            "Alderamin": "Caven", "Algol": "Dorado", "Alnair": "Florence",
            "Alpha Hydri": "Ephraim", "Alpheratz": "Sarius", "Ankaa": "Talun",
            "Bellatrix": "Maret", "Caph": "Kryll",
            "Delta Capricorni": "Vandicon", "Diphda": "Ithaca",
            "Fomalhaut": "Jintann Verge", "Gamma Cassiopeiae": "Kasara",
            "Hamal": "Lak'vai Gate", "Kugel": "Moclus Reach",
            "Markab": "Navidia", "Matar": "Olix",
            "Menkar": "Union Relay Station", "Mirach": "Retepsia Gate",
            "Moktar": "Sanctuary Gate", "Persian": "Tarazed Gate",
            "Polaris": "Velos Gate", "Ruchbah": "Xelaya Gate",
            "Scheat": "Yardarm", "Schedar": "Zehra",
            "Sheratan": "Anhkana Gate", "Zaurak": "Ekos Gate",
        }
        systems = effective_display_names("system")
        self.assertEqual(len(expected), 29, "the target tier must stay at 29")
        wrong = {
            key: systems.get(key) for key, value in expected.items()
            if systems.get(key) != value
        }
        self.assertEqual(
            wrong, {},
            "Union core systems must not carry invented catalog syllables",
        )


    def test_moons_do_not_use_generated_catalog_labels(self):
        """Round 189: twenty-eight moons still carried labels of the form
        `<System> IV a` / `<System> IV b` -- `Sargun IV a`, `Moclus IV b`,
        `Janisi IV a`. They are unique and they parse, but they read as
        catalogue rows rather than places, and the player meets them in the
        jump overlay and on the planet card.

        Each value is now drawn from that moon's own description (Ringsong
        for the ground that rings under a boot, Coldkeep for the Otranta
        dead, Halfsky for the banded bulk that fills half a black sky).
        The guard names every key and value so a future legitimate rename
        must update this test in the same change. Keys are untouched.
        """
        expected = {
            "Bender IV a": "Ringsong", "Bender IV b": "Plumelight",
            "Botwin League IV a": "Slowfall", "Botwin League IV b": "Flourfrost",
            "Goth IV a": "Hardline", "Goth IV b": "Stillstar",
            "Kael IV a": "Ringfrost", "Kael IV b": "Sheets",
            "Meridian Collective IV a": "Hardmark",
            "Meridian Collective IV b": "Unjudged",
            "Midgard System IV a": "Clanmark", "Midgard System IV b": "Frostmark",
            "Orfan Tribes IV a": "Waymark", "Orfan Tribes IV b": "Bearing",
            "Orville Space IV a": "Capsule", "Orville Space IV b": "Terrible Beauty",
            "Otranta IV a": "Coldkeep", "Otranta IV b": "Last Breath",
            "Silurians IV a": "Claimstone", "Silurians IV b": "Ironfrost",
            "Successor Houses IV a": "Greydeep",
            "Successor Houses IV b": "Dustcloak",
            "Tandoga IV a": "Stormwatch", "Tandoga IV b": "Halfsky",
            "Them IV a": "Termline", "Them IV b": "Longprint",
            "Tzenketh IV a": "Hollowfrost", "Tzenketh IV b": "Scrapline",
        }
        displays = effective_planet_display_names()
        wrong = {
            key: displays.get(key) for key, value in expected.items()
            if displays.get(key) != value
        }
        self.assertEqual(
            wrong, {},
            "moons must not carry generated `<System> IV a` catalog labels",
        )

        # The general form must be gone map-wide, not just in the named tier:
        # no planet may display a `<word> <roman|number> <letter>` row label.
        pattern = re.compile(r"^.* (?:[IVX]+|[0-9]+) [a-z]$")
        offenders = sorted(
            (key, value)
            for key, value in displays.items()
            if pattern.match(value or "")
        )
        self.assertEqual(
            offenders, [],
            "no planet may display a generated catalog row label",
        )


    # Non-canon invented government keys that a re-theme pass replaced with a
    # canon display name. The key stays (systems, fleets, missions, saves all
    # reference it); the player-facing string must not.
    RENAMED_GOVERNMENT_KEYS = (
        "Crildari", "Korath", "Quarg", "Successor", "Syndicate", "Heliarch",
        "Lunarium", "Remnant", "Ka'het", "Ka'sei", "Kor Mereti", "Kor Sestor",
        "Kor Efret", "Pug", "Avgi", "Bunrodea", "Gegno", "Conlatio",
        "Incipias", "Drak", "Sheragi", "Vyrmeid", "Rulei", "Hicemus",
        "Marauder", "Predecessor", "New Houses", "Old Houses",
        "People's Houses", "High Houses",
    )

    def test_mod_prose_does_not_speak_in_a_renamed_government_key(self):
        """Round 189: the display name is the player-facing name; the key is an
        engine ID. A re-theme pass that changes only `display name` leaves the
        old invented noun in dialog, descriptions and log headings, so the
        player reads `Crildari` in a transmission while the government card
        says `Kamalid`.

        Four Crildari prose lines in the diplomatic-mission event and one
        `log "Factions"` heading were the live cases. This guard covers every
        mod prose file so the next re-theme cannot leave the same hole.
        """
        mod_files = sorted((ROOT / "data/orville").rglob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        offenders = []
        for path in mod_files:
            if path.name.endswith(".backup"):
                continue
            for lineno, raw in enumerate(
                path.read_text(encoding="utf-8", errors="replace").splitlines(), 1
            ):
                text = raw.strip()
                if not text or text.startswith("#") or "`" not in text:
                    continue
                for key in self.RENAMED_GOVERNMENT_KEYS:
                    if re.search(r"\b%s\b" % re.escape(key), text):
                        offenders.append(
                            (path.name, lineno, key, text[:100])
                        )
        self.assertEqual(
            offenders, [],
            "mod prose must use the canon display name, not the engine key",
        )

    def test_no_planet_or_system_display_embeds_a_renamed_government_key(self):
        """Round 189: `New Houses Landing` was the last place a renamed
        government key survived in a player-facing value -- the government
        displays `Calivon (Off-Limits)`, so the landing field named for houses
        that were never built read as a faction that no longer exists. The
        world is `Staker's Landing` now, named for the claim-stakers its
        berths actually serve.
        """
        mod_files = sorted((ROOT / "data/orville").rglob("*.txt")) + sorted(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        offenders = []
        for path in mod_files:
            if path.name.endswith(".backup"):
                continue
            key = None
            for lineno, raw in enumerate(
                path.read_text(encoding="utf-8", errors="replace").splitlines(), 1
            ):
                text = raw.strip()
                if not text or text.startswith("#"):
                    continue
                if not raw.startswith("\t"):
                    m = re.match(r'(planet|system) "([^"]+)"', text)
                    key = m.group(2) if m else None
                elif key:
                    m = re.match(r'"display name" "([^"]*)"', text)
                    if not m:
                        continue
                    for renamed in self.RENAMED_GOVERNMENT_KEYS:
                        if re.search(r"\b%s\b" % re.escape(renamed), m.group(1)):
                            offenders.append(
                                (path.name, lineno, key, m.group(1), renamed)
                            )
        self.assertEqual(
            offenders, [],
            "no display name may embed a renamed government key",
        )


    def test_no_two_worlds_share_a_description_body(self):
        """Round 190: seventy-six worlds shared twenty cloned description
        bodies -- fourteen worlds all read `X is a <kind> world, its economy
        built on the shipyard that dominates the northern continent and on the
        farms that supply it`, five all read `its cities built underground to
        escape the heat of the furnaces above`, and so on. Each was unique
        enough to parse and to pass every display-name check, so the player
        met the same paragraph on a dozen worlds and the map read as filler.

        Every body is now grounded in that world's own name, system and
        government. The guard is structural: no description body may appear
        twice, and no body may be shorter than 80 characters (the four Sol
        bodies are exempt because they are canon and already carry prose).
        """
        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        blocks = re.split(r'(?m)^(?=planet ")', text)[1:]
        self.assertGreater(len(blocks), 700, "orville planet count changed")
        bodies = []
        for block in blocks:
            key = re.match(r'planet "([^"]+)"', block).group(1)
            m = re.search(r"(?m)^\tdescription `([^`]*)`", block)
            self.assertIsNotNone(m, "planet %s has no description" % key)
            if key not in CANON_PLANETS:
                bodies.append((key, m.group(1)))
        counts = collections.Counter(body for _, body in bodies)
        duplicates = sorted(
            (body, count) for body, count in counts.items() if count > 1
        )
        self.assertEqual(
            duplicates, [],
            "no two worlds may share a description body",
        )

        # The subtler form: a template body with the world's own name swapped
        # into the first clause. Fourteen worlds read `<name> is a <kind>
        # world, its economy built on the shipyard that dominates the northern
        # continent and on the farms that supply it` -- distinct strings, one
        # paragraph. Compare with the leading name and the leading predicate
        # stripped, so a re-cloned template cannot pass on a technicality.
        def skeleton(body: str) -> str:
            text = re.sub(r"^[^ ]+(?: [^ ]+)? is (?:a|an) ", "", body)
            return re.sub(r"\s+", " ", text).strip().lower()

        skel = collections.Counter(skeleton(body) for _, body in bodies)
        cloned = sorted(
            (body, count) for body, count in skel.items() if count > 1
        )
        self.assertEqual(
            cloned, [],
            "no two worlds may share a template description body",
        )

        thin = sorted(
            (key, len(body)) for key, body in bodies if len(body) < 80
        )
        self.assertEqual(
            thin, [],
            "every world needs a description of at least 80 characters",
        )

    def test_planet_description_prose_has_no_three_world_shared_frame(self):
        """Round 198: fifty-seven description frames were shared by three.

        The remaining clones ran through foundry worlds, zoo worlds, shipyard
        worlds, tracking stations, underground Janisi cities, frozen moons,
        agricultural straits and old-quarter ports.  Rewriting a twenty-five-
        world break-set -- one world from each family -- removed every one;
        the largest remaining description frame belongs to two worlds.  This
        guard keeps any six-word description frame from returning in three.
        """
        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        blocks = re.split(r'(?m)^(?=planet ")', text)[1:]
        frames = collections.defaultdict(set)
        for block in blocks:
            key = re.match(r'planet "([^"]+)"', block).group(1)
            match = re.search(r"(?m)^\tdescription `([^`]*)`$", block)
            if not match:
                continue
            words = re.findall(r"[a-z0-9']+", match.group(1).lower())
            for index in range(len(words) - 5):
                frames[" ".join(words[index:index + 6])].add(key)
        shared = sorted(
            (frame, sorted(keys))
            for frame, keys in frames.items()
            if len(keys) >= 3
        )
        self.assertEqual(
            shared, [],
            "three or more descriptions share a six-word frame: "
            + "; ".join(f"{frame!r}={keys}" for frame, keys in shared[:5]),
        )

    def test_spaceport_prose_has_no_three_world_shared_frame(self):
        """Round 197: thirty-four frontier spaceports were one boilerplate.

        The beacon worlds shared four variants of the same paragraph: land
        only when necessary, the regolith is stable/firm/load-bearing/slow to
        shift, and the beacon transmits "Union beacon. No services. Proceed
        at own risk."  All thirty-four now have their own approach, hazard
        and beacon voice, and the largest remaining spaceport frame belongs
        to two worlds.  This guard keeps any six-word spaceport frame from
        returning in three.
        """
        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        blocks = re.split(r'(?m)^(?=planet ")', text)[1:]
        frames = collections.defaultdict(set)
        for block in blocks:
            key = re.match(r'planet "([^"]+)"', block).group(1)
            match = re.search(r"(?m)^\tspaceport `([^`]*)`$", block)
            if not match:
                continue
            words = re.findall(r"[a-z0-9']+", match.group(1).lower())
            for index in range(len(words) - 5):
                frames[" ".join(words[index:index + 6])].add(key)
        shared = sorted(
            (frame, sorted(keys))
            for frame, keys in frames.items()
            if len(keys) >= 3
        )
        self.assertEqual(
            shared, [],
            "three or more spaceports share a six-word frame: "
            + "; ".join(f"{frame!r}={keys}" for frame, keys in shared[:5]),
        )

    def test_planet_prose_drops_em_dashes_and_cloned_family_openings(self):
        """Round 193-197: the largest cloned planet families were still live.

        The previous guard compared whole bodies and stripped only a leading
        name, so a template could survive by swapping the world name and
        appending one unique clause.  The first-wave, northern-shipyard,
        cratered-survey, airless-moon, snowfield, docking-arm, administrative-
        capital, colony, frozen-moon, tracking-station, harbor, old-quarters,
        shipyard-farm, Navidian, agricultural-strait, Janisi-emplacement,
        glowing-port, frontier-port, temperate-convoy, coastal-interior,
        Bruidian, furnace, sinkhole, wind, old-forest, busy-channel, dune,
        ash-and-slag, the last capital/administrative families, and the
        thirty-four-world beacon spaceport all did exactly that.  Their
        descriptions, many of their spaceports, and the remaining unicode em
        dashes in the planet and expansion prose are now gone.

        The check is intentionally narrow: these are the shared frames that
        were actually found in the player-visible text, not a ban on every
        common phrase.  A frame may appear once as an intentional echo; a
        second world using it means the template has returned.
        """
        paths = (
            "data/orville/planets.txt",
            "data/zz-orville/orville expansion.txt",
        )
        for relative in paths:
            text = (ROOT / relative).read_text(encoding="utf-8")
            self.assertNotIn(
                "\u2014", text,
                f"{relative}: player-visible prose must use an ASCII dash",
            )

        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        frames = (
            "settled in the first wave of expansion",
            "shipyard that dominates the northern continent",
            "bears the scars of a billion impacts",
            "is an airless moon of grey regolith",
            "has no permanent population",
            "a cold bright world of snowfields",
            "a sprawling complex of docking arms",
            "heavily populated and industrially developed",
            "deep space tracking station watches the",
            "coats every crater rim",
            "built around a deep natural harbor",
            "Union administrative capital and a large commercial port",
            "world on the union frontier its",
            "union jurisdiction its deep space tracking",
            "world under union administration the cities",
            "the long seasons are marked by",
            "the arrival and departure of the",
            "the cities are on the coast because the interior",
            "spaceport glows at night like",
            "landing fields are ringed with emplacements",
            "is a frontier world whose port",
            "built to outlast the argument that founded",
            "industry fills the northern continent agriculture the southern",
            "the interior is farms and automated",
            "the heat of the furnaces above",
            "surface pocked with sinks and caverns",
            "wind doesn't move it it screams",
            "forests older than any settlement",
            "is one of the busiest channels",
            "sea of dunes each crest sharp",
            "scorched plain of ash and slag",
            "industrial world with a union capital",
            "industrial world with a union administrative",
            "only when they must the regolith",
            "union beacon no services proceed",
            "proceed at own risk",
            "the regolith is stable",
            "the regolith is firm",
            "the regolith is slow to shift",
            "the regolith is load bearing",
            "the regolith is settled",
        )
        returned = sorted(
            (frame, text.lower().count(frame.lower()))
            for frame in frames
            if text.lower().count(frame.lower()) > 1
        )
        self.assertEqual(
            returned, [],
            "a cloned planet-description frame returned: "
            + ", ".join(f"{frame!r}={count}" for frame, count in returned),
        )

    def test_every_government_owning_a_world_has_a_full_hail_tier(self):
        """Round 191: fifteen government keys owned 68 systems and planets
        between them and declared no `friendly hail` / `hostile hail` pair at
        all. `Government::GetHail()` (Government.cpp:727) returns
        `phrase ? phrase->Get() : ""`, so hailing a ship of those factions
        rendered an empty panel -- no greeting, no warning, nothing. The
        parser cannot see it: an absent optional attribute is valid data, and
        every one of those worlds parsed clean at 0E/0W.

        The guard requires all four states (friendly, friendly disabled,
        hostile, hostile disabled) for every key that owns at least one
        system or planet, and it exempts only the bodies that own no port a
        captain can hail: uninhabited space, the derelict asteroid, and the
        wormhole marker. Bribe hails stay optional -- a post-scarcity Union
        government has nothing to accept, and `GetShipBribeRejectionHail()`
        already supplies a default.
        """
        required = (
            "friendly hail", "friendly disabled hail",
            "hostile hail", "hostile disabled hail",
        )
        declared = collections.defaultdict(set)
        for path in sorted((ROOT / "data").rglob("*.txt")):
            if path.name.endswith(".backup"):
                continue
            active = None
            for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
                text = raw.strip()
                if not text or text.startswith("#"):
                    continue
                level = indent(raw)
                try:
                    tokens = shlex.split(text, comments=True)
                except ValueError:
                    continue
                if not tokens:
                    continue
                if level == 0:
                    active = tokens[1] if tokens[0] == "government" and len(tokens) > 1 else None
                elif level == 1 and active and tokens[0] in required and len(tokens) > 1:
                    declared[active].add(tokens[0])

        exempt = {"Uninhabited", "Magic Asteroid", "Wormhole Alpha"}
        owners = government_owners()
        offenders = [
            f"{key} ({owners[key]} worlds) missing {', '.join(sorted(set(required) - declared[key]))}"
            for key in sorted(owners)
            if key not in exempt and owners[key] and set(required) - declared[key]
        ]
        self.assertEqual(
            offenders, [],
            "every government that owns a world needs all four hail states, "
            "or hailing its ships renders a blank panel",
        )

        # The tiers this round added must actually be present, not merely
        # absent of gaps -- a future sweep that deletes them has to fail here.
        for key, stem in (
            ("Bunrodea", "bunrodea"), ("Bunrodea (Guard)", "bunrodea guard"),
            ("Gegno", "gegno"), ("Gegno Scin", "gegno scin"),
            ("Gegno Vi", "gegno vi"), ("Predecessor", "predecessor"),
            ("Builder", "builder"), ("Drak", "drak"), ("Vyrmeid", "vyrmeid"),
            ("Incipias", "incipias"), ("Conlatio", "conlatio"),
            ("Rulei", "rulei"), ("Sheragi", "sheragi"),
        ):
            with self.subTest(government=key):
                self.assertEqual(
                    declared.get(key), set(required),
                    f"{key} must keep its four hail phrases ({stem})",
                )


    def test_world_governments_hail_in_orville_voice_and_are_understandable(self):
        """Round 192: two defects the parser cannot see.

        (1) 22 government keys owning ~190 worlds between them pointed their
        four hail states at STOCK Endless Sky phrases -- Coalition's
        "longcow ranch" lines, the human Syndicate set, the Successor house
        set, Avgi, Pug, untranslated Korath. The phrases resolve, so nothing
        is "referred to, but not fully defined" and the parser stays clean.

        (2) 28 world-owning keys declared a non-empty `language` that the
        player is never taught (no `set "language: X"` exists in the tree),
        so Ship::CanSendHail() (Ship.cpp:2045) returned false and HailPanel
        rendered "(An alien voice says something in a language you do not
        recognize.)" -- the Orville tiers written in Round 191 were
        unreachable for Bunrodea, Gegno and Builder.

        The guard requires every world-owning key to (a) resolve all four
        hail states to a phrase defined under data/orville/, and (b) have an
        empty effective language. Bribe hails stay optional.
        """
        hails, languages = effective_government_hails()
        sources = phrase_source_files()
        owners = government_owners()
        exempt = {"Uninhabited", "Magic Asteroid", "Wormhole Alpha"}

        stock_voiced = []
        for key in sorted(owners):
            if key in exempt or not owners[key]:
                continue
            for state in HAIL_STATES:
                phrase = hails[key].get(state)
                if not phrase:
                    continue
                where = sources.get(phrase, set())
                if where and not any(p.is_relative_to(ROOT / "data/orville") for p in where):
                    stock_voiced.append(f"{key} {state}={phrase}")

        self.assertEqual(
            stock_voiced, [],
            "every world-owning government must hail with a phrase defined "
            "under data/orville/, not a stock Endless Sky phrase",
        )

        unlearnable = [
            f"{key} ({owners[key]} worlds) language={languages[key]!r}"
            for key in sorted(owners)
            if key not in exempt and owners[key] and languages.get(key)
        ]
        self.assertEqual(
            unlearnable, [],
            "a world-owning government with a non-empty `language` can never "
            "be hailed: the player is taught no language anywhere in the tree",
        )

        # The three tiers written this round must stay, not merely be absent
        # of stock phrases -- a later sweep that deletes one fails here.
        for phrase in (
            "friendly xelaya", "hostile xelaya",
            "friendly disabled xelaya", "hostile disabled xelaya",
            "friendly raider clans", "hostile raider clans",
            "friendly disabled raider clans", "hostile disabled raider clans",
            "friendly janisi", "hostile janisi",
            "friendly disabled janisi", "hostile disabled janisi",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(
                    phrase, sources,
                    f"{phrase} must stay defined under data/orville/",
                )
                self.assertTrue(
                    any(p.is_relative_to(ROOT / "data/orville") for p in sources[phrase]),
                    f"{phrase} must be defined in data/orville/, not stock data",
                )

        # And the keys that were rewired must point at them.
        for key, phrase in (("Coalition", "friendly xelaya"),
                            ("Syndicate", "friendly raider clans"),
                            ("Korath", "friendly janisi")):
            with self.subTest(government=key):
                self.assertEqual(hails[key].get("friendly hail"), phrase)


    def test_paying_governments_have_orville_bribe_tiers(self):
        """Round 193: the last literal stock line in the mod.

        Eight world-owning keys carry a NON-ZERO `bribe` fraction, so
        HailPanel::KeyDown (HailPanel.cpp:362-398) takes the acceptance
        branch and Government::GetShipBribeAcceptanceHail()
        (Government.cpp:745) supplies the stock default
        "It's a pleasure doing business with you." unless the key declares
        its own phrase -- a credit line in a post-scarcity setting, and the
        only bribe text still literally Endless Sky.

        The guard requires every world-owning key with `bribe > 0` to
        declare both a ship acceptance and a ship rejection phrase, and
        every bribe phrase any world-owning key resolves to be defined
        under data/orville/. `bribe 0` keys are exempt: they can never
        reach the acceptance branch, and a post-scarcity Union government
        has nothing to accept.
        """
        hails, _ = effective_government_hails()
        bribes = effective_bribe_fractions()
        sources = phrase_source_files()
        owners = government_owners()
        exempt = {"Uninhabited", "Magic Asteroid", "Wormhole Alpha"}

        missing = []
        for key in sorted(owners):
            if key in exempt or not owners[key] or bribes.get(key, 0.) <= 0.:
                continue
            for state in ("ship bribe acceptance hail", "ship bribe rejection hail"):
                if state not in hails[key]:
                    missing.append(f"{key} ({owners[key]} worlds) missing {state}")
        self.assertEqual(
            missing, [],
            "a government that charges a bribe needs its own acceptance and "
            "rejection lines, or the engine serves the stock default",
        )

        stock = []
        for key in sorted(owners):
            if key in exempt or not owners[key]:
                continue
            for state, phrase in hails[key].items():
                where = sources.get(phrase, set())
                if where and not any(p.is_relative_to(ROOT / "data/orville") for p in where):
                    stock.append(f"{key} {state}={phrase}")
        self.assertEqual(
            stock, [],
            "bribe hails must be Orville lines, not stock Endless Sky text",
        )

        # The tiers written this round must stay -- a later sweep that
        # deletes one fails here rather than silently restoring the default.
        for phrase in ("raider clans ship bribe acceptance",
                       "raider clans ship bribe rejection",
                       "raider planet bribe acceptance",
                       "bruidian planet bribe rejection",
                       "dakeeli ship bribe acceptance",
                       "dakeeli planet bribe rejection",
                       "calivon ship bribe acceptance",
                       "calivon planet bribe acceptance"):
            with self.subTest(phrase=phrase):
                self.assertTrue(
                    any(p.is_relative_to(ROOT / "data/orville") for p in sources.get(phrase, set())),
                    f"{phrase} must stay defined under data/orville/",
                )

        for key, phrase in (("Syndicate", "raider clans ship bribe acceptance"),
                            ("Avgi", "dakeeli ship bribe acceptance"),
                            ("People's Houses", "calivon ship bribe acceptance")):
            with self.subTest(government=key):
                self.assertEqual(hails[key].get("ship bribe acceptance hail"), phrase)


    def test_fleet_keys_hail_in_orville_voice(self):
        """Round 194: the same defect one tier down.

        Round 192/193 covered keys that own WORLDS. Six keys own fleets but no
        world and still resolved their hail states to stock Endless Sky
        phrases (Deep Security -> "friendly deep", the Hai merchant and
        Unfettered keys -> "friendly hai" / "friendly unfettered" /
        "friendly civilian"). They are hailable in space, so the player hears
        stock text. The guard requires every key that owns a fleet to resolve
        its four hail states to a phrase defined under data/orville/.
        """
        hails, _ = effective_government_hails()
        sources = phrase_source_files()
        fleet_keys = fleet_owning_governments()
        exempt = {"Uninhabited", "Magic Asteroid", "Wormhole Alpha"}

        stock = []
        for key in sorted(fleet_keys):
            if key in exempt:
                continue
            for state in HAIL_STATES:
                phrase = hails[key].get(state)
                if not phrase:
                    continue
                where = sources.get(phrase, set())
                if where and not any(p.is_relative_to(ROOT / "data/orville") for p in where):
                    stock.append(f"{key} {state}={phrase}")
        self.assertEqual(
            stock, [],
            "a key that puts ships in space must hail with an Orville phrase, "
            "not a stock Endless Sky one",
        )

        for key, phrase in (("Deep Security", "friendly union navy"),
                            ("Hai Merchant", "friendly bruidian navy")):
            with self.subTest(government=key):
                self.assertEqual(hails[key].get("friendly hail"), phrase)


    def test_rethemed_keys_hail_in_orville_voice(self):
        """Round 195: the same defect one tier further out.

        Rounds 192-194 covered keys that own WORLDS and keys that own FLEETS.
        Extending the audit to every key whose DISPLAY NAME was re-themed to an
        Orville name found 19 more the player can still hear speaking stock End
        Sky, or that cannot hail at all:

          (a) all four hail states point at a STOCK phrase (Deep, Drak
              (Hostile), Drak (Incipias), Heliarch Test Dummy,
              Hai (Wormhole Access), Hai (Unfettered Challenger),
              Lunarium (Hidden));
          (b) the key declares NO hail states, so Government::GetHail()
              (Government.cpp:727) returns "" and the panel renders blank
              (Korath Nanobots, Ember Waste);
          (c) the key charges a non-zero `bribe` but declares no acceptance
              line, so GetShipBribeAcceptanceHail() serves the stock default
              (Bounty Hunter, Hai Merchant x3, Marauder, Militia, ...);
          (d) the key carries a `language` the player is never taught, so
              Ship::CanSendHail() (Ship.cpp:2045) blocks the hail entirely
              (Ka'het, Ka'het (Infighting), Ember Waste, Lunarium (Hidden)).

        The guard requires every re-themed key to resolve all four hail states
        to a phrase defined under data/orville/, to declare both ship bribe
        lines when it charges a bribe, and to have an empty effective
        language. Keys whose display name is still a stock Endless Sky word
        (Aberrant, Derelict, Pirate, ...) are out of scope -- they were never
        re-themed and their stock voice is correct for what they are.
        """
        hails, languages = effective_government_hails()
        sources = phrase_source_files()
        displays = effective_display_names("government")
        bribes = effective_bribe_fractions()

        def orville(phrase):
            where = sources.get(phrase, set())
            return bool(where) and any(
                p.is_relative_to(ROOT / "data/orville") for p in where)

        offenders = []
        for key in sorted(displays):
            display = displays[key]
            if display == key or display in STOCK_DISPLAY_NAMES:
                continue
            states = hails.get(key, {})
            for state in HAIL_STATES:
                phrase = states.get(state)
                if phrase is None:
                    offenders.append(f"{key} ({display}) missing {state}")
                elif not orville(phrase):
                    offenders.append(f"{key} ({display}) {state}={phrase}")
            if bribes.get(key, 0.) > 0.:
                for state in ("ship bribe acceptance hail",
                              "ship bribe rejection hail"):
                    phrase = states.get(state)
                    if phrase is None:
                        offenders.append(
                            f"{key} ({display}) missing {state} "
                            f"(bribe={bribes[key]})")
                    elif not orville(phrase):
                        offenders.append(
                            f"{key} ({display}) {state}={phrase} "
                            f"(bribe={bribes[key]})")
            if languages.get(key):
                offenders.append(
                    f"{key} ({display}) language={languages[key]!r}")

        self.assertEqual(
            offenders, [],
            "a key that shows an Orville name in the HUD must hail with an "
            "Orville phrase, charge no bribe it cannot answer, and speak a "
            "language the player can actually be taught",
        )

        # The tiers written this round must stay -- a later sweep that
        # deletes one fails here rather than silently restoring stock text.
        for key, state, phrase in (
            ("Deep", "friendly hail", "friendly union navy"),
            ("Drak (Hostile)", "hostile hail", "hostile bruidian navy"),
            ("Korath Nanobots", "friendly hail", "friendly janisi"),
            ("Ember Waste", "friendly hail", "friendly moclan navy"),
            ("Lunarium (Hidden)", "friendly hail", "friendly incipias"),
            ("Bounty Hunter", "ship bribe acceptance hail",
             "contractor ship bribe acceptance"),
            ("Militia", "ship bribe acceptance hail",
             "moclan ship bribe acceptance"),
            ("Hai (Wormhole Access)", "ship bribe acceptance hail",
             "bruidian ship bribe acceptance"),
        ):
            with self.subTest(government=key, state=state):
                self.assertEqual(hails[key].get(state), phrase)

        # And the languages that blocked the hail must stay cleared.
        for key in ("Ka'het", "Ka'het (Infighting)", "Ember Waste",
                    "Lunarium (Hidden)"):
            with self.subTest(language=key):
                self.assertFalse(
                    languages.get(key),
                    f"{key} must not declare a language the player is never "
                    f"taught, or its hail is replaced by the alien-voice line",
                )


    def test_hail_phrases_speak_at_least_three_times(self):
        """Round 196: a one-line hail tier reads as a placeholder.

        `Phrase::Get()` (Phrase.cpp) picks one of the block's `word` lines at
        random, so a tier with a single line says the same thing every time --
        and the disabled tiers are the ones a player hears most, because they
        follow every fight. 31 Orville tiers shipped with one or two lines.
        The guard requires every phrase defined under data/orville/ to carry at
        least three `word` lines, so a future trim that leaves a tier with one
        line fails here rather than shipping a placeholder.
        """
        text = (ROOT / "data/orville/hails.txt").read_text(encoding="utf-8")
        thin = []
        for match in re.finditer(r'(?ms)^phrase "([^"]+)"\n(.*?)(?=^phrase "|\Z)', text):
            name = match.group(1)
            count = len(re.findall(r'"([^"]*)"', match.group(2)))
            if count < 3:
                thin.append(f"{name} ({count} lines)")
        self.assertEqual(
            thin, [],
            "every Orville hail phrase needs at least three `word` lines, or "
            "the tier repeats itself and reads as a placeholder",
        )

        # The tiers rewritten this round must keep their new lines.
        for phrase in ("hostile disabled gegno scin", "hostile disabled rulei",
                       "hostile disabled janisi", "raider clans planet bribe acceptance",
                       "calivon planet bribe acceptance"):
            with self.subTest(phrase=phrase):
                match = re.search(
                    r'(?ms)^phrase "%s"\n(.*?)(?=^phrase "|\Z)' % re.escape(phrase),
                    text)
                self.assertIsNotNone(match, f"{phrase} must stay defined")
                assert match is not None
                self.assertGreaterEqual(
                    len(re.findall(r'"([^"]*)"', match.group(1))), 3,
                    f"{phrase} must keep at least three lines",
                )


    def test_anhkana_chapter_keeps_s1e6_chapel_canon(self):
        """The Anhkana chapter must keep the Yakar chapel's canon voices.

        S1E6 names High Priest Sazeron as the Yakar's chaplain alongside
        Haros, Teleya and Coja.  A later briefing pass had left him out.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = dict(mission_blocks(path))
        self.assertIn("Orville Border Fire 1", blocks)
        text = "\n".join(blocks["Orville Border Fire 1"])
        for marker in (
            "High Priest Sazeron", "Haros", "Teleya", "Coja", "Anhkana",
        ):
            self.assertIn(
                marker, text,
                f"The Anhkana chapter lost its S1E6 marker {marker!r}",
            )

    def test_lakvai_missions_name_ambassador_ktz(self):
        """S2E10's pact belongs to Ambassador K.T.Z., not an anonymous envoy.

        The two Blood of Patriots chapters left him as "Krill ambassador" and
        "Krill envoy", and chapter 10's log claimed the pact was already
        signed before chapter 11's signing escort.  Keep his name and the
        provisional-cease-fire handoff in place.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = dict(mission_blocks(path))
        for key in ("Orville Krill War 10", "Orville Krill War 11"):
            self.assertIn(key, blocks)
            self.assertIn(
                "K.T.Z.", "\n".join(blocks[key]),
                f"{key} lost Ambassador K.T.Z.",
            )
        log = next(
            line for line in blocks["Orville Krill War 10"]
            if line.startswith("\t\tlog ")
        )
        self.assertIn("provisional cease-fire", log)
        self.assertNotIn("Lak'vai was signed", log)
        self.assertIn(
            "A peace is only as strong as those who uphold it",
            "\n".join(blocks["Orville Krill War 11"]),
        )

    def test_nothing_left_on_earth_keeps_canon_s2e4(self):
        """Chapter 18 must stay the canon S2E4 ambush and escape.

        The earlier chapter used an invented "perfect record" survey world.
        The mission key, `step18` and `ch78` are stable save/chain ids; the
        player-facing story is the S2E4 one. Keep the canon anchors present
        and the old fanon premise out.
        """
        text = (ROOT / "data/orville/orville campaign.txt").read_text(
            encoding="utf-8")
        match = re.search(
            r'(?ms)^mission "Orville Episode: Nothing Left on Earth"\n'
            r'(.*?)(?=^mission ")', text)
        self.assertIsNotNone(match, "S2E4 chapter must stay in the campaign")
        assert match is not None
        block = match.group(1)
        for marker in (
            "Nothing Left on Earth Excepting Fishes", "Janel Tyler", "Teleya",
            "Sensoria 2", "Chak'tal", "Arnak", "Kastra 4", "Billy Joel",
            "The King and I", "twenty-three",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, block)
        for fanon in ("The Perfect Record", "fossil record", "strata"):
            with self.subTest(fanon=fanon):
                self.assertNotIn(fanon, block)
        for stable in (
            'set "orville arc: step18"', 'set "orville arc: ch78"',
            'set "orville: teleya released"', 'set "orville: teleya held"',
        ):
            with self.subTest(stable=stable):
                self.assertIn(stable, block)

    def test_identity_part_two_airlock_keeps_ensign_canon(self):
        """The airlock victim is a young engineering ensign, not Gordon.

        Identity Pt II puts Mercer on Deck 7 to watch Secondary space an
        unnamed young ensign from Engineering, while Isaac is sent to upgrade
        the shields.  Primary then gives Isaac Roots and orders him to choose
        a new name.  An earlier branch text named Gordon as the prisoner,
        which would have spaced the pilot before his shuttle run.
        """
        blocks = dict(mission_blocks(ROOT / "data/orville/orville campaign.txt"))
        block = "\n".join(blocks["Orville First Contact 8"])
        for marker in (
            "Deck 7", "young engineering ensign", "Secondary releases the airlock",
            "Roots", "choose another name",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, block)
        for contradiction in (
            "takes Gordon toward the airlock", "spaces the engineer instead",
            "Get the crew clear",
        ):
            with self.subTest(contradiction=contradiction):
                self.assertNotIn(contradiction, block)

    def test_identity_part_two_keeps_sphere_and_dalak_canon(self):
        """Identity Pt II must keep Spheres 29/31, Sphere 15 and Dalak.

        Kelly and Gordon escape in a shuttle, Sphere 15 pursues them into
        Krill space, and Captain Dalak's destroyer kills it before the Krill
        fleet joins the temporary alliance at Earth. Keep those names in the
        campaign so a later prose pass cannot flatten them back into "two
        Kaylon vessels".
        """
        text = (ROOT / "data/orville/orville campaign.txt").read_text(
            encoding="utf-8")
        match = re.search(
            r'(?ms)^mission "Orville First Contact 8"\n'
            r'(.*?)(?=^mission ")', text)
        self.assertIsNotNone(match, "Identity Pt II must stay in the campaign")
        assert match is not None
        block = match.group(1)
        for marker in (
            "Spheres 29 and 31", "Sphere 15", "Dalak", "temporary alliance",
            "Roosevelt", "Captain Marcos", "Tell your mother I am sorry",
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, block)
        for stable in (
            'set "orville arc: step23"', 'set "orville arc: ch8"',
            "passengers 8",
        ):
            with self.subTest(stable=stable):
                self.assertIn(stable, block)

        domino = re.search(
            r'(?ms)^mission "Orville Kaylon Invasion 17"\n'
            r'(.*?)(?=^mission ")', text)
        self.assertIsNotNone(domino, "Domino: Alliance War must stay in the campaign")
        assert domino is not None
        for marker in ("Dalak", "Draconis 427", "Krill"):
            with self.subTest(domino=marker):
                self.assertIn(marker, domino.group(1))


    def test_domino_briefings_keep_battle_before_aftermath(self):
        """Domino's offer must not spoil Charly's death or Teleya's capture.

        The Krill-Moclan signing is the teaser before the Battle of Xelaya;
        the Draconis 427 offer then sends the player after Dr. Kalba and the
        stolen device. Charly's sacrifice and Teleya's capture belong to the
        mission and its aftermath, not to the briefing.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        xelaya = blocks["Orville Kaylon Invasion 16"]
        domino = blocks["Orville Kaylon Invasion 17"]
        aftermath = blocks["Orville New Horizons 29"]

        for marker in (
            "moclans have signed an alliance", "captain rechik", "dojin",
            "sixty-one kaylon spheres", "quantum",
        ):
            with self.subTest(xelaya=marker):
                self.assertIn(marker, xelaya.lower())
        for marker in (
            "Dr. Kalba", "Draconis 427", "Dalak", "temporary alliance",
        ):
            with self.subTest(domino=marker):
                self.assertIn(marker, domino)
        for spoiler in (
            "Charly Burke overloaded", "did not come back up the lift",
            "Teleya is captured either way",
            "Ensign Burke regarded me as an enemy", "Her existence was brief",
        ):
            with self.subTest(spoiler=spoiler):
                self.assertNotIn(spoiler, domino)
        for marker in (
            "Charly Burke's sacrifice", "Teleya is captured", "Medal of Valor",
        ):
            with self.subTest(aftermath=marker):
                self.assertIn(marker, aftermath)
        for stable in (
            'set "orville: domino mercy"',
            'set "orville: domino vengeance"',
            'set "orville: domino aftermath mercy"',
            'set "orville: domino aftermath survey"',
        ):
            with self.subTest(stable=stable):
                self.assertIn(stable, xelaya + domino + aftermath)

    def test_moclan_sanctuary_and_topas_choice_keep_canon_depth(self):
        """Sanctuary names the Korick/Toren/Mersa escape-line family.

        S2E12's underground is not only Heveena and Topa: Toren and Korick
        carry their daughter Mersa out in a stasis case.  The S3E5 mission
        also had a Kaylon census non-sequitur in its Moclan explanation; keep
        the scene answer rooted in Topa's choice.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        sanctuary = blocks["Orville Moclan Crisis 12"]
        for marker in (
            "Toren", "Korick", "Mersa", "stasis case",
            "Heveena's transport", "passengers 5",
        ):
            with self.subTest(sanctuary=marker):
                self.assertIn(marker, sanctuary)

        topa = blocks["Orville Aftermath 25"]
        self.assertNotIn("How many left the collective?", topa)
        self.assertNotIn("What does Topa actually want?", topa)
        for marker in (
            "Topa wants the outside to match what she has always known.",
            "Klyden hears the choice as a verdict on his own life.",
            "This is a family matter. I won't make it a policy.",
        ):
            with self.subTest(topa=marker):
                self.assertIn(marker, topa)


    def test_tomorrow_and_road_not_taken_keep_two_part_canon(self):
        """The S2 finale must keep young Kelly and the alternate timeline.

        Tomorrow is not a time loop: a gravitational wave pulls a younger
        Kelly seven years forward, she asks the captain for a second date,
        and Claire wipes her memory before the accelerator sends her home.
        Her refusal in 2414 creates the timeline of The Road Not Taken, where
        the Kaylon won, Alara and Yaphit hold the Resistance cache, Bortus
        keeps the crashed Orville alive, and Claire goes back through the
        black hole.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        tomorrow = blocks["Orville Episode: Tomorrow"]
        for marker in (
            'name "Tomorrow, and Tomorrow, and Tomorrow"',
            "younger Kelly Grayson", "Vendek 2", "quantum accelerator",
            "Claire wiped her memory", "turned me down",
            'has "orville arc: step30"', 'set "orville arc: step31"',
            'set "orville arc: ch91"',
        ):
            with self.subTest(tomorrow=marker):
                self.assertIn(marker, tomorrow)
        for contradiction in (
            "same day four times", "Same Day Twice", "the loop closes",
        ):
            with self.subTest(tomorrow_contradiction=contradiction):
                self.assertNotIn(contradiction, tomorrow)

        road = blocks["Orville Episode: Road Not Taken"]
        for marker in (
            'name "The Road Not Taken"', "Kelly turned down your second date",
            "Kelly turned me down", "Kaylon won", "beta-secretase",
            "Alara Kitan", "Yaphit", "Bortus", "black hole",
            "Claire", "said yes", 'has "orville arc: step31"',
            'set "orville arc: step32"', 'set "orville arc: ch92"',
        ):
            with self.subTest(road=marker):
                self.assertIn(marker, road)
        for contradiction in (
            "Krill won", "parallel Orville", "The Other Orville",
            "scan her registry",
        ):
            with self.subTest(road_contradiction=contradiction):
                self.assertNotIn(contradiction, road)


    def test_campaign_player_is_not_hardcoded_as_ed(self):
        """The captain uses the player's chosen name, not Ed Mercer's.

        The campaign casts the player in Mercer's role.  Older chapters used
        bare "Ed" in narration, dialogue labels and logs, and the Janisi
        delegation addressed the captain as Ed.  Only the historical canon
        line that names Ed Mercer in 2414 may remain; production comments are
        ignored.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        offenders = []
        for number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            if line.lstrip().startswith("#"):
                continue
            if "Ed Mercer" in line:
                continue
            if re.search(r"\b(?:Ed|Mercer)\b", line):
                offenders.append(f"{number}: {line.strip()}")
        self.assertEqual(
            offenders, [],
            "the campaign hardcodes the player as Ed/Mercer: "
            + "; ".join(offenders),
        )


    def test_campaign_logs_do_not_open_with_their_mission_titles(self):
        """Round 196: thirty-one campaign logs repeated the mission name.

        The logbook read as a stack of file headings -- "About a Girl: ...",
        "Pria: ...", "Firestorm: ..." -- before the captain's journal entry
        began.  The title prefixes are gone, so no log may lead with its
        mission name, the part of that name or mission key before the colon,
        or any of those followed by a period.  Mission keys, `has`/`set`
        chains, cargo, payments and completion actions are unchanged.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        offenders = []
        for key, lines in mission_blocks(path):
            block = "\n".join(lines)
            name_match = re.search(r'^\tname "(.*)"$', block, re.MULTILINE)
            log_match = re.search(r'^\t\tlog "(.*)"$', block, re.MULTILINE)
            if not (name_match and log_match):
                continue
            name = name_match.group(1).strip()
            log = log_match.group(1).strip().lower()
            prefixes = {
                name,
                name.split(":", 1)[0].strip(),
                key.split(":", 1)[0].strip(),
            }
            for prefix in prefixes:
                if len(prefix) < 5:
                    continue
                if log.startswith(prefix.lower() + ":") or log.startswith(
                    prefix.lower() + "."
                ):
                    offenders.append(f"{key}: {log[:70]}")
                    break
        self.assertEqual(
            offenders, [],
            "campaign logs still repeat their mission title: "
            + "; ".join(offenders),
        )


    def test_s1_midseason_episodes_keep_canon(self):
        """
        Pria, Into the Fold, Cupid's Dagger, Firestorm, New Dimensions,
        Mad Idolatry and Ja'loja must keep their episode anchors.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        checks = {
            "Orville Episode: Pria": (
                ("Pria Lavesque", "Horizon", "dark matter storm", "axion",
                 "Benzian", "wormhole", "uploaded himself"),
                ("Pria Bilen", "time drive"),
            ),
            "Into the Fold: Xelaya Calling": (
                ("Into the Fold: The Spatial Fold", "Arboreus Prime",
                 "class-two spatial fold", "thirty-six", "Drogen",
                 "polloxus", "dysonium"),
                ("gravity-shear", "gravity shear", "innermost moon",
                 "glory hole"),
            ),
            "Orville Episode: Cupid's Dagger": (
                ("Lopovius", "Navarian", "Bruidian", "Darulio",
                 "common ancestor", "pheromone"),
                ("Lapovius", "will marry"),
            ),
            "Orville Episode: Firestorm": (
                ("Harrison Payne", "Alara", "simulation", "Directive 38",
                 "plasma storm"),
                ("Payne is pinned. I cannot reach her", "my temper",
                 "sedate you, Captain"),
            ),
            "Orville Episode: New Dimensions": (
                ("doorway", "Horbalak", "Krill", "quantum bubble", "LaMarr",
                 "two-dimensional"),
                ("The planet is a disc", "weather event", "cannot look up"),
            ),
            "Orville Episode: Mad Idolatry": (
                ("Valondis", "multiphasic", "seven hundred years", "Ozawa",
                 "Fadolin", "Baleth"),
                ("Kandarian",),
            ),
            "Orville New Horizons 31": (
                ("Ja'loja", "n'kafas", "Great Release",
                 "urinate only once per year"),
                ("gomaskah memory",),
            ),
        }
        for mission, (required, forbidden) in checks.items():
            self.assertIn(mission, blocks)
            block = blocks[mission]
            for marker in required:
                with self.subTest(mission=mission, marker=marker):
                    self.assertIn(marker, block)
            for contradiction in forbidden:
                with self.subTest(mission=mission, contradiction=contradiction):
                    self.assertNotIn(contradiction, block)

    def test_s1_opener_and_s2_midseason_keep_canon(self):
        """About a Girl, Home, Birthday Cake, A Happy Refrain and Deflectors.

        The Moclan case goes to a tribunal on Moclus, Heveena testifies, and
        Gondus Elden is revealed as a woman. Home is the Kitan family and the
        Borrin hostage crisis, and Alara stays on Xelaya. Regor 2 reads
        birthdays as astrology; Talla Keyali is the new security chief, and
        LaMarr and Gordon make a new star with a solar sail. A Happy Refrain
        is Claire and Isaac, not a Bortus/Klyden divorce. Deflectors keeps
        Cassius human and leaves the Bortus/Klyden silence unbroken.
        """
        path = ROOT / "data/orville/orville campaign.txt"
        blocks = {name: "\n".join(lines) for name, lines in mission_blocks(path)}
        checks = {
            "Orville Kaylon Signal 3": (
                ("Moclan tribunal", "Heveena", "Gondus Elden", "Kagus",
                 "Vorak", "topa protected"),
                ("Union Council", "The Council will be full"),
            ),
            "Orville Border Fire 2": (
                ("Moclan tribunal",),
                ("Union Council will hear",),
            ),
            "Orville First Contact 6": (
                ("Drenala", "Solana", "Borrin", "Serris", "PM-32",
                 "pickles", "staying on Xelaya"),
                ("Alara chose to stay and beat it",),
            ),
            "Orville New Horizons 32": (
                ("University of Xenara", "Xelayan Exobiological Society",
                 "made a life ashore", "walked us back to the shuttle"),
                ("survey archive",),
            ),
            "Orville Episode: Birthday Cake": (
                ("Regor 2", "Giliac", "Talla Keyali", "First Prefect",
                 "solar sail", "wasanda"),
                ("governed by children", "adults do not vote",
                 "The Children's World", "Alara"),
            ),
            "A Happy Refrain: The Divorce": (
                ("Claire", "Isaac", "Singing in the Rain", "3:14",
                 "Septar", "chocolate cake", "rain starts"),
                ("Bortus and Klyden filed for divorce", "The Uncoupling",
                 "divorce is a legal procedure"),
            ),
            "Orville Episode: Deflectors": (
                ("Cassius, the schoolteacher", "Locar", "Talla",
                 "kodashik", "silence between them"),
                ("Retepsian friend",),
            ),
            "Orville First Contact 8": (
                ("Isaac asked me to try again", "In the rain"),
                ("they're divorced now",),
            ),
            "Orville Coalition 18": (
                ("A Xelayan surveyor from the Xenara campus",
                 "living in the Kitan house",
                 "a life here was for other people"),
                ("Xenara, a Xelayan surveyor", "The crew teases her"),
            ),
        }
        for mission, (required, forbidden) in checks.items():
            self.assertIn(mission, blocks)
            block = blocks[mission]
            for marker in required:
                with self.subTest(mission=mission, marker=marker):
                    self.assertIn(marker, block)
            for contradiction in forbidden:
                with self.subTest(mission=mission, contradiction=contradiction):
                    self.assertNotIn(contradiction, block)


if __name__ == "__main__":
    unittest.main(verbosity=2)
