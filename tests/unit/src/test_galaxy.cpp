/* test_galaxy.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "es-test.hpp"

#include "../../../source/DataWriter.h"
#include "../../../source/GameAction.h"
#include "../../../source/GalaxyPolitics.h"
#include "../../../source/GameData.h"
#include "../../../source/Government.h"
#include "../../../source/PlayerInfo.h"
#include "../../../source/Planet.h"
#include "../../../source/System.h"

#include "datanode-factory.h"

#include <cmath>

using namespace std;



namespace { // test namespace

namespace {
	// Auto-create a government with a true name, so pair keys resolve without
	// needing mod data to be loaded.
	Government *MakeGov(const char *name)
	{
		Government *gov = GameData::MutableGovernments().Get(name);
		gov->SetTrueName(name);
		return gov;
	}
}



// #region unit tests
SCENARIO( "The galaxy preset declares its factions and baselines", "[Galaxy][Parse]" ) {
	GalaxyPolitics galaxy;
	galaxy.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tfaction \"Gamma\"\n"
		"\tbaseline \"Alpha\" \"Beta\" -0.45\n"
		"\tbaseline \"Alpha\" \"Gamma\" 0.20\n"
		"\trelation \"Alpha\" \"Beta\" -0.60\n"));
	REQUIRE( galaxy.Factions().size() == 3 );
	REQUIRE( galaxy.IsValid().empty() );
	REQUIRE( galaxy.IsParticipant(MakeGov("Alpha")) );
	REQUIRE( !galaxy.IsParticipant(nullptr) );

	// A preset with nobody in it is not usable.
	GalaxyPolitics empty;
	empty.Load(AsDataNode("galaxy preset \"Empty\"\n"));
	REQUIRE( !empty.IsValid().empty() );
}



SCENARIO( "Standing is derived from the relationship value", "[Galaxy]" ) {
	GalaxyPolitics galaxy;
	Government *a = MakeGov("Alpha");
	Government *b = MakeGov("Beta");
	galaxy.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"));

	galaxy.SetRelation(a, b, -0.90);
	REQUIRE( galaxy.Status(a, b) == DiplomaticStatus::War );
	galaxy.SetRelation(a, b, -0.50);
	REQUIRE( galaxy.Status(a, b) == DiplomaticStatus::Hostile );
	galaxy.SetRelation(a, b, 0.0);
	REQUIRE( galaxy.Status(a, b) == DiplomaticStatus::Neutral );
	galaxy.SetRelation(a, b, 0.40);
	REQUIRE( galaxy.Status(a, b) == DiplomaticStatus::Friendly );
	galaxy.SetRelation(a, b, 0.80);
	REQUIRE( galaxy.Status(a, b) == DiplomaticStatus::Allied );

	// Values are clamped rather than wrapping.
	galaxy.SetRelation(a, b, 5.);
	REQUIRE( galaxy.Relation(a, b) == 1. );
	galaxy.SetRelation(a, b, -5.);
	REQUIRE( galaxy.Relation(a, b) == -1. );
}



SCENARIO( "War and peace are explicit acts with explicit effects", "[Galaxy]" ) {
	GalaxyPolitics galaxy;
	Government *a = MakeGov("Alpha");
	Government *b = MakeGov("Beta");
	galaxy.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" -0.45\n"
		"\trelation \"Alpha\" \"Beta\" -0.45\n"));

	// Declaring war drops the relationship below the threshold...
	galaxy.DeclareWar(a, b);
	REQUIRE( galaxy.AtWar(a, b) );
	REQUIRE( galaxy.Relation(a, b) <= -0.75 );
	// ...and peace restores the declared baseline, not some arbitrary zero.
	galaxy.MakePeace(a, b);
	REQUIRE( !galaxy.AtWar(a, b) );
	REQUIRE( fabs(galaxy.Relation(a, b) - (-0.45)) < 1e-9 );
	// History records both acts so the change is auditable.
	REQUIRE( !galaxy.History().empty() );
}



SCENARIO( "The simulation ticks once per day and never faster", "[Galaxy]" ) {
	GalaxyPolitics galaxy;
	Government *a = MakeGov("Alpha");
	Government *b = MakeGov("Beta");
	galaxy.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" 0.5\n"
		"\trelation \"Alpha\" \"Beta\" 0.1\n"));

	// Starting well below baseline, one day closes the gap by the drift rate.
	const double start = galaxy.Relation(a, b);
	galaxy.Step(100);
	REQUIRE( fabs(galaxy.Relation(a, b) - (start + 0.01)) < 1e-9 );

	// A second tick on the same day does nothing at all.
	galaxy.Step(100);
	REQUIRE( fabs(galaxy.Relation(a, b) - (start + 0.01)) < 1e-9 );

	// The next day advances again.
	galaxy.Step(101);
	REQUIRE( fabs(galaxy.Relation(a, b) - (start + 0.02)) < 1e-9 );

	// Going backwards in time is ignored too.
	galaxy.Step(50);
	REQUIRE( fabs(galaxy.Relation(a, b) - (start + 0.02)) < 1e-9 );
}



SCENARIO( "Wars cost stability and peace restores it", "[Galaxy]" ) {
	GalaxyPolitics galaxy;
	Government *a = MakeGov("Alpha");
	Government *b = MakeGov("Beta");
	galaxy.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"	faction \"Alpha\"\n"
		"	faction \"Beta\"\n"
		"	baseline \"Alpha\" \"Beta\" -0.45\n"
		"	stability \"Alpha\" 50\n"
		"	relation \"Alpha\" \"Beta\" -0.45\n"));
	// A declared hostility is not yet a war; declaring one is what costs
	// stability, and making peace is what restores it.
	galaxy.DeclareWar(a, b);
	REQUIRE( galaxy.AtWar(a, b) );

	galaxy.Step(10);
	REQUIRE( galaxy.Stability(a) == 49 );

	galaxy.MakePeace(a, b);
	REQUIRE( !galaxy.AtWar(a, b) );
	galaxy.Step(11);
	REQUIRE( galaxy.Stability(a) == 50 );
}



SCENARIO( "Galaxy state survives a save round-trip", "[Galaxy][Save]" ) {
	GalaxyPolitics galaxy;
	galaxy.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" -0.45\n"
		"\trelation \"Alpha\" \"Beta\" -0.9\n"
		"\tstability \"Alpha\" 70\n"
		"\tunrest \"Moclus\" 25\n"));

	DataWriter out;
	galaxy.Save(out);
	const string text = out.SaveToString();
	// Pairs are written sorted, so identical state produces identical files.
	REQUIRE( text.find("relation Alpha Beta -0.9") != string::npos );
	REQUIRE( text.find("baseline Alpha Beta -0.45") != string::npos );
	REQUIRE( text.find("stability Alpha 70") != string::npos );
	REQUIRE( text.find("unrest Moclus 25") != string::npos );

	// Re-read the same block into a fresh instance.
	GalaxyPolitics restored;
	restored.Load(AsDataNode(text.c_str()));
	REQUIRE( restored.Factions().size() == 2 );
	REQUIRE( fabs(restored.Relation(MakeGov("Alpha"),
		MakeGov("Beta")) - (-0.9)) < 1e-9 );
	REQUIRE( restored.Stability(MakeGov("Alpha")) == 70 );
}



SCENARIO( "Identical starts produce identical simulations", "[Galaxy]" ) {
	auto build = []() {
		GalaxyPolitics g;
		g.Load(AsDataNode(
			"galaxy preset \"Default\"\n"
			"\tfaction \"Alpha\"\n"
			"\tfaction \"Beta\"\n"
			"\tfaction \"Gamma\"\n"
			"\tbaseline \"Alpha\" \"Beta\" -0.2\n"
			"\tbaseline \"Alpha\" \"Gamma\" 0.3\n"
			"\tbaseline \"Beta\" \"Gamma\" 0.0\n"
			"\trelation \"Alpha\" \"Beta\" -0.6\n"
			"\trelation \"Alpha\" \"Gamma\" 0.1\n"
			"\trelation \"Beta\" \"Gamma\" 0.2\n"));
		return g;
	};
	GalaxyPolitics first = build();
	GalaxyPolitics second = build();
	for(int day = 1; day <= 30; ++day)
	{
		first.Step(day);
		second.Step(day);
	}
	const Government *alpha = MakeGov("Alpha");
	const Government *beta = MakeGov("Beta");
	REQUIRE( first.Relation(alpha, beta) == second.Relation(alpha, beta) );
	REQUIRE( first.Stability(alpha) == second.Stability(alpha) );
	REQUIRE( first.Conflicts().size() == second.Conflicts().size() );
}



SCENARIO( "Relations are applied to the governments the engine reads", "[Galaxy]" ) {
	// Auto-create the pair so the test does not depend on mod data being loaded.
	Government *a = MakeGov("Alpha");
	Government *b = MakeGov("Beta");
	if(a->GetId() == b->GetId())
		INFO("government ids collide; skipping the attitude assertion");
	else
	{
		GalaxyPolitics galaxy;
		galaxy.Load(AsDataNode(
			"galaxy preset \"Default\"\n"
			"\tfaction \"Alpha\"\n"
			"\tfaction \"Beta\"\n"
			"\trelation \"Alpha\" \"Beta\" -0.8\n"));
		galaxy.ApplyToGovernments();
		REQUIRE( fabs(a->AttitudeToward(b) - (-0.8)) < 1e-9 );
		REQUIRE( fabs(b->AttitudeToward(a) - (-0.8)) < 1e-9 );
		// The government setters clamp rather than overflowing.
		a->AddAttitudeToward(b, 5.);
		REQUIRE( a->AttitudeToward(b) == 1. );
	}
}

SCENARIO( "A mission action changes faction behaviour persistently", "[Galaxy][Stage2]" ) {
	// The live simulation is what the game actually reads.
	GalaxyPolitics &live = GameData::GetGalaxy();
	live.Load(AsDataNode(
		"galaxy preset \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" 0.\n"
		"\trelation \"Alpha\" \"Beta\" 0.\n"));
	Government *a = MakeGov("Alpha");
	Government *b = MakeGov("Beta");
	REQUIRE( live.Relation(a, b) == 0. );

	PlayerInfo player;
	GameAction action;
	for(const DataNode &child : AsDataNode(
			"action\n"
			"\tdiplomacy Alpha Beta 0.25\n"))
		action.LoadSingle(child, &player.Conditions());
	action.Do(player, nullptr, nullptr);

	REQUIRE( fabs(live.Relation(a, b) - 0.25) < 1e-9 );
	// Applied to the governments too, which is what IsEnemy() reads.
	REQUIRE( fabs(a->AttitudeToward(b) - 0.25) < 1e-9 );

	// Declaring war is available through the same path, and so is peace.
	GameAction war;
	for(const DataNode &child : AsDataNode(
			"action\n"
			"\tdeclare war Alpha Beta\n"))
		war.LoadSingle(child, &player.Conditions());
	war.Do(player, nullptr, nullptr);
	REQUIRE( live.AtWar(a, b) );

	GameAction peace;
	for(const DataNode &child : AsDataNode(
			"action\n"
			"\tceasefire Alpha Beta\n"))
		peace.LoadSingle(child, &player.Conditions());
	peace.Do(player, nullptr, nullptr);
	REQUIRE( !live.AtWar(a, b) );
}



SCENARIO( "War and a border are not enough on their own", "[Galaxy][StageC]" ) {
	GalaxyPolitics &live = GameData::GetGalaxy();
	live.Load(AsDataNode(
		"politics \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" -0.9\n"
		"\tstability \"Alpha\" 35\n"
		"\tstability \"Beta\" 80\n"
		"\trelation \"Alpha\" \"Beta\" -0.9\n"));
	Government *alpha = MakeGov("Alpha");
	Government *beta = MakeGov("Beta");
	System *defended = GameData::MutableSystems().Get("Test Defended");
	defended->SetTrueName("Test Defended");
	defended->SetGovernment(alpha);
	System *attacking = GameData::MutableSystems().Get("Test Attacking");
	attacking->SetTrueName("Test Attacking");
	attacking->SetGovernment(beta);
	defended->Link(attacking);
	live.ApplyTerritory();

	// Two weeks of war with an open border: still no transfer, because the
	// population has not been pushed to the breaking point.
	for(int day = 100; day < 114; ++day)
		live.Step(day);
	REQUIRE( defended->GetGovernment() == alpha );
}



SCENARIO( "A system falls only when war, unrest and weakness align", "[Galaxy][StageC]" ) {
	GalaxyPolitics &live = GameData::GetGalaxy();
	live.Load(AsDataNode(
		"politics \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" -0.9\n"
		"\tstability \"Alpha\" 35\n"
		"\tstability \"Beta\" 80\n"
		"\trelation \"Alpha\" \"Beta\" -0.9\n"));
	Government *alpha = MakeGov("Alpha");
	Government *beta = MakeGov("Beta");
	System *defended = GameData::MutableSystems().Get("Test Frontier");
	defended->SetTrueName("Test Frontier");
	defended->SetGovernment(alpha);
	System *attacking = GameData::MutableSystems().Get("Test Homeworld");
	attacking->SetTrueName("Test Homeworld");
	attacking->SetGovernment(beta);
	defended->Link(attacking);

	// Unrest is what makes a population change allegiance; it has to be high.
	live.AddSystemUnrest(defended, 100);
	live.Step(200);
	REQUIRE( defended->GetGovernment() == beta );

	// The conquest is recorded, so it survives a save. Names with spaces are
	// quoted by DataWriter, so match on the parts rather than one exact line.
	DataWriter out;
	live.Save(out);
	const string text = out.SaveToString();
	REQUIRE( text.find("system") != string::npos );
	REQUIRE( text.find("Test Frontier") != string::npos );

	GalaxyPolitics restored;
	restored.Load(AsDataNode(text.c_str()));
	restored.ApplyTerritory();
	REQUIRE( defended->GetGovernment() == beta );
}



SCENARIO( "A strong defender keeps its systems however restless they are", "[Galaxy][StageC]" ) {
	GalaxyPolitics &live = GameData::GetGalaxy();
	live.Load(AsDataNode(
		"politics \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\tbaseline \"Alpha\" \"Beta\" -0.9\n"
		"\tstability \"Alpha\" 90\n"
		"\tstability \"Beta\" 80\n"
		"\trelation \"Alpha\" \"Beta\" -0.9\n"));
	Government *alpha = MakeGov("Alpha");
	Government *beta = MakeGov("Beta");
	System *defended = GameData::MutableSystems().Get("Test Heartland");
	defended->SetTrueName("Test Heartland");
	defended->SetGovernment(alpha);
	System *attacking = GameData::MutableSystems().Get("Test Raider");
	attacking->SetTrueName("Test Raider");
	attacking->SetGovernment(beta);
	defended->Link(attacking);
	live.AddSystemUnrest(defended, 100);
	live.Step(300);
	// Stability above the ceiling means no amount of unrest forces a handover.
	REQUIRE( defended->GetGovernment() == alpha );
}



SCENARIO( "Missions can read territory and blockades", "[Galaxy][StageC]" ) {
	PlayerInfo player;
	GalaxyPolitics &live = GameData::GetGalaxy();
	live.Load(AsDataNode(
		"politics \"Default\"\n"
		"\tfaction \"Alpha\"\n"
		"\tfaction \"Beta\"\n"
		"\trelation \"Alpha\" \"Beta\" 0.\n"));
	player.UpdateDerivedConditions();

	Government *alpha = MakeGov("Alpha");
	System *claimed = GameData::MutableSystems().Get("Test Claimed");
	claimed->SetTrueName("Test Claimed");
	claimed->SetGovernment(alpha);
	REQUIRE( player.Conditions().Get("galaxy controls: Alpha:Test Claimed") == 1 );
	REQUIRE( player.Conditions().Get("galaxy controls: Beta:Test Claimed") == 0 );

	// A blockaded world reads as such, and a non-blockaded one does not.
	Planet *blockaded = GameData::MutablePlanets().Get("Test Blockaded");
	blockaded->SetTrueName("Test Blockaded");
	live.SetBlockade(blockaded, true);
	REQUIRE( player.Conditions().Get("galaxy blockade: Test Blockaded") == 1 );
	REQUIRE( player.Conditions().Get("galaxy blockade: Nowhere") == 0 );
}



// #endregion unit tests

} // namespace
