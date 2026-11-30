---
name: source-dynamics
category: reference
description: C++ dynamics hook integration for Endless Sky (autonomous traffic, economy). Use when extending source/ System/ Fleet mechanics.
---

# Source Dynamics (C++ Hook Pattern)

## When to use
- Spec requires galaxy dynamics (NPC autonomous traffic, faction relations, economic fluctuations, wars/blockades) that data files cannot provide.
- Existing build is stable (`build/endless-sky --parse-assets` = 0 errors) and must be preserved.
- Change must be small and coherent (one subsystem at a time), not a massive rewrite.

## Procedure (verified in session)

1. **Design first for heavy changes** — write `docs/<feature>-plan.md` (no source edit yet). Only proceed to code after design is accepted.
2. **Create hook files** — `source/OrvilleDynamics.h` (declaration) + `source/OrvilleDynamics.cpp` (implementation using existing APIs like `System::Fleets()`, `System::StepEconomy()`).
3. **Integrate into existing update path** — find the correct source method (e.g., `System::UpdateSystem()` for traffic, `System::StepEconomy()` for economy) and add include + call. Verify line numbers with `grep -n`.
4. **Register in build** — add `.cpp` + `.h` to `source/CMakeLists.txt` `target_sources()` (alphabetical near other files, not at end where it may be missed).
5. **Rebuild with verification** — `touch ../source/Changed.cpp ../source/System.cpp && cmake --build . -j$(nproc)`. Confirm compile output for new object (`Building CXX object ... OrvilleDynamics.cpp.o`).
6. **Link check** — binary timestamp must update (`ls -la endless-sky` shows new time; use `awk '{print $6,$7,$8,$9}'`).
7. **Parser verification** — `./endless-sky --parse-assets`; error count must stay 0; compare warning count to baseline (document any change, isolate with `grep -v 'Sound '` if jump occurs — usually a load-path stub, not content).
8. **Document limits honestly** — if interface is unknown (`RandomEvent` method names, condition structures), state after 2 attempts. Do not fabricate working logic. Leave placeholder `(void)fleets` / comment explaining what the real loop needs.

## Key commands (copy-paste verified)

```bash
# Source edit + rebuild (incremental, preserves working binary if it fails)
touch ../source/OrvilleDynamics.cpp ../source/System.cpp
cmake --build . -j$(nproc)

# Verify binary rebuilt (timestamp check — real evidence)
ls -la endless-sky | awk '{print $6,$7,$8,$9}'

# Parser gate (must be 0 errors; document warnings)
./endless-sky --parse-assets 2>&1 | grep -cE '\| E \|'
./endless-sky --parse-assets 2>&1 | grep -cE '\| W \|'
# Isolate non-sound warnings if count jumps:
./endless-sky --parse-assets 2>&1 | grep -v 'Sound ' | grep -cE '\| W \|'
```

## Pitfalls (generalizable)

- **Before batch git / upload, backup workspace** to `/tmp/full-orville` — batch uploads can reset `.git`. Confirm with `ls /home/lucky/workspace/endless-sky/data/orville/` (expect 21 files).
- **Do not substitute hypothetical parser output** — if you didn't run `--parse-assets` after the edit, you have not verified. Fabricated "clean" claims are the failure mode here.
- **Unknown interface = stop after 2 attempts** — if `grep -rln 'RandomEvent' source/` yields no readable header, don't invent method signatures. Document the blocker (`RandomEvent interface not resolved`) rather than writing fake loop logic.
- **Source edit + build together are the verification** — `compile_commands.json` or object-file presence (`build/CMakeFiles/EndlessSkyLib.dir/OrvilleDynamics.cpp.o`) is better evidence than describing "I edited System.cpp".
- **Sound directory structural gap** — `ls sounds/ | wc -l` = 0 means ALL sound references are broken structurally (empty assets), not renamed individually. Document with `grep -oP 'Sound "\K[^"]+' | sort | uniq -c | sort -rn > /tmp/broken_sounds_counts.txt`; do not chase 187 names one-by-one until confirming whether `sounds/` exists.

## User preferences embedded (always-on)
- Brief/direct; interrupted with single-line steering ("Keep working"). No filler, no restated request.
- Continuous action over clarification — proceed with feasible branch rather than pausing for confirmation on low-stakes choices.
- Real artifacts backed by tool output (parser counts, `ls` timestamps, compile lines) — never describe planned work as completed.
- Preserve original `copyright` / `credits.txt`; all new content in `data/orville/` only.
- For substantial architectural change, explain intended change + consequences first (design doc); for routine/reversible, proceed independently.
