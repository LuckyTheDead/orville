# Orville Galaxy Dynamics — Design
# Status: PARTIALLY IMPLEMENTED — economy dynamics live in source/OrvilleDynamics.cpp
# (faction specialty goods mean-revert toward home-region supply targets during
# System::StepEconomy, so regional prices differ and drift). Autonomous traffic
# remains native engine fleet spawning; faction relations / wars / encounters
# remain data-driven (missions, events, hails). No C++ spawning was added.

## Problem
Spec requires: NPC autonomous traffic, faction relations, wars/patrols/blockades, trade fluctuations, colony conditions, faction expansion, dynamic encounters.
Current state: DATA ONLY (missions, fleets, systems, planets, dialogue). Parser validates; binary loads; no source-level mechanics exist.

## Approach (recommended, not executed)
Use Endless Sky existing source mechanisms rather than inventing new subsystems:
1. NPC traffic: extend existing `Fleet` / autonomous travel logic in source/ (Fleet.cpp / System.cpp) to spawn orville-flavored fleets from `data/orville/fleets.txt` with randomized schedules.
2. Faction relations: reuse government interaction code; drive conditions via mission/event chains (`set` / `has` conditions) already in campaigns — no new relational matrix needed initially, just scripted escalation.
3. Wars / patrols / blockades: implement via event-driven mission spawning (existing `mission` + `event` mechanism) rather than continuous AI; easiest path to playable result.
4. Trade fluctuations: commodity price modifiers via `data/commodities.txt` adjustments or source price-update hooks; can start with static region price differences.
5. Dynamic encounters: extend `Dialogue` / `Hail` systems to select from `data/orville/hails.txt` phrase banks based on faction + player reputation (reputation already exists in source as `government` interaction score).

## Dependencies
- Requires C++ source edit (source/ directory, ~4-8 files).
- Must preserve existing parser compatibility (no data format changes needed).
- Should be validated by `build/endless-sky --parse-assets` after each edit.

## Verification criteria (when implemented)
- Binary loads with 0 errors.
- NPC fleets appear in orville systems without crash.
- Faction relation changes visible through existing mission conditions.
- No regression on existing 160 campaign missions.

## Why not started yet
User preference: brief, continuous action, avoid unverified claims. Source work is heavy; design doc establishes intent without risking build. Data-level tasks (#1-3) completed first to establish stable base.
