#!/usr/bin/env python3
"""Focused regressions for Orville mission flow, routing, and display names."""
from pathlib import Path
import math
import re
import shlex
import unittest

ROOT = Path(__file__).resolve().parents[1]
CANON_PLANETS = {
    "Earth", "Moclus", "Xelaya", "Kaylon", "Calivon", "Retepsia", "Navidia",
    "Them", "Lak'vai", "Epsilon 2", "Kastra 4", "Tarazed 3", "Anhkana",
    "Midgard Prime", "Union Point", "Sanctuary", "Dorahl", "Chak'tal", "Alibar",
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


def mission_blocks(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    starts = [i for i, line in enumerate(lines) if line.startswith('mission "')]
    for n, start in enumerate(starts):
        end = starts[n + 1] if n + 1 < len(starts) else len(lines)
        yield lines[start].split('"', 2)[1], lines[start:end]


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

    def test_renamed_wormhole_key_is_not_repeated_in_planet_prose(self):
        text = (ROOT / "data/orville/planets.txt").read_text(encoding="utf-8")
        block = re.search(
            r'(?ms)^planet "Successor Wormhole"\n(.*?)(?=^planet |\Z)', text
        )
        self.assertIsNotNone(block, "the wormhole's planet block must remain addressable by its key")
        if block is not None:
            self.assertNotIn("Successor Wormhole", block.group(1))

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

    def test_choice_flags_are_read_somewhere(self):
        """Every 'orville: <flag>' set by a choice must be read by a later
        branch/condition, or the choice has no consequence."""
        mod_files = list((ROOT / "data/orville").rglob("*.txt")) + list(
            (ROOT / "data/zz-orville").rglob("*.txt")
        )
        set_flags, read_flags = set(), set()
        for path in mod_files:
            text = path.read_text(encoding="utf-8")
            set_flags.update(re.findall(r'set "(orville: [^"]+)"', text))
            # Flag reads are `has`/`if`/`not` conditions, including the condition
            # child under a `branch` node.
            read_flags.update(re.findall(r'(?:if|not|has) "(orville: [^"]+)"', text))
        unread = sorted(set_flags - read_flags)
        self.assertEqual(unread, [], f"choice flags set but never read: {unread}")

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


if __name__ == "__main__":
    unittest.main(verbosity=2)
