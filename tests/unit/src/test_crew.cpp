/* test_crew.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "es-test.hpp"

#include "../../../source/Crew.h"
#include "../../../source/PlayerInfo.h"

#include "datanode-factory.h"

#include <cmath>

using namespace std;



namespace { // test namespace

// #region unit tests
SCENARIO( "Crew department names round-trip", "[Crew][Parse]" ) {
	for(const CrewRole role : CrewRoles())
	{
		const char *name = CrewRoleName(role);
		REQUIRE( name );
		REQUIRE( *name );
		REQUIRE( CrewRoleFromString(name) == role );
	}
	// An unknown department falls back to Operations rather than failing.
	REQUIRE( CrewRoleFromString("Cook") == CrewRole::Operations );
	REQUIRE( string(CrewRoleName(CrewRole::Medical)) == "Medical" );
	REQUIRE( CrewRoles().size() == 6 );
}



SCENARIO( "A crew member loads from its save node", "[Crew][Save]" ) {
	CrewMember member;
	member.Load(AsDataNode(
		"member\n"
		"\tid \"crew-7\"\n"
		"\tname \"Isaac\"\n"
		"\trole \"Science\"\n"
		"\tskill 5\n"
		"\texperience 40\n"
		"\tassignment \"flagship\"\n"
		"\tinjured 1\n"
		"\t\"injury days\" 3\n"
		"\tmorale 65\n"));
	REQUIRE( member.id == "crew-7" );
	REQUIRE( member.name == "Isaac" );
	REQUIRE( member.role == CrewRole::Science );
	REQUIRE( member.skill == 5 );
	REQUIRE( member.experience == 40 );
	REQUIRE( member.assignment == "flagship" );
	REQUIRE( member.injured );
	REQUIRE( member.injuryDays == 3 );
	REQUIRE( member.morale == 65 );
	// Injured crew are unavailable.
	REQUIRE( !member.IsAvailable() );
	member.injuryDays = 0;
	REQUIRE( member.IsAvailable() );
}



SCENARIO( "Crew ids are unique and stable", "[Crew]" ) {
	// Two generated members must never share an id.
	const CrewMember a = CreateCrewMember(4, CrewRole::Security);
	const CrewMember b = CreateCrewMember(5, CrewRole::Security);
	REQUIRE( a.id != b.id );
	REQUIRE( a.id == "crew-4" );
	REQUIRE( !a.name.empty() );
	REQUIRE( a.skill == 1 );
}



SCENARIO( "CrewCount ignores the injured", "[Crew]" ) {
	list<CrewMember> roster;
	CrewMember science = CreateCrewMember(1, CrewRole::Science);
	CrewMember hurt = CreateCrewMember(2, CrewRole::Science);
	hurt.injured = true;
	hurt.injuryDays = 2;
	roster.push_back(science);
	roster.push_back(hurt);
	REQUIRE( CrewCount(roster, CrewRole::Science) == 1 );
	REQUIRE( CrewCount(roster, CrewRole::Medical) == 0 );
}



SCENARIO( "The roster exposes department conditions", "[Crew]" ) {
	PlayerInfo player;
	// Derived conditions exist only once registered; a PlayerInfo built without
	// loading a save has none.
	player.UpdateDerivedConditions();
	REQUIRE( player.Crew().empty() );
	REQUIRE( player.CrewInRole(CrewRole::Science) == 0 );
	REQUIRE( player.Conditions().Get("crew science") == 0 );
	REQUIRE( player.Conditions().Get("crew total") == 0 );

	REQUIRE( player.HireCrew(CrewRole::Science) );
	REQUIRE( player.Crew().size() == 1 );
	REQUIRE( player.CrewInRole(CrewRole::Science) == 1 );
	REQUIRE( player.CrewInRole(CrewRole::Medical) == 0 );
	REQUIRE( player.Conditions().Get("crew science") == 1 );
	REQUIRE( player.Conditions().Get("crew total") == 1 );

	// Assignment and dismissal address the member by its stable id.
	const string id = player.Crew().front().id;
	player.AssignCrew(id, "flagship");
	REQUIRE( player.Crew().front().assignment == "flagship" );
	REQUIRE( player.FindCrew(id) != nullptr );
	REQUIRE( player.FindCrew("crew-999") == nullptr );
	REQUIRE( player.DismissCrew(id) );
	REQUIRE( player.Crew().empty() );
	REQUIRE( !player.DismissCrew(id) );
}



SCENARIO( "Hiring is capped so the roster stays readable", "[Crew]" ) {
	PlayerInfo player;
	for(int i = 0; i < 20; ++i)
		player.HireCrew(CrewRole::Engineering);
	REQUIRE( player.Crew().size() == 12 );
}



SCENARIO( "Department payoff scales with heads and skill and is capped", "[Crew][Stage2]" ) {
	list<CrewMember> roster;
	REQUIRE( ComputeCrewPerformance(roster).security == 0 );

	// One fit officer of skill 1 is worth 8 + 4 = 12%.
	CrewMember guard = CreateCrewMember(1, CrewRole::Security);
	guard.skill = 1;
	roster.push_back(guard);
	CrewPerformance performance = ComputeCrewPerformance(roster);
	REQUIRE( performance.security == 12 );
	REQUIRE( performance.Get(CrewRole::Security) == 12 );
	REQUIRE( performance.medical == 0 );

	// Skill matters: a veteran of skill 4 is worth 8 + 16 = 24%.
	roster.front().skill = 4;
	REQUIRE( ComputeCrewPerformance(roster).security == 24 );

	// Injured crew do not contribute until they recover.
	roster.front().injured = true;
	roster.front().injuryDays = 3;
	REQUIRE( ComputeCrewPerformance(roster).security == 0 );
	roster.front().injured = false;
	roster.front().injuryDays = 0;

	// Two officers average out at 36%.
	CrewMember more = CreateCrewMember(2, CrewRole::Security);
	more.skill = 5;
	roster.push_back(more);
	REQUIRE( ComputeCrewPerformance(roster).security == 36 );

	// The cap keeps a full roster from trivialising a system.
	CrewMember third = CreateCrewMember(3, CrewRole::Security);
	third.skill = 5;
	roster.push_back(third);
	REQUIRE( ComputeCrewPerformance(roster).security == 40 );
}



SCENARIO( "Crew modifiers are derived from the payoff", "[Crew][Stage2]" ) {
	CrewPerformance performance;
	performance.command = 20;
	performance.operations = 10;
	performance.engineering = 5;
	performance.security = 25;
	const CrewModifiers modifiers = ComputeCrewModifiers(performance);
	REQUIRE( fabs(modifiers.turn - 1.2 ) < 1e-9 );
	REQUIRE( fabs(modifiers.acceleration - 1.1 ) < 1e-9 );
	REQUIRE( fabs(modifiers.repair - 1.05 ) < 1e-9 );
	REQUIRE( fabs(modifiers.boarding - 1.25 ) < 1e-9 );
	// An empty roster leaves every multiplier at 1.
	const CrewModifiers none = ComputeCrewModifiers(CrewPerformance());
	REQUIRE( none.turn == 1. );
	REQUIRE( none.boarding == 1. );
}



SCENARIO( "Fatigue and death persist through the save", "[Crew][Save][Stage2]" ) {
	CrewMember member;
	member.Load(AsDataNode(
		"member\n"
		"	id \"crew-3\"\n"
		"	name \"Ty Finn\"\n"
		"	role \"Medical\"\n"
		"	fatigue 80\n"
		"	alive 0\n"));
	REQUIRE( member.fatigue == 80 );
	REQUIRE( !member.alive );
	REQUIRE( !member.IsAvailable() );

	DataWriter out;
	member.Save(out);
	const string text = out.SaveToString();
	REQUIRE( text.find("fatigue 80") != string::npos );
	REQUIRE( text.find("alive 0") != string::npos );
}



SCENARIO( "The roster exposes its mechanical payoff as conditions", "[Crew][Stage2]" ) {
	PlayerInfo player;
	player.UpdateDerivedConditions();
	REQUIRE( player.Conditions().Get("crew security effect") == 0 );
	REQUIRE( player.Conditions().Get("crew lost") == 0 );

	// A recruited security officer immediately raises the boarding bonus.
	REQUIRE( player.HireCrew(CrewRole::Security) );
	const int bonus = player.CrewEffects().security;
	REQUIRE( bonus > 0 );
	REQUIRE( player.Conditions().Get("crew security effect") == bonus );

	// Losing that officer removes the bonus again.
	const string id = player.Crew().front().id;
	player.DismissCrew(id);
	REQUIRE( player.CrewEffects().security == 0 );
	REQUIRE( player.Conditions().Get("crew security effect") == 0 );
}



SCENARIO( "A medical officer shortens recovery", "[Crew][Stage2]" ) {
	PlayerInfo player;
	REQUIRE( player.HireCrew(CrewRole::Science) );
	REQUIRE( player.HireCrew(CrewRole::Medical) );
	const string hurtId = player.Crew().front().id;
	CrewMember *hurt = player.FindCrew(hurtId);
	REQUIRE( hurt != nullptr );
	hurt->assignment = "flagship";
	hurt->injured = true;
	hurt->injuryDays = 5;
	CrewMember *doctor = player.FindCrew(player.Crew().back().id);
	doctor->assignment = "flagship";
	player.RefreshCrewEffects();

	const int before = player.FindCrew(hurtId)->injuryDays;
	player.StepCrew();
	REQUIRE( player.FindCrew(hurtId)->injuryDays < before - 1 );

	// Without a medical officer the same injury heals more slowly.
	PlayerInfo solo;
	REQUIRE( solo.HireCrew(CrewRole::Science) );
	const string aloneId = solo.Crew().front().id;
	CrewMember *alone = solo.FindCrew(aloneId);
	alone->assignment = "flagship";
	alone->injured = true;
	alone->injuryDays = 5;
	solo.RefreshCrewEffects();
	solo.StepCrew();
	REQUIRE( solo.FindCrew(aloneId)->injuryDays == 4 );
}

SCENARIO( "Relations persist and stay symmetric", "[Crew][Stage2]" ) {
	CrewMember member;
	member.Load(AsDataNode(
		"member\n"
		"\tid \"crew-1\"\n"
		"\tname \"Isaac\"\n"
		"\taffinity \"crew-2\" 45\n"));
	REQUIRE( member.AffinityToward("crew-2") == 45 );
	// No recorded opinion reads as neutral rather than as an error.
	REQUIRE( member.AffinityToward("crew-9") == 0 );

	DataWriter out;
	member.Save(out);
	REQUIRE( out.SaveToString().find("affinity crew-2 45") != string::npos );

	PlayerInfo player;
	REQUIRE( player.HireCrew(CrewRole::Science) );
	REQUIRE( player.HireCrew(CrewRole::Medical) );
	CrewMember *first = player.FindCrew(player.Crew().front().id);
	CrewMember *second = player.FindCrew(player.Crew().back().id);
	player.AdjustAffinity(first->id, second->id, 70);
	REQUIRE( first->AffinityToward(second->id) == 70 );
	REQUIRE( second->AffinityToward(first->id) == 70 );
	// Clamped at both ends, and a self-reference is refused outright.
	player.AdjustAffinity(first->id, second->id, 999);
	REQUIRE( first->AffinityToward(second->id) == 100 );
	player.AdjustAffinity(first->id, first->id, 50);
	REQUIRE( first->AffinityToward(first->id) == 0 );
}



SCENARIO( "Officers posted together grow close", "[Crew][Stage2]" ) {
	PlayerInfo player;
	REQUIRE( player.HireCrew(CrewRole::Command) );
	REQUIRE( player.HireCrew(CrewRole::Operations) );
	CrewMember *a = player.FindCrew(player.Crew().front().id);
	CrewMember *b = player.FindCrew(player.Crew().back().id);
	a->assignment = "flagship";
	b->assignment = "flagship";
	a->SetAffinity(b->id, 58);
	b->SetAffinity(a->id, 58);

	// One day of shared service is worth one point; no randomness involved.
	player.DevelopCrewRelationships();
	REQUIRE( a->AffinityToward(b->id) == 59 );
	REQUIRE( CrewFriendCount(player.Crew()) == 0 );

	player.DevelopCrewRelationships();
	REQUIRE( a->AffinityToward(b->id) == 60 );
	REQUIRE( CrewFriendCount(player.Crew()) == 1 );

	// An officer who serves elsewhere is unaffected.
	REQUIRE( player.HireCrew(CrewRole::Security) );
	CrewMember *elsewhere = player.FindCrew(player.Crew().back().id);
	REQUIRE( a->AffinityToward(elsewhere->id) == 0 );
}



SCENARIO( "Bonds and rivalries are exposed as conditions", "[Crew][Stage2]" ) {
	PlayerInfo player;
	player.UpdateDerivedConditions();
	REQUIRE( player.HireCrew(CrewRole::Command) );
	REQUIRE( player.HireCrew(CrewRole::Operations) );
	CrewMember *a = player.FindCrew(player.Crew().front().id);
	CrewMember *b = player.FindCrew(player.Crew().back().id);

	player.AdjustAffinity(a->id, b->id, 65);
	REQUIRE( player.Conditions().Get("crew bonds") == 1 );
	REQUIRE( player.Conditions().Get("crew rivalries") == 0 );

	// A bitter falling-out flips the pair from bonded to rival.
	player.AdjustAffinity(a->id, b->id, -130);
	REQUIRE( CrewFriendCount(player.Crew()) == 0 );
	REQUIRE( CrewRivalCount(player.Crew()) == 1 );
	REQUIRE( player.Conditions().Get("crew bonds") == 0 );
	REQUIRE( player.Conditions().Get("crew rivalries") == 1 );
}



SCENARIO( "Relations to dismissed officers are cleaned up", "[Crew][Stage2]" ) {
	PlayerInfo player;
	REQUIRE( player.HireCrew(CrewRole::Command) );
	REQUIRE( player.HireCrew(CrewRole::Operations) );
	CrewMember *a = player.FindCrew(player.Crew().front().id);
	const string gone = player.Crew().back().id;
	player.AdjustAffinity(a->id, gone, 65);
	REQUIRE( a->AffinityToward(gone) == 65 );

	REQUIRE( player.DismissCrew(gone) );
	player.NormalizeCrewRelationships();
	REQUIRE( a->AffinityToward(gone) == 0 );
	// A pair that disagrees is reconciled rather than trusted to one side.
	REQUIRE( player.HireCrew(CrewRole::Engineering) );
	CrewMember *c = player.FindCrew(player.Crew().back().id);
	a->SetAffinity(c->id, 80);
	c->SetAffinity(a->id, 40);
	player.NormalizeCrewRelationships();
	REQUIRE( a->AffinityToward(c->id) == 60 );
	REQUIRE( c->AffinityToward(a->id) == 60 );
}



SCENARIO( "Losing an officer grieves only those who were close", "[Crew][Stage2]" ) {
	PlayerInfo player;
	REQUIRE( player.HireCrew(CrewRole::Command) );
	REQUIRE( player.HireCrew(CrewRole::Medical) );
	REQUIRE( player.HireCrew(CrewRole::Security) );
	vector<string> ids;
	for(const CrewMember &member : player.Crew())
		ids.push_back(member.id);
	CrewMember *close = player.FindCrew(ids[0]);
	CrewMember *dying = player.FindCrew(ids[1]);
	CrewMember *stranger = player.FindCrew(ids[2]);
	player.AdjustAffinity(dying->id, close->id, 80);
	close->morale = 90;
	stranger->morale = 90;

	player.IncurGrief(*dying);
	REQUIRE( close->morale == 65 );
	// Nobody recorded a bond with the stranger, so they are unmoved.
	REQUIRE( stranger->morale == 90 );
}



SCENARIO( "Science staff shorten investigations", "[Crew][Stage2]" ) {
	PlayerInfo player;
	REQUIRE( EvidenceYield(player) == 1 );

	// One recruited science officer is worth 12% and buys no extra samples yet.
	REQUIRE( player.HireCrew(CrewRole::Science) );
	REQUIRE( player.CrewEffects().science >= 12 );
	REQUIRE( EvidenceYield(player) == 1 );

	// A veteran team reaches 25% and starts producing extra evidence per action.
	for(int i = 0; i < 8 && player.CrewEffects().science < 25; ++i)
		REQUIRE( player.HireCrew(CrewRole::Science) );
	INFO("science effect: " << player.CrewEffects().science);
	if(player.CrewEffects().science >= 25)
	{
		REQUIRE( EvidenceYield(player) >= 2 );
		// Capped, so a full roster cannot trivialize an investigation.
		REQUIRE( EvidenceYield(player) <= 4 );
	}
}



// #endregion unit tests

} // namespace
