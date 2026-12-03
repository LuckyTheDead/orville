# Questline canon mapping (Orville: The Game) — 2026-11-09

Questline matching show air order, not invented parallel arcs.

| Step | Episode | Chapter (mission) |
|---|---|---|
| 0 | S1E1 Old Wounds | Old Wounds |
| 1 | S1E1 coda | The Emissary (Isaac's provisional commission) |
| 2 | S1E2 Command Performance | Command Performance |
| 3 | S1E3 About a Girl | About a Girl: The Egg |
| 4 | S1E3 About a Girl | About a Girl: The Council |
| 5 | S1E4 If the Stars Should Appear | If the Stars Should Appear: Dorahl |
| 6 | S1E5 Pria | The Ship from Tomorrow |
| 7 | S1E6 Krill | The Anhkana |
| 8 | S1E7 Majority Rule | The Number of Us |
| 9 | S1E8 Into the Fold | Into the Fold: The Gravity Shear |
| 10 | S1E9 Cupid's Dagger | The Dagger |
| 11 | S1E10 Firestorm | The Storm Inside |
| 12 | S1E11 New Dimensions | The Flat World |
| 13 | S1E12 Mad Idolatry | The God in the Hill |
| 14 | S2E1 Ja'loja | Ja'loja |
| 15 | S2E2 Primal Urges | The Honest Room |
| 16 | S2E3 Home | Home: Xelaya |
| 17 | S2E3 Home (coda) | Home: Xelaya Visit |
| 18 | S2E4 Nothing Left on Earth Excepting Fishes | The Perfect Record |
| 19 | S2E5 All the World Is Birthday Cake | The Children's World |
| 20 | S2E6 A Happy Refrain | The Uncoupling |
| 21 | S2E7 Deflectors | The Deflector |
| 22 | S2E8 Identity | Identity Pt I: The Tribunal |
| 23 | S2E9 Identity, Part II | Identity Pt II: The Takeover |
| 24 | S2E10 Blood of Patriots (prelude) | The Krill Offensive |
| 25 | S2E10 Blood of Patriots | Blood of Patriots: Orrin Channing |
| 26 | S2E10 Lak'vai Pact | Lak'vai Pact |
| 27 | S2E11 Lasting Impressions | The Perfect Woman |
| 28 | S2E12 Sanctuary | Sanctuary: Heveena |
| 29 | S2E12 Topa: The Hearing | Topa: The Hearing |
| 30 | S2E12 Moclus Expelled | Moclus Expelled |
| 31 | S2E13 Tomorrow, and Tomorrow, and Tomorrow | The Same Day Twice |
| 32 | S2E14 The Road Not Taken | The Other Orville |
| 33 | S3E1 Electric Sheep (prelude) | New Horizons: Xelayan Sky |
| 34 | S3E1 New Horizons refit | New Horizons: Refit |
| 35 | S3E1 Electric Sheep | Electric Sheep |
| 36 | S3E2 Shadow Realms | Shadow Realms: Sanctuary II |
| 37 | S3E3 Mortality Paradox | Mortality Paradox |
| 38 | S3E4 Gently Falling Rain | Gently Falling Rain |
| 39 | S3E5 A Tale of Two Topas | A Tale of Two Topas |
| 40 | S3E6 Twice in a Lifetime | Ten Years Too Late |
| 41 | S3E7 From Unknown Graves | From Unknown Graves: Forgiveness |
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

**2026-12-02 canon pass:** Identity Pt I/II now follow the observer reveal, the Builders' slavery/pain-simulator history, and the takeover; the 13-button salute is Directive 98, the Primary knows it, and two Spheres destroy the Roosevelt. Isaac is ordered to kill Ty, kills Primary/Secondary/Tertiary instead, gives Ty the shuttle codes, and EMP-pulses every Kaylon aboard including himself; Yaphit reboots him, and Kelly/Gordon bring Krill reinforcements that break the invasion at Earth. `Electric Sheep` now matches canon: self-deactivation, MURDERER graffiti, and restoration by Charly Burke and Dr. Finn's team from a backup. Non-canon remote-deactivation, EM-weakness broadcast, Spheres-retreat, and upper-quantum-ring-loss beats were removed. Kaylon war fleets stand down on 1 January 2423. The `Future Unknown: Marriage` offer is now the preparation scene, with the ceremony and reception shown on arrival at the chapel; its mercy/survey/declined flags are unchanged.

**2026-12-02 race-arc pass:** all 100 race-arc missions now use varied 2-4 choice conversations; the accept/explain/decline template is gone. Calivon's zoo arcs now release or repatriate live beings instead of delivering them to enclosures. Kaylon salvage hull and outfit model keys stay stable, with canon-facing display names (Interceptor, Cruiser, Capital Sphere, Construct, Machinery, Cloak Checker, Dissident Gun, Fuel Siphon) supplied by `data/orville/ships.txt` and `data/zz-orville/faction equipment.txt`. Kaylon hull descriptions now describe collective constructs rather than Union crews, Kaylon fleets use the `kaylon` designation phrase, and the shared `Combat Drone` key is left as a generic drone because Union, Moclan and Krill fleets carry it. Because display names are global engine overrides, stock fleets that share a hull key also show the Orville/Kaylon name; that is accepted for save stability. A follow-up campaign pass rewrote seven repeated scenes (Moclan expulsion, Xelaya survey, Sanctuary II, Isaac's return, Dinal, Anaya/Teleya) and cleaned the Dorahlian/Navidian/Xelayan race-arc prose without changing keys, flags, cargo or payments. The eight thinnest race-arc missions also received a closing scene beat, and the Eldorian scout's pronoun was corrected; choice counts and mission mechanics were left alone. The `kaylon arc.txt` header now states both gates plainly: membership at ch20/step47, arc access at ch30/step48.

**What remains documented:** Race arcs (100 missions) are non-canon contact stories, not Orville episodes; systems/planets filler remains stock-tile geography. The playable questline spine (orville ch0-49) now matches show order.
