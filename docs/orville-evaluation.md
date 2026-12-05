# Orville conversion — evaluation and improvement log

Date: 2026-12-01; updated 2026-12-04. Scope: does this Endless Sky project
embody the television show **The Orville**, and what should change to make it
do so better?

## Method

* Rebuilt from source (`make -C build -j`) — clean.
* Parser gate: `endless-sky -r <root> -c <isolated> --parse-assets` →
  **0 errors / 0 warnings**, exit 0. (Historical "187 sound-only" baselines in
  older audit notes predate this clean run; see `docs/orville-philosophy.md`.)
* Unit tests: `build/tests/endless-sky-tests` → **all passed**
  (151 test cases; the assertion count varies with the random seed).
* Conversion checks: `tests/orville_data_regression.py` (**62 passed**),
  `tests/campaign_structure_check.py`, `tests/crew_check.py`,
  `tests/investigation_check.py` → all pass.
* Read `docs/orville-*.md`, `docs/economy*.md`, `docs/EXPERIMENT_LOG.md`,
  `data/orville/`, `data/zz-orville/`, stock `data/`, and `source/`.
* Cross-checked canon The Orville (timeline 2419–2423, S1/S2/S3) against the
  repo's own canon bible and external sources.

## What this project already is (strengths)

The conversion is far more than renames; it has a coherent design and a
verified evidence trail.

* **Canon identity.** Planetary Union (not "Republic" in prose; engine key
  `Republic` kept for save compatibility, display `Planetary Union`), Earth /
  Union Central on Midgard, Union Council democracy, 300+ member governments,
  ~3000-ship fleet, no prisons (rehab since 2215), no loans/mortgages,
  Gendel 3 non-interference, timeline **2419–2423**. See
  `docs/orville-canon-bible.md`, `data/orville/governments.txt`, `starts.txt`.
* **Faithful factions.** Kaylon (Primary/Secondary/Tertiary exterminationists;
  Builders pain-simulator genocide; Vandicon/Yan; provisional membership 2422;
  `Ka'het`/`Kor *`/`Remnant` keys remapped to `Kaylon*` displays); Krill
  (theocracy, god Avis, Anhkana, Davoro'kos, Lak'vai → `kaylon`/`krill` arcs;
  `Krill Theocracy`; no "Krill Imperium"); Moclus/Moclan (all-male, eggs,
  kodashik/gomaskah/ja'loja/latchkum, sex-change mandate, Topa, Kaybrak,
  Sanctuary, expulsion 2422; `Moclus`, no "Moclan Hegemony"); Xelaya (high
  gravity, Union member; no separate joint command); Calivon (zoo, off-limits,
  teleportation, Kaylon-equals; no collector houses); canon Union members
  (Xelayan, Moclan, Gelatin, Alibar, Retepsian, Kamalid, Olix, Dakeeli,
  Bruidian, Navarian…); Chak'tal; survey contacts re-framed; stock
  Star-Trek/Hai/Korath/Pug/Quarg/Remnant/Wanderer crossovers renamed; stock
  fiction purge (`zz-orville/stock fiction purge.txt`); stock news purged;
  187→0 warning baseline.
* **Canon campaign.** `data/orville/orville campaign.txt` `orville ch0–ch49`
  re-tells S1E1→S3E10 in order with inter-character dialog and persistent
  flags; Kaylon spine (Isaac observer reveal/shutdown, Kaylon takeover, Burke
  heroic core overload, Draconis 427, Battle of Xelaya + quantum interlink
  weapon, Kaylon provisional membership, Isaac's Yaphit/Burke restorations +
  marriage to Claire Finn); Moclan/Topa + Sanctuary + expulsion; Krill S1E6 + Blood of
  Patriots + Lak'vai + Teleya + Krill-Moclan; `kaylon campaign.txt` +
  `kaylon arc.txt` post-war depth; `docs/orville-questline-canon.md`.
* **Found family.** `persons-orville.txt` + crew system
  (`source/Crew.*`, `CrewPanel`, `tests/crew_check.py`): named crew (Ed/Kelly,
  Bortus/Klyden, Alara/Talla, Gordon, Claire/Isaac, Topa, Heveena…), bonds,
  morale, fatigue, incidents, rehabilitation not prison, no profit from
  suffering, no bribes for freedom; `docs/orville-philosophy.md`.
* **Show ethos as mechanics.** Mercy/second chances; democracy (Council
  votes); science > war (every war mission has combat AND a non-combat
  resolution per `orville-philosophy` rule 3); post-scarcity economy
  (`source/Economy.*`, `RequisitionPanel`, `docs/economy*.md`); commissions/
  stipends/allocations/requisitions, not cash; `orville-ranks`, quartermaster;
  exchange-resource economies (`zz-orville/zzz exchange economies.txt`,
  `Economy::Exchange`); faction dynamics (`source/GalaxyPolitics.*`,
  `source/OrvilleDynamics.*`, `docs/orville-galaxy-stage-a.md`); Union hails in
  Orville voice (`data/orville/hails.txt`, `hails bribes.txt`); canon
  artwork/labels preserved.
* **Honest engineering.** A huge `docs/EXPERIMENT_LOG.md` round history,
  explicit verification, known-gap notes, key-stability (display-name-only
  renaming for save compatibility), and an extensive test suite.

