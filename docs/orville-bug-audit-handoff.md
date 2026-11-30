# Orville bug-audit handoff

## Checkpoint
The hyperspace-routing, stock planet-label, and faction-display stages are verified. The repository-only parser run reports **0 errors / 0 warnings** using the explicit resource root and an isolated config below. The broader audit is not a claim that every gameplay path has been smoke-tested; no live gameplay/UI loop was run for this checkpoint, and the user's normal saves were not touched.

## Completed fixes already in the tree
- `data/orville/intro missions.txt`: aligned the `label study` response so “What is the station studying?” displays its response and reaches the accept/delivery branch for Ada (`Epsilon 2`).
- `data/orville/jobs.txt`: corrected mission-body indentation; descriptions using `<payment>` have a live completion payment action.
- `data/zz-orville/zz link repair.txt`: supplemental routes use `add link`, preserving existing links, and reciprocal links are declared.
- `data/zz-orville/zzzz route cleanup.txt`: removes the out-of-range pairs Deep Space–Kael, Frontier Zone–Midgard System, and Midgard System–Otranta. Each direction is removed explicitly.
- `data/orville/governments.txt`: replaced the flagged `Gelatin` faction displays with Hemblicite / Janisi displays; corresponding exchange definitions retain the real government keys.
- `data/zz-orville/planet display names.txt`: added Orville-facing labels for exposed planet keys and all 18 stock wormhole planets, without renaming internal keys.
- `data/orville/planets.txt`: removed the obsolete `Successor Wormhole` label from visible description text while preserving the planet key and meaning.
- `tests/orville_data_regression.py`: expanded the focused audit to model wormhole display-name delegation and prevent the stock-key fallback from returning.

## Name and faction audit findings
`Planet::DisplayName()` delegates wormhole planets to `Wormhole::DisplayName()` (`source/Planet.cpp:467-470`), and `Wormhole::Load()` accepts `"display name"` (`source/Wormhole.cpp:95-103`). A `planet "..."` display override alone is therefore insufficient for a wormhole: keep the matching `wormhole "..."` display override in sync. The regression checks all 18 planet-to-wormhole links and requires the two aliases to match.

- All 18 non-canon stock wormhole planet labels now resolve to non-stock aliases; all 18 aliases are unique and have no collision with another planet/system key or display name.
- The full non-canon stock planet fallback audit now returns no leaked keys.
- A system-government audit covered 719 final systems and 43 referenced governments. Remaining display-name fallbacks are `Calivon` (canon, 2 systems), `Kaylon` (canon, 1), and generic `Uninhabited` (266); no unintended raw stock faction labels remain in those systems.
- The flagged `Gelatin` label is absent from Orville data; Hemblicite / Janisi display and exchange-key regressions pass.

## Routing semantics and verification
Root-level `link "A" "B"` / `unlink "A" "B"` nodes are supported by `UniverseObjects::Load` and operate bidirectionally. Inside a `system` block, `link "B"` is a directed edge; `add link` appends and `remove link` removes only that direction. Keep reciprocal entries explicit for system-block links. See `source/UniverseObjects.cpp` and `source/System.cpp`.

The regression audit in `tests/orville_data_regression.py` models both directive forms and examines every unique edge touching an Orville-defined system, including stock-origin edges and stock endpoints whose names sort earlier than the mod system. Synthetic regressions cover those asymmetric and lexical-order cases.

Verified against the current data:
- 36/36 Orville-defined systems reachable from Midgard System; maximum shortest route is 5 jumps.
- All audited routes are reciprocal; no missing endpoint positions.
- 0 links exceed the default 100-unit jump-drive range; longest is Deep Region–Tandoga at 94.89.
- Midgard retains routes to Alpha Hydri, Deep Region, and Sanctuary, as well as nearby Orville systems.
- Current data contains no root-level `link` / `unlink` directives; the regression helper nevertheless models them.

## Verification
- `python3 tests/orville_data_regression.py -v`: **24 tests passed**. Coverage includes planet fallbacks, wormhole alias parity, legacy faction labels, exchange government keys, route symmetry/reachability/range, and the earlier mission-structure repairs.
- Build: `make -C build -j"$(nproc)"` completed successfully.
- Parser gate (repo data only):
  ```bash
  LD_LIBRARY_PATH=/home/lucky/workspace/tools/mamba/envs/es/lib:$LD_LIBRARY_PATH \
    ./build/endless-sky -r /home/lucky/workspace/endless-sky \
    -c /home/lucky/.hermes/cache/scratch/orville-parser-config --parse-assets
  ```
  Result: **0 errors / 0 warnings**, exit 0. The isolated config avoids reading the user's normal saves/plugins.
- A non-isolated invocation once emitted `government "Gelatin" is referred to, but not fully defined`; no such reference exists in the repository's `data/`. Its source was not identified, so use the explicit resource root and isolated config for reproducible workspace verification.
- The earlier parser-warning backlog (Kaylon NPC fleet nesting, race-arc decline/fail nesting, diplomacy source/destination, early-mission distance, and expansion description scope) is now regression-guarded and the isolated parser is clean.

## Remaining boundary
No live gameplay/UI smoke test was performed for this checkpoint. If one is requested later, use a throwaway config and do not modify `~/.local/share/endless-sky/` saves. Preserve upstream copyright, license, and designer-credit files unchanged.