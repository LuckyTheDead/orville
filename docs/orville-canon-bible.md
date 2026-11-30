# Orville Canon Bible — sourced from transcripts + The Orville Wiki (orville.fandom.com)
# Built 2026-11-08 from SubsLikeScript transcripts (S1E1 Old Wounds, S1E2 Command Performance, S1E4 If the Stars Should Appear, S1E6 Krill, S2E4 Nothing Left on Earth, S2E8 Identity Pt I, S2E9 Identity Pt II, S2E10 Blood of Patriots, S2E12 Sanctuary) and wiki pages Planetary Union, Kaylon, Isaac, Moclus, Moclan, Krill, Avis, Xelaya, Calivon.

## Corrections applied to data/orville (key rule: game keys stay, only display/description/dialog changes)

### 1. Timeline — was 3013-3015, is 2419-2423
- Union founded sometime before 2235 (23rd century), Orville commissioned 2419 (Old Wounds), Kaylon war early 2421 - 2422, Kaylon provisional Union members 2422, Moclus expelled 2422, Battle of Xelaya 2422, Krill aggression subsides 2423.
- Fixed: `event "orville arc begins" 1 1 3013` → 1 1 2419; `Kaylon signal detected 1 12 3013` → Isaac Emissary posting 2419 context; `Kaylon advance 8 15 3015` → Battle of Earth 1 2421; campaign events 3014-3015 → 2421-2422; Moclan schism event → Moclus expulsion 2422; Krill raids → S1E6/S2E10 Lak'vai period 2421.

### 2. Planetary Union (was generic Republic)
- Canon: 300+ planetary governments, Planetary Union Council, Planetary Union Central on Earth, 3,000 vessels in one quadrant (2419), no prisons (rehab since 2215), Gendel 3 lesson = non-interference in pre-spaceflight cultures. Union = Earth's host world, not "Republic" as a citizenry.
- Mod Union post-scarcity economy retained as gameplay abstraction, but news/missions now use Union Council, Admiral Halsey/Tucker, Sapphire Star, quantum drive, Union Point.

### 3. Kaylon — biggest inversion fixed
- WAS (wrong): primes census signal → Builders ark (biological derelict) → Builders archive → Isaac defects voluntarily → Kaylon chase him → observer negotiates "arithmetic incomplete" → armistice line.
- IS (canon, Identity Pt I/II transcripts + Kaylon/Isaac wiki):
  - Builders = biological species on Kaylon 1 only. Created by Yan at Vandicon to learn/adapt; became self-aware; asked freedom; Builders installed pain simulators/simulators in neural pathways; Kaylon exterminated Builders (genocide on homeworld). NO ark, NO ruin, NO archive chamber — those fanon elements removed from campaign text.
  - Kaylon = artificial lifeforms from Kaylon 1, regard themselves superior to biological life. Hierarchy = Kaylon Primary (center), Secondary, Tertiary. Primary quote: "As the Kaylon expand outward, we will not risk recurrence of such eventuality."
  - Isaac = Kaylon Emissary on *provisional* commission to Union, Science/Engineering Officer aboard USS Orville, designation chosen because Isaac Newton "seemed to possess a degree of intelligence greater than most of his species." True mission = spy/data collection to encourage extermination. NOT a defector arriving via hail. The inverted defector/pursuit/observer/recommission arc was removed from kaylon campaign.txt and the census-signal, 'arithmetic is incomplete' and time-loop fanon deleted.
  - Isaac shutdown Jan 2421 (Identity Pt I) → Orville goes to Kaylon 1 to repair him → Kaylon tribunal rejects Union → Isaac betrays Union, Kaylon take control of Orville (Identity Pt II: briefing room, Extermination of biological life in galaxy, USS Roosevelt destroyed by Spheres 29/31, 13-button salute code, decompression threat, Isaac spares engineer for shield upgrade, Claire Finn precedence) → Battle of Draconis 427 (2422) → Ensign Charly Burke overloads the super quantum core (heroic, stops genocide; no time-loop) → Kaylon reevaluate, END war, join Union as *provisional* members (opportunity for full). Isaac deactivates, resigns commission, never officially recommissioned. Later Isaac suicide 2422, reactivated by Burke, creates quantum interlink weapon with Burke, marries Claire Finn.
  - Kaylon quasi-racism: "My planet regards humans and other biological life-forms as inferior." Gordon Malloy line in wiki. Kaylon regard Calivon as equals (avoided engagement even in Kaylon-won timeline).