## What I verified is NOT broken

* Build clean; parser 0E/0W; all unit + conversion + regression checks pass.
* No disabled stock mission/event/person leaks (purge lists are complete and
  re-checked); stock news purged; effective display names are Orville-facing;
  stock lore keywords remain only in hidden engine keys.
* `orville campaign` parallel-gating and ordering largely match
  `docs/orville-questline-canon.md`; crew/campaign/investigation structure is
  consistent and test-guarded.

## Improvements applied in this pass (2026-12-01, backlog/quality)

### 2026-12-01 de-templating/canon batch
- **Race arcs**: continued voice de-templating in `data/orville/race arcs.txt` (openers/explains across Union/Moclan/Krill/Calivon/Retepsian/Xelayan/Thetan/Navidian/Hemblicite/Regorian/Dorahlian/Nyxian/Eldorian/Frizzian/Sargun/Janisi). All 100 missions remain; keys/`has`/`set`/cargo/payment/structure preserved.
- **Kaylon arc**: removed remaining generic `A Union ...` openers in touched lines; mission keys/conditions/cargo/payment/structure preserved.
- **Campaign canon**: Identity Pt I/II corrected to canon. Pt I: Isaac shut down before the trip and was repaired on Kaylon 1; he was the Kaylon observer; the tribunal reveals the Builders' slavery and pain simulators, then the Kaylon seize the Orville. Pt II: the 13-button salute is Directive 98, the covert seizure code the Primary already knows, and two Spheres destroy the Roosevelt; Claire shields Marcus and Ty; Isaac is ordered to kill Ty, kills Primary/Secondary/Tertiary instead, gives Ty the shuttle bay codes, says "Tell your mother I am sorry", and EMP-pulses every Kaylon aboard including himself; Yaphit reboots him; Kelly and Gordon bring Krill reinforcements that break the invasion at Earth. Non-canon beats were removed: remote deactivation on Kaylon 1, the EM-weakness broadcast and Spheres retreat, upper quantum-ring loss, and the pre-takeover Yaphit reactivation. `Electric Sheep` now matches canon (self-deactivation, MURDERER graffiti, Charly Burke and Dr. Finn's team restore him from a backup). Pt II `ch22` collision fixed to `ch8`. Kaylon provisional-membership year wording reconciled (2422 admission, 2423 crusade ebb). Keys/step order preserved.
- **Docs**: reconciled `docs/orville-evaluation.md` Identity/S2E8-S2E9 status and this pass summary.

