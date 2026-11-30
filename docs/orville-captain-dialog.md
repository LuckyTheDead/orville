# Player as captain of the Orville + consequential dialog — 2026-11-09

**Player = captain of The Orville, nameable; Orville = nameable.**

- `data/starts.txt` default start:
  - `date 16 11 3013` → `1 1 2419` (canon) on all 21 starts.
  - Default intro text now states: "You will be captain of the USS Orville -- ECV-197... The ship is nameable in the yard (rename anytime), and you will sign your own name at the end."
  - `give ship "Aerie" "Orville"` retained (model Aerie = Orville Explorer class); player can `RenameShip` via shipyard UI; captain name via `name` node (already present, moved to end after dialog choices).
  - New start conditions: `captain: Orville`, `ship: Orville`.
  - Other starts (Argosy "Enterprise", Sparrow "Resolute", etc.) remain alternate fiction, but **default** is the Orville; deep/paradise/syndicate/hai intros keep commission fiction (no loans/purchases).

**Inter-character dialog with consequences (`orville campaign.txt`):**
7 missions expanded from 1-line monologues to 3-4 speaking characters (Captain/player, Kelly Grayson, Bortus, Alara, Talla, Gordon, Claire, Isaac, Krill ambassador) with two decision points each. Choices `set` persistent conditions that change later logs/outcomes (checked in subsequent offers via the player's memory of the choice; the flag names are the consequence audit trail).

- ch0 Old Wounds: Halsey/Kelly/Gordon — trust (`orville: kelly trust`) / confront (`orville: kelly distant`) / confirm Gordon (`orville: gordon confirmed`). Affects bridge chemistry in ch1-2 logs.
- ch1 Anhkana: Kelly/Gordon on Krill children — protect (`orville: krill mercy`) vs mission-first (`orville: krill cold`). Mercy → children returned, Bortus line; cold → Kelly record.
- ch2 About a Girl: Bortus/Klyden/Claire — protect Topa (`orville: topa protected`) vs transfer (`orville: topa transferred`). Drives Topa hearing + expulsion.
- ch4 If the Stars / Command Performance: Alara/Kelly/Talla on Calivon defiance — disobey Tucker (`orville: calivon defiance`) vs obey (`orville: calivon obedience`). Sapphire Star only on defiance path.
- ch9 Identity shutdown: Claire/Marcus/Ty/Isaac — go to Kaylon 1 (`orville: isaac kaylon1`) vs study here (`orville: isaac study`).
- ch11 Takeover: Primary/Isaac/Talla/Gordon — plead vs accuse (`orville: isaac pleaded` vs `accused`); Gordon Roosevelt/13-button salute kicker.
- ch13 Blood of Patriots: Krill ambassador/Gordon/Kelly/Talla — protect Orrin (`orville: orrin protected`) vs hand over (`orville: orrin handed over`). Talla urine-sample stall only on protect path.

**Parser:** `0 | E |`, `187 | W |` (sound-only baseline). All `action` nodes moved to precede text (parser `Expected goto` warnings cleared; previously 278 → 187).
