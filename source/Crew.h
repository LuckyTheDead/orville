/* Crew.h
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#pragma once

class PlayerInfo;

#include "DataNode.h"
#include "DataWriter.h"

#include <list>
#include <map>
#include <string>
#include <vector>

// The six shipboard departments of a Union vessel. The order is the display
// order used by the crew roster.
enum class CrewRole {
	Command,
	Operations,
	Science,
	Engineering,
	Medical,
	Security,
};

// A single member of the crew. This is a person, not a ship: the Person class
// in Person.h is a named NPC vessel and has nothing to do with the roster.
struct CrewMember {
	// Load from a `member` node inside the save's `crew` block.
	void Load(const DataNode &node);
	void Save(DataWriter &out) const;

	// "crew-0007". Unique and stable for the life of the save.
	std::string id;
	std::string name;
	CrewRole role = CrewRole::Operations;
	// 1 (recruit) to 5 (department veteran). Grows with experience.
	int skill = 1;
	int experience = 0;
	// "" (unassigned), "flagship", or the UUID of a specific ship.
	std::string assignment;
	bool injured = false;
	// Days of recovery remaining; the member is unavailable while this is > 0.
	int injuryDays = 0;
	// 0..100. Stage 2 uses it for incidents and performance.
	int morale = 70;
	// 0..100. Rises while the member is posted somewhere, falls while they
	// are ashore/unassigned. High fatigue feeds incidents.
	int fatigue = 0;
	// False once the member has died. The record stays on the roster so the
	// loss is visible; they no longer count for any department.
	bool alive = true;

	// Pairwise affinity toward other named officers, keyed by their crew id.
	// -100 is bitter enmity, +100 is unshakeable loyalty. Always maintained
	// symmetrically: adjusting one side adjusts the other (see
	// PlayerInfo::AdjustAffinity). Kept out of the display name pool by the
	// small roster cap, so these stay readable rather than becoming a matrix.
	std::map<std::string, int> affinity;

	// "Isaac" rather than "crew-0007" in the roster.
	const std::string &DisplayName() const { return name.empty() ? id : name; }
	// Role as it appears in the roster and in the `role` save field.
	const char *RoleName() const;
	bool IsAvailable() const { return alive && (!injured || injuryDays <= 0); }

	// Affinity toward one other officer; 0 when there is no recorded opinion.
	int AffinityToward(const std::string &otherId) const;
	// Write one side directly (clamped). Prefer PlayerInfo::AdjustAffinity,
	// which keeps both sides in agreement.
	void SetAffinity(const std::string &otherId, int value);
};



// The mechanical payoff of the roster, in whole percent. Each value is what
// the department adds to one shipboard system; zero means nobody is posted.
struct CrewPerformance {
	int science = 0;
	int engineering = 0;
	int medical = 0;
	int security = 0;
	int command = 0;
	int operations = 0;

	// The value for one department.
	int Get(CrewRole role) const;
};



// Shipboard multipliers derived from CrewPerformance. These are what the
// engine actually applies; the percentages above are what the player sees.
struct CrewModifiers {
	double turn = 1.;
	double acceleration = 1.;
	double repair = 1.;
	double boarding = 1.;
};



// Sum of the available (fit, living) headcount and the average skill in one
// department. Used to derive the percentages above.
int CrewHeadcount(const std::list<CrewMember> &crew, CrewRole role);
double CrewAverageSkill(const std::list<CrewMember> &crew, CrewRole role);

// Compute the whole performance table from a roster.
CrewPerformance ComputeCrewPerformance(const std::list<CrewMember> &crew);

// Convert a performance table into ship multipliers.
CrewModifiers ComputeCrewModifiers(const CrewPerformance &performance);

// Count of assigned (not injured) crew in one department.
int CrewCount(const std::list<CrewMember> &crew, CrewRole role);

// Pairs whose affinity is at or above `threshold`. Two officers with a bond
// steady each other instead of collapsing.
int CrewFriendCount(const std::list<CrewMember> &crew, int threshold = 60);
// Pairs whose affinity is at or below `threshold`; rivals argue and cost
// morale when they serve together.
int CrewRivalCount(const std::list<CrewMember> &crew, int threshold = -40);

// The strongest recorded opinion `member` holds about anyone else: the id of
// that officer and the value. Returns false when the member has no relations.
bool StrongestRelation(const CrewMember &member, std::string &otherId, int &value);

CrewRole CrewRoleFromString(const std::string &name);
const char *CrewRoleName(CrewRole role);

// The six department names in display order.
const std::vector<CrewRole> &CrewRoles();

// How many evidence samples a scan, board or assist yields on an investigation,
// given the shipboard science department. The roster therefore changes how long
// an investigation takes rather than whether it can be finished: skill shortens
// the work instead of gating it. Returns at least 1.
int EvidenceYield(const PlayerInfo &player);

// Build a fresh member with the given numeric id and department. The name is
// drawn from a small pool so a roster of a dozen stays readable.
CrewMember CreateCrewMember(int id, CrewRole role);

// The Orville's own department heads. Used to seed a captain's roster when a
// save predates the roster (or when a start scenario does not define one).
std::list<CrewMember> OrvilleCrew();
