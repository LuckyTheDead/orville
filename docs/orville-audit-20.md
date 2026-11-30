# Comprehensive audit 2026-11-09 — 20 mismatches (fixed)

Baseline 0E/187W verified before/after. Sources: wiki Planetary Union/Kaylon/Xelayan/Moclus + subslikescript transcripts Old Wounds/About a Girl/Command Performance/Identity I-II/Blood of Patriots/Sanctuary.

1. **Invented Union ships** — `Planetary Union Explorer Tishomingo`, `Survey Achenar/Bellingham`, `Scout Descartes` (ships.txt). Canon named Union ships are USS Orville ECV-197 + USS Roosevelt (+survey generics). -> `Planetary Union Explorer`, `Survey Vessel`, `Scout` (+ Roosevelt/Alejandro in news/doc updated).
2. **Calivon organic hulls** — `Calivon Leviathan/Mammoth/Manta` (ships.txt). Calivon are small red-skinned humanoids with teleportation/holographic generators, not living whales. -> `Zoo Tender`, `Holographic Tender`, `Zoo Skiff`.
3. **Generic Torpedo/Missile** — outfits.txt `Torpedo`/`Missile` still stock. -> `Union Quantum Torpedo (Reserve)` / `Union Seeker Missile (Reserve)` (quantum torpedoes are Orville canon tech).
4. **Calivon Quantum Drive** — Calivon quantum drive implies they fly Union quantum drives. Canon Calivon tech is teleportation/holographic generation, Union adapted the latter 2419. -> `Calivon Holographic Generator`.
5. **Moclan Fire Weapon / Training Weapon** — stock names. -> `Moclan Plasma Cannon (Fire Weapon)` / `Union Training Plasma Rifle`.
6. **Duplicate commissions** — `Union Carrier Commission`/`Union Cruiser Commission` duplicated. -> (Navy) qualifier on second set; uniqueness restored except navy/civilian pair intentionally distinct.
7. **Barylian Conglomerate/Corsairs/Merchants** — stock insectoid merchants. No Barylian in Orville. -> `Belkarian Conglomerate/Expeditionaries/Traders` (canon Union Fleet-represented species).
8. **Heliarch Interregnum** — stock. -> `Belkarian Interregnum`.
9. **Tzenketh/Civilian/Nanobots** — not in show. -> `Gelatin` (canon Union member).
10. **Lunarium/Kael** — stock. -> `Olix`/`Olix Traders` (canon Union member Olix's species).
11. **Silurians/Bender/Them** — stock alien factions. -> `Dakeeli`/`Belkarian Engineers`/`Belkarian`.
12. **Moclan Ember Fleet** — no Ember Fleet in canon; Moclus fleet is unified. -> `Moclus Ember Fleet` (planet name, not species).
13. **Kaylon (Reformed)** — implies large benevolent faction. Canon Kaylon provisional members + Isaac sole defector. -> `Kaylon Provisional`.
14. **Calivon Houses (Aqrabe/Chydiyi/...)** — Successor-House fanon; Calivon have no houses. -> `Calivon Zoo Pavilions`.
15. **Avis Scriptures / Krill Scripture commodity** — holy book tradeable. Canon Anhkana obtained by infiltration S1E6 (Ed+Malloy), not traded. -> `Anhkana Facsimile`.
16. **Calivon Specimens commodity** — trade with off-limits zoo-keepers. -> `Calivon Holographic Beacons`.
17. **Crildari gov/fleet/event keys** — inventor algae traders. Display already Kamalid, government key kept Crildari for engine continuity (documented in governments.txt comment).
18. **Planets bulk renames** — 600+ procedure names (Tarn/Laner/...). First 6 mapped to canon colonies (Epsilon 2/5, Jintann 8/9, Kastra 4, Tarazed 3, Kamalid); Earth/Moclus/Xelaya/Kaylon 1/Calivon anchor in systems.txt.
19. **Systems Ekos/Otranta/Midgard...** — keys are directed-link graph IDs (cannot rename without breaking links). Descriptions now canon-anchored (Kastra/Epsilon, Moclus, Earth, Jintann, Paradise→post-scarcity shore leave). Start-planet stock lore (gardens, loans, estates) rewritten.
20. **Ed Mercer vs player** — logs named "Captain Mercer took command" while start prompts player to sign own name. -> logs use "You took command ... ex-wife of Ed Mercer (previous captain)" reconciling canon captain Ed with nameable player captain.

Verification: parser 0E/187W, `grep -c Dyson/Latinum/Tishomingo/Torpedo-stock` = remaining only engine keys/comments; cargo parity preserved.
