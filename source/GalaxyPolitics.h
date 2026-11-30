/* GalaxyPolitics.h
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#pragma once

#include <map>
#include <set>
#include <string>
#include <vector>

class DataNode;
class DataWriter;
class Government;
class Planet;
class System;



// Diplomatic standing between two factions. This is derived from the pair's
// relationship value every tick rather than stored, so "what we feel" and "how
// we act" can never drift apart. DeclareWar() lowers the value below the War
// threshold; MakePeace() raises it back to baseline.
enum class DiplomaticStatus : int {
	War = 0,
	Hostile = 1,
	Neutral = 2,
	Friendly = 3,
	Allied = 4
};



// An active conflict between two factions. Separate from the relationship
// value so that "we are fighting" is legible state, not just a number: it is
// what gates escalation, blockades and (later) territorial change, and it is
// what the history log records.
struct Conflict {
	std::string a;
	std::string b;
	int days = 0;
};



// Persistent faction-level simulation for The Orville conversion.
//
// Stock Endless Sky has no faction-to-faction dynamics: Government::AttitudeToward
// is written only by the data loader and never changes at runtime, and Politics
// tracks nothing but the player's reputation. This class adds the missing layer:
//
//   * relationships between the participating governments, which are applied to
//     Government::AttitudeToward and therefore drive IsEnemy(), patrols, escorts
//     and combat without any further hooks;
//   * conflicts, which give a cause to hostility instead of leaving it as noise;
//   * stability, which falls during wars and recovers in peacetime;
//   * an event history, so every change is auditable.
//
// The whole thing is deliberately small: a fixed roster of factions declared in
// data, a handful of numbers each, and one deterministic step per day.
class GalaxyPolitics {
public:
	// Parse a definition (from a data file) or a save. The token set is shared:
	//   galaxy preset "Default"
	//       faction "Republic"
	//       relation "Republic" "Krill" -0.6
	//       baseline "Republic" "Krill" -0.6
	//       unrest "Moclus" 20
	//       blockade "Moclus"
	//
	// Conflicts are not listed: they are derived from the relationship value
	// crossing the War threshold, so a declared hostility of -0.9 *is* a war
	// and cannot silently drift into one.
	void Load(const DataNode &node);
	void Save(DataWriter &out) const;

	// Advance the simulation by one in-game day. Safe to call more than once per
	// day: the date is remembered and repeated ticks are ignored.
	void Step(int day);

	const std::string &TrueName() const { return trueName; }
	void SetTrueName(const std::string &name) { trueName = name; }
	// Returns an empty string if this preset is usable, otherwise the reason.
	std::string IsValid() const;

	const std::vector<std::string> &Factions() const { return factions; }
	bool IsParticipant(const Government *gov) const;

	double Relation(const Government *a, const Government *b) const;
	DiplomaticStatus Status(const Government *a, const Government *b) const;
	bool AtWar(const Government *a, const Government *b) const;
	int ConflictDays(const Government *a, const Government *b) const;
	int Stability(const Government *gov) const;
	int Unrest(const Planet *planet) const;
	int SystemUnrest(const System *system) const;
	bool Blockaded(const Planet *planet) const;
	// True when `system` is linked to a system controlled by `gov`.
	bool Borders(const System *system, const Government *gov) const;
	const std::vector<Conflict> &Conflicts() const { return conflicts; }
	const std::vector<std::string> &History() const { return history; }

	// Change how two factions feel about each other, applied symmetrically to
	// both governments' attitude tables.
	void AddRelation(const Government *a, const Government *b, double delta);
	void SetRelation(const Government *a, const Government *b, double value);
	// War is a very low relationship plus an explicit conflict record; peace is
	// the reverse. Nothing here invents a war without one of those two causes.
	void DeclareWar(const Government *a, const Government *b);
	void MakePeace(const Government *a, const Government *b);
	void AddStability(const Government *gov, int delta);
	void AddUnrest(const Planet *planet, int delta);
	// Unrest is tracked per system (a planet contributes to its own system), so
	// territorial pressure is one number per contested region.
	void AddSystemUnrest(const System *system, int delta);
	void SetBlockade(const Planet *planet, bool blockaded);
	void RecordEvent(const std::string &text);

	// Write the current relationships into the governments' attitude tables.
	// The galaxy owns the numbers; the governments are the engine's view.
	void ApplyToGovernments();

	// --- Stage C: territory -------------------------------------------------
	// Record a system takeover. Called by Step() when every condition for a
	// transfer is met; never directly by mission data.
	void TransferSystem(System *system, const Government *newGovernment);
	// Re-apply the recorded territorial map to the systems.
	void ApplyTerritory();
	// Snapshot (once) and later restore the data-defined government of every
	// system, so a new game cannot inherit a previous session's conquests.
	void CaptureSystemBaselines();
	void RestoreSystemBaselines();
	bool TryTransfer(const Government *defender, const Government *attacker);

private:
	// Pairs are keyed by government TrueName in roster order, so iteration and
	// saving are deterministic regardless of map ordering.
	static std::string PairKey(const std::string &a, const std::string &b);

	std::string trueName;
	std::vector<std::string> factions;
	std::map<std::string, double> relations;
	std::map<std::string, double> baselines;
	std::map<std::string, int> stability;
	std::map<std::string, int> unrest;
	std::set<std::string> blockades;
	// Stage C: who controls which system, and what the data originally said.
	std::map<std::string, std::string> territory;
	std::map<std::string, std::string> systemBaselines;
	std::vector<Conflict> conflicts;
	std::vector<std::string> history;
	int lastDay = 0;
};