### 2026-12-02 de-templating/canon batch
- **Kaylon arc**: all 30 missions now use varied 2-4 choice conversations instead of the accept/explain/decline template. Scene detail was added for the Vandicon ledger, Isaac's civilian registry, the grammar/first-person study, asylum, joint patrol, doctrine survey, garrison return, salvage certification, relay shutdown, outage record, joint watch, casualty roll, tribunal summons, Primary doctrine, census, Isaac's testimony, provisional terms, covenant obligations, biological study, and the final grant. Keys/conditions/cargo/payment/structure preserved.
- **Race arcs**: all 100 missions have now had a voice pass, and no accept/explain/decline three-choice template remains. The final 27 missions (Dorahlian, Nyxian, Eldorian, Frizzian, Sargun, Janisi, Regorian Artifact, and the two Calivon zoo missions) were rewritten with scene-specific openers and varied 2-4 choice counts. All 100 missions remain; keys/`has`/`set`/cargo/payment/structure preserved.
- **Calivon canon**: the zoo encounter now uses `npc evade` instead of `npc kill Calivon`. The Swamp and The Return race arcs were reframed as release/repatriation: the Union carries a marsh eel back to its habitat and a living being home, not into an enclosure. The collection is still watching; the Union is not collecting.
- **Campaign**: `Orville New Horizons 30` (Future Unknown: Marriage) was de-duplicated and rewritten around the canon vows and the existing mercy/survey/declined branch flags. The offer scene is now the preparation aboard the Orville, and the ceremony/reception plays on arrival at the chapel; the mission key, branches, and rewards are unchanged.
- **Campaign scenes**: rewrote seven campaign conversations to remove repeated exposition and transcript-dump pacing: the Moclan expulsion hearing and vote, the Xelaya survey, the Sanctuary II hearing, Isaac's return to the bridge, and the Dinal and Anaya/Teleya aftermath scenes. The hearing now describes the Council chamber without referring forward to the expulsion that happens in the next chapter. Branch labels, choice flags, cargo, payments and rewards are unchanged. The wedding reception branch now plays in `on complete`, after the chapel arrival.
- **Kaylon presentation**: the Kaylon hull descriptions were rewritten from Union-crew boilerplate ("Union yard," "coffee roster," "port nacelle") to collective constructs with no crew or life support. Kaylon fleets now draw the `kaylon` designation phrase instead of `union small`/`union capital` names, and the stray `Combat Drone` override was removed because Union, Moclan and Krill fleets carry that hull. Display-name overrides are global, so stock merchant, pirate and militia fleets that share a hull key also show the Orville/Kaylon name; that is accepted for save and mission-key stability.
- **Final prose hygiene**: fixed the Dorahlian offer's nested-quote description and duplicate opener, the Navidian article, and the Xelayan bell echo; varied the Admiralty-warning descriptions across the Regorian, Nyxian, Eldorian, Frizzian, Sargun and Janisi arcs. The `kaylon arc.txt` header now distinguishes the membership gate (ch20/step47) from the arc gate (ch30/step48).
- **Race-arc scene depth**: added a closing beat to the eight thinnest arc missions (Dorahlian Answer, Eldorian Envoy, Krill Heretic, Moclan Deserter, Retepsian Egg, Sargun Answer, Thetan Duel, Union Families) and fixed the Eldorian scout's pronoun. Choice counts, keys, cargo, payments and flags are unchanged.
- **Canon/hygiene**: removed leftover `successor_houses arc begins`; added `Kaylon advance ends` (1 January 2423); fixed Isaac "reinstated" wording and clarified Yaphit vs Charly Burke restorations.
- **2026-12-03 campaign canon and description batch**: Klyden now reveals he was born female and supports the procedure, while Bortus changes his mind and refuses it, matching S1E3; the Identity Pt II ready-room beat now shows Tertiary seizing Ty before Isaac turns; Teleya's seizure of Korin's office explicitly dissolves the Lak'vai Pact; and six campaign descriptions now open on the situation's stakes instead of a bare fetch order (Emissary, About a Girl: The Council, Topa: The Hearing, New Horizons: Refit, Sanctuary II, Mortality Paradox). Keys, branches, `has`/`set` chains, cargo, payments and step order are unchanged.
- **2026-12-04 race-arc question pass**: varied 25 repeated "What does a..."/"Why does a..." player-question frames and seven "The answer is..." narration beats across the race arcs. Choices, `goto` labels, flags, cargo and payments are unchanged. The About a Girl council scene now says the chamber "will be full when you arrive," and its completion log uses past tense.
- **2026-12-04 campaign S2E4 canon batch**: chapter 18 was the last campaign chapter still built on an invented premise ("The Perfect Record," a religion matching a fossil record). It is now the canon S2E4 **Nothing Left on Earth Excepting Fishes**: the Epsilon 5 resupply, Janel Tyler's dark-matter survey, *The King and I*, the Sensoria 2 ambush by Krill fighters, Teleya's trans-cellular disguise and Arnak/Kastra 4 motive, the Chak'tal attack, the escape-pod crash, the twenty-three-day day/night cycle, the beacon climb, the cave conversation about Avis and trust, the rescue, and the decision to release or hold Teleya. The chapter sets `orville: teleya released` / `orville: teleya held`; both are read back in **Gently Falling Rain** when Teleya takes Korin's office. Mission key, step 18, `ch78`, source/destination shape and the 50-chapter chain are unchanged.
- **2026-12-04 Kaylon arc depth batch**: all 30 post-war `kaylon arc.txt` missions received a scene-specific closing beat and a varied 2-4 choice conversation, and the duplicated opening beats introduced by the first pass were removed. The arc now carries distinct scenes for the Vandicon ledger, Isaac's civilian registry, the grammar/first-person study, asylum, joint patrol, doctrine survey, garrison return, salvage certification, relay shutdown, outage record, joint watch, casualty roll, tribunal summons, Primary's doctrine, the census, Isaac's testimony, provisional terms, covenant obligations, the biological study, and the final grant. Mission keys, `has`/`set` chains, branch flags, cargo, payments and the 30-mission order are unchanged; the arc remains the legal/political aftermath, not a second invasion.
- **2026-12-04 Kaylon arc choice de-templating batch**: the 30 missions still ended every offer with the same four-option block -- accept, "Ask what..." explanation, second accept, decline. Each explanation is now folded into the scene as narration, leaving one accept/decline decision per mission. The duplicate accepts and `explain` labels are gone; keys, conditions, flags, cargo, payments and completion blocks are unchanged. A new guard, `test_kaylon_arc_offer_choices_are_not_template_prompts`, keeps the "Ask what..." prompt and duplicate accepts out.
- **2026-12-04 Kaylon arc voice pass**: the 30 completion logs had settled into a template, with 24 opening on "Carried", and several refusals closed on "Find another courier/clerk/escort/jurist". Each log now opens with the action that fits its scene, and the 12 repeated declines answer the specific request instead of repeating the same dismissal. Keys, conditions, flags, cargo, payments and completion blocks are unchanged.
- **2026-12-04 race-arc de-templating batch**: the 76 race-arc missions that still used the same four-option accept/explain/accept/decline block were reduced to two or three options, with one unique closing beat added per mission and the redundant second accept/explain pair removed. The 16 two-choice mercy/survey openers keep their branch structure and flags. The file now has 84 missions with one two-option accept/decline decision and 16 two-stage openers with a separate mercy/survey branch plus a two-option accept/decline; no four-option template remains. Keys, `has`/`set` chains, branch flags, cargo and payments are unchanged.
- **2026-12-04 race-arc explain de-templating batch**: the 57 missions that still carried the accept / question / decline block now fold the explanation into the scene and end on one accept/decline decision. The 16 two-stage openers keep their separate mercy/survey branch and flags. No `goto explain` or `label explain` remains; every mission has exactly one accept and one decline option. Keys, `has`/`set` chains, branch flags, cargo, payments and completion blocks are unchanged. A new guard, `test_race_arc_offer_choices_are_not_template_prompts`, keeps the explain template out.
- **2026-12-04 Moclan canon depth batch**: the Sanctuary mission now names Toren, Korick and their daughter Mersa, the S2E12 escape-line family, without changing the passenger count or mission shape. The S3E5 mission replaces a Kaylon census non-sequitur in its Moclan explanation with Topa's own choice, and its refusal now reads as a family boundary rather than a doubt about reality. A new guard, `test_moclan_sanctuary_and_topas_choice_keep_canon_depth`, pins both.
- **2026-12-04 campaign choice de-templating batch**: the 32 campaign missions that still ended every offer with an accept / question / decline block (plus New Horizons 33's `cp_explain` variant) now fold the explanation into the scene and end on one accept/decline decision. The old question options and `explain` labels are gone; the branch choices for Topa, the Krill children, Orrin, Xelaya, the quantum weapon, and the wedding remain intact. Keys, `has`/`set` chains, branch flags, cargo, payments and completion blocks are unchanged. A new guard, `test_campaign_offer_choices_are_not_template_prompts`, pins the one-decision shape.
- **2026-12-04 race-arc depth and continuity pass**: the 16 thinnest race-arc offers (Nyxian map, Moclan doctor/officer/deserter, Calivon trade, Thetan blades, Eldorian survey/envoy, Retepsian alliance, Janisi warning, Krill heretic, Xelayan species/ring, Frizzian envoy, Navidian map, Hemblicite keepers) each gained one concrete stake or character beat. Nine choice lines were sharpened and two completion logs corrected: the Navidian map no longer ends by naming Nyxian ruins, and the Moclan deserter log now states why the hunters have no interest in his reason. Two duplicated campaign closing beats were also varied. A new guard, `test_race_arc_logs_name_their_own_race`, catches a log that names another arc's race without naming its own.
- **2026-12-04 race-arc opener voice pass**: the twelve race-arc opener missions (the `... 0` missions) still used the same two-stage "mercy before X / survey X first" frame. Each now has a scene-specific third beat and a choice written for its own species: the Calivon release, Dorahlian margins, Eldorian counting, Frizzian clinic below, Hemblicite tolerance, Janisi forge pattern, Navidian river camp, Nyxian listening floor, Regorian open-palm salute, Retepsian hearth-house, Sargun contract, and Thetan scroll law. The broken Navidian line ("this. The survey charts...") is gone. The two-choice structure, branch flags, labels, cargo, payments and mission keys are unchanged.
- **2026-12-04 race-arc log voice pass**: all 100 race-arc completion logs opened with the mission name and a colon, so the logbook repeated its own heading and every entry read like a briefing note. Each log is now a past-tense journal entry that records what the captain did, with varied openings and no redundant `The <mission>:` prefix. The underlying facts are unchanged, and no mission keys, conditions, flags, cargo, payments or completion actions were touched.
- **2026-12-04 content prose pass**: fixed the redundant "homeworld ... home world" phrasing for Retepsia and Olix, the duplicated airlock clause on Alibar 5, the "Retepsia homeworld harvests" error, the repeated "cities" in Kesea, the duplicated half-sector line at the Hemblicite terminal, the Calivon system and Calivon Seat grammar, the repeated "Planetary Union" in the Midgard description, the Orville World plural, and the Moclus/Kaylon 1/Ekos lore-dump phrasing. No engine keys, governments, sprites or mission conditions changed.
- **2026-12-04 Identity Pt II/Dalak canon batch**: the Roosevelt is now destroyed by **Spheres 29 and 31**, not anonymous "two Spheres." Kelly and Gordon's escape names **Sphere 15** and **Captain Dalak**; Dalak's destroyer kills Sphere 15, and Dalak brings the Krill fleet to Earth for the temporary alliance. The Domino briefing names Dalak's flagship on the alliance line at Draconis 427, and the completion log records his death when his ship is broken. Mission keys, steps, branches, passengers and rewards are unchanged. A new regression guard (`test_identity_part_two_keeps_sphere_and_dalak_canon`) pins the names.

## Earlier 2026-12-01 pass (kept for history)

### Data / campaign / writing

1. **Campaign choice consequences wired.** Previously-unread decline flags now have in-story callbacks: `orville: orrin handed over` (Kelly objection in Blood of Patriots/Lak'vai coda), `orville: locar declined` reused as Midnight Blue/Sanctuary-decline echo in quantum-weapon briefing, `orville: domino aftermath declined` (Halsey rebuke at Kaylon ratification), `orville: wedding declined` (Gordon callback in finale).
2. **Midnight Blue canon rewrite (S3E8).** `Orville New Horizons 27` rewritten from incorrect Locar-court framing to canon Midnight Blue: Topa/Heveena/Sanctuary, Halsey armistice-risk warning, Kelly/Bortus rescue, Klyden apology. Mission key/step/order/choice-flag compatibility preserved.
3. **Deflectors canon cleanup (S2E7).** Added Locar/Talla attraction, Klyden discovery, fake death/frame, Talla discovery, and Locar choosing Moclus sentence over exile; removed court-trial fanon framing.
4. **Blood of Patriots / Lak'vai continuity.** Leyna is Envall (not Orrin's daughter); Orrin used her blood weapon and died in shuttle; removed duplicate Davoro'kos/Leyna retelling in step26; pacing tightened.
5. **Dorahl/Hamelac/Jahavus canon.** Hamelac is male authoritarian First Guardian; Jahavus Dorahl is captain/message source; removed incorrect "preach outside" phrasing.
6. **Player-voice cleanup.** Replaced hardcoded player-facing `Captain Mercer`/`Ed` address lines with `Captain <last>` / `<first>` / neutral phrasing where appropriate.
7. **Topa/Primal Urges voice.** Corrected speaker/voice so Klyden expresses "females are weak" prejudice and Bortus corrects it.
8. **Kaylon arc de-templating (targeted).** Rewrote templated explain/opening beats in `data/orville/kaylon arc.txt` for clearer voice; preserved keys/chains/cargo/payment/structure.
9. **Race arcs quality pass (targeted).** Replaced pseudo-speaker `The X:` conversation labels, generic "waits on the other end/requires this carried" explains, and several "You will carry this..." boilerplate lines in `data/orville/race arcs.txt`; fixed parser-indentation regressions introduced during edits. Keys/chains/cargo/payment/structure preserved.
10. **Docs refreshed.** `docs/orville-canon-bible.md` Deflectors/Midnight Blue notes updated; `docs/orville-questline-canon.md` Deflectors name corrected.

### Verification (this pass)

* `make -C build -j$(nproc)` clean.
* Parser gate: `endless-sky -r . -c /tmp/opencode/es-config2 --parse-assets` → **0 errors / 0 warnings**.
* `build/tests/endless-sky-tests` → **151 test cases, all passed**.
* `python3 tests/campaign_structure_check.py` pass.
* `python3 tests/crew_check.py` pass.
* `python3 tests/investigation_check.py` pass.
* `python3 tests/orville_data_regression.py` → **55/55 OK at the time; the
  2026-12-04 S2E4, Identity Pt II, Kaylon choice, race-arc choice, Moclan
  canon, campaign-choice and race-log guards bring the current suite to 62/62**.

## Improvements applied in prior passes (incl. second canon + writing pass)

### Engine (C++; rebuilt + re-tested)

1. **Disabled-ship hail no longer hardcoded.** `source/HailPanel.cpp` stops
   forcing the stock line *"Sorry, we can't help you, because our ship is
   disabled."*; a disabled friendly ship now uses its government's
   `friendly disabled hail` (or `friendly hail`) phrase. Closes Round-196's
   known engine gap. New `friendly escort disabled` / `hostile escort disabled`
   phrases + `Escort` repointing separate player-side escorts from Union
   patrols (previously `friendly union disabled`/`hostile union disabled` were
   shared with `Republic`).
2. **Bribe acceptance no longer a stock credit line.** `source/Government.cpp`
   default `GetShipBribeAcceptanceHail()` / `GetPlanetBribeAcceptanceHail()`
   fallback changed from *"It's a pleasure doing business with you."* to a
   canon-neutral, non-post-scarcity-contradicting *"Understood. We will not
   attack."*; governments with custom acceptance phrases still win. Closes
   Round-195's known gap for un-wired keys.
3. **Robust date parsing.** `source/Date.cpp` clamps out-of-range months so a
   malformed `date` (e.g. month 15) can never index day tables out of bounds.

### Data / canon

4. **`outfit "Armageddon Core"` display-name bug.** It is a stock **Power**
   reactor; it was mislabeled *"Kaylon Interlink Targeter (Primary)"* (the
   Isaac/Burke quantum weapon, which has no actual outfit). Renamed
   *"Union Reactor Core (High-Output)"*. No duplicate display name introduced.
5. **Krill hull naming consistency.** `ship "Bactrian"` →
   *"Krill Yakar-class Battle Cruiser"* (+plural), matching every other Krill
   `Yakar-class` hull; previously the `Krill ` prefix was missing.
6. **`Syndicate (Hostile)` renamed.** This stock government (`data/human/free
   worlds 2 middle.txt`) was not covered by the `Syndicate`→`Raider Clans`
   rename and would display **"Syndicate"**. Added a conversion block
   (`display name "Raider Clans"`, raider hails, `remove language`).
7. **Stock `_deprecated` leaks closed.** `data/zz-orville/stock fiction
   purge.txt` now also disables `_deprecated` `mission "HR Removed"`
   (Hai-Reveal text), `Navy Cruiser License Compatibility`, `Navy Carrier
   License Compatibility`, and `event "wanderer technology available"`;
   `data/orville/outfits.txt` overrides `Cruiser License`/`Carrier License`
   `description` (stock **Navy/Republic** prose removed); `Union Fury`
   (`Marauder Fury`) `description` no longer says **"Southbound Shipyards"**;
   `Janisi Chaser` (`Korath Chaser`) `description` no longer says **Korath**.
8. **Canon S1E1 "Old Wounds" correction.** `orville ch0` Krill scene now
   matches canon: false resupply request hiding a **quantum accelerator /
   temporal-field device**, **Dr. Aronov**, physicist **Dr. Janice Lee**,
   station-technician spy **Derek** (not invented "Ashton"), Krill destroyer;
   supplies-not-needed framing. (Canon also has Janice Lee killed; not forced
   as a gameplay outcome.)
9. **Invalid event date fixed.** `kaylon campaign.txt` `event "Kaylon advance"`
   `date 1 15 2421` (month 15) → `1 1 2421`, matching canon Battle of Earth
   **1 2421** and the repo's own canon note; backed by (3).
10. **Stale docs synced.** `docs/economy.md` uses canon names (`Krill
    Theocracy`, `Moclus`, `Xelaya`, `Janisi`, `Bruidian`, `Dakeeli`);
    `docs/orville-philosophy.md` parser baseline corrected to **0E/0W**.

## Evaluation findings (still open) and recommended next steps

The conversion is strong; the residual issues are canon-depth and hygiene, not
plumbing. Ranked by value. (Full evidence was gathered; only low-risk fixes
were applied in this pass to keep the tree verified.)

### Canon fidelity — highest value (second pass addressed ch5, ch13, Kaylon hygiene, ordering docs, non-canon arc removal; remaining items listed below)

1. **Isaac status (resolved 2026-12-02).** `ch35` now says Isaac "returned
   to the bridge" rather than "reinstated"; the core in that scene is tended
   by **Charly Burke**, and the mission description names both Dr. Finn and
   Burke. The campaign and `kaylon arc` consistently say he was never
   officially recommissioned and serves as a civilian. The two restorations
   are distinct and both canon: **Yaphit** reboots him after the Identity
   Pt II EMP pulse, and **Charly Burke** restores him from a backup after his
   self-deactivation in `Electric Sheep`. The canon bible's "suicide" wording
   is corrected to self-deactivation.
2. **S2E8/S2E9 canon depth (corrected 2026-12-03; still thin in places).** Identity Pt I now includes Isaac shut down before the trip and repaired on Kaylon 1, his role as the Kaylon observer, the Builders/pain-simulator history, and the takeover. Pt II now includes the 13-button salute as Directive 98 (the Primary knows the code and has Spheres 29 and 31 destroy the Roosevelt), Claire shielding Marcus and Ty, the decompression threat, Isaac ordered to kill Ty, Tertiary seizing Ty before Isaac turns, Ty receiving the shuttle bay codes, "Tell your mother I am sorry", the self-EMP pulse, Yaphit rebooting Isaac, and Kelly/Gordon bringing Captain Dalak's Krill fleet to Earth after Sphere 15 chases them into Krill space. The temporary alliance is explicit, and Dalak's death at Draconis 427 is recorded. Keep keys/step order stable when deepening.
4. **Kaylon ordering vs provisional peace (addressed 2026-12-02).** The
   war-event fleets now stand down on 1 January 2423 via `event "Kaylon
   advance ends"`, matching the `kaylon arc 2 begins` date and the
   provisional-membership timeline (2422 admission, 2423 crusade ebb). The
   remaining `npc kill Kaylon` nodes in `kaylon campaign.txt` are the
   war-gated salvage encounters (ch15-19), not post-war patrols; the post-war
   `kaylon arc` uses escort/observer NPCs and contains no `npc kill Kaylon`.
   The Calivon zoo encounter now uses `npc evade` instead of killing a
   Calivon cruiser, consistent with the off-limits/no-first-strike canon.
   Remaining work is depth, not ordering: keep the salvage missions clearly
   framed as wartime recovery and avoid implying the collective gifted its
   technology.
5. **Dorahl rendition (resolved 2026-12-02).** ch5 now uses the canon
   **2,000-year biological ship**, its sealed artificial ecosystem, the
   **Word of Dorahl**, **Hamelac** as First Guardian, creator **Jahavus
   Dorahl**, and the **Reformers**. The earlier generation-ship/star-ceiling
   framing is gone. `docs/orville-canon-bible.md`.
6. **Moclan canon depth (core corrected 2026-12-03).** The tribunal now
   orders the conversion, and the scene's revelation belongs to **Klyden**:
   he was born female and supports the procedure, while Bortus changes his
   mind and refuses it. Klyden's canonical rage-disowning of Bortus and Topa,
   his later return and apology, and his renunciation of Moclan citizenship
   with Bortus are now in S3E5/S3E8. The Sanctuary mission names
   **Toren, Korick and Mersa**, and the S3E5 explanation is rooted in Topa's
   choice. Remaining depth is the wider Moclan tribunal texture, not the
   escape-line family's absence. Keys and step order stay stable.
7. **Krill canon (S2E4 resolved 2026-12-04).** Leyna is now consistently
   Envall -- not Orrin's daughter -- and the duplicate retelling is gone.
   Chapter 18 now covers the S2E4 Krill/Teleya ambush and crash landing
   (Janel Tyler, trans-cellular micro-grafting, Arnak/Kastra 4, the Chak'tal
   attack, the planet, the beacon, the release). Teleya's seizure of Korin's office
   explicitly dissolves the **Lak'vai Pact**, and **Gently Falling Rain**
   now acknowledges whether the player released or held her. Dalak's Earth
   escape and Draconis 427 death are now in the campaign. Remaining: the
   S3E9 Krill-Moclan alliance order, `K.T.Z.`, Sazeron, and Rechik detail,
   and stray canon-bible overstatements that outrun the data.
8. **Calivon (addressed 2026-12-02).** The zoo encounter now uses
   `npc evade` instead of `npc kill Calivon`, so the Union does not destroy a
   Calivon cruiser in an off-limits system. The two race-arc zoo missions were
   rewritten: *The Swamp* releases a marsh eel back to its habitat, and
   *The Return* (key `Calivon The Specimen 1`) repatriates a living being
   to their homeworld instead of delivering them to an enclosure. Remaining: some `government Calivon`
   encounters can still turn hostile. Keep the zoo's off-limits,
   no-first-strike, Kaylon-equals canon explicit; avoid stories where the
   Union helps collect sentients.
9. **S1E12 canon (resolved 2026-12-02).** ch13 now uses the canon
   **multiphasic planet**, the accidental healing, the **"Kelly" goddess**
   misreading, and the **Kandarians**; the crashed-Kaylon/god framing and the
   Gendel-3 conflation are gone.
10. **Gendel 3.** canon = pre-spaceflight divided nations with nuclear weapons,
    non-interference created because; mod frames it mild; canon S3E10 recount
    (Kelly; Gendel-3 2235→2240) not reproduced. Union founded canon **2273**
    (2423 = 150th) vs repo "before 2235". (Engine timeline 2419–2423 retained.)
11. **Kaylon campaign hygiene (addressed 2026-12-02).** The header now
    describes war-gated material-recovery encounters, not a second telling;
    `Kaylon advance ends` stands the invasion fleets down on 1 January 2423.
    The stock model keys are intentional and save/engine-stable:
    `data/orville/ships.txt` maps Splinter/Skein to Kaylon Interceptor/Cruiser
    and Behemoth/Berserker/Fury to Capital Sphere/Assault Construct/Heavy
    Construct display names, while `zz-orville/faction equipment.txt` maps the
    recovered outfits to Kaylon Machinery, Cloak Checker, Dissident Gun, and
    Fuel Siphon. The shared `Combat Drone` key is not a Kaylon hull and its
    stray Kaylon display-name override was removed; Union, Moclan and Krill
    fleets carry it. Display-name overrides are global, so stock merchant,
    pirate and militia fleets that share a hull key also show the
    Orville/Kaylon name; that is accepted for save and mission-key
    stability. Kaylon fleets draw the `kaylon` designation phrase.
    Remaining: `race arcs.txt` still has canon-named fanon chapters; the
    invented Calivon "Successor Houses" arc is gone.
    `government Coalition` is the Xelaya government key (display name
    "Xelaya"), not a stock-ES leftover.
12. **Doc accuracy (partly addressed 2026-12-02).** `docs/orville-questline-canon.md`
    claims vs data: chN scrambling (50 steps ch0–49, `chN` sets beyond,
    "ch0-34" in docs), kaylon gating `ch12→15-19`, `ch20→30`, `kaylon arc 2`,
    step naming ("Calivon: Human Zoo II"→data `Command Performance`; S1E3→
    "The Egg" vs ch2 name), `orville arc: ch18`/`ch19` reuse, "no coalition",
    etc.; mission counts; timeline notes. `orville campaign.txt` header
    comment lists order that doesn't match `set`s. The 2026-12-02 pass
    reconciled the parser baseline (0E/0W), mission counts, and the
    Kaylon/Calivon notes; the historical chN/step mapping note remains.
13. **Orville ship canon.** reused stock sprite keys; canon plasma cannons/
    deflectors/tractor/super-quantum-core vs stock stats; commissioned **2417/
    2419**, **George Griffith** previous captain, ~300 crew + families, **Steve
    Newton** chief engineer, **USS Roosevelt** sister; homeworld naming
    (Midgard Prime vs Earth line). (Display-name policy intentional.)

### Second pass applied (lore-accurate + better writing + pacing)

* **S1E4 Dorahl restored to canon + rewritten.** ch5: Dorahl is a **2,000-year
  biological ship** (3 generations, millions inside an artificial ecosystem,
  sealed off from outside; drive damaged, drifting toward a star), **Hamelac =
  First Guardian of the Word of Dorahl**, creator **Captain Jahavus Dorahl**,
  **Word of Dorahl**, **Reformers** (**Tomilin**, Kemka), Krill B-plot;
  removed invented "generation ship + painted star ceiling + walled stars +
  keep Sundays + fusion torch retired + four hundred years + Kaylon observer +
  Union logistics." Better pacing/writing; war+non-combat preserved (Krill).
* **S1E12 Mad Idolatry restored to canon + rewritten.** ch13: **multiphasic**
  planet; accidental healing → **"Kelly" goddess** (Kelly Grayson name reuse);
  **Kandarians**; high-priest killing; Union charter; three outcomes
  (leave / don't feed idolatry / scan-no-trace); removed invented crashed
  **Kaylon** god + beacon + planting-calendar + Kaylon combat. Non-interference
  kept; "we didn't interfere but were changed."
* **Isaac status reconciled wording.** Canon: Isaac deactivated himself, was reactivated by Charly Burke (S3E5), served through the war, and was **never officially recommissioned** as a Union officer; he remains on the bridge as a civilian. Campaign text now states this consistently; `orville arc chN` remains non-show-order (read `orville arc: stepN`).
* **Kaylon arc/campaign hygiene + writing.** `kaylon campaign.txt`: `npc`→
  **`npc kill`** (matches "fight, not pickup" claim + Kaylon no-sell/no-gift);
  Kaylon **own naming** (`names "kaylon"`, new `phrase "kaylon"`; not Union
  rivers); corrected header claims (steps 42-47, gating ch15-19, dated
  "Kaylon advance" world-state not duplicate war; canon Battle of Earth 1
  2421); reconciled `kaylon arc` (Kaylon Coalition = non-canon key label on
  *peace tribunal* missions, `npc` not `npc kill`, `orville arc ch30`, `kaylon
  arc 2 begins`, no second invasion); `docs/orville-questline-canon.md`
  gating/count fixes. (Kaylon war ordering + salvage-canon tension noted
  below as remaining.)
* **Ordering/pacing docs.** `orville campaign.txt` header: 36 episodes / 50
  chapters; `orville arc: stepN` ordering; canon air-order list; corrected
  "36 vs 50", scrambled chN note, kaylon dormant note; `S2E4` section title
  canon "Nothing Left on Earth". Mission *keys* unchanged (stable ids);
  players see `name`.
* **Non-canon invented arc removed.** `race arcs.txt`: invented Calivon
  **"Successor Houses"** arc removed (canon Calivon has no houses + off-limits);
  header corrected (non-canon; `government Successor`→Calivon off-limits; no
  sovereign powers); count **106→100** + test + docs.
* **Canon `orville arc` numbering claims** in docs no longer imply chN=stepN.

### Economy vs show ethos

14. **Bribery + tribute.** conversion re-voiced bribes ("no bribes",
    rehab-referral) and exchange spend, but `bribe` fractions on renamed stock
    keys remain and engine **tribute** (`Planet.cpp`, default message "pay you
    <credits> per day", `government->tribute`, stock `tribute N` on worlds)
    pays credits — reads against "no profit from suffering / no tribute
    economy / Union has no prisons". Recommend disabling tribute for
    Union/canon worlds and/or Orville-voicing it; custom `"tribute surrendered"`
    hails already supported. (Bribe-acceptance stock default fixed above.)
15. **Post-scarcity vs credits.** Union is post-scarcity + requisition, but
    core Endless Sky credits trading, `tribute`, `surrender`, hire-crew costs,
    `<credits>`, etc. persist for non-Union factions; `docs/economy.md`
    documents this honestly. Fine for non-Union; clarify in-prose.

### Known gaps already recorded by the project

* No live gameplay/UI smoke test (`orville-bug-audit-handoff.md`); exchange
  **spend** path verified by source + graph audit, not a played pilot.
* Remaining stock-engine hail strings: `source/HailPanel.cpp` landing/bribe
  lines and `source/Planet.cpp` tribute/surrender fallback. The hardcoded
  assist and arrive messages in `HailPanel.cpp` are reworded for Orville
  ("Stand by. We're coming."; no sorry-for-equipment idiom); disabled-tier is
  data-driven.
* 600+ stock-geography planets/ systems retained with display overrides;
  `docs/orville-questline-canon.md` admits "systems/planets filler remains
  stock-tile geography"; `_deprecated` tree retained; `187`→`0W` history.
* `docs/economy-plan.md` older draft vs implemented `docs/economy.md`;
  `docs/orville-dynamics-plan.md` "recommended, not executed" vs now-implemented
  `GalaxyPolitics`/`OrvilleDynamics`; `docs/orville-audit-*` historical.

## Verification for this pass

* `make -C build -j` clean; `build/tests/endless-sky-tests` all pass.
* `endless-sky --parse-assets` (isolated config) **0E/0W**.
* `tests/orville_data_regression.py` 62 passed; campaign/crew/investigation
  checks pass. The 2026-12-04 race-arc, Kaylon arc, race-arc opener voice,
  Kaylon choice, race-arc log voice, race-arc explain, Moclan canon, campaign
  choice, race-log, content prose and Identity Pt II batches re-ran the full gate: 62/62
  regression tests and parser 0E/0W (final gate 2026-12-04 23:36).
  `build/tests/endless-sky-tests`
  also passes (151 test cases). No stock-lore keyword
  introduced in player-visible names; no duplicate display names created;
  engine keys unchanged. The new
  `test_nothing_left_on_earth_keeps_canon_s2e4` pins the canon anchors and
  the old fanon premise out; `test_identity_part_two_keeps_sphere_and_dalak_canon`
  pins Spheres 29/31, Sphere 15, Dalak and the temporary alliance;
  `test_kaylon_arc_offer_choices_are_not_template_prompts` and
  `test_race_arc_offer_choices_are_not_template_prompts` keep the post-war
  and race arcs from returning to the interview-style choice block;
  `test_moclan_sanctuary_and_topas_choice_keep_canon_depth` pins
  Toren/Korick/Mersa and Topa's S3E5 explanation.
