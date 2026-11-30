# Faction Economy System — IMPLEMENTED (see docs/economy.md for syntax)

## Architecture
- `source/Economy.h/.cpp`: `EconomyModel` enum + `EconomyPolicy` struct owned by
  `Government` (parsed from `government "X" economy "..."` blocks; default MARKET).
  Policies answer per-transaction questions (may purchase, price multiplier,
  necessities free, sales allowed) and hold requisition catalog entries.
- Requisition requirements: raw `DataNode` copied at load, turned into a
  `ConditionSet` at check time against the player's `ConditionsStore`, plus a
  numeric government-reputation threshold (`Government::Reputation()`).
- Issuance reuses existing native paths: `PlayerInfo::GiftShip()` for ships,
  flagship outfit grant (same as `GameAction` gift outfits) for outfits.

## Data syntax
```
government "Republic"
    economy "post-scarcity"
        necessities free
        repairs free
        fuel free
        mission payments paid
        price multiplier 1.0
        requisition
            ship "Sparrow"
                requires
                    has "license: Pilot's"
                reputation 0.0
            outfit "Hyperdrive"
                requires
                    has "license: Pilot's"
                reputation 0.5
```
Models: `market`, `post-scarcity`, `central-allocation`, `state-controlled`,
`barter`. Unconfigured governments default to `market` (existing behavior).

## Transaction hooks
- OutfitterPanel / ShipyardPanel: allocation-only policies block consumer
  purchase with a requisition message; state-controlled scales price.
- TradingPanel: post-scarcity necessities cost 0 for eligible citizens
  (supply/exports still constrain — scarcity preserved).
- Repairs/fuel: this engine version charges no credits for them at planets
  (verified in source), so the flags are recorded for completeness.
- Mission payments: GameAction payment unchanged unless policy opts out
  (Union pays its citizens — configured `paid`).

## UI
- `RequisitionPanel`: list + detail + Request, modeled on ShopPanel.
  Opened from SpaceportPanel ("Requisition" button) when the planet's
  government has a non-empty requisition catalog.
- Shows requirements and why a request is denied (failed condition,
  reputation, foreigner). Foreigners (reputation < 0 or wrong species
  condition) see catalog but cannot request unless requirements pass —
  requirements are the access rule, per design.

## Tests
- `tests/unit/src/test_economy.cpp`: policy parsing/defaults, market buy,
  post-scarcity free necessities, allocation blocking, requisition
  condition/reputation checks, barter/state-controlled prices.
- Parser run after every change (`--parse-assets`, E0 / sounds-only W).