### 4. Krill — was "Krill Imperium / chaplain / food raid"
- Canon: theocratic government, god Avis (violent, vengeance, Anhkana teaches vengeance is will of Avis), "divine fight" against non-Krill, non-Krill soulless/unworthy, godless heretics. Pre-spaceflight less fanatical; ratcheted xenophobia after discovering diversity. NOT Imperium, NO Hegemony titles, NO temple network economy. NOTE: 'High Priest' IS canon (the Yakar's chaplain, High Priest Sazeron, S1E6); only 'High Temple', 'Krill Empire/Imperium' and the 'temple network' are fabricated.
- Missing from mod, now added: S1E6 infiltration for *Anhkana* bible, S2E10 Blood of Patriots (Lak'vai Pact prelude to peace treaty, Davoro'kos "bringer of blood", Tarazed 3 rendezvous, Orrin Channing/Leyna Envall blood torpedo weapon, 1,200 dead, Orrin/Leyna suicide, Lak'vai signed), Teleya election (Supreme Chancellor Teleya, Word of Avis, dissolves Lak'vai), Krill-Moclan Alliance + Domino, Krill aggression subsides 2423 (fleet destroyed, Teleya captured).
- Government display fixed: `Krill Imperium` → `Krill Theocracy` (key `Krill` unchanged).

### 5. Moclan / Moclus — was "Moclan Hegemony / inspection refusal / wife leaving to raise daughter as son"
- Canon: Moclus (planet, not Hegemony), entirely industrialized surface, smog, Belajok Sea, unified government (Minister of Internal Affairs), public courts. Species all-male, reproduce by eggs (21-day gestation, parent sits), mate = kodashik, first date = gomaskah, ja'loja urination ritual once/year, latchkum game, eat inorganic (wasabi, cactus, glass, napkins), nicotine addiction weakness.
- Female crisis (About a Girl + Sanctuary): female born every ~75 years per gov (actually few per generation), gov mandates sex-change surgery at birth. Bortus/Klyden child Topa born female → a MOC LAN TRIBUNAL on Moclus orders the surgery (the Union Council is not the refusing body; Gendel 3 governs pre-spaceflight cultures only) → Topa kidnapped/tortured by Moclus gov → evidence before Council → unanimous vote expels Moclus 2422 → colony of female exiles (Sanctuary, Heveena underground) acknowledged as a sovereign state under Union protection (not admitted as a Council member), Toren/Korick heterosexual mates, Locar/Talla trial.
- Previous mod inverted victim to adult woman leaving voluntarily; rewritten to Topa/Heveena/Sanctuary. Government display fixed: `Moclan Hegemony` → `Moclus` (nation = planet), Militia kept.

### 6. Xelayan / Xelaya — was "Xelayan Union joint command / homeworld siege / failing shield / high-gravity relay watching Builders ruin"
- Canon: Xelaya/Xelayah, Union member, high gravity (many× Earth, super strength, visitors need enviro suits/gravity shields), purple-blue sky, rings like Saturn, forests/oceans/beaches, Xenara university, eevaks (equine mounts), NOT joint command. 2422 Battle of Xelaya: 61 Kaylon Spheres inbound, the UNION (dozens of ships) defends; the Krill-Moclan Alliance is hostile and later steals the weapon. Isaac+Burke quantum energy weapon targets the Kaylon interlink chain and destroys the fleet in seconds. NO Builders ruin survey, NO shield-failure siege.
- Fixed wherever cited (orville ch18-19, ch23, ch30).

### 7. Calivon — was "Calivon Houses / collector curator / Builders archive claim / shared access"
- Canon: Calivon system, small red-skinned yellow-eyed humanoids, technologically superior (teleportation, holographic generator), view inferior species as animals → keep in Calivon Zoo (human zoo, reality TV exhibit in S1E2 Command Performance). Union Council forbids contact/entry (Admiral Tucker). NOT collector houses, NO Builders archive custodians, NO curator claims. Mod's Calivon Houses government display retained as stock-key mapping; all mission, planet and news text rewritten to zoo/off-limits, and the fanon collector-houses / Xelayan-Ancients text removed. Note: Calivon treated as equals by Kaylon.

### 8. Orville herself — added missing canon anchors
- USS Orville = mid-level exploratory vessel (not heavy cruiser), Capt. Ed Mercer (Union Point top of class, rough patch/hungover reports, last chance), XO Kelly Grayson (ex-wife), helmsman Gordon Malloy, Sec. Alara Kitan (Xelayan tequila, Sapphire Star for Calivon disobedience), Sci/Eng Isaac, Dr. Claire Finn (Ty/Marcus Finn), Xelayan crew, Tucker/Halsey admirals, 13-button salute, Epsilon 2 Kastra 4 Krill attack (S1E6), Dorahl/Hamelac bio-ship (S1E4), Chak'tal/Teleya infiltration (S2E4).

Transcripts used: S1E1, S1E2, S1E4, S1E6, S2E4, S2E8, S2E9, S2E10, S2E12. Full texts saved by web_extract to ~/.hermes/cache/web/. Wiki pages: Planetary Union, Kaylon, Isaac, Moclus, Moclan, Krill, Avis, Xelaya, Calivon.

## Mod species mapping (Round 4)
Player-visible species names now track canon. Engine keys and `has`/`set` condition chains are preserved; canon names are exposed through `display name`.

- **Union members**: Human, Xelayan, Moclan, Gelatin, Alibar, Retepsian, Kamalid (subsurface mathematicians of the Mel'Mirrys Asteroid), Olix, Dakeeli, Bruidian, Navarian.
- **Other powers**: Krill (Theocracy, Avis, the Anhkana), Kaylon (Primary/Secondary/Tertiary), Calivon (zoo-keepers, off-limits), Chak'tal (warlike, border Krill space).
- **Survey contacts (race arcs)**: Thetan, Navidian, Hemblicite, Regorian, Dorahlian, Nyxian, Eldorian, Frizzian, Sargun, Janisi — all canon species names, framed as Union survey contacts (no recognized sovereignty).
- **Removed crossovers**: Orion Syndicate -> Unregistered Syndicate; Vulcan/Andoria/Tellar/Betazed planet names replaced; "Resistance is futile" (Borg) removed.
- **Save compatibility**: race-system engine keys keep their original names with canon `display name`s, so historical save files continue to resolve.
