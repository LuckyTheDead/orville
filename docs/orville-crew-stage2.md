# Orville Phase 4, Stage 2 — crew mechanical effects

Implemented 2026-11-23. Scope as approved in the resume handoff: per-department
mechanical effects with visible feedback, shipboard incidents driven by crew
state, and death where it is earned by neglect.

## Model

`source/Crew.h` carries the roster (`CrewMember`) plus two derived types:

* `CrewPerformance` — six whole-percent values, one per department.
* `CrewModifiers` — the `1 + percent/100` multipliers the engine applies.

Per department the payoff is `8 * fitHeads + 4 * round(avgSkill)`, capped at
**40%**. Fit means alive and not injured. One recruit is worth 12%; three
veterans cap the system. So the roster is small and each posting is legible,
and losing one officer is felt.

| Department | Effect | Where it lands |
|---|---|---|
| Command | `turn` multiplier | `Ship::CrewTurnRate()` |
| Operations | `acceleration` multiplier | `Ship::CrewAcceleration()` |
| Science | adds to `crew scan power` | `PlayerInfo::CalculateScanners()` |
| Engineering | `repair` multiplier | hull / shield regen in `Ship::Update()` |
| Medical | extra injury-recovery days | `PlayerInfo::StepCrew()` |
| Security | `boarding` multiplier | `CaptureOdds` tables in `BoardingPanel` |

## Feedback (never silent)

* Conditions `crew <department> effect` expose each percentage to data files,
  alongside the existing `crew <department>` headcounts, `crew injured`,
  `crew total`, and the new `crew lost`.
* `PlayerInfo::RefreshCrewEffects()` posts a message when a department's
  payoff moves by 5 points or more, e.g. *"Security staff now add 24% to
  boarding."* Losing the last fit officer says so explicitly.
* The roster panel prints the live bonus next to each department
  (`Security: 1 (+12%)`) and marks exhausted or lost crew in the status column.
* `BoardingPanel` states the security bonus in its message log.

## Shipboard incidents

`PlayerInfo::StepCrew()` runs once per day (from `DoAccounting()`) and advances
fatigue, morale, injuries and experience before rolling incidents:

* **Exhaustion** — fatigue ≥ 90 can collapse a crew member (2 days off duty).
* **Discord** — a member below 30 morale can shake the whole roster (−5 to
  everyone else) before recovering slightly.
* **Neglect** — an injury past 8 days with no fit medical officer and morale
  ≤ 20 can turn fatal. Posting medical staff is the prevention; `crew lost`
  counts the deaths and the roster keeps the name marked *Lost*.

Morale drifts toward `70 − fatigue/4 − 12 if injured`; posted crew gain fatigue,
unassigned crew shed it. Nothing here is random-only: every roll has a stated
threshold and a stated consequence.

## Save compatibility

`fatigue`, `alive` and `affinity` are new optional fields on the `member` save
node (`alive 0` only when dead; each relation is `affinity "<other id>" <value>`).
Saves written before these existed load with the defaults — alive, rested,
no recorded opinions.

## Relationships

Officers are not just a headcount: they hold opinions about one another.
`CrewMember::affinity` maps another officer's crew id to a value from −100
(bitterness) to +100 (loyalty), and `PlayerInfo::AdjustAffinity()` always
writes both sides so a pair never disagrees with itself. The roster stays small
and named, so this reads as a handful of relationships rather than a matrix.

* **Forming** — two living officers posted to the same ship (the flagship or a
  specific vessel) gain +1 per day. Nothing else creates goodwill, so a bond is
  earned by shared service. Crossing +60 announces *"X and Y have become close."*
* **Breaking** — an argument costs a pair 15. Rivalry does not grow on its own;
  it has to be caused. Crossing −40 announces that they can barely work together.
* **Steadying** — an exhausted officer whose posting includes a bonded friend
  (≥ +60) is talked down instead of collapsing: fatigue drops to 70, the bond
  deepens by 5, and the log says who intervened.
* **Grief** — when an officer dies, everyone with affinity ≥ +40 loses 25 morale
  and is named. Losing a stranger costs nothing; losing a friend costs plenty.
* **Repair** — `NormalizeCrewRelationships()` runs after loading: it drops
  references to dismissed officers and averages any pair whose two sides
  disagree, so a hand-edited save cannot fake a one-sided bond.

Conditions `crew bonds` and `crew rivalries` expose the counts, and the roster's
status column shows each officer's strongest tie (*", close to Isaac"* /
*", rival of Bortus"*).

## Verification

* `cmake --build . -j$(nproc)` clean; `build/tests/endless-sky-tests` passes
  including the new `[Crew][Stage2]` cases (payoff scaling and cap, modifier
  derivation, fatigue/alive round-trip, condition exposure, medical recovery).
* `./build/endless-sky --parse-assets` → `Parse completed with no error(s).`
  (the Stage-1 blocker fix is what makes this possible).
* `tests/crew_check.py`, `tests/campaign_structure_check.py`,
  `tests/investigation_check.py` all exit 0.
