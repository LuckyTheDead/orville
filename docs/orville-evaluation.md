# Orville conversion — evaluation and improvement log

Date: 2026-12-01; updated 2026-12-11. Scope: does this Endless Sky project
embody the television show **The Orville**, and what should change to make it
do so better?

## Method

* Rebuilt from source (`make -C build -j`) — clean.
* Parser gate: `endless-sky -r <root> -c <isolated> --parse-assets` →
  **0 errors / 0 warnings**, exit 0. (Historical "187 sound-only" baselines in
  older audit notes predate this clean run; see `docs/orville-philosophy.md`.)
* Unit tests: `build/tests/endless-sky-tests` → **all passed**
  (151 test cases; the assertion count varies with the random seed).
* Conversion checks: `tests/orville_data_regression.py` (**91 passed**),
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
- **2026-12-05 race-arc log opener pass**: all 100 race-arc completion logs now open with varied time, place, consequence, number or absolute-phrase constructions instead of the transport-verb formula left by the earlier voice pass. The 100 logs use 68 distinct first words, no opener is used more than six times, and none begins with Carried, Took, Brought or Delivered. A new guard, `test_race_arc_logs_do_not_return_to_transport_openers`, pins the distribution. Keys, conditions, flags, cargo, payments and structure are unchanged.
- **2026-12-05 S2E13/S2E14 canon pass**: the two-part season finale had been replaced with fanon. Chapter 31 was a four-iteration time loop that only Mercer remembered, and chapter 32 was a parallel Orville from a Krill-won war that crossed into the present for a registry scan. Both now follow the episodes. **Tomorrow, and Tomorrow, and Tomorrow** opens on the gravitational wave that amplifies Aronov's quantum accelerator and pulls a younger Kelly Grayson seven years forward; she learns about the marriage and divorce, asks Ed for a second date, and is sent home after Claire wipes her memory. **The Road Not Taken** opens in the timeline her refusal created: the Kaylon won, Earth is dark, the Moon is debris, a wrecked Orville lies under the Pacific, Kelly's scavenger crew remembers the life that should have been, Alara and Yaphit hold the Resistance cache with the last vial of beta-secretase, Bortus has kept the wreck alive, and Claire goes back to wipe young Kelly's memory so the timeline can reset. Mission keys, steps 30-32, `ch91`/`ch92`, passengers, NPC shape and reputation are unchanged. New guard: `test_tomorrow_and_road_not_taken_keep_two_part_canon`.
- **2026-12-05 S1 mid-season canon pass**: five first-season chapters carried fanon or wrong premises. **Pria** named the captain Pria Bilen and invented a "time drive"; it now follows the *Horizon* rescue, the dark matter storm and axion particles, the 29th-century override box, the Benzian collectors and the destroyed wormhole, with Isaac's consciousness upload intact. **Into the Fold** called the anomaly a gravity shear and put the shuttle on an "innermost moon"; it now follows the Arboreus Prime vacation, Ty's game, the class-two spatial fold, the thirty-six moons, Claire's capture by Drogen, the polloxus poisoning, Isaac's protection of the boys, the dysonium search and Claire's escape. **Cupid's Dagger** misspelled Lopovius as Lapovius and married the ambassadors; it now keeps the birthing-bucket DNA, Darulio's pheromones, the synthesized-pheromone ceasefire and the common-ancestor result. **Firestorm** gave Payne the wrong gender and made the chapter about Mercer's temper; it now follows Alara's freeze, her resignation attempt, Isaac's simulation and the Directive 38 infraction. **New Dimensions** turned the doorway into a two-dimensional planet; it now follows the Horbalak smuggler, the stolen Krill rifles, Yaphit's quantum bubble, the crossing and LaMarr's promotion. **Mad Idolatry** and **Ja'loja** were tightened to the multiphasic world, the Valondis, Isaac's seven-hundred-year stay, and the n'kafas/Great Release. The Into the Fold display name changes to "Into the Fold: The Spatial Fold." Mission keys, steps, `has`/`set` chains, cargo, payments and NPC shape are unchanged. New guard: `test_s1_midseason_episodes_keep_canon`.
- **2026-12-05 S1 opener and S2 mid-season canon pass**: *About a Girl: The Tribunal* now follows the Moclan tribunal on Moclus, with Kagus, Heveena, Gondus Elden and the arbitration verdict instead of a Union Council vote. *Home* follows the arm-wrestling injury, the Kitan family, the Borrin hostage crisis and Alara's decision to stay on Xelaya. *Home: Xelaya Visit* becomes a return visit to Alara ashore and names the University of Xenara and the Xelayan Exobiological Society. *All the World Is Birthday Cake* replaces the invented children's parliament with Regor 2, Giliac, Talla Keyali, the prison camp and the solar-sail star. *A Happy Refrain* is Claire and Isaac's romance, not a Bortus/Klyden divorce. *Deflectors* keeps Cassius human and leaves the Bortus/Klyden silence unbroken. The later Xelayan survey in *Coalition 18* now treats Alara as a Xelayan resident who meets the shuttle, not as a crew member still aboard. Mission keys, steps, `has`/`set` chains, cargo, payments and NPC shape are unchanged. New guard: `test_s1_opener_and_s2_midseason_keep_canon`.
- **2026-12-05 bare-imperative pass**: six briefs still opened a sentence with a command outside the transport-verb guard -- "Get their warning," "Put the recording," "Follow it," "Return to destination," "Hold the firing line," and "Fly the migration leg." Two more hid lowercase commands after a semicolon ("watch the heat," "keep the shields honest"). All eight now state the stake: the warning has to reach the Admiralty, the recording belongs in front of it, the fold is already closing, the loop closes at the destination, the firing line has to hold, the migration leg will not wait, the heat speaks last, and the shields have to answer honestly. New guard: `test_mission_briefs_do_not_open_on_bare_imperatives` rejects sentence-initial commands across the four content files. Mission keys, tokens, conditions, flags, cargo and payments are unchanged.
- **2026-12-05 Identity Pt II airlock pass**: the takeover chapter had collapsed the Deck 7 punishment into an anonymous "engineer," then let one branch name **Gordon** as the prisoner -- which would have spaced the pilot before his shuttle run. The scene now follows the episode: a young Engineering ensign is dragged to the airlock, Mercer watches from Deck 7, Isaac argues the ensign's training is worth keeping, Primary sends Isaac to upgrade the shields, and Secondary releases the airlock. The Primary then gives Isaac *Roots* and orders him to choose another name. The description no longer opens on "Get the crew clear," and the log records the ensign and the Roots scene. New guard: `test_identity_part_two_airlock_keeps_ensign_canon` pins the canon details and rejects the Gordon contradiction. Mission key, `step23`, `ch8`, passengers and NPC structure are unchanged.
- **2026-12-05 description finale pass**: 92 of 130 race-arc and Kaylon briefs ended on a flat itinerary sentence, many in the same "X will Y at <destination>" or "must come to <destination>" shape. Forty-two now close on the stake instead -- the forge that has not taken a commission, the scripture that goes back in silence or not at all, the bell that will be rung before the forge speaks first, the landing kit packed for a pre-contact world. Three encounter briefs that shared the closer "The survey kit is bound for <destination>" now end on separate images, and the repeated "war the Union has never heard of" motif is down to one use. New guard: `test_mission_briefs_do_not_repeat_a_signature_phrase` rejects any six-word run used in more than two briefs. Mission keys, `<destination>` tokens, conditions, flags, cargo and payments are unchanged.
- **2026-12-05 escort-dialog opener pass**: the npc-join scenes had one shared frame -- 30 of 31 race-arc dialogs and 5 of 8 Kaylon dialogs opened with "The ...". Twenty-seven race-arc and two Kaylon join scenes now lead on an object, count, place, gesture or name, leaving 26 distinct openers in the race arcs and 6 in the Kaylon arc. New guard: `test_escort_join_dialogs_vary_their_openers` caps any single opener at five uses. Mission keys, NPC definitions, `has`/`set` chains, flags, cargo and payments are unchanged.
- **2026-12-05 K.T.Z. and canon-bible reconciliation**: the two Blood of Patriots chapters now name **Ambassador K.T.Z.** where they previously said only "Krill ambassador" and "Krill envoy". Chapter 10 no longer claims the Lak'vai Pact was already signed; its log hands off a provisional cease-fire and the Davoro'kos bringing K.T.Z. to Tarazed 3, and chapter 11 carries his canon line, "A peace is only as strong as those who uphold it." The canon bible now records Orrin's solo shuttle death and Leyna's custody instead of a joint suicide, and admits that some generic `government Calivon` encounters can still turn hostile. New guard: `test_lakvai_missions_name_ambassador_ktz`. Mission keys, steps, flags, cargo and payments are unchanged.
- **2026-12-05 Battle of Xelaya and Kaylon recap pass**: *Battle of Xelaya* no longer replays the *Quantum Weapon* briefing verbatim; its offer now opens on Xelaya under evacuation, with the sixty-one Spheres on the outer marker and the weapon still being bolted down. Domino's second Bernstein quote is now a variation, not a clone. Three Kaylon coalition recaps that restated the terms were rewritten as decision beats -- the four doctrine drafts, the Council's mismatched signatures, the covenant that binds the Kaylon first. Six Kaylon choice options that opened with "Then" now lead with their own image. New guards: `test_kaylon_arc_offer_recaps_do_not_restate_the_brief`, `test_orville_dialogue_does_not_reuse_long_lines_across_missions`, and a case-insensitive Domino marker check. Mission keys, `has`/`set` chains, flags, cargo, payments and choice targets are unchanged.
- **2026-12-05 race-arc recap and Sazeron pass**: thirteen race-arc offers ended their narration with a recap line that restated the mission brief almost clause for clause. Each now frames the cost of the decision -- the blank space on the Sargun tally, the open caliper on the Hemblicite contract, the unwrapped Regorian objects, the unlocked scripture case. The new guard `test_race_arc_offer_recaps_do_not_restate_the_brief` compares each of the 100 recaps with its description and rejects any pair at 0.5 similarity or above; the highest remaining is 0.48. In *The Anhkana*, **High Priest Sazeron** now gives the Yakar's sermon, closing the S1E6 chapel gap; `test_anhkana_chapter_keeps_s1e6_chapel_canon` pins Sazeron, Haros, Teleya, Coja and the Anhkana. Mission keys, `has`/`set` chains, flags, cargo, payments and choice targets are unchanged.
- **2026-12-05 description imperative and ride-frame pass**: the transport-order guard had missed lowercase imperatives after a semicolon; five more briefs (Union recruiter and shipyard, Calivon memory case, Nyxian dig, Orville wedding escort) now name the person or cargo that must arrive instead of ordering the player. Nine race-arc openers also repeated "X rides with you" as their ready line, including the `label ..._ready` fallbacks; each now uses its own loading image, and the guard is case-insensitive. A new guard, `test_race_arc_openers_do_not_share_a_ride_frame`, caps the frame at two uses.
- **2026-12-05 race-arc and Kaylon description pass**: all 100 race-arc mission descriptions now open on a concrete situation -- storm damage, a refused inspection, a forge that will not wait -- instead of the imperative "Take ... to <destination>" formula, and the 30 Kaylon descriptions received the same treatment. Every `<destination>` token, mission key, condition, flag, cargo and payment is unchanged. The first mechanical pass left duplicated clauses in a few offers (the Moclan officer's answer, the Retepsian fleet's courtesy, the Dorahlian arbiter's nightfall), which were tightened. The description guard, `test_mission_descriptions_do_not_use_transport_orders`, pins the declarative briefs.
- **2026-12-05 campaign and encounter description pass**: 32 campaign and eight encounter descriptions still ended on a second-sentence "Take/Carry/Escort ... to <destination>" order, and five race-arc briefs still opened on "Recover ... <destination>". Each now names the person, ship or document that is due at the destination and leaves the stake in view. Keys, conditions, flags, cargo, payments and structure are unchanged. The description guard now covers both opening and mid-paragraph transport orders.
- **2026-12-04 race-arc opener voice pass**: the twelve race-arc opener missions (the `... 0` missions) still used the same two-stage "mercy before X / survey X first" frame. Each now has a scene-specific third beat and a choice written for its own species: the Calivon release, Dorahlian margins, Eldorian counting, Frizzian clinic below, Hemblicite tolerance, Janisi forge pattern, Navidian river camp, Nyxian listening floor, Regorian open-palm salute, Retepsian hearth-house, Sargun contract, and Thetan scroll law. The broken Navidian line ("this. The survey charts...") is gone. The two-choice structure, branch flags, labels, cargo, payments and mission keys are unchanged.
- **2026-12-04 race-arc log voice pass**: all 100 race-arc completion logs opened with the mission name and a colon, so the logbook repeated its own heading and every entry read like a briefing note. Each log became a past-tense journal entry that records what the captain did, with no redundant `The <mission>:` prefix. The underlying facts were unchanged, and no mission keys, conditions, flags, cargo, payments or completion actions were touched. The remaining transport-verb openings were replaced in the 2026-12-05 opener pass below.
- **2026-12-04 content prose pass**: fixed the redundant "homeworld ... home world" phrasing for Retepsia and Olix, the duplicated airlock clause on Alibar 5, the "Retepsia homeworld harvests" error, the repeated "cities" in Kesea, the duplicated half-sector line at the Hemblicite terminal, the Calivon system and Calivon Seat grammar, the repeated "Planetary Union" in the Midgard description, the Orville World plural, and the Moclus/Kaylon 1/Ekos lore-dump phrasing. No engine keys, governments, sprites or mission conditions changed.
- **2026-12-04 Identity Pt II/Dalak canon batch**: the Roosevelt is now destroyed by **Spheres 29 and 31**, not anonymous "two Spheres." Kelly and Gordon's escape names **Sphere 15** and **Captain Dalak**; Dalak's destroyer kills Sphere 15, and Dalak brings the Krill fleet to Earth for the temporary alliance. The Domino briefing names Dalak's flagship on the alliance line at Draconis 427, and the completion log records his death when his ship is broken. Mission keys, steps, branches, passengers and rewards are unchanged. A new regression guard (`test_identity_part_two_keeps_sphere_and_dalak_canon`) pins the names.
- **2026-12-05 travel-formula pass**: 82 race-arc and Kaylon briefs that still leaned on "must reach", "travels to", "is bound for", "is expected at", "arrives at", "comes to" or "go to" now name the concrete action at the destination -- the bell rung, the case opened, the census entered, the covenant filed. Every `<destination>` token, mission key, condition, flag, cargo and payment is unchanged, and no brief duplicates another. The description guard now also caps any single travel phrase at three appearances across the 130 briefs; the old high was fourteen uses of "must reach".
- **2026-12-05 Kaylon log opener pass**: sixteen of the 30 post-war completion logs opened with "Delivered" or "Brought", and the rest repeated a verb-first summary cadence. Each log now opens on the fact that changed -- silence at the border, Yan's ledger, grammar lessons, shelter granted, error admitted -- while keeping the same mission events and completion actions. The logs use 26 distinct first words, no opener appears more than four times, and none begins with Carried, Took, Brought or Delivered. A new guard, `test_kaylon_arc_logs_do_not_return_to_transport_openers`, pins the distribution. Mission keys, `has`/`set` chains, flags, cargo and payments are unchanged.
- **2026-12-05 Domino briefing pass**: the two Domino chapters now brief the player in the episode's order. **Battle of Xelaya** keeps the Krill-Moclan signing as the Act 1 teaser (Dojin offers armaments, Captain Rechik demands Moclan command, Teleya makes shared command the condition) before the sixty-one-Sphere battle, and **Domino: Alliance War** opens on Perry's destroyed shuttle, the trail to Dr. Kalba, and the temporary Union-Kaylon alliance instead of narrating Charly Burke's death and Teleya's capture before the mission begins. Charly's sacrifice, the medal and Teleya's custody remain in **Domino: Aftermath**. Mission keys, `has`/`set` chains, branch flags, cargo, payments and step order are unchanged. A new guard, `test_domino_briefings_keep_battle_before_aftermath`, pins the briefing order and keeps the aftermath out of the offer.
- **2026-12-08 S3 mid-season canon pass**: three mid-season chapters still carried fanon premises. **Lasting Impressions** now follows the 2015 time capsule bound for the Delta Pavonis Museum, Doctor Sherman's opening of it, Laura Huggins's iPhone and video, the cigarettes Bortus and Klyden discover, Laura Alpha, and Gordon's attempt to delete Greg from the simulation. **Twice in a Lifetime** now follows the stolen Aronov device, Gordon's jump to 2015, the Orville's short jump to 2025, his wife Laura and son Edward, the bar called O-ville, the temporal-law argument, and the return to early 2015 that erases the family he remembers. **From Unknown Graves** now follows the Janisi delegation and the men-as-staff deception, Situla 4, Doctor Villka and Timmis, K-1's pain-trigger flashback, and Isaac's temporary emotion upgrade, ending with Claire refusing the memory wipe that would make it permanent. Charly's reconciliation in Engineering stays. Mission keys, steps, `has`/`set` chains, branch flags, cargo, payments and NPC shape are unchanged. New guard: `test_s3_midseason_episodes_keep_canon`.
- **2026-12-08 S3 early-season canon pass**: four chapters between Electric Sheep and Twice in a Lifetime still carried fanon premises. **Shadow Realms** (formerly "Shadow Realms: Sanctuary II") now follows Vice Admiral Paul Christie, Claire's history with him, the Krill passage terms and Kalarr Expanse warning, the spore station, Christie's mutation, Talla's fight, Claire's virus ultimatum, and her dinner with Isaac. **Mortality Paradox** now follows Talla's return from Xelaya, the Avior signal and Narran 1, Oakwood High School, the plane with no pilot, the Moclan morgue, Lake Ruell, the Kaylon-designed projector, the disguised Kaylon convoy, and Dinal of Kandar 1. **Gently Falling Rain** now follows Teleya's election, Korin's execution, the imprisoned delegation, Ed's secret release and Anaya, Directive 21, and Alcuzan's survival. **A Tale of Two Topas** now follows the Hemblicite tomb, Topa shadowing Kelly, Kimbok33, Heveena's testimony, the Union refusal, Isaac's surgery during Bortus's concert, and Klyden's departure. Mission keys, steps, `has`/`set` chains, branch flags, cargo, payments and NPC shape are unchanged. New guard: `test_s3_early_episodes_keep_canon`.
- **2026-12-08 encounter voice and chronology pass**: the 18 standalone encounters still shared one lecture register, and three post-war memorials were offered before the events they describe. Each mission now opens on a concrete scene with its own voice: the Kaylon probe's catalogue, the Krill pilgrim transport, the glowing rift's sample, the Moclan refusal, the Xelayan shield range, the Calivon boundary, the Retepsian migration, the Kaylon tribunal, the Gendel 3 survey, the land-for-protection offer, the rimward charts, the makers' library, the disabled raider, the unvisited moon, the Moclan asylum hearing, Burke's core, Isaac's transfer file, and Halsey's six frontier files. The raider scene distinguishes a summary cell from the Union's rehabilitation system. `Observer: Kaylon Witness` now waits for `event: kaylon arc 2 begins`; `Survey: Isaac Forgiveness` waits for `kaylon arc 2: ch24`; `Survey: Burke Sacrifice Remembrance` waits for `orville arc: ch17` (Draconis 427). All mission keys, cargo, payments, branch labels, `set` flags, choice targets and the other offer gates are unchanged. Em dashes were removed from the encounter prose.
- **2026-12-08 zz-orville commission voice pass**: the ten early-game commissions, four survey investigations and three diplomacy jobs still opened their briefs on transport imperatives ("Carry the relief watch", "Sweep every hulk", "Approach, observe", "Land on both", "Board her", "Carry the ceasefire terms"), and the Survey debrief log listed only three of the four reports it claimed to have read. Each brief now states the situation and the stake in declarative prose, and the debrief log names the Sanctuary wreck. Mission keys, offer gates, cargo and passenger counts, payments, diplomacy/ceasefire effects, `set` conditions and branch structure are unchanged.
- **2026-12-08 job board voice and memorial pass**: the 13 extra Union jobs and the 28 core job-board missions still shared a narrow register: most extra-Union briefs ended on "settles in service credit", one core brief opened on "Get the chain there unbroken", and the core jobs file carried ten unicode em dashes in dialogue. The extra commissions now open on their own local stake (the courier desk, the booked families, the season about to turn, the three committees, the clinic's last week, the slow freighter, the counting engines, the silent relay, the rim detail, the memorial flowers, the liaison rotation, the observer notebook), and the core jobs file's cold-chain and survey briefs are declarative. The census engines are explicitly crated as survey kits, the passenger scene names its actual destination instead of asserting a Kaylon star, and the provisional-observer visit and completion scenes no longer repeat the same opening. The three quartermaster milestones no longer share the "your allocation balance has earned" frame, and the Kaylon salvage brief no longer ends on "Get there first." The memorial commission now waits for `event: Krill border raid` before it offers flowers for the crews lost in that fighting; the other offer gates, mission keys, cargo, passenger counts, payments, branch structure and NPC shape are unchanged. New guard: `test_job_briefs_keep_their_scenes_and_memorial_gate`; the six-word and command-opening guards now cover the quartermaster, core jobs and Kaylon campaign files as well.
- **2026-12-09 planet-description de-templating pass**: the existing `test_no_two_worlds_share_a_description_body` guard had only compared whole bodies and stripped a leading name, so a world could pass by swapping its name and appending one unique clause. The full wave rewrote 350 descriptions and 103 spaceports across 390 worlds. The first tier covered first-wave settlement, the northern shipyard, cratered survey worlds, airless moons, snowfields, docking-arm ports, administrative capitals, colony worlds, frozen crater moons, tracking-station worlds and harbor worlds. The second tier covered the single-shallow-sea old quarters, shipyard-and-farm worlds, Navidian delta camps, the industrial/agricultural strait worlds, Janisi emplacement worlds, glowing ports, frontier ports, temperate convoy worlds, coastal-interior colonies, Bruidian stone cities, furnace worlds, sinkhole worlds, screaming-wind deserts and old-forest worlds. Each now has its own scene and stake, grounded in its geography rather than a shared predicate; the largest remaining six-word run fell from 24 descriptions to 5. The final mechanical pass removed all 233 remaining unicode em dashes from `data/orville/planets.txt` and all 29 from `data/zz-orville/orville expansion.txt`. The five hardcoded "Mercer" references in the campaign's visible narration and dialogue were converted to "you" or first person, leaving only a production comment and the historical "Ed Mercer" line in the alternate-timeline recap. New guard: `test_planet_prose_drops_em_dashes_and_cloned_family_openings`, now pinning 29 shared frames; `test_no_two_worlds_share_a_description_body` remains in place for exact and name-swapped clones.
- **2026-12-09 race-arc log voice pass**: the 100 race-arc completion logs still carried the absolute-clause frame that the earlier opener pass introduced: 28 began with a dangling phrase ("Margins already full, ...", "Wrapped in cloth, ...", "Still warm, ...") before the subject arrived. Seventy logs were rewritten in all so each begins with its actor or the fact that changed, and six repeated cloth/crossed-out-code dialogue lines were varied in the Foundry, Trade, Keepers, Warning, Recruiter and archivist scenes. The logs now use 58 distinct first words, no opener more than eleven times, and no six-word run appears in more than two missions. New guard: `test_race_arc_logs_do_not_return_to_inverted_absolute_openers`, which pins the 28 removed first clauses; the transport-opener distribution guard remains. Keys, `has`/`set` chains, flags, cargo, payments and completion actions are unchanged.
- **2026-12-09 campaign identity pass**: the S2 finale and the Janisi delegation still addressed the captain as "Ed" in 12 player-visible places even though the campaign uses the player's chosen name. The two `Ed:` speaker labels are now `<first>:`, Claire names the first date as Kelly's rather than "Ed's", narration and mission text use "you" or first person, and the Janisi scene makes the captain one of the luggage carriers. The historical 2414 line naming Ed Mercer remains as the one deliberate canon anchor, and production comments were left alone. New guard: `test_campaign_player_is_not_hardcoded_as_ed`; keys, steps, `has`/`set` chains, cargo, payments and branch structure are unchanged.
- **2026-12-09 final planet-family pass**: the last five-world frame ("one of the busiest channels"), the four dune worlds, the four ash-and-slag worlds and the eight capital/administrative worlds still shared predicates. Their 21 descriptions and 13 spaceports now have their own geography and working detail: Vilmora's orbital yard over a ferry strait, Janisi Deep's cooled slag pad, Kurak's split upper and lower aprons, Nymij's seasonal camp terminal, Sargun II's pole-star berths and Thetan Reach III's waypoint beacon. No six-word frame now appears in four descriptions; the largest remaining frame is three. The planet guard's frame list now pins 34 shared openings. Keys, governments, economies and spaceport functions are unchanged.
- **2026-12-10 campaign logbook pass**: thirty-one of the fifty campaign completion logs began by repeating the mission title ("About a Girl: ...", "Pria: ...", "Firestorm: ...", "Majority Rule: ..."), so the ending screen read like a stack of file headings rather than the captain's journal. The prefixes are gone; four entries that compressed mutually exclusive branches into "did this, or did that" lists now report the outcome without the join, and eleven "The" openers were recast around their subjects. The 50 logs now use 30 distinct first words, no opener more than six times, and no six-word run anywhere. New guard: `test_campaign_logs_do_not_open_with_their_mission_titles`. Mission keys, steps, `has`/`set` chains, cargo, payments, branch labels and completion actions are unchanged.
- **2026-12-10 beacon-spaceport pass**: thirty-four frontier worlds still shared one spaceport paragraph in four variants -- "Ships land on X only when they must. The regolith is stable/firm/load-bearing/slow to shift; the cold/vacuum/atmosphere is not. The beacon transmits ... 'Union beacon. No services. Proceed at own risk.'" All thirty-four now have their own approach, hazard and beacon voice: Theta Draconis 4's moving crevasse shelf, Leri's thin ice shelf, Loa's wind-rebuilt meridian ridge, Lesi's north-pole hard edge, Luni's lit winter ridge, Merax's crevasse-split glacier, Thetan Reach III's compass-spinning dunes, and the rest. Four additional pre-existing spaceport frames were varied. Spaceport six-word frames shared by three worlds fell from 49 to 0; the largest remaining is two. New guard: `test_spaceport_prose_has_no_three_world_shared_frame`; the planet frame list now pins eight removed beacon phrases. The description surface followed in the next pass. Keys, governments, economies and planet attributes are unchanged.
- **2026-12-10 planet-description break-set pass**: fifty-seven six-word description frames were still shared by exactly three worlds each across 83 planets -- Union-frontier industry, Janisi foundries, Calivon zoo worlds, shipyards, tracking stations, agricultural straits, old-quarter ports, underground cities, frozen moons and dune worlds. A twenty-five-world break-set (Tsumar, Ghoran, Lodo, Aldon, Xanion, Leff, Kinya, Kur, Bruidian Outpost, Veyik, Beldon, Caelia, Cinder, Leep, Ulmara, Halana, Kanda, Lawa, Zeholan, Luki, Olon, Yllon, Nyxian II, Sheets, Navidian Drift III) now gives each family its own geography and working detail. No six-word description or spaceport frame is shared by three worlds anywhere in the file; the largest is two. New guard: `test_planet_description_prose_has_no_three_world_shared_frame`. Keys, governments, economies and planet attributes are unchanged.
- **2026-12-11 race-arc survey-branch pass**: the eight survey choices still shared the same "The survey logs the ..." opener, and the Eldorian and Nyxian Warning briefs shared an identical "belongs in front of the Admiralty at <destination>" sentence. The eight branches now each close on their own local record -- the academy flyway, the family scroll, the river delta, the yard tolerances, the annotated registry, the signal count, the chalked foundry count, the tally on the forge door -- and the Warning sentence was recast. Twelve other cloned constructions across the Moclan, Sargun, Regorian, Navidian, Nyxian, Calivon, Union and Retepsian arcs were varied; the repetition that remained is deliberate, such as the Moclan legal formula and the Eldorian listening line at two uses. Brief-level six-word frames shared by two missions fell from six to zero, and no six-word frame now appears in three race-arc missions. The last player-visible em dash in `hails.txt` became a colon, and the Retepsian "We do not chase. We arrive." threat now speaks with the house and ledger. New guard: `test_race_arc_dialogue_does_not_share_a_three_mission_frame`. Keys, labels, `has`/`set` chains, flags, cargo, payments and mission structure are unchanged.
- **2026-12-11 campaign/quartermaster dialogue pass**: three end-of-war recaps repeated "never officially recommissioned as a Union officer" for Isaac, and the Topa surgery scene said he "was never commissioned," contradicting his provisional commission and later resignation. The five Isaac lines now state the canon plainly in their own scene voices: he returned his provisional commission after the war, is a civilian, and the Union never restored it; the surgery scene says he is already a civilian and no Union regulation binds his hands. The three quartermaster milestones no longer share "is entered in your service record"; each log and dialog records its reward differently. Two cross-culture hail formulas ("That is the whole of the..." and the Janisi/Olix "not leave a hull to the...") were varied; the remaining three-use hail frames sit inside one culture or government family. New guard: `test_campaign_dialogue_does_not_share_a_three_mission_frame`. Keys, steps, `has`/`set` chains, flags, cargo, payments and mission structure are unchanged.
- **2026-12-11 Union requisition catalog pass**: forty-two shipyard and outfitter descriptions in `data/orville/governments.txt` had repeated the same "Issued by Union Council requisition" formula fourteen times, and most quartermaster notes followed "a X, allocated for Y." Each hull and outfit now describes its actual job in its own voice: the Argosy's survey endurance, the Aerie's convoy record, the Arrow's first-arrival speed, the Clipper's passenger schedule, the Container Transport's outer-route patience, the Blackbird's high-risk charting, the Corvette's post-Draconis response, the Cruiser's independent command, the Firebird's screening role, the carrier's responsibility for the wing, and the discovery-gated scanners' separate release stories. No six-word frame appears in three requisition descriptions. New guard: `test_union_requisition_descriptions_do_not_share_a_three_item_frame`. Item keys, categories, allocation costs, limits, delays, rank/discovery requirements and all requisition mechanics are unchanged.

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
* `python3 tests/orville_data_regression.py` → **91/91 OK**. (The suite stood
  at 55/55 at the time of the audit; the S2E4, S1 mid-season, S2 finale, Identity Pt II
  airlock, Anhkana, K.T.Z., Kaylon choice, Kaylon recap, race-arc choice,
  race-arc recap, escort-dialog opener, description-finale, bare-imperative,
  Moclan canon, campaign-choice, race-log naming, race-log opener, race-arc
  ride-frame, Kaylon-log opener, cross-mission dialogue, description, S3
  mid-season, S3 early-season, Domino-briefing, job-board, planet-prose,
  campaign-identity, campaign-logbook, spaceport-frame, description-frame,
  race-arc dialogue-frame, campaign dialogue-frame and requisition-formula
  guards account for the growth.)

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
2. **S2E8/S2E9 canon depth (corrected 2026-12-03; airlock deepened 2026-12-05).** Identity Pt I now includes Isaac shut down before the trip and repaired on Kaylon 1, his role as the Kaylon observer, the Builders/pain-simulator history, and the takeover. Pt II now includes the 13-button salute as Directive 98 (the Primary knows the code and has Spheres 29 and 31 destroy the Roosevelt), Claire shielding Marcus and Ty, the decompression threat, the young Engineering ensign airlocked on Deck 7 while Mercer watches, Isaac's failed plea and transfer to the shields, Primary giving Isaac *Roots* and ordering a new name, Isaac ordered to kill Ty, Tertiary seizing Ty before Isaac turns, Ty receiving the shuttle bay codes, "Tell your mother I am sorry", the self-EMP pulse, Yaphit rebooting Isaac, and Kelly/Gordon bringing Captain Dalak's Krill fleet to Earth after Sphere 15 chases them into Krill space. The temporary alliance is explicit, and Dalak's death at Draconis 427 is recorded. Keep keys/step order stable when deepening.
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
   escape and Draconis 427 death are now in the campaign. The S3E9 signing
   order and Rechik are now named in the Xelaya teaser, and High Priest
   Sazeron speaks at the Yakar's chapel service, and **Ambassador K.T.Z.**
   demands Orrin's extradition and signs the Lak'vai Pact at Tarazed 3. The
   canon bible now says Orrin died alone in the shuttle explosion and Leyna
   was taken into custody, and records that some generic Calivon encounters
   can still turn hostile. Remaining: stray canon-bible claims that outrun
   the data.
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
    (Kelly; Gendel-3 2235→2240) not reproduced. The Guide to The Orville dates
    the Union to **2273** (150th anniversary in 2423), while *Future Unknown*
    places Union officers active in **2235**; the repo follows the episode's
    "before 2235" date and records the dispute rather than inventing a founder.
    (Engine timeline 2419–2423 retained.)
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
    The 100 race-arc display names were audited during the 2026-12-05
    description pass: they are original species-side stories, not reused
    canon episode titles. The invented Calivon "Successor Houses" arc is gone.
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
* **Isaac status reconciled wording.** Canon: Isaac deactivated himself, was reactivated by Charly Burke (S3E5), served through the war, returned his provisional commission, and was **never officially recommissioned** as a Union officer; he remains on the bridge as a civilian. Campaign text now states this consistently, including the Topa surgery scene; `orville arc chN` remains non-show-order (read `orville arc: stepN`).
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
* `tests/orville_data_regression.py` 91 passed; campaign/crew/investigation
  checks pass. The 2026-12-04/05 race-arc, Kaylon arc, race-arc opener voice,
  Kaylon choice, Kaylon recap, race-arc recap, race-arc log voice, race-arc
  explain, escort-dialog opener, description finale, S1 mid-season, S2 finale,
  S1 opener/S2 mid-season, S3 mid-season, bare-imperative, Identity Pt II airlock,
  Moclan canon, campaign choice, Xelaya recap, campaign dialogue, race-log naming,
  race-log opener, ride-frame, Kaylon log opener, race-arc/Kaylon/campaign/
  encounter description, content prose, Identity Pt II, Anhkana/Sazeron,
  K.T.Z./Lak'vai, Domino briefing, travel-formula, encounter voice/chronology,
  zz-orville commission, job-board, planet-description, campaign-identity,
  final planet-family, campaign-logbook, beacon-spaceport, description
  break-set, race-arc survey-branch, campaign/quartermaster and Union
  requisition catalog batches re-ran the full gate:
  91/91 regression tests and parser 0E/0W
  (final gate 2026-12-11 09:31).
  `build/tests/endless-sky-tests`
  also passes (151 test cases). No stock-lore keyword
  introduced in player-visible names; no duplicate display names created;
  engine keys unchanged. The new
  `test_s1_midseason_episodes_keep_canon` pins Pria Lavesque, Lopovius,
  Alara's simulation, the two-dimensional doorway and the thirty-six moons;
  `test_s3_midseason_episodes_keep_canon` pins the 2015 time capsule,
  the Aronov device and erased family, and the Janisi/K-1/emotion-upgrade
  chapter;
  `test_s3_early_episodes_keep_canon` pins the Kalarr spore station,
  Dinal's Kandarian illusion, Teleya's election and Anaya, and Topa's
  Kimbok33 surgery;
  `test_nothing_left_on_earth_keeps_canon_s2e4` pins the canon anchors and
  the old fanon premise out; `test_identity_part_two_keeps_sphere_and_dalak_canon`
  pins Spheres 29/31, Sphere 15, Dalak and the temporary alliance;
  `test_kaylon_arc_offer_choices_are_not_template_prompts` and
  `test_race_arc_offer_choices_are_not_template_prompts` keep the post-war
  and race arcs from returning to the interview-style choice block;
  `test_mission_descriptions_do_not_use_transport_orders` keeps the
  mission briefs declarative and caps any one travel formula at three uses;
  `test_moclan_sanctuary_and_topas_choice_keep_canon_depth` pins
  Toren/Korick/Mersa and Topa's S3E5 explanation;
  `test_race_arc_logs_do_not_return_to_transport_openers` and
  `test_race_arc_logs_do_not_return_to_inverted_absolute_openers` keep the
  race logs subject-first and varied;
  `test_kaylon_arc_logs_do_not_return_to_transport_openers` keeps the
  post-war logs from collapsing back onto Delivered/Brought openings;
  `test_race_arc_openers_do_not_share_a_ride_frame` keeps the nine opener
  ready lines from repeating one loading frame;
  `test_race_arc_offer_recaps_do_not_restate_the_brief` keeps the choice
  recaps from echoing the mission description;
  `test_kaylon_arc_offer_recaps_do_not_restate_the_brief` extends that rule
  to the 30 post-war missions;
  `test_orville_dialogue_does_not_reuse_long_lines_across_missions` blocks
  copy-pasted exposition between chapters;
  `test_anhkana_chapter_keeps_s1e6_chapel_canon` pins the Yakar chapel
  voices, including High Priest Sazeron;
  `test_lakvai_missions_name_ambassador_ktz` pins K.T.Z. as the S2E10
  ambassador and the provisional-cease-fire handoff;
  `test_escort_join_dialogs_vary_their_openers` keeps the 39 npc-join scenes
  from collapsing back onto one sentence frame;
  `test_mission_briefs_do_not_repeat_a_signature_phrase` caps any six-word
  run at two briefs across the campaign, race arcs, Kaylon arc and
  encounters;
  `test_identity_part_two_airlock_keeps_ensign_canon` keeps the Deck 7
  ensign, Secondary, Roots and the name order in Identity Pt II;
  `test_s1_midseason_episodes_keep_canon` keeps Pria Lavesque, Lopovius,
  Alara's simulation, the two-dimensional doorway, the thirty-six moons and
  the Valondis in the S1 chapters;
  `test_tomorrow_and_road_not_taken_keep_two_part_canon` keeps young Kelly,
  Vendek 2, beta-secretase, Alara/Yaphit, Bortus and the timeline reset in
  the S2 finale;
  `test_campaign_player_is_not_hardcoded_as_ed` keeps the captain's chosen
  name in the S2 finale and the Janisi delegation;
  `test_campaign_logs_do_not_open_with_their_mission_titles` keeps the fifty
  campaign logbook entries opening on the event, not the mission heading;
  `test_spaceport_prose_has_no_three_world_shared_frame` keeps any six-word
  spaceport frame out of three worlds;
  `test_planet_description_prose_has_no_three_world_shared_frame` keeps any
  six-word description frame out of three worlds;
  `test_mission_briefs_do_not_open_on_bare_imperatives` keeps Get/Put/Fly/
  Return/Hold/Follow and the wider command vocabulary out of brief openings;
  `test_domino_briefings_keep_battle_before_aftermath` pins the Xelaya
  signing, the Draconis 427 briefing and the aftermath separation.
