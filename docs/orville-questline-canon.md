# Questline canon mapping (Orville: The Game) — 2026-11-09

Questline matching show air order, not invented parallel arcs.

| Step | Episode | Chapter (mission) |
|---|---|---|
| 0 | S1E1 Old Wounds | Old Wounds |
| 1 | S1E1 coda | The Emissary (Isaac's provisional commission) |
| 2 | S1E2 Command Performance | Command Performance |
| 3 | S1E3 About a Girl | About a Girl: The Egg |
| 4 | S1E3 About a Girl | About a Girl: The Tribunal |
| 5 | S1E4 If the Stars Should Appear | If the Stars Should Appear: Dorahl |
| 6 | S1E5 Pria | The Ship from Tomorrow |
| 7 | S1E6 Krill | The Anhkana |
| 8 | S1E7 Majority Rule | The Number of Us |
| 9 | S1E8 Into the Fold | Into the Fold: The Spatial Fold |
| 10 | S1E9 Cupid's Dagger | Cupid's Dagger |
| 11 | S1E10 Firestorm | The Storm Inside |
| 12 | S1E11 New Dimensions | The Flat World |
| 13 | S1E12 Mad Idolatry | The God in the Hill |
| 14 | S2E1 Ja'loja | Ja'loja |
| 15 | S2E2 Primal Urges | The Honest Room |
| 16 | S2E3 Home | Home: Xelaya |
| 17 | S2E3 Home (coda) | Home: Xelaya Visit |
| 18 | S2E4 Nothing Left on Earth Excepting Fishes | Nothing Left on Earth Excepting Fishes |
| 19 | S2E5 All the World Is Birthday Cake | All the World Is Birthday Cake |
| 20 | S2E6 A Happy Refrain | A Happy Refrain |
| 21 | S2E7 Deflectors | Deflectors |
| 22 | S2E8 Identity | Identity Pt I: The Tribunal |
| 23 | S2E9 Identity, Part II | Identity Pt II: The Takeover |
| 24 | S2E10 Blood of Patriots (prelude) | The Krill Offensive |
| 25 | S2E10 Blood of Patriots | Blood of Patriots: Orrin Channing |
| 26 | S2E10 Lak'vai Pact | Lak'vai Pact |
| 27 | S2E11 Lasting Impressions | Lasting Impressions |
| 28 | S2E12 Sanctuary | Sanctuary: Heveena |
| 29 | S2E12 Topa: The Hearing | Topa: The Hearing |
| 30 | S2E12 Moclus Expelled | Moclus Expelled |
| 31 | S2E13 Tomorrow, and Tomorrow, and Tomorrow | Tomorrow, and Tomorrow, and Tomorrow |
| 32 | S2E14 The Road Not Taken | The Road Not Taken |
| 33 | S3E1 Electric Sheep (prelude) | New Horizons: Xelayan Sky |
| 34 | S3E1 New Horizons refit | New Horizons: Refit |
| 35 | S3E1 Electric Sheep | Electric Sheep |
| 36 | S3E2 Shadow Realms | Shadow Realms |
| 37 | S3E3 Mortality Paradox | Mortality Paradox |
| 38 | S3E4 Gently Falling Rain | Gently Falling Rain |
| 39 | S3E5 A Tale of Two Topas | A Tale of Two Topas |
| 40 | S3E6 Twice in a Lifetime | Twice in a Lifetime |
| 41 | S3E7 From Unknown Graves | From Unknown Graves |
| 42 | S3E8 Midnight Blue | Midnight Blue |
| 43 | S3E9 Domino (prelude) | The Quantum Weapon (Design) |
| 44 | S3E9 Battle of Xelaya | Battle of Xelaya (Deployment) |
| 45 | S3E9 Domino | Domino: Alliance War |
| 46 | S3E9 Domino: Aftermath | Domino: Aftermath |
| 47 | S3E10 Future Unknown (prelude) | Kaylon Provisional Membership |
| 48 | S3E10 Future Unknown | Future Unknown: Marriage |
| 49 | S3E10 close | New Horizons: Sympathy |

**Kaylon depth arcs (not re-tellings):**
- `kaylon campaign.txt` (kaylon arc:) gated on **orville arc** Kaylon-war flags (ch15-19, during and immediately after the war): material-recovery and salvage encounters, not a second invasion. Header says the file does not retell first contact, invasion, coalition or provisional membership; the war fleets stand down on 1 January 2423.
- `kaylon arc.txt` (kaylon arc 2:) gated at **orville arc: ch30** + event `kaylon arc 2 begins` (post-war): census study, Vandicon, Primary/Secondary/Tertiary hierarchy, post-war study. No second invasion/coalition tell; Xelayan siege/armistice-line text removed or corrected to Xelaya 2422 defence.

**What was fixed this round:** order inversions (Home/Ja'loja/Deflectors moved before Identity; Quantum Weapon moved before Xelaya/Domino; Electric Sheep split duplicated name), parallel gating added (triplicate removed), observer/commission resolution corrected (Isaac never recommissioned). Parser: 0E/0W.

**2026-12-02 canon pass:** Identity Pt I/II now follow the observer reveal, the Builders' slavery/pain-simulator history, and the takeover; the 13-button salute is Directive 98, the Primary knows it, and Spheres 29 and 31 destroy the Roosevelt. Isaac is ordered to kill Ty, kills Primary/Secondary/Tertiary instead, gives Ty the shuttle codes, and EMP-pulses every Kaylon aboard including himself; Yaphit reboots him, and Kelly/Gordon bring Krill reinforcements that break the invasion at Earth. `Electric Sheep` now matches canon: self-deactivation, MURDERER graffiti, and restoration by Charly Burke and Dr. Finn's team from a backup. Non-canon remote-deactivation, EM-weakness broadcast, Spheres-retreat, and upper-quantum-ring-loss beats were removed. Kaylon war fleets stand down on 1 January 2423. The `Future Unknown: Marriage` offer is now the preparation scene, with the ceremony and reception shown on arrival at the chapel; its mercy/survey/declined flags are unchanged.

**2026-12-02 race-arc pass:** all 100 race-arc missions now use varied 2-4 choice conversations; the accept/explain/decline template is gone. Calivon's zoo arcs now release or repatriate live beings instead of delivering them to enclosures. Kaylon salvage hull and outfit model keys stay stable, with canon-facing display names (Interceptor, Cruiser, Capital Sphere, Construct, Machinery, Cloak Checker, Dissident Gun, Fuel Siphon) supplied by `data/orville/ships.txt` and `data/zz-orville/faction equipment.txt`. Kaylon hull descriptions now describe collective constructs rather than Union crews, Kaylon fleets use the `kaylon` designation phrase, and the shared `Combat Drone` key is left as a generic drone because Union, Moclan and Krill fleets carry it. Because display names are global engine overrides, stock fleets that share a hull key also show the Orville/Kaylon name; that is accepted for save stability. A follow-up campaign pass rewrote seven repeated scenes (Moclan expulsion, Xelaya survey, Sanctuary II, Isaac's return, Dinal, Anaya/Teleya) and cleaned the Dorahlian/Navidian/Xelayan race-arc prose without changing keys, flags, cargo or payments. The eight thinnest race-arc missions also received a closing scene beat, and the Eldorian scout's pronoun was corrected; choice counts and mission mechanics were left alone. The `kaylon arc.txt` header now states both gates plainly: membership at ch20/step47, arc access at ch30/step48.

**2026-12-03 campaign canon pass:** Klyden now reveals he was born female and supports the procedure, while Bortus changes his mind and refuses it, matching S1E3. The Identity Pt II ready-room beat now shows Tertiary seizing Ty before Isaac turns, and Teleya's seizure of Korin's office explicitly dissolves the Lak'vai Pact. Six campaign descriptions (Emissary, About a Girl: The Council, Topa: The Hearing, New Horizons: Refit, Sanctuary II, Mortality Paradox) now open on the situation's stakes instead of a bare fetch order. Keys, branches, `has`/`set` chains, cargo, payments and step order are unchanged.

**2026-12-04 race-arc question pass:** varied 25 repeated "What does a..."/"Why does a..." player-question frames and seven "The answer is..." narration beats across the race arcs; choices, labels, flags, cargo and payments are unchanged. The About a Girl council scene was later replaced by the Moclan tribunal in the 2026-12-05 opener/mid-season pass.

**2026-12-04 campaign canon pass:** chapter 18 was retitled from the invented "The Perfect Record" to **Nothing Left on Earth Excepting Fishes** and rewritten to the canon S2E4 spine: the Epsilon 5 resupply, Janel Tyler/the dark-matter survey, *The King and I*, the Sensoria 2 shuttle ambush, Teleya's trans-cellular disguise and Arnak/Kastra 4 motive, the Chak'tal attack, the escape-pod crash, the twenty-three-day day/night cycle, the beacon climb, the cave conversation, the rescue, and the decision to release or hold Teleya. The chapter now sets `orville: teleya released` / `orville: teleya held`, and both are read back in the S3E4 **Gently Falling Rain** scene when Teleya takes Korin's office. Mission key, step 18, `ch78`, source/destination shape and the 50-chapter chain are unchanged.

**2026-12-04 Kaylon arc depth pass:** all 30 post-war missions now have a mission-specific closing beat and a varied 2-4 choice conversation, with the duplicated opening beats from the first pass removed. The scenes cover the Vandicon ledger, Isaac's civilian registry, the grammar/first-person study, asylum, joint patrol, doctrine survey, garrison return, salvage certification, relay shutdown, outage record, joint watch, casualty roll, tribunal summons, Primary's doctrine, the census, Isaac's testimony, provisional terms, covenant obligations, the biological study, and the final grant. Keys, conditions, flags, cargo, payments and mission order are unchanged. The arc remains the legal/political aftermath of the war, not a second invasion.

**2026-12-04 Kaylon arc choice de-templating pass:** the 30 missions had kept the same accept / "Ask what..." explain / second accept / decline block. The explanation is now part of the scene, and each mission offers one accept and one decline. Keys, conditions, flags, cargo, payments and completion blocks are unchanged; a regression guard keeps the template prompt and duplicate accepts out.

**2026-12-04 Kaylon arc voice pass:** the 30 completion logs no longer open on the same "Carried" formula, and the repeated "Find another courier/clerk/escort/jurist" refusals now answer their own scenes. Keys, conditions, flags, cargo, payments and completion blocks are unchanged.

**2026-12-04 race-arc de-templating pass:** the 76 four-option accept/explain/accept/decline conversations were reduced to two or three options, each with a unique closing beat; the redundant second accept/explain pair is gone. The 16 two-choice mercy/survey openers keep their branch structure and flags. The file now has 84 missions with one two-option accept/decline decision and 16 two-stage openers with a separate mercy/survey branch plus a two-option accept/decline. Keys, conditions, flags, cargo, payments and branch labels are unchanged.

**2026-12-04 race-arc explain de-templating pass:** all 57 missions that still had an accept / question / decline block now fold the explanation into the scene and end on one accept/decline decision. The 16 two-stage openers keep their separate mercy/survey branch and flags. No `goto explain` or `label explain` remains; every mission has exactly one accept and one decline. Keys, conditions, flags, cargo, payments, completion blocks and branch labels are unchanged. A regression guard keeps the template out.

**2026-12-04 Moclan canon depth pass:** **Sanctuary: Heveena** now names Toren, Korick and their daughter Mersa, the S2E12 escape-line family, without changing `passengers 5` or the branch shape. **A Tale of Two Topas** replaces the Kaylon census non-sequitur in its Moclan explanation with Topa's own choice, and the refusal reads as a family boundary rather than doubt about reality. A regression guard pins both.

**2026-12-04 campaign choice de-templating pass:** the 32 campaign missions that still ended every offer with an accept / question / decline block, plus New Horizons 33's `cp_explain` variant, now fold the explanation into the scene and end on one accept/decline decision. The branch choices for Topa, the Krill children, Orrin, Xelaya, the quantum weapon and the wedding remain intact. Keys, conditions, flags, cargo, payments and completion blocks are unchanged. A regression guard pins the one-decision shape.

**2026-12-04 race-arc depth and continuity pass:** the 16 thinnest offers (Nyxian map, Moclan doctor/officer/deserter, Calivon trade, Thetan blades, Eldorian survey/envoy, Retepsian alliance, Janisi warning, Krill heretic, Xelayan species/ring, Frizzian envoy, Navidian map, Hemblicite keepers) gained one concrete stake or character beat each. Nine choice lines were sharpened and two completion logs corrected; the Navidian migration map now names the Navidian route and camps instead of Nyxian ruins, and the Moclan deserter log states the warrant's blind spot. Two duplicated campaign closers were varied. A regression guard pins the race-log naming rule.

**2026-12-05 race-arc log opener pass:** all 100 completion logs now open with varied time, place, consequence, number or absolute-phrase constructions instead of the transport-verb formula left by the earlier voice pass. The logs use 68 distinct first words, no opener more than six times, and none begins with Carried, Took, Brought or Delivered. A regression guard pins the opener distribution. Keys, conditions, flags, cargo, payments and structure are unchanged.

**2026-12-05 race-arc and Kaylon description pass:** all 100 race-arc mission descriptions and all 30 Kaylon descriptions no longer open with a Take/Carry/Bring/Survey imperative. Each brief leads with the situation's stake -- the storm-damaged coast, the refused inspection, the forge that will not wait -- and then names the destination. Duplicate clauses left by the first pass were removed. A regression guard pins the rule; keys, conditions, flags, cargo, payments and structure are unchanged.

**2026-12-05 S2E13/S2E14 canon pass:** the two-part season finale was still fanon: chapter 31 was a four-iteration time loop remembered only by Mercer, and chapter 32 was a parallel Orville from a Krill-won war asking for a registry scan. Both now follow the episodes. **Tomorrow, and Tomorrow, and Tomorrow** opens on the gravitational wave that pulls a younger Kelly Grayson seven years forward; she learns about the marriage and divorce, asks Ed for a second date, and is sent home through the quantum accelerator after Claire wipes her memory. **The Road Not Taken** opens in the timeline her refusal created: the Kaylon won, Earth is dark, the Moon is debris, a wrecked Orville lies under the Pacific, Kelly's scavenger crew remembers the life that should have been, Alara and Yaphit hold the Resistance cache with the last vial of beta-secretase, Bortus has kept the wreck alive, and Claire goes back to 2414 to wipe young Kelly's memory. The timeline resets and Kelly accepts the second date. Mission keys, steps 30-32, `ch91`/`ch92`, passengers, NPC shape and reputation are unchanged. New guard: `test_tomorrow_and_road_not_taken_keep_two_part_canon`.

**2026-12-05 bare-imperative pass:** eight briefs still contained commands the transport guard missed: six sentence openers ("Get their warning," "Put the recording," "Follow it," "Return to destination," "Hold the firing line," "Fly the migration leg") and two lowercase commands after semicolons ("watch the heat," "keep the shields honest"). Each now states the stake instead. A guard rejects sentence-initial commands across the campaign, race arcs, Kaylon arc and encounters. Mission keys, conditions, flags, cargo and payments are unchanged.

**2026-12-05 Identity Pt II airlock pass:** the takeover chapter now follows the episode's Deck 7 punishment: a young Engineering ensign is airlocked while Mercer watches, Isaac argues the ensign's training is worth keeping and is sent to upgrade the shields, and Secondary releases the airlock. Primary then gives Isaac *Roots* and orders him to choose another name. The branch that named Gordon as the prisoner -- which would have spaced the pilot -- is gone, and a guard pins the canon details. Mission key, `step23`, `ch8`, passengers and NPC structure are unchanged.

**2026-12-05 description finale pass:** forty-two race-arc and Kaylon briefs that ended on a flat "X will Y at <destination>" itinerary now close on the stake instead, and three encounter briefs that shared "The survey kit is bound for <destination>" now end on separate images. The repeated "war the Union has never heard of" motif is down to one use. A new guard rejects any six-word run in more than two briefs. Mission keys, `<destination>` tokens, conditions, flags, cargo and payments are unchanged.

**2026-12-05 escort-dialog opener pass:** thirty of thirty-one race-arc npc-join dialogs and five of eight Kaylon ones opened with "The ...". Twenty-nine scenes now open on an object, count, place, gesture or name instead; a guard caps any single opener at five uses. Mission keys, NPC definitions, conditions, flags, cargo and payments are unchanged.

**2026-12-05 K.T.Z. and canon-bible reconciliation:** the Blood of Patriots chapters now name **Ambassador K.T.Z.** in the extradition demand and at the Lak'vai signing, and chapter 10 hands off a provisional cease-fire instead of claiming the pact is already signed. K.T.Z.'s canon line, "A peace is only as strong as those who uphold it," is in chapter 11. The canon bible now records Orrin's solo shuttle death and Leyna's custody, and notes that some generic Calivon encounters can still turn hostile. A regression guard pins K.T.Z. and the handoff; mission keys, steps, flags, cargo and payments are unchanged.

**2026-12-05 Battle of Xelaya and Kaylon recap pass:** *Battle of Xelaya* now opens on the evacuation and the sixty-one Spheres instead of replaying the *Quantum Weapon* briefing verbatim; Domino's second Bernstein quote is varied. Three Kaylon coalition recaps became decision beats -- the four doctrine drafts, the Council's mismatched signatures, the covenant binding the Kaylon first -- and six "Then ..." option openers were rewritten. New guards cover Kaylon recap/description overlap and long dialogue reused across missions. Mission keys, conditions, flags, cargo, payments and choice targets are unchanged.

**2026-12-05 race-arc recap and Sazeron pass:** thirteen race-arc offers no longer repeat the mission brief in the narration line immediately before the choice; each line now frames the cost of the decision. The new `test_race_arc_offer_recaps_do_not_restate_the_brief` guard compares all 100 recaps with their descriptions and rejects 0.5 similarity or above (highest remaining 0.48). High Priest **Sazeron** now gives the Yakar's sermon in *The Anhkana*, alongside Haros, Teleya and Coja; `test_anhkana_chapter_keeps_s1e6_chapel_canon` pins the S1E6 voices. Mission keys, conditions, flags, cargo, payments and choice targets are unchanged.

**2026-12-05 description imperative and ride-frame pass:** five briefs the earlier guard missed -- lowercase "carry/haul/escort" orders after a semicolon -- now name the person or cargo due at the destination, and the guard is case-insensitive. Nine race-arc openers stopped repeating "X rides with you" in their ready lines and label fallbacks; each has its own loading image. A new guard caps the ride frame at two uses. Mission keys, conditions, flags, cargo and payments are unchanged.

**2026-12-05 campaign and encounter description pass:** 32 campaign and eight encounter descriptions no longer close on an imperative "Take/Carry/Escort ... to <destination>" sentence, and five race-arc "Recover ... <destination>" briefs were converted the same way. Each now names the person, ship or document that is due at the destination and leaves the stake in view. The description guard covers both opening and mid-paragraph transport orders; keys, conditions, flags, cargo, payments and structure are unchanged.

**2026-12-05 travel-formula pass:** 82 race-arc and Kaylon briefs that still leaned on "must reach", "travels to", "is bound for", "is expected at", "arrives at", "comes to" or "go to" now name the action at the destination -- the bell rung, the case opened, the census entered, the covenant filed. Every `<destination>` token, mission key, condition, flag, cargo and payment is unchanged. The description guard caps any single travel phrase at three appearances across the 130 briefs; the old high was fourteen uses of "must reach".

**2026-12-05 Domino briefing pass:** the Xelaya chapter keeps the Krill-Moclan signing as the Act 1 teaser, with Dojin, Captain Rechik and Teleya's shared-command condition, before the Battle of Xelaya, and the Draconis 427 chapter now briefs Perry's destroyed shuttle, Dr. Kalba's outpost and the temporary Union-Kaylon alliance without narrating Charly Burke's death or Teleya's capture before the mission. The sacrifice, medal and custody remain in Domino: Aftermath. Keys, `has`/`set` chains, branch flags, cargo, payments and step order are unchanged; `test_domino_briefings_keep_battle_before_aftermath` pins the order.

**2026-12-05 Kaylon log opener pass:** all 30 post-war completion logs now lead with the fact that changed -- silence at the border, Yan's ledger, grammar lessons, shelter granted, error admitted -- instead of the Delivered/Brought cadence used by sixteen of them. The logs use 26 distinct first words, no opener more than four times, and no transport-verb openings. A regression guard pins the distribution; mission keys, `has`/`set` chains, flags, cargo, payments and completion actions are unchanged.

**2026-12-04 race-arc opener voice pass:** the twelve opener missions now carry a scene-specific third beat and choices written for their own species instead of the shared "mercy before X / survey X first" frame. The broken Navidian camp line is fixed. The two-choice structure, branch flags, labels, cargo, payments and mission keys are unchanged.

**2026-12-04 race-arc log voice pass:** all 100 race-arc logs were rewritten from the `The <mission>:` briefing-note format into past-tense journal entries. The facts, keys, conditions, flags, cargo, payments and completion actions were unchanged; the remaining transport-verb openings were replaced in the 2026-12-05 opener pass.

**2026-12-04 content prose pass:** cleaned redundant homeworld phrasing on Retepsia and Olix, the duplicated Alibar airlock clause, the Kesea and Hemblicite terminal repetitions, the Calivon grammar, the Midgard name repetition, and the Moclus/Kaylon 1/Ekos description pacing. No engine keys, governments, sprites or mission conditions changed.

**2026-12-04 Identity Pt II/Dalak canon pass:** the Roosevelt is destroyed by Spheres 29 and 31. Sphere 15 pursues Kelly and Gordon into Krill space; Captain Dalak's destroyer kills it, and Dalak brings the Krill fleet to Earth for the temporary alliance. The Domino briefing names Dalak's flagship on the alliance line at Draconis 427, and the completion log records his death. Mission keys, steps, branches, passengers and rewards are unchanged. A regression guard pins the names.

**2026-12-05 S1 mid-season canon pass:** *Pria* now names **Pria Lavesque**, the *Horizon*, the dark matter storm and the Benzian buyers; *Into the Fold* is renamed **Into the Fold: The Spatial Fold** and follows Arboreus Prime, the class-two fold, the thirty-six moons, Drogen and the polloxus sickness; *Cupid's Dagger* uses **Lopovius** and the common-ancestor DNA result; *Firestorm* is Alara's simulation and Payne's death, not Mercer's temper; *New Dimensions* is the two-dimensional doorway, the Horbalak smuggler and LaMarr's promotion; *Mad Idolatry* and *Ja'loja* keep the Valondis, Isaac's seven-hundred-year stay and the n'kafas. Mission keys, steps, `has`/`set` chains, cargo, payments and NPC shape are unchanged. A regression guard pins the anchors.

**2026-12-05 S1 opener and S2 mid-season canon pass:** *About a Girl: The Tribunal* now follows the Moclan tribunal on Moclus, with Kagus, Heveena, Gondus Elden and the arbitration verdict instead of a Union Council vote. *Home* follows the arm-wrestling injury, the Kitan family, the Borrin hostage crisis and Alara's decision to stay on Xelaya. *Home: Xelaya Visit* becomes a return visit to Alara ashore and names the University of Xenara and the Xelayan Exobiological Society. *All the World Is Birthday Cake* replaces the invented children's parliament with Regor 2, Giliac, Talla Keyali, the prison camp and the solar-sail star. *A Happy Refrain* is Claire and Isaac's romance, not a Bortus/Klyden divorce. *Deflectors* keeps Cassius human and leaves the Bortus/Klyden silence unbroken. The later Xelayan survey in *Coalition 18* treats Alara as a Xelayan resident who meets the shuttle, not as a crew member still aboard. Mission keys, steps, `has`/`set` chains, cargo, payments and NPC shape are unchanged. A regression guard pins the anchors.

**2026-12-08 S3 mid-season canon pass:** *Lasting Impressions* (formerly "The Perfect Woman") now follows the Saratoga Springs 2015 time capsule, Laura Huggins's iPhone and video, Laura Alpha and Greg, and the cigarettes Bortus and Klyden discover. *Twice in a Lifetime* (formerly "Ten Years Too Late") now follows the Aronov device, Gordon's 2015 jump, the Orville's 2025 arrival, Laura and son Edward, the O-ville bar, temporal law, and the return to early 2015 that erases the family. *From Unknown Graves* (formerly "From Unknown Graves: Forgiveness") now follows the Janisi delegation, Situla 4, Doctor Villka and Timmis, K-1's pain-trigger flashback, Isaac's temporary emotion upgrade, and Claire's refusal of the memory wipe. Mission keys, steps, `has`/`set` chains, branch flags, cargo, payments and NPC shape are unchanged. A regression guard pins the anchors.

**2026-12-08 S3 early-season canon pass:** *Shadow Realms* (formerly "Shadow Realms: Sanctuary II") now follows the Naklav passage, K.T.Z.'s warning about the Kalarr Expanse, Admiral Christie and the spore station, Talla's fight, and Claire's virus ultimatum. *Mortality Paradox* now follows Narran 1, Oakwood High School, the Moclan morgue, Lake Ruell, the Kaylon projector and Dinal's Kandarian illusion. *Gently Falling Rain* now follows Teleya's election, Korin's execution, Anaya, Directive 21 and the Dalakos rescue. *A Tale of Two Topas* now follows Kimbok33, Heveena's testimony, the Union refusal, Isaac's surgery and Klyden's departure. Mission keys, steps, `has`/`set` chains, branch flags, cargo, payments and objective classes are unchanged. A regression guard pins the anchors.

**What remains documented:** Race arcs (100 missions) are non-canon contact stories, not Orville episodes; systems/planets filler remains stock-tile geography. The playable questline spine (orville ch0-49) now matches show order.
