# Faction Economy System

Every government has an economic policy (`source/Economy.h`), parsed from an
`economy` block in its data definition. Governments without one default to
`market` — existing content, saves, and credit balances are unaffected.

## Models

| Model | Behavior |
|---|---|
| `market` (default) | Conventional credits. Existing behavior. |
| `post-scarcity` | Necessities, repairs, fuel are free for eligible visitors; supply still limits stock. |
| `central-allocation` | No consumer market, no credit sales. Ships/outfits only via requisition. |
| `state-controlled` | Market commerce with a `price multiplier` and the same allocation gates as market. |
| `barter` | No credit sales; consumer market disabled (exchange rules via requisition/catalog). |

## Syntax

```
government "Republic"
    economy "post-scarcity"
        necessities free
        repairs free
        fuel free
        mission payments paid        # or "unpaid"
        consumer market enabled      # or "disabled"
        ship acquisition market      # or "allocation required"
        outfit acquisition market    # or "allocation required"
        sales enabled                # or "disabled"
        price multiplier 1.25
        requisition
            ship "Argosy"
                requires
                    has "license: Pilot's"
                    has "orville arc: ch2"
                reputation 0.2
            outfit "Hyperdrive"
                requires
                    has "license: Pilot's"
```

- `requires` takes ordinary condition lines (`has`/`not`), evaluated against
  the player's conditions at request time (licenses, mission progress, etc.).
  A comparison is written **directly** (`"union rank" >= 2`), never behind
  `has` -- `has` takes a single condition name, so `has "union rank" >= 2`
  fails to parse and the entry is silently locked for every captain.
- `reputation <n>` requires that government reputation (never negative-gated
  beyond the value given).
- Requisitioned ships join the fleet via `PlayerInfo::GiftShip`; outfits are
  installed on the flagship if space allows, else placed in cargo; supplies
  load into cargo tonnage.
- The requisition screen opens with the **Requisition** button (key `R`) on
  any planet whose government has a catalog, and with the **Requisition**
  button (key `q`) inside shipyards and outfitters. The screen uses the
  shared planet-dialog interface: thumbnail list, wrapped detail pane
  (reason, specs, requirements, issued/limit), and footer buttons.
- `limit <n>` on an entry caps how many times it may be issued to one player;
  issued counts persist in player conditions (`requisition issued: <name>`).
- `delay <days>` (default 2 for ships, 1 for outfits/supplies) delays delivery:
  approval records the arrival day in conditions (`requisition arrival:
  <name>`), and `PlayerInfo::DeliverRequisitions` (called from daily
  accounting) issues the item when the day arrives.

## Orville configuration (data/orville/governments.txt)

- **Planetary Union** (`Republic`): post-scarcity. Free necessities/repairs/
  fuel, paid missions, requisition catalog (Argosy/Aerie civilian, Arrow
  military gated on `orville arc: ch2` + reputation, Hyperdrive/Fusion Reactor).
- **Kaylon**: central-allocation. No consumer market, no sales; requisition
  catalog gated on Kaylon arc progress.
- **Krill Theocracy** (`Krill`): state-controlled, prices ×1.25.
- **Moclus** (`Moclan`): state-controlled, prices ×1.15.
- **Retepsian** (`Wanderer`): state-controlled, prices ×1.1.
- **Xelaya** (`Coalition`): post-scarcity (free necessities/repairs/fuel, market still open for non-necessities).
- **Calivon** (`Calivon`, `Successor`), **Retepsian Science** (`Gegno`), **Dakeeli** (`Avgi`), **Bruidian** (`Bunrodea`), **Olix** (`Incipias`, `Pug`), **Dakeeli** (`Rulei`), **Chak'tal** (`Sheragi`), **Kaylon (Dissident)** (`Remnant`), **Moclus**, **Alibar**, **Kamalid**, **Navarian**: market (explicit, defaults documented).
  (Retained stock keys are renamed to canon Orville factions; see `docs/orville-canon-bible.md`. Stock `Motilali/Meridian/Orfan/Botwin/Tandoga/Kael/Goth/Silurians/Bender` names were removed.)
- **Bruidian** (`Drak`): state-controlled, prices ×1.5.
- **Bruidian** (`Vyrmeid`): state-controlled, prices ×1.2.
- **Janisi** (`Korath`): state-controlled, prices ×1.3.
- **Raiders** (`Pirate`): barter.

## Transaction coverage

- Outfit purchases: blocked under allocation-only policies (message points
  to Requisition); state-controlled prices scaled.
- Ship purchases: blocked under allocation-only policies; prices scaled in
  `PlayerInfo::BuyShip`.
- Commodity trading: necessities free under post-scarcity (cargo space and
  system supply still bind); sales refused under allocation/barter.
- Mission payments: unchanged unless a policy sets them unpaid.
- Repairs/fuel: this engine version charges no credits for refueling or
  landed repair, so the flags are recorded but have no charge site to alter.
