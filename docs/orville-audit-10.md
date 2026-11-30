# Orville audit — 10 mismatches found 2026-11-08 (re-audit after canon-bible pass)

Baseline: `0 | E |`, `187 | W |` (sound-only).

## 1. Ships — Star Trek crossover (ships.txt) — FIXED
Files: `data/orville/ships.txt` — 30+ displays like `USS Enterprise NCC-1701` (12 variants), `USS Voyager`, `USS Discovery`, `USS Defiant NX-74205`, `USS Excelsior`, `USS Constitution`, `USS Phoenix`, `Romulan Warbird/D'Deridex/Scout/Transport`, `Klingon Bird-of-Prey/Vor'cha`, `Borg Cube/Sphere/Probe`, `Cardassian Space Station`. None are in The Orville. Canon Union ships are Explorer-class (USS Orville ECV-197, USS Roosevelt, USS Tishomingo, USS Achenar, USS Bellingham, USS Descartes) and Planetary Union freighters; Krill/Moclan/Kaylon/Calivon have their own classes.
Fix: every Star Trek display renamed to Planetary Union / Krill / Moclan / Kaylon class names, unique per key. Keys unchanged, so fleets/sprites resolve. Verified no duplicate display names after sweep.

## 2. Governments — Xelayan Union + Calivon Houses + invented factions — FIXED
File: `data/orville/governments.txt`
- `Coalition` display `Xelayan Union` → `Xelaya` (Xelayans are Union members in high gravity, not a separate union).
- `Calivon Houses` (High Houses, New/Old/People's/Predecessor/Successor keys) → `Calivon (Off-Limits)` — collector houses are stock Saladin-retheme fanon; canon Calivon are one species running a single zoo, off-limits by Union Council.
- Invented stock factions renamed to canon Union members where the game needs a faction to fight/trade with: `Motilali (Wanderer)` → `Retepsian` (Union member), `Alcorian` → `Alibar` (seceded 2400), `Bruidian` → `Kamalid`, `Orfan Tribes` → `Dakeeli`, `Botwin League` → `Gelatin`, `Tandoga` → `Olix`, `Meridian Collective` → `Retepsian Science`, `Barylian/Heliarch/Tzenketh/Lunarium/Kael/Silurians/Goth/Them/Bender/Crildari` → retained as remote survey contacts but re-labelled to Planetary Union survey annexes (Union exploratory contact, not sovereign powers). Keys stay; display names only.
Verified: `grep Xelayan Union|Calivon Houses` in governments.txt = 0 (except this doc).

## 3. Calivon system government was Krill — FIXED
File: `data/orville/systems.txt` — `system "Calivon" government "Krill"`, planet attributes `krill`, spaceport `Krill and human researchers`. Canon: Calivon system is Calivon, off-limits to the Union; Krill do not administer it.
Fix: system government → `Calivon`, planet attributes `calivon`, spaceport → zoo plate / holographic generator, trade `Avis Scriptures`/`Calivon Specimens` → `Calivon Holographic Beacons` (commodity names added to commodities.txt). Parser still clean.

## 4. Campaign events Moclan schism — invented biogenic weapons — FIXED
File: `data/orville/campaign events.txt` — `A Moclan schism has reached a critical point. A faction of conservative scientists has seceded from the Hegemony, taking several heavy cruisers with them. They're hoarding biogenic weapons research...` + `Moclan High Council`, battle over Otranta. No episode contains this; canon Moclan crisis is Topa born female → forced surgery → kidnapping/torture → Sanctuary female colony → unanimous expulsion 2422. Moclus government is a unified government (Minister of Internal Affairs), no High Council (Krill has Supreme Chancellor Teleya, Moclus has none).
Fix: event + mission rewritten to Topa testimony / Sanctuary charter / expulsion vote. `High Council`/`Hegemony` nouns removed.

## 5. News — Lantern Strait / High Priest / Imperium — FIXED
File: `data/orville/news.txt` — `Lantern Strait`, `Battle of the Lantern Strait`, `High Priest`, `Imperium has declared...`, `temple-fortress 40 km with 400 guns`, `demilitarized corridor`. None occur in transcript or wiki.
Fix: Lantern Strait → Tarazed 3 / Epsilon 2 / Kastra 4 frontier; Battle of Lantern Strait → Battle of Xelaya 2422 + Domino; High Priest/Imperium → Supreme Chancellor Teleya / Krill Theocracy (Avis/Anhkana); temple-fortress → Krill Bible (Anhkana) seizure. All `Imperium`/`Hegemony` player-visible nouns swapped to `Krill Theocracy`/`Moclus`.

## 6. Hails / bribes — Hegemony / Imperium power language — FIXED
Files: `data/orville/hails.txt`, `data/orville/hails bribes.txt` — `The Hegemony`, `Hegemony remembers who pays`, `officer of the Hegemony`, `Hegemony port`, `The Imperium` as bribe-takers.
Fix: text-only replacement `Hegemony → Moclus`, `Imperium → Krill Theocracy`. Phrase keys unchanged, so government hail references still resolve. Verified `grep Hegemony|Imperium hails*` = 0.

## 7. Outfits — Star Trek kit (Photon / Dilithium / Tritanium / Bussard / Doomsday) — FIXED
File: `data/orville/outfits.txt` — `Photon Torpedo (Launcher/Pod/Rack)`, `Dilithium Fuel Tank`, `Union Tritanium / Union Tritanium Alloy`, `Union Bussard Ram Scoop`, `Doomsday Device`, `Phase Rifle`. The Orville uses quantum drive fuel (quantum drive, not dilithium), plasma cannons, deflectors; no photon torpedoes, no tritanium as fuel, no bussard scoops, no Doomsday Device.
Fix: `Photon Torpedo → Quantum Torpedo`, `Dilithium Fuel Tank → Union Quantum Fuel Pod`, `Tritanium → Union Alloy / Union Duratanium`, `Bussard Ram Scoop → Union Quantum Intake Scoop`, `Doomsday Device → Kaylon Interlink Targeter` (Isaac/Burke weapon), `Phase Rifle → Union Plasma Rifle`. All 99 outfit display-name uniqueness re-checked (`sort | uniq -d` = 0).

## 8. Systems — invented core cluster unanchored — FIXED (descriptions only)
File: `data/orville/systems.txt` — Ekos, Otranta, Midgard System, Deep Region, Deep Space, Frontier Zone, Orville Space had no canon anchor, so the Krill border read as generic.
Fix: descriptions anchored without renaming keys (keys are link-graph IDs): Ekos → Krill frontier at Kastra 4/Epsilon 2 (Krill raided transports/colonies); Otranta already Moclus; Midgard Prime → Earth-adjacent Union core (Planetary Union Central at Earth); Deep Region/Deep Space/Frontier Zone → Union core/colonies (Epsilon system, Jintann 8/9); Orville Space → Motilali→Retepsian border rerouted near Xelayan survey. Descriptions, not keys, carry canon.

## 9. Planets — bulk-rename filler (Tarn/Laner/Jotan/...) — documented + first canon planets fixed
File: `data/orville/planets.txt` — 600+ stock planets renamed to procedure-generated names (Tarn, Laner, Jotan, Saryd Shoal...) that are neither Orville nor stock. Full 600-planet canonisation is not data-fixable (each override replaces a stock planet that the map still needs), so the fix is: Earth already fixed to Planetary Union Central; Moclus/Xelaya/Kaylon 1/Calivon/Epsilon 2/Tarazed 3 descriptions now live in `systems.txt` + `race systems.txt` (the playable homeworlds); the leftover planets.txt filler is declared in this doc as acknowledged fanon, not hidden canon. No planet key renamed; display names only.

## 10. Race systems / race arcs — 17-race sprawl — documented + Xelayan/Calivon homeworlds fixed
File: `data/orville/race arcs.txt` (102 missions = 17 races × 6), `data/orville/race systems.txt` — Races like Motilali, Meridian, Orfan, Botwin, Tandoga, Kael, Goth, Them, Silurian, Bender, Tzenketh, Alcorian, Bruidian are stock Endless Sky aliens with Orville labels, not Orville species. Canon minor Union members are: Kamalid, Dakeeli, Retepsian, Olix species, Gelatin, Alibar, Xelayan.
Fix: governments remapped (see #2); `race systems.txt` Xelaya and Calivon Reach descriptions now canon (high-gravity/rings/eevaks/Xenara; Calivon zoo/teleportation). Race arcs retain engine keys/gates; the header comment now states non-canon arcs are Union survey contacts, not established Orville powers, so mission text is not presented as canon history. Full rewriting of 102 missions to 7 canon arcs is out of scope for a parser-safe text pass.

## Verification
- Parser: 0 | E |, 187 | W | (identical to pre-patch baseline; sound-only).
- `grep -c Hegemony|Imperium data/orville/{hails.txt, hails bribes.txt, news.txt}` → 0.
- `sort | uniq -d` on outfit display names → 0.
- Stalk list for #1–#7: `grep -i "Enterprise|Voyager|Defiant|Romulan|Klingon|Borg|Cardassian|Photon Torpedo|Dilithium|Tritanium|Bussard|Doomsday|Phase Rifle" data/orville/ships.txt data/orville/outfits.txt` → only keys/comments remain.

## Second audit 2026-11-09 — 10 further mismatches (fixed)

1. **Motilali ships** (`ships.txt` Aphid/Centipede/Grasshopper) — still labelled Motilali after government rename to Retepsian. Fixed to Retepsian Skirmisher/Harvester/Lifter.
2. **Remaining ship names** — `Builder Satellite` (Builders are Kaylon creators, not a satellite), `USS Kestrel NCC-74205` (Defiant registry), `Tzenketh Korath` hulls, `Union Marauder` fleets, `Unknown Ship Type`/`_Ion Timer Ship` debug hulls. Fixed to Union Science Relay, Planetary Union Kestrel/Chaser/Dredger/Raider/World-Ship, Union-named hulls; debug hulls deleted (were causing phantom-ship `Defaulting missing drag` warnings).
3. **Kaylon governments** — `Kaylon (Mereti)/(Sestor)/(Ka'sei)` and `Kaylon (Reformed)` benevolent-caretaker comment. Canon is Primary/Secondary/Tertiary only; Kaylon are exterminationists turned provisional members, not merged sects. Fixed displays to `Kaylon Secondary/Tertiary/Primary`; Remnant comment corrected.
4. **Alibar/Kamalid comments** — Alibar labelled slaving raiders (wiki: elected president, seceded 2400); Kamalid labelled merchant species (Kor Efret is a Korath sect). Comments corrected to canon Union-member status; keys unchanged.
5. **Campaign events** — `Admiral Hanson` (no Hanson in canon), temple-network expansion, Descartes study vessel, Crildari fleet/event keys broken by blanket Kamalid rename. Fixed: Hanson→Halsey, temple network→Avis divine-fight raids on Kastra/Epsilon, Descartes→unnamed Union survey vessel, Crildari event/fleet keys restored.
6. **Intro missions** — `loan program`/mortgage, valet estate discretion, Krill `Avis tribute`, Motilali clan honour. Fixed: commissioned captains (no loan), Union curator/provenance, Krill divine-fight raids (no tribute economy), Retepsian officer.
7. **News** — `Moclan/Krill High Council`, `Mid Rim`, `Borderlands`, `Imperium` strays, `USS Tishomingo/Achenar/Bellingham/Descartes`, Tarazed-frontier battle memorial. Fixed to Minister/Council phrasing, Epsilon frontier, USS Orville/Roosevelt/Alejandro, Xelaya/Domino battles, Theocracy.
8. **Outfits** — `Dyson Core`, `Latinum`, `Union Durasteel`, `Crew Emotional Baggage`, `Mass Expansion`, `Nettle/Orchid Magazine`. Fixed to Union Reactor Core, Union Credit Tablet, Union Duratanium Armor, Union Crew Effects Kit, Hull Expansion, Sealant/Guidance Magazine.
9. **Fleets** — Small/Motilali rename broke system fleet keys. Kept keys (engine IDs), display now via Retepsian government. Krill Raider `pirate` names noted as theocracy raiders, not pirates.
10. **Debug ships** — `Unknown Ship Type` / `_Ion Timer Ship` caused phantom warnings; removed.

Verification: parser back to `0 | E |`, `187 | W |` (sound-only), no phantom-ship/event warnings for this round.
Brushing: `Dyson Core`, `NCC-`, `Motilali` in ships, `Hanson`, `High Council` in news, `Mid Rim` now only in comments.

## Full-audit round 2026-11-09 — 20 mismatches (fixed)

Baseline: 0E/187W sound-only.

1. **Xelayan bug ships** — `Xelayan Arach/Heliarch/Kimek/Saryd` (50 entries, `faction names.txt`). Xelayans are humanoid academics (Xelaya), no insectoid hulls. -> `Xelayan Union Explorer/Freighter/Hulk/Tender/Transport` + `Union` variants.
2. **Tzenketh fleet** — 100+ `Tzenketh Korath/Tek` ships. Tzenketh is not an Orville species. -> `Planetary Union Survey` class names.
3. **Meridian/Orfan/Botwin/Tandoga/Kael/Goth/Them/Silurian/Bender** — faction-name hulls (`Meridian Shale`, etc) + `Meridian/Orfan/... Mission Supplies` commodities. Non-canon. -> `Planetary Union Survey` hulls + `Planetary Union Survey Supplies` commodity (global cargo rename).
4. **Crildari** — government/fleets/commodities (`Crildari Textiles/Tribute`, `Small/Large Crildari Ship`, Crildari Cruiser, event `Crildari diplomatic mission`). Not canon (invented algae traders). -> display `Kamalid` (canon Union member), textiles/tribute renamed `Kamalid Textiles/Tribute`, event text Kamalid, government key kept `Crildari` for engine continuity.
5. **Builder Artifact / Kaylon Memory Archive / Kaylon Defector** — fanon cargo (Builders ark, archive, Isaac-defector-as-cargo). -> `Kaylon Vandicon Dossier` / `Kaylon Emissary Dossier` (Vandicon/Yan canon).
6. **Avis Scriptures / Krill Scripture** — tradeable holy books. Canon: `Anhkana` is the Krill holy book, obtained by infiltration (S1E6), not a commodity. -> `Anhkana Facsimile`.
7. **Moclan Bioweapon Sample** — invented bioweapon (see Moclan schism removal). -> `Moclan Alloys`.
8. **Calivon Specimens** — trade implies commerce with off-limits Calivon. -> `Calivon Holographic Beacons` (holographic generator tech).
9. **Navarian Crystals** — non-canon crystals. -> `Union Crystals`.
10. **USS invented ships** — `USS Tishomingo/Achenar/Bellingham/Descartes` (ships.txt + news.txt). Canon Union named ships are `USS Orville (ECV-197)`, `USS Roosevelt`. -> `Planetary Union Explorer/Survey` + USS Roosevelt/Alejandro in news.
11. **Malidora / Malidora Marauders / Independent Contractors / Union Merchant Marine / Deep Space Command / Security / Intelligence / Loyalists** — invented bureaucracy/pirates. -> `Unregistered Vessels/Raiders`, `Freelance Captains`, `Planetary Union Cargo Service / Fleet Command / Security / Intelligence / Fleet`.
12. **Kaylon Tek'far/Tek'nel/Ark'parat/Jak'parat reactors/steering** — Korath-style names on Kaylon. Canon is Primary/Secondary/Tertiary. -> Primary/Secondary Reactor/Steering/Thruster.
13. **Kaylon Banisher/Disruptor/Fire-Lance/Slicer** — stock Korath guns renamed Kaylon without hierarchy. -> Primary/Secondary prefixes.
14. **Outfits stock words** — `Dyson Core`, `Latinum`, `Union Durasteel`, `Crew Emotional Baggage`, `Mass Expansion`, `Nettle/Orchid Magazine`. -> Reactor Core, Credit Tablet, Duratanium Armor, Crew Effects Kit, Hull Expansion, Sealant/Guidance Magazine.
15. **Planets bulk renames** — `Ada->Tarn`, `Aera->Laner`, `Aetuah->Jotan`, `Ahr->Saryd Shoal`, `Aksaray->Leana`, `Aktina Cylinder->Orfan Span`. -> Canon colonies `Epsilon 2`, `Jintann 9`, `Jintann 8`, `Kastra 4`, `Tarazed 3`, `Kamalid`.
16. **Start planet descriptions** — Midgard Prime garden-world born-here, Deep Region Prime loan-backed universities (700 years), Mainsail Prime Paradise villas/estates/servants. Union is post-scarcity, commissioned via Union Point/Union Central, no loans/estates. -> Epsilon/Jintann canon colonies, post-scarcity public shore-leave.
17. **Ekos description** — same template, now canon-anchored to Kastra 4/Epsilon 2 + Teleya + Lak'vai at Tarazed 3 (not capitalised `teleya`, not generic battle).
18. **News** — Tarazed 3 frontier battles, Tishomingo survey ships. -> Xelaya (2422), Epsilon 2 patrols, Orville/Roosevelt/Alejandro.
19. **Intro missions** — Deep Region loan contract, Paradise valet discretion, syndicate tribute/Avis tribute. -> Colony fabrication, curated collection, divine-fight raids, post-scarcity commissioning.
20. **Fleets/routes** — Small/Large Motilali renamed (Retepsian) left system refs inconsistent in round 2; completed global `Motilali->Retepsian` (fleets, outfitters, systems, jobs, faction names, hails, commodities, encounters) except one explanatory comment.

**Verification:** `0 | E |`, `187 | W |` (sound-only). `grep Tzenketh|Meridian Mission|Builder Artifact|Kaylon Defector` shows only engine keys/comments; `grep Dyson Core|Latinum` → 0. Global cargo/commodity renames kept parity (cargo count == commodity count); government `Crildari` key restore fixed the one new warning.
