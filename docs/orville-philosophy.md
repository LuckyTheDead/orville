# Orville core philosophy — design constraints for this conversion (2026-11-09)

**Philosophy:** The Orville is not about power fantasy or cash. It is about:
- **Exploration as moral work** — survey, first contact, non-interference (Gendel 3). The Union has 3,000 ships but explores; it does not annex.
- **Found family** — bridge crew who choose each other (Ed/Kelly, Bortus/Klyden, Gordon/John, Claire/Isaac, Alara/Talla) over rank. Dialog should show these bonds, not quartermasters.
- **Mercy / second chances** — prisoners become people (Topa, Orrin, Isaac). Union has no prisons since 2215 — only rehabilitation. Choices should forgive, protect children, refuse dehumanization.
- **Science > war** — quantum interlink (Isaac/Burke) is a weapon built to stop a genocide, debated as reproduction of Builders' "off-switch" servitude.
- **Democracy** — Union Council must vote; Moclus expulsion was unanimous, Kaylon provisional membership is provisional, Lak'vai is consent of both sides.

**Design rules for every change in this repo:**
1. No profit from suffering, no bribes for freedom, no prisons. If a shop lists a brig, it is a rehabilitation facility. If a mission pays, it pays for survey/escort/rescue, not for evicting people.
2. Characters speak to each other (Captain↔Kelly, Bortus↔Klyden, Alara↔Talla, Gordon↔Isaac, Claire↔Ty/Marcus) before the player decides. The decision sets a flag the next scene can cite.
3. Every war mission must have combat (an `npc` fleet) AND a non-combat resolution (talk, shield, survey) the player can choose; power is not the point.
4. Canon weight over invented spectacle: Epsilon 2, Kastra 4, Tarazed 3, Nekkar, Xelaya, Calivon, Kaylon 1, Moclus, Sanctuary — these are the only headlined worlds.
5. Post-scarcity: no loans, no mortgages, no estate valets. Commissions, stipends, allocations, requisitions.

## Character Bible — found-family crew (persons)

Engine note: Endless Sky `person` blocks have no portrait, display-name, or
description field (`source/Person.cpp`); the person token is the display name
and the hail `phrase` is the only voice line. The 8 crew below are therefore
registered as minimal valid persons in `data/orville/persons-orville.txt`
(`frequency 0` + `"never dies"`, ship `"Aerie"` = USS Orville, so they never
spawn as duplicate ships) and are anchored by name in mission descriptions
(ch0 Old Wounds, ch2 About a Girl: The Egg, ch12 Sanctuary: Heveena) in
`data/orville/orville campaign.txt`. This bible carries the lore the engine
cannot. None of the 8 existed in `data/persons.txt` (stock author/joke
persons only).

| Person (display name) | Role / species | Found-family bond | Canon anchor |
|---|---|---|---|
| Bortus | Second Officer, Moclan serving the Planetary Union | Mate Klyden; father of Topa; egg-parent (21-day gestation, parent sits) | About a Girl S1E3; Ja'loja S2E1; Happy Refrain S2E6 (gomaskah 2413) |
| Alara Kitan | Security Chief, Xelayan (Xelaya, Union member) | Chose Ed/Kelly over Admiral Tucker's direct order | Command Performance S1E2, Sapphire Star; Home S2E3 |
| Talla Keyali | Xelayan Security | Stalls the Krill with boarding regulations; witness for Sanctuary | Deflectors S2E7 (Locar case); Blood of Patriots S2E10 |
| Kelly Grayson | First Officer / Commander, human, ex-wife of Ed Mercer | Professional then trusting; defends non-combatants and Topa's choice | Old Wounds S1E1; About a Girl; Krill S1E6 |
| Claire Finn | Chief Medical Officer, human; mother of Marcus and Ty | Refugees' doctor; refuses forced surgery; later Isaac's wife | About a Girl (refuses procedure); Identity Pt I/II; Future Unknown |
| Isaac | Science Officer, Kaylon Emissary on provisional commission (designation from Isaac Newton) | Studies the Finn family; reports to Kaylon 1; betrayal, shutdown, reactivation | Identity Pt I S2E8 / Pt II S2E9; Electric Sheep S3E1; quantum interlink with Burke |
| Topa | Moclan female, Bortus/Klyden's child | Born female, raised male, chooses to remain female; Council evidence triggers Moclus expulsion 2422 | About a Girl S1E3; Topa hearing + expulsion 2422; Tale of Two Topas S3E5 |
| Heveena | Moclan female, underground escape line | Runs the Sanctuary underground; "one small victory at a time" | Sanctuary S2E12 (Haveena female colony, Toren/Korick) |

Voice lines: each person's hail `phrase` in `persons-orville.txt` is a
canon-anchored one-liner (see that file). Do not add `portrait`,
`"display name"`, or `description` to a person block — the parser drops
them with a warning. The parser gate is `0 errors / 0 warnings`
(`endless-sky --parse-assets`, isolated config); any new warning is a
regression. (Historical "187 sound-only" baselines in older audit notes
predate the current clean run.)
