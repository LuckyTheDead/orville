# Phase 5, Stage A+B — persistent diplomacy and faction simulation

Implemented 2026-11-23. Stage A is the state model, persistence and tick; Stage B
is the player-facing loop that drives it.

## What was missing

Stock `Government::attitudeToward` is written only by the data loader and never
changes at runtime, and `Politics` tracks nothing but the player's reputation.
So two NPC factions can never become friendlier or go to war, no matter what the
player does.

## Model (`source/GalaxyPolitics.h/.cpp`)

One class owns three separate things:

| Group | State |
|---|---|
| Relationships | `relations[pair]` in [-1, 1], plus the declared `baselines[pair]` they drift back toward |
| Conflicts | derived from the relationship crossing the War threshold; recorded as timed `Conflict` entries |
| Stability / unrest | per-faction stability, per-planet unrest, per-planet blockades |

Standing (`War / Hostile / Neutral / Friendly / Allied`) is **derived** from the
relationship value every tick, so how two factions feel and how they behave can
never disagree. Declaring war lowers the relationship below the threshold;
making peace restores the declared baseline.

Relationships are applied to `Government::AttitudeToward` through
`SetAttitudeToward`, which is what `Politics::IsEnemy` already reads. That is why
a change here moves patrols, escorts and combat with no further hooks.

Nothing flips territory, and no war starts without one of two causes: the data
declares a pair already below the war threshold, or a mission action explicitly
declares it.

## Scheduling

`PlayerInfo::AdvanceDate` (once per in-game day) calls `galaxy.Step(date)` and
then the faction supply drift. Nothing runs per frame, and `Step` remembers the
last day so repeated ticks on the same day are ignored and backdating is a no-op.
The step has no random inputs at all, so identical starts produce identical
simulations.

## Persistence

`PlayerInfo::Save` writes a `galaxy` block; `PlayerInfo::Load` reads it. `GameData`
keeps the pristine preset (`galaxyPresets["Default"]`) and a live copy
(`GameData::GetGalaxy()`); `GameData::ResetGalaxy()` copies the preset over the
live state on a new game or revert, so sessions cannot leak into each other.
Saves from before this block existed simply load the data-defined state.

Debugging conditions: `galaxy war count`, `galaxy relation: <A>:<B>` (hundredths),
`galaxy stability: <gov>`.

## Player agency

`GameAction` understands seven new tokens, all routed through `GalaxyPolitics`:

```
diplomacy <A> <B> <delta>     # nudge a relationship
relation <A> <B> <value>      # set it outright
declare war <A> <B>
ceasefire <A> <B>
stability <gov> <delta>
unrest <planet> <delta>
blockade <planet> [0|1]
```

They work in any mission action node (`on offer`, `on complete`, ...) and in
conversations, and they are saved with the mission.

Three commissions in `data/zz-orville/diplomacy missions.txt` demonstrate the
loop: a backchannel thaws Union–Moclan relations, enforcing a Krill corridor
chills Union–Krill relations, and a ceasefire initiative is only offered while a
war is actually running.

## OrvilleDynamics

Previously unreachable code (no call sites anywhere). `UpdateEconomy` is now
called daily for every system, so regional prices differ by faction and drift as
trade depletes or restocks them. The empty `UpdateSystem` stub was deleted.

## Verification

* `cmake --build . -j$(nproc)` clean.
* `build/tests/endless-sky-tests` — all pass, including 9 `[Galaxy]` cases
  covering thresholds, war/peace, tick timing, stability cost, save round-trip,
  determinism, attitude application, and the mission-action path.
* `./build/endless-sky --parse-assets` → `Parse completed with no error(s).`
* `SAVE_VERSION` bumped to 2 for the new `galaxy` block.

## Stage C — territory

Territorial change is gated so it can never look arbitrary. A system changes
hands only when **all** of these hold for the same pair:

1. the two factions are at war (a conflict record exists);
2. the system's unrest is at least 70;
3. the defender's stability is at most 40;
4. the attacker's stability is at least 50;
5. the system is linked to a system the attacker controls (a real front line).

Unrest itself is derived, never random: each system drifts toward a pressure
target of +30 while its controller is at war, plus +40 if any of its planets is
blockaded. So a player who blockades a border world during a war is what makes
the takeover possible — the cause is always legible.

At most **one transfer per day** is allowed, and candidate systems are visited in
name order, so the outcome is deterministic. On transfer the system's government
is changed; planets without their own government follow automatically via
`Planet::GetGovernment`, so patrols, fleet spawns and landing access all move to
the new owner without further work.

Territory is persisted as an explicit map in the `galaxy` block
(`system <name> <government>`) rather than by rewriting system definitions.
`GameData::ResetGalaxy()` snapshots every system's data-defined government once
and restores it on a new game or revert, so a session cannot inherit another
session's conquests.

Borders use `System::AllLinks()` (the raw graph), not `System::Links()`, because
the latter is filtered by the player's jump-drive range — using it would have
made strategic borders depend on which ship you were flying.

## Finishing touches

* **Blockades bite.** `Planet::CanUseServices()` returns false for a blockaded
  world, so it gates landing services, refit/refuel and the planet panel's shop
  access at one shared point.
* **Territory-readable conditions** for missions and news:
  `galaxy controls: <gov>:<system>` (1 if that government holds the system),
  `galaxy blockade: <planet>`, `galaxy unrest: <system>`.
* **Four factions**, not three: Kaylon joined the roster, which already starts
  below the war threshold against the Union. Adding another faction is data-only
  (`faction` plus `baseline`/`relation` lines).

## Not done yet

Nothing further is required by the phase brief; expansion beyond four factions is
data-only, and the remaining polish items are noted above under known limitations.

Known limitation: `GameData::Revert()` resets the galaxy, but a mid-session
reload of universe data (`Change`) does not re-apply attitudes until the next
daily step.
