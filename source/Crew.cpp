/* Crew.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "Crew.h"

#include "Files.h"
#include "Logger.h"
#include "PlayerInfo.h"
#include "Random.h"

#include <algorithm>
#include <cstdlib>
#include <iterator>
#include <map>

using namespace std;

namespace {
	// Department names, indexed by CrewRole. Keep in sync with CrewRole.
	const map<CrewRole, string> ROLE_NAMES = {
		{CrewRole::Command, "Command"},
		{CrewRole::Operations, "Operations"},
		{CrewRole::Science, "Science"},
		{CrewRole::Engineering, "Engineering"},
		{CrewRole::Medical, "Medical"},
		{CrewRole::Security, "Security"},
	};

	// Given names and family names for generated crew. Deliberately small: the
	// roster is meant to be readable, not a spreadsheet.
	const vector<string> FIRST_NAMES = {
		"Alara", "Bortus", "Claire", "Gordon", "Isaac", "Kelly", "LaMarr",
		"Talla", "Charly", "Ty", "Marcus", "Halsted", "Kitan", "Finn",
	};
	const vector<string> LAST_NAMES = {
		"Kitan", "Moclan", "Finn", "Malloy", "Grayson", "LaMarr", "Keyali",
		"Burke", "Mercer", "Tomel", "Vega", "Okafor", "Reyes", "Strand",
	};
}



void CrewMember::Load(const DataNode &node)
{
	for(const DataNode &child : node)
	{
		const string &key = child.Token(0);
		bool hasValue = child.Size() >= 2;
		if(key == "id" && hasValue)
			id = child.Token(1);
		else if(key == "name" && hasValue)
			name = child.Token(1);
		else if(key == "role" && hasValue)
			role = CrewRoleFromString(child.Token(1));
		else if(key == "skill" && hasValue)
			skill = static_cast<int>(child.Value(1));
		else if(key == "experience" && hasValue)
			experience = static_cast<int>(child.Value(1));
		else if(key == "assignment" && hasValue)
			assignment = child.Token(1);
		else if(key == "injured" && hasValue)
			injured = child.Value(1) != 0.;
		else if(key == "injury days" && hasValue)
			injuryDays = static_cast<int>(child.Value(1));
		else if(key == "morale" && hasValue)
			morale = static_cast<int>(child.Value(1));
		else if(key == "fatigue" && hasValue)
			fatigue = static_cast<int>(child.Value(1));
		else if(key == "alive" && hasValue)
			alive = child.Value(1) != 0.;
		else if(key == "affinity" && child.Size() >= 3)
			SetAffinity(child.Token(1), static_cast<int>(child.Value(2)));
		else
			child.PrintTrace("Skipping unrecognized crew attribute:");
	}
}


void CrewMember::Save(DataWriter &out) const
{
	out.Write("id", id);
	out.Write("name", name);
	out.Write("role", RoleName());
	out.Write("skill", skill);
	out.Write("experience", experience);
	out.Write("assignment", assignment);
	if(injured)
		out.Write("injured", 1);
	if(injuryDays)
		out.Write("injury days", injuryDays);
	out.Write("morale", morale);
	out.Write("fatigue", fatigue);
	if(!alive)
		out.Write("alive", 0);
	for(const auto &relation : affinity)
		out.Write("affinity", relation.first, relation.second);
}



int CrewMember::AffinityToward(const string &otherId) const
{
	auto it = affinity.find(otherId);
	return it == affinity.end() ? 0 : it->second;
}



void CrewMember::SetAffinity(const string &otherId, int value)
{
	if(otherId.empty() || otherId == id)
		return;
	affinity[otherId] = clamp(value, -100, 100);
}


const char *CrewMember::RoleName() const
{
	auto it = ROLE_NAMES.find(role);
	return it == ROLE_NAMES.end() ? "Operations" : it->second.c_str();
}



namespace {
	// Count pairs once, in one pass, so friend and rival counts cannot drift
	// apart. Pairs are visited in roster order; a pair is counted by its
	// stronger (more extreme) side when the two sides disagree.
	int CountPairs(const list<CrewMember> &crew, bool friends, int threshold)
	{
		int count = 0;
		for(auto a = crew.begin(); a != crew.end(); ++a)
		{
			if(!a->alive)
				continue;
			for(auto b = next(a); b != crew.end(); ++b)
			{
				if(!b->alive)
					continue;
				const int toward = a->AffinityToward(b->id);
				const int back = b->AffinityToward(a->id);
				const int value = friends ? max(toward, back) : min(toward, back);
				if(friends ? (value >= threshold) : (value <= threshold))
					++count;
			}
		}
		return count;
	}
}



int CrewFriendCount(const list<CrewMember> &crew, int threshold)
{
	return CountPairs(crew, true, threshold);
}



int CrewRivalCount(const list<CrewMember> &crew, int threshold)
{
	return CountPairs(crew, false, threshold);
}



bool StrongestRelation(const CrewMember &member, string &otherId, int &value)
{
	bool found = false;
	value = 0;
	for(const auto &relation : member.affinity)
	{
		if(!found || abs(relation.second) > abs(value))
		{
			otherId = relation.first;
			value = relation.second;
			found = true;
		}
	}
	return found;
}



int CrewCount(const list<CrewMember> &crew, CrewRole role)
{
	int count = 0;
	for(const CrewMember &member : crew)
		if(member.role == role && member.IsAvailable())
			++count;
	return count;
}



int CrewHeadcount(const list<CrewMember> &crew, CrewRole role)
{
	return CrewCount(crew, role);
}



double CrewAverageSkill(const list<CrewMember> &crew, CrewRole role)
{
	int total = 0;
	int count = 0;
	for(const CrewMember &member : crew)
		if(member.role == role && member.IsAvailable())
		{
			total += member.skill;
			++count;
		}
	return count ? static_cast<double>(total) / count : 0.;
}



namespace {
	// A department's payoff: heads matter more than raw skill, and the whole
	// thing is capped so a full roster cannot trivialize a system. One fit
	// officer of skill 1 is worth 12%; three veterans cap out at 40%.
	constexpr int MAX_EFFECT = 40;

	int EffectFor(const list<CrewMember> &crew, CrewRole role)
	{
		const int heads = CrewHeadcount(crew, role);
		if(!heads)
			return 0;
		const int average = static_cast<int>(CrewAverageSkill(crew, role) + 0.5);
		return min(MAX_EFFECT, 8 * heads + 4 * max(0, average));
	}
}



int CrewPerformance::Get(CrewRole role) const
{
	switch(role)
	{
		case CrewRole::Command: return command;
		case CrewRole::Operations: return operations;
		case CrewRole::Science: return science;
		case CrewRole::Engineering: return engineering;
		case CrewRole::Medical: return medical;
		case CrewRole::Security: return security;
	}
	return 0;
}



CrewPerformance ComputeCrewPerformance(const list<CrewMember> &crew)
{
	CrewPerformance performance;
	for(const CrewRole role : CrewRoles())
	{
		const int value = EffectFor(crew, role);
		switch(role)
		{
			case CrewRole::Command: performance.command = value; break;
			case CrewRole::Operations: performance.operations = value; break;
			case CrewRole::Science: performance.science = value; break;
			case CrewRole::Engineering: performance.engineering = value; break;
			case CrewRole::Medical: performance.medical = value; break;
			case CrewRole::Security: performance.security = value; break;
		}
	}
	return performance;
}



CrewModifiers ComputeCrewModifiers(const CrewPerformance &performance)
{
	CrewModifiers modifiers;
	modifiers.turn = 1. + performance.command / 100.;
	modifiers.acceleration = 1. + performance.operations / 100.;
	modifiers.repair = 1. + performance.engineering / 100.;
	modifiers.boarding = 1. + performance.security / 100.;
	return modifiers;
}


CrewRole CrewRoleFromString(const string &name)
{
	for(const auto &it : ROLE_NAMES)
		if(it.second == name)
			return it.first;
	return CrewRole::Operations;
}


const char *CrewRoleName(CrewRole role)
{
	auto it = ROLE_NAMES.find(role);
	return it == ROLE_NAMES.end() ? "Operations" : it->second.c_str();
}


const vector<CrewRole> &CrewRoles()
{
	static const vector<CrewRole> roles = {
		CrewRole::Command, CrewRole::Operations, CrewRole::Science,
		CrewRole::Engineering, CrewRole::Medical, CrewRole::Security,
	};
	return roles;
}



CrewMember CreateCrewMember(int id, CrewRole role)
{
	CrewMember member;
	member.id = "crew-" + to_string(id);
	member.role = role;
	member.skill = 1;
	member.morale = 70;
	member.name = FIRST_NAMES[Random::Int(FIRST_NAMES.size())] + " "
		+ LAST_NAMES[Random::Int(LAST_NAMES.size())];
	return member;
}



int EvidenceYield(const PlayerInfo &player)
{
	// Every 25% of science payoff buys one extra sample per action, up to three:
	// a lone recruit still makes progress, a veteran team is simply faster.
	const int bonus = clamp(player.CrewEffects().science / 25, 0, 3);
	return 1 + bonus;
}



list<CrewMember> OrvilleCrew()
{
	static const vector<pair<string, pair<CrewRole, int>>> HEADS = {
		{"Kelly Grayson", {CrewRole::Command, 4}},
		{"Gordon Malloy", {CrewRole::Operations, 4}},
		{"Bortus", {CrewRole::Command, 3}},
		{"Isaac", {CrewRole::Science, 5}},
		{"John LaMarr", {CrewRole::Engineering, 3}},
		{"Claire Finn", {CrewRole::Medical, 4}},
		{"Alara Kitan", {CrewRole::Security, 4}},
	};
	list<CrewMember> crew;
	for(const auto &head : HEADS)
	{
		CrewMember member;
		member.name = head.first;
		member.role = head.second.first;
		member.skill = head.second.second;
		member.morale = 70;
		crew.emplace_back(member);
	}
	return crew;
}
