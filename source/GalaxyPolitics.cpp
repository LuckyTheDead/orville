/* GalaxyPolitics.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "GalaxyPolitics.h"

#include "DataNode.h"
#include "DataWriter.h"
#include "GameData.h"
#include "Government.h"
#include "Messages.h"
#include "Planet.h"
#include "System.h"

#include <algorithm>
#include <cmath>

using namespace std;

namespace {
	// Standing thresholds on a relationship value in [-1, 1]. Derived every
	// tick so there is exactly one source of truth for how two factions behave.
	constexpr double WAR_THRESHOLD = -0.75;
	constexpr double HOSTILE_THRESHOLD = -0.35;
	constexpr double FRIENDLY_THRESHOLD = 0.25;
	constexpr double ALLIED_THRESHOLD = 0.60;

	// How fast relationships drift back toward their declared baseline when no
	// conflict is pinning them. Small on purpose: diplomacy should be slow.
	constexpr double DRIFT_PER_DAY = 0.01;
	// A war grinds the relationship down further, and costs both sides stability.
	constexpr double WAR_GRIND_PER_DAY = 0.01;
	constexpr int STABILITY_WAR_COST = 1;

	// Stage C gates. A system changes hands only when every one of these holds,
	// which is what stops arbitrary conquest.
	constexpr int UNREST_NEEDED = 70;
	constexpr int DEFENDER_STABILITY_MAX = 40;
	constexpr int ATTACKER_STABILITY_MIN = 50;
	constexpr int UNREST_RISE_PER_DAY = 5;
	constexpr int UNREST_FALL_PER_DAY = 2;
	constexpr int UNREST_WAR_PRESSURE = 30;
	constexpr int UNREST_BLOCKADE_PRESSURE = 40;

}



string GalaxyPolitics::PairKey(const string &a, const string &b)
{
	// Lexicographic ordering keeps pair keys independent of roster order.
	return (a < b) ? a + "\t" + b : b + "\t" + a;
}



void GalaxyPolitics::Load(const DataNode &node)
{
	for(const DataNode &child : node)
	{
		const string &key = child.Token(0);
		if(key == "faction" && child.Size() >= 2)
		{
			const string &name = child.Token(1);
			if(find(factions.begin(), factions.end(), name) == factions.end())
				factions.push_back(name);
		}
		else if((key == "relation" || key == "baseline") && child.Size() >= 4)
		{
			const string &pk = PairKey(child.Token(1), child.Token(2));
			const double value = child.Value(3);
			if(key == "baseline")
				baselines[pk] = value;
			else
				relations[pk] = value;
		}
		else if(key == "stability" && child.Size() >= 3)
			stability[child.Token(1)] = static_cast<int>(child.Value(2));
		else if(key == "unrest" && child.Size() >= 3)
			unrest[child.Token(1)] = static_cast<int>(child.Value(2));
		else if(key == "blockade" && child.Size() >= 2)
		{
			if(child.Size() >= 3 && child.Value(2) == 0.)
				blockades.erase(child.Token(1));
			else
				blockades.insert(child.Token(1));
		}
		else if(key == "system" && child.Size() >= 3)
			territory[child.Token(1)] = child.Token(2);
		else if(key == "history" && child.Size() >= 2)
			history.push_back(child.Token(1));
		else if(!key.empty() && key.front() != '#')
			child.PrintTrace("Skipping unrecognized galaxy attribute:");
	}
}



void GalaxyPolitics::Save(DataWriter &out) const
{
	out.Write("galaxy");
	out.BeginChild();
	{
		for(const string &faction : factions)
			out.Write("faction", faction);
		// Saved in sorted key order: identical state must produce identical files.
		for(const auto &it : relations)
			out.Write("relation", it.first.substr(0, it.first.find('\t')),
				it.first.substr(it.first.find('\t') + 1), it.second);
		for(const auto &it : baselines)
			out.Write("baseline", it.first.substr(0, it.first.find('\t')),
				it.first.substr(it.first.find('\t') + 1), it.second);
		for(const auto &it : stability)
			out.Write("stability", it.first, it.second);
		for(const auto &it : unrest)
			out.Write("unrest", it.first, it.second);
		for(const string &planet : blockades)
			out.Write("blockade", planet);
		for(const auto &it : territory)
			out.Write("system", it.first, it.second);
		for(const string &event : history)
			out.Write("history", event);
	}
	out.EndChild();
}



string GalaxyPolitics::IsValid() const
{
	if(factions.empty())
		return "galaxy preset \"" + trueName + "\" defines no factions";
	return "";
}



bool GalaxyPolitics::IsParticipant(const Government *gov) const
{
	if(!gov)
		return false;
	return find(factions.begin(), factions.end(), gov->TrueName()) != factions.end();
}



double GalaxyPolitics::Relation(const Government *a, const Government *b) const
{
	if(!a || !b || a == b)
		return 0.;
	auto it = relations.find(PairKey(a->TrueName(), b->TrueName()));
	return it == relations.end() ? 0. : it->second;
}



DiplomaticStatus GalaxyPolitics::Status(const Government *a, const Government *b) const
{
	const double value = Relation(a, b);
	if(value <= WAR_THRESHOLD)
		return DiplomaticStatus::War;
	if(value <= HOSTILE_THRESHOLD)
		return DiplomaticStatus::Hostile;
	if(value < FRIENDLY_THRESHOLD)
		return DiplomaticStatus::Neutral;
	if(value < ALLIED_THRESHOLD)
		return DiplomaticStatus::Friendly;
	return DiplomaticStatus::Allied;
}



bool GalaxyPolitics::AtWar(const Government *a, const Government *b) const
{
	return Status(a, b) == DiplomaticStatus::War;
}



int GalaxyPolitics::ConflictDays(const Government *a, const Government *b) const
{
	if(!a || !b)
		return 0;
	const string &pk = PairKey(a->TrueName(), b->TrueName());
	for(const Conflict &conflict : conflicts)
		if(PairKey(conflict.a, conflict.b) == pk)
			return conflict.days;
	return 0;
}



int GalaxyPolitics::Stability(const Government *gov) const
{
	if(!gov)
		return 100;
	auto it = stability.find(gov->TrueName());
	return it == stability.end() ? 100 : it->second;
}



int GalaxyPolitics::Unrest(const Planet *planet) const
{
	if(!planet)
		return 0;
	const System *system = planet->GetSystem();
	return system ? SystemUnrest(system) : 0;
}



int GalaxyPolitics::SystemUnrest(const System *system) const
{
	if(!system)
		return 0;
	auto it = unrest.find(system->TrueName());
	return it == unrest.end() ? 0 : it->second;
}



bool GalaxyPolitics::Borders(const System *system, const Government *gov) const
{
	if(!system || !gov)
		return false;
	for(const System *neighbor : system->AllLinks())
		if(neighbor && neighbor->GetGovernment() == gov)
			return true;
	return false;
}



bool GalaxyPolitics::Blockaded(const Planet *planet) const
{
	return planet && blockades.count(planet->TrueName());
}



void GalaxyPolitics::AddRelation(const Government *a, const Government *b, double delta)
{
	if(!IsParticipant(a) || !IsParticipant(b))
		return;
	SetRelation(a, b, Relation(a, b) + delta);
}



void GalaxyPolitics::SetRelation(const Government *a, const Government *b, double value)
{
	if(!IsParticipant(a) || !IsParticipant(b) || a == b)
		return;
	const string &pk = PairKey(a->TrueName(), b->TrueName());
	const double clamped = clamp(value, -1., 1.);
	if(clamped == relations[pk])
		return;
	relations[pk] = clamped;
	ApplyToGovernments();

	const string prefix = "[Galactic] ";
	const string names = a->DisplayName() + " and " + b->DisplayName();
	if(clamped <= WAR_THRESHOLD)
		RecordEvent(prefix + names + " are now at war.");
	else if(clamped <= HOSTILE_THRESHOLD)
		RecordEvent(prefix + names + " are now hostile.");
	else if(clamped >= ALLIED_THRESHOLD)
		RecordEvent(prefix + names + " have become allies.");
	else
		RecordEvent(prefix + names + " are now at peace.");
}



void GalaxyPolitics::DeclareWar(const Government *a, const Government *b)
{
	if(!IsParticipant(a) || !IsParticipant(b))
		return;
	if(ConflictDays(a, b) > 0 || AtWar(a, b))
		return;
	// A war is a very low relationship; saying so out loud is what makes the
	// change legible rather than arbitrary.
	SetRelation(a, b, WAR_THRESHOLD - 0.1);
}



void GalaxyPolitics::MakePeace(const Government *a, const Government *b)
{
	if(!IsParticipant(a) || !IsParticipant(b))
		return;
	const string &pk = PairKey(a->TrueName(), b->TrueName());
	const double base = baselines.count(pk) ? baselines[pk] : 0.;
	SetRelation(a, b, base);
	RecordEvent("[Galactic] " + a->DisplayName() + " and " + b->DisplayName()
		+ " have signed a ceasefire.");
}



void GalaxyPolitics::AddStability(const Government *gov, int delta)
{
	if(!IsParticipant(gov))
		return;
	const string &name = gov->TrueName();
	stability[name] = clamp(stability[name] + delta, 0, 100);
}



void GalaxyPolitics::AddUnrest(const Planet *planet, int delta)
{
	if(!planet)
		return;
	if(const System *system = planet->GetSystem())
		AddSystemUnrest(system, delta);
	else
	{
		const string &name = planet->TrueName();
		unrest[name] = clamp(unrest[name] + delta, 0, 100);
	}
}



void GalaxyPolitics::AddSystemUnrest(const System *system, int delta)
{
	if(!system)
		return;
	const string &name = system->TrueName();
	unrest[name] = clamp(unrest[name] + delta, 0, 100);
}



void GalaxyPolitics::SetBlockade(const Planet *planet, bool blockaded)
{
	if(!planet)
		return;
	const string &name = planet->TrueName();
	if(blockaded)
		blockades.insert(name);
	else
		blockades.erase(name);
}



void GalaxyPolitics::RecordEvent(const string &text)
{
	history.push_back(text);
}



void GalaxyPolitics::ApplyToGovernments()
{
	for(size_t i = 0; i < factions.size(); ++i)
		for(size_t j = i + 1; j < factions.size(); ++j)
		{
			Set<Government> &governments = GameData::MutableGovernments();
			Government *a = governments.Find(factions[i]);
			Government *b = governments.Find(factions[j]);
			if(!a || !b)
				continue;
			const string &pk = PairKey(factions[i], factions[j]);
			const double value = relations.count(pk) ? relations[pk]
				: (baselines.count(pk) ? baselines[pk] : 0.);
			a->SetAttitudeToward(b, value);
			b->SetAttitudeToward(a, value);
		}
}



void GalaxyPolitics::Step(int day)
{
	if(day <= lastDay)
		return;
	lastDay = day;

	// Relationships drift back toward their declared baseline unless a conflict
	// pins them. The step has no random inputs at all, so a given date and roster
	// always produce the same outcome.
	for(size_t i = 0; i < factions.size(); ++i)
		for(size_t j = i + 1; j < factions.size(); ++j)
		{
			const string &a = factions[i];
			const string &b = factions[j];
			const string &pk = PairKey(a, b);
			const bool wasWar = Status(GameData::Governments().Find(a),
				GameData::Governments().Find(b)) == DiplomaticStatus::War;

			double &value = relations[pk];
			const double base = baselines.count(pk) ? baselines[pk] : 0.;
			if(wasWar)
				value = max(-1., value - WAR_GRIND_PER_DAY);
			else if(value < base)
				value = min(base, value + DRIFT_PER_DAY);
			else if(value > base)
				value = max(base, value - DRIFT_PER_DAY);

			const bool isWar = value <= WAR_THRESHOLD;
			if(isWar)
			{
				Conflict *existing = nullptr;
				for(Conflict &conflict : conflicts)
					if(PairKey(conflict.a, conflict.b) == pk)
					{
						existing = &conflict;
						break;
					}
				if(existing)
					++existing->days;
				else
				{
					Conflict created;
					created.a = a;
					created.b = b;
					created.days = 1;
					conflicts.push_back(created);
					RecordEvent("[Galactic] " + a + " and " + b + " are at war.");
				}
			}
			else
			{
				for(size_t k = 0; k < conflicts.size(); )
				{
					if(PairKey(conflicts[k].a, conflicts[k].b) == pk)
						conflicts.erase(conflicts.begin() + k);
					else
						++k;
				}
			}
		}

	// Wars cost stability; peacetime restores it.
	for(const string &name : factions)
	{
		Government *gov = GameData::MutableGovernments().Find(name);
		if(!gov)
			continue;
		int &value = stability[name];
		const bool atWar = any_of(conflicts.begin(), conflicts.end(),
			[&](const Conflict &c) { return c.a == name || c.b == name; });
		value = clamp(value + (atWar ? -STABILITY_WAR_COST : 1), 0, 100);
	}

	// Unrest: contested systems drift toward a pressure target. War and blockade
	// are the only things that raise it, so unrest is always traceable.
	set<string> blockadedSystems;
	for(const string &name : blockades)
	{
		const Planet *planet = GameData::Planets().Find(name);
		if(planet && planet->GetSystem())
			blockadedSystems.insert(planet->GetSystem()->TrueName());
	}
	for(auto &it : GameData::MutableSystems())
	{
		System &system = it.second;
		const Government *controller = system.GetGovernment();
		if(!controller || !IsParticipant(controller))
			continue;
		const bool atWar = any_of(conflicts.begin(), conflicts.end(),
			[&](const Conflict &c)
			{ return c.a == controller->TrueName() || c.b == controller->TrueName(); });
		int target = 0;
		if(atWar)
			target += UNREST_WAR_PRESSURE;
		if(blockadedSystems.count(system.TrueName()))
			target += UNREST_BLOCKADE_PRESSURE;
		int &value = unrest[system.TrueName()];
		if(value < target)
			value = min(target, value + UNREST_RISE_PER_DAY);
		else if(value > target)
			value = max(target, value - UNREST_FALL_PER_DAY);
	}

	// Territory: at most one transfer per day, so a conquest is always a legible
	// event rather than a cascade. Every gate must hold for the same pair.
	for(const Conflict &conflict : conflicts)
	{
		Government *a = GameData::MutableGovernments().Find(conflict.a);
		Government *b = GameData::MutableGovernments().Find(conflict.b);
		if(!a || !b)
			continue;
		if(TryTransfer(b, a) || TryTransfer(a, b))
			break;
	}

	ApplyToGovernments();
}



bool GalaxyPolitics::TryTransfer(const Government *defender, const Government *attacker)
{
	if(Stability(defender) > DEFENDER_STABILITY_MAX)
		return false;
	if(Stability(attacker) < ATTACKER_STABILITY_MIN)
		return false;
	// Systems are visited in name order, so the choice of which world falls is
	// deterministic and reproducible.
	for(auto &it : GameData::MutableSystems())
	{
		System &system = it.second;
		if(system.GetGovernment() != defender)
			continue;
		if(SystemUnrest(&system) < UNREST_NEEDED)
			continue;
		if(!Borders(&system, attacker))
			continue;
		TransferSystem(&system, attacker);
		return true;
	}
	return false;
}



void GalaxyPolitics::TransferSystem(System *system, const Government *newGovernment)
{
	if(!system || !newGovernment)
		return;
	const Government *previous = system->GetGovernment();
	const string &key = system->TrueName();
	territory[key] = newGovernment->TrueName();
	system->SetGovernment(newGovernment);
	RecordEvent("[Galactic] " + key + " has fallen to " + newGovernment->DisplayName()
		+ ", taken from " + (previous ? previous->DisplayName() : string("no one")) + ".");
	Messages::Add({"[Galactic] " + key + " is now controlled by "
		+ newGovernment->DisplayName() + ".", GameData::MessageCategories().Get("high")});
}



void GalaxyPolitics::ApplyTerritory()
{
	for(const auto &it : territory)
	{
		System *system = GameData::MutableSystems().Find(it.first);
		Government *gov = GameData::MutableGovernments().Find(it.second);
		if(system && gov)
			system->SetGovernment(gov);
	}
}



void GalaxyPolitics::CaptureSystemBaselines()
{
	if(!systemBaselines.empty())
		return;
	for(const auto &it : GameData::Systems())
	{
		const Government *gov = it.second.GetGovernment();
		systemBaselines[it.first] = gov ? gov->TrueName() : string();
	}
}



void GalaxyPolitics::RestoreSystemBaselines()
{
	for(const auto &it : systemBaselines)
	{
		System *system = GameData::MutableSystems().Find(it.first);
		if(!system)
			continue;
		if(it.second.empty())
			system->SetGovernment(nullptr);
		else
		{
			Government *gov = GameData::MutableGovernments().Find(it.second);
			if(gov)
				system->SetGovernment(gov);
		}
	}
}
