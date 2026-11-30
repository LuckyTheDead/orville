/* test_economy.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "es-test.hpp"

// Include only the tested class's header.
#include "../../../source/Economy.h"
#include "../../../source/Government.h"
#include "../../../source/PlayerInfo.h"

// Include the datanode factory for parsing policy blocks.
#include "datanode-factory.h"

using namespace std;

#include <string>



namespace { // test namespace

// #region unit tests
SCENARIO( "EconomyPolicy defaults to MARKET", "[Economy][Defaults]" ) {
	EconomyPolicy policy;
	REQUIRE( policy.Model() == EconomyModel::MARKET );
	REQUIRE( policy.IsMarket() );
	REQUIRE( policy.consumerMarketEnabled );
	REQUIRE( policy.PriceMultiplier() == 1.0 );
	REQUIRE( !policy.necessitiesFree );
	REQUIRE( !policy.shipAcquisitionAllocation );
	REQUIRE( !policy.outfitAcquisitionAllocation );
	REQUIRE( policy.salesEnabled );
	REQUIRE( policy.missionPaymentsPaid );
	REQUIRE( !policy.HasRequisitionCatalog() );
}

SCENARIO( "POST_SCARCITY policy frees necessities but keeps allocation gates", "[Economy][PostScarcity]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"	necessities free\n"
		"	repairs free\n"
		"	fuel free\n"));
	REQUIRE( policy.Model() == EconomyModel::POST_SCARCITY );
	REQUIRE( policy.necessitiesFree );
	REQUIRE( policy.repairsFree );
	REQUIRE( policy.fuelFree );
	// Post-scarcity postings pay no crew salary.
	REQUIRE( policy.AreCrewSalariesFree() );
	// Consumer market remains enabled for non-necessity goods; military
	// allocation is configured separately.
	REQUIRE( policy.consumerMarketEnabled );
	REQUIRE( !policy.shipAcquisitionAllocation );
}

SCENARIO( "Crew salaries can be made explicit", "[Economy][Salary]" ) {
	EconomyPolicy paid;
	paid.Load(AsDataNode("economy \"market\"\n	crew salaries paid\n"));
	REQUIRE( !paid.AreCrewSalariesFree() );

	EconomyPolicy free;
	free.Load(AsDataNode("economy \"central-allocation\"\n	crew salaries free\n"));
	REQUIRE( free.AreCrewSalariesFree() );

	// The default for a plain market economy is to pay salaries.
	EconomyPolicy def;
	def.Load(AsDataNode("economy \"market\""));
	REQUIRE( !def.AreCrewSalariesFree() );
}

SCENARIO( "CENTRAL_ALLOCATION disables consumer markets and sales", "[Economy][CentralAllocation]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"central-allocation\""));
	REQUIRE( policy.Model() == EconomyModel::CENTRAL_ALLOCATION );
	REQUIRE( !policy.consumerMarketEnabled );
	REQUIRE( policy.shipAcquisitionAllocation );
	REQUIRE( policy.outfitAcquisitionAllocation );
	REQUIRE( !policy.salesEnabled );

	Government gov;
	PlayerInfo player;
	REQUIRE( !policy.CanPurchaseShip(player, gov) );
	REQUIRE( !policy.CanPurchaseOutfit(player, gov) );
}

SCENARIO( "MARKET policy allows conventional purchases", "[Economy][Market]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"market\""));
	Government gov;
	PlayerInfo player;
	REQUIRE( policy.CanPurchaseShip(player, gov) );
	REQUIRE( policy.CanPurchaseOutfit(player, gov) );
}

SCENARIO( "STATE_CONTROLLED scales prices", "[Economy][StateControlled]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"state-controlled\"\n"
		"\tprice multiplier 1.25\n"));
	REQUIRE( policy.Model() == EconomyModel::STATE_CONTROLLED );
	REQUIRE( policy.PriceMultiplier() == 1.25 );
	REQUIRE( policy.consumerMarketEnabled );
}

SCENARIO( "BARTER disables credit sales", "[Economy][Barter]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"barter\""));
	REQUIRE( policy.Model() == EconomyModel::BARTER );
	REQUIRE( !policy.consumerMarketEnabled );
	REQUIRE( !policy.salesEnabled );
}

SCENARIO( "Requisition catalog parses entries and requirements", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\tship \"Argosy\"\n"
		"\t\t\trequires\n"
		"\t\t\t\thas \"license: Pilot's\"\n"
		"\t\toutfit \"Hyperdrive\"\n"
		"\t\t\treputation 0.5\n"));
	REQUIRE( policy.HasRequisitionCatalog() );
	REQUIRE( policy.Catalog().size() == 2 );
	REQUIRE( policy.Catalog()[0].name == "Argosy" );
	REQUIRE( policy.Catalog()[0].isShip );
	REQUIRE( policy.Catalog()[1].name == "Hyperdrive" );
	REQUIRE( !policy.Catalog()[1].isShip );
	REQUIRE( policy.Catalog()[1].hasReputation );
	REQUIRE( policy.Catalog()[1].reputation == 0.5 );
}

SCENARIO( "Requisition requirements gate on conditions and reputation", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\tship \"Argosy\"\n"
		"\t\t\trequires\n"
		"\t\t\t\thas \"license: Pilot's\"\n"
		"\t\tship \"Aerie\"\n"));
	Government gov;
	PlayerInfo player;
	// No conditions set: the licensed entry fails, the open entry passes.
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	REQUIRE( policy.RequirementsMet(policy.Catalog()[1], player, gov) );
	// Granting the condition flips the gated entry to eligible.
	player.Conditions().Set("license: Pilot's", 1);
	REQUIRE( policy.RequirementsMet(policy.Catalog()[0], player, gov) );
}

SCENARIO( "Requisition requirements gate on numeric conditions", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\tship \"Aerie\"\n"
		"\t\t\trequires\n"
		"\t\t\t\t\"union rank\" >= 2\n"));
	Government gov;
	PlayerInfo player;
	REQUIRE( policy.Catalog().size() == 1 );
	// A comparison is written directly, not behind the "has" keyword.
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	player.Conditions().Set("union rank", 1);
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	player.Conditions().Set("union rank", 2);
	REQUIRE( policy.RequirementsMet(policy.Catalog()[0], player, gov) );
}

SCENARIO( "Requisition limits block repeat issuance", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"central-allocation\"\n"
		"\trequisition\n"
		"\t\tship \"Fury\"\n"
		"\t\t\tlimit 1\n"));
	REQUIRE( policy.Catalog().size() == 1 );
	REQUIRE( policy.Catalog()[0].limit == 1 );
	Government gov;
	PlayerInfo player;
	REQUIRE( policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	player.Conditions().Set("requisition issued: Fury", 1);
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
}

SCENARIO( "Supplies entries parse with tonnage", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\tsupplies \"Union Rations\" 20\n"
		"\t\t\tdescription \"Sealed mission rations.\"\n"
		"\t\t\trequires\n"
		"\t\t\t\thas \"license: Pilot's\"\n"));
	REQUIRE( policy.Catalog().size() == 1 );
	REQUIRE( policy.Catalog()[0].isSupplies );
	REQUIRE( policy.Catalog()[0].count == 20 );
	REQUIRE( policy.Catalog()[0].description == "Sealed mission rations." );
}

SCENARIO( "Model name round-trips", "[Economy][Parse]" ) {
	REQUIRE( EconomyModelFromString("market") == EconomyModel::MARKET );
	REQUIRE( EconomyModelFromString("post-scarcity") == EconomyModel::POST_SCARCITY );
	REQUIRE( EconomyModelFromString("central-allocation") == EconomyModel::CENTRAL_ALLOCATION );
	REQUIRE( EconomyModelFromString("state-controlled") == EconomyModel::STATE_CONTROLLED );
	REQUIRE( EconomyModelFromString("barter") == EconomyModel::BARTER );
	REQUIRE( EconomyModelFromString("nonsense") == EconomyModel::MARKET );
	REQUIRE( string(EconomyModelName(EconomyModel::POST_SCARCITY)) == "post-scarcity" );
}

SCENARIO( "Allocation resource gates requisitions and is deducted on issue", "[Economy][Requisition][Allocation]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\tallocation name \"test allocation\"\n"
		"\trequisition\n"
		"\t\tship \"Argosy\"\n"
		"\t\t\tallocation 20\n"));
	REQUIRE( policy.HasAllocation() );
	REQUIRE( policy.AllocationName() == "test allocation" );
	Government gov;
	PlayerInfo player;
	// No allocation: the entry is gated.
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	// Grant allocation: the entry becomes eligible and the balance is visible.
	player.Conditions().Set("test allocation", 25);
	REQUIRE( policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	REQUIRE( policy.Allocation(player) == 25 );
	// Paying the allocation cost reduces the balance.
	REQUIRE( DeductAllocation(policy, policy.Catalog()[0], player) );
	REQUIRE( policy.Allocation(player) == 5 );
	// Once the balance is below the cost, the entry is gated again.
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	// Deducting with insufficient balance fails and leaves the balance unchanged.
	REQUIRE( !DeductAllocation(policy, policy.Catalog()[0], player) );
	REQUIRE( policy.Allocation(player) == 5 );
}

SCENARIO( "Free governments have no allocation resource", "[Economy][Requisition][Allocation]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"market\""));
	REQUIRE( !policy.HasAllocation() );
	Government gov;
	PlayerInfo player;
	// Allocation is a no-op when the government does not use it.
	RequisitionEntry entry;
	entry.name = "Argosy";
	entry.isShip = true;
	entry.allocation = 20;
	REQUIRE( policy.RequirementsMet(entry, player, gov) );
	REQUIRE( DeductAllocation(policy, entry, player) );
}

SCENARIO( "POST_SCARCITY can disable consumer market and sales", "[Economy][PostScarcity]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\tconsumer market disabled\n"
		"\tsales disabled\n"));
	REQUIRE( policy.Model() == EconomyModel::POST_SCARCITY );
	REQUIRE( !policy.consumerMarketEnabled );
	REQUIRE( !policy.salesEnabled );
	// The Union still pays for commissions and still issues requisitions.
	REQUIRE( policy.missionPaymentsPaid );
	REQUIRE( policy.HasRequisitionCatalog() == false );
}

SCENARIO( "Requisition catalog parses commission entries", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\toutfit \"Navy License\"\n"
		"\t\t\tcategory \"Commission\"\n"
		"\t\t\tallocation 25\n"
		"\t\t\trequires\n"
		"\t\t\t\thas \"license: Pilot's\"\n"));
	REQUIRE( policy.Catalog().size() == 1 );
	REQUIRE( policy.Catalog()[0].name == "Navy License" );
	REQUIRE( policy.Catalog()[0].category == "Commission" );
	REQUIRE( policy.Catalog()[0].allocation == 25 );
	REQUIRE( !policy.Catalog()[0].isShip );
	REQUIRE( !policy.Catalog()[0].isSupplies );
}

SCENARIO( "Catalog metadata parses category and justification", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\tship \"Argosy\"\n"
		"\t\t\tcategory \"Survey\"\n"
		"\t\t\tjustification \"Quartermaster's note: a charting hull.\"\n"));
	REQUIRE( policy.Catalog()[0].category == "Survey" );
	REQUIRE( policy.Catalog()[0].justification == "Quartermaster's note: a charting hull." );
}

SCENARIO( "Model predicates classify each economy", "[Economy][Parse]" ) {
	EconomyPolicy market;
	market.Load(AsDataNode("economy \"market\""));
	REQUIRE( market.IsMarket() );
	REQUIRE( !market.IsPostScarcity() );
	REQUIRE( !market.IsCentralAllocation() );
	REQUIRE( !market.IsStateControlled() );
	REQUIRE( !market.IsBarter() );

	EconomyPolicy post;
	post.Load(AsDataNode("economy \"post-scarcity\""));
	REQUIRE( post.IsPostScarcity() );

	EconomyPolicy central;
	central.Load(AsDataNode("economy \"central-allocation\""));
	REQUIRE( central.IsCentralAllocation() );

	EconomyPolicy state;
	state.Load(AsDataNode("economy \"state-controlled\""));
	REQUIRE( state.IsStateControlled() );

	EconomyPolicy barter;
	barter.Load(AsDataNode("economy \"barter\""));
	REQUIRE( barter.IsBarter() );
}

SCENARIO( "Exchange resource replaces the credit balance", "[Economy][Exchange]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"state-controlled\"\n"
		"\tallocation name \"krill exchange\"\n"));
	PlayerInfo player;
	// The government trades, but the player has no balance yet.
	REQUIRE( policy.HasAllocation() );
	REQUIRE( policy.TradesWithPlayer() );
	REQUIRE( policy.Exchange(player) == 0 );
	REQUIRE( !policy.Spend(player, 10) );
	REQUIRE( policy.Exchange(player) == 0 );

	// Earning exchange raises the balance; exchange and allocation agree.
	policy.Earn(player, 25);
	REQUIRE( policy.Exchange(player) == 25 );
	REQUIRE( policy.Allocation(player) == 25 );
	REQUIRE( policy.Spend(player, 10) );
	REQUIRE( policy.Exchange(player) == 15 );

	// Overspending fails and leaves the balance untouched.
	REQUIRE( !policy.Spend(player, 99) );
	REQUIRE( policy.Exchange(player) == 15 );

	// A zero or negative amount is always covered.
	REQUIRE( policy.Spend(player, 0) );
	REQUIRE( policy.Exchange(player) == 15 );
}

SCENARIO( "Governments without an exchange do not trade", "[Economy][Exchange]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"market\""));
	PlayerInfo player;
	REQUIRE( !policy.HasAllocation() );
	REQUIRE( !policy.TradesWithPlayer() );
	REQUIRE( policy.Exchange(player) == 0 );
	REQUIRE( !policy.Spend(player, 1) );
	// Earning is a no-op when the government has no exchange resource.
	policy.Earn(player, 50);
	REQUIRE( policy.Exchange(player) == 0 );
}

SCENARIO( "Port balance is zero while the player is not landed", "[Economy][Exchange]" ) {
	PlayerInfo player;
	REQUIRE( player.PortGovernment() == nullptr );
	REQUIRE( player.PortBalance() == 0 );
	REQUIRE( !player.SpendPort(1) );
	player.EarnPort(10);
	REQUIRE( player.PortBalance() == 0 );
}

SCENARIO( "Post-scarcity governments keep requisition gates but no market", "[Economy][Exchange]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\tconsumer market disabled\n"
		"\tsales disabled\n"
		"\tship acquisition allocation\n"
		"\toutfit acquisition allocation\n"
		"\tallocation name \"union allocation\"\n"));
	PlayerInfo player;
	// Requisition economies use their allocation as the exchange resource,
	// but the consumer market is closed so the panels route to requisition.
	REQUIRE( policy.HasAllocation() );
	REQUIRE( !policy.consumerMarketEnabled );
	REQUIRE( !policy.salesEnabled );
	REQUIRE( policy.Exchange(player) == 0 );
}

SCENARIO( "Requisition entries carry delivery delays and limits", "[Economy][Requisition]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\trequisition\n"
		"\t\tship \"Argosy\"\n"
		"\t\t\tdelay 4\n"
		"\t\t\tlimit 1\n"
		"\t\toutfit \"Beam Laser\"\n"));
	REQUIRE( policy.Catalog().size() == 2 );
	REQUIRE( policy.Catalog()[0].delay == 4 );
	REQUIRE( policy.Catalog()[0].limit == 1 );
	// Ships default to a two-day build, outfits to one.
	REQUIRE( policy.Catalog()[1].delay == 1 );
	REQUIRE( policy.Catalog()[1].limit == 0 );
}

SCENARIO( "Discovery requirements gate requisitions and are persistent", "[Economy][Requisition][Discovery]" ) {
	EconomyPolicy policy;
	policy.Load(AsDataNode("economy \"post-scarcity\"\n"
		"\tallocation name \"union allocation\"\n"
		"\trequisition\n"
		"\t\toutfit \"Outfit Scanner\"\n"
		"\t\t\tallocation 15\n"
		"\t\t\tlimit 1\n"
		"\t\t\tdelay 2\n"
		"\t\t\trequires\n"
		"\t\t\t\thas \"license: Pilot's\"\n"
		"\t\t\t\thas \"discovery: derelict drift\"\n"));
	Government gov;
	PlayerInfo player;
	player.Conditions().Set("license: Pilot's", 1);
	player.Conditions().Set("union allocation", 40);
	REQUIRE( policy.Catalog().size() == 1 );
	// The survey has not been flown: the issue is refused.
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	// Completing the survey records a permanent discovery condition.
	player.Conditions().Set("discovery: derelict drift", 1);
	REQUIRE( policy.RequirementsMet(policy.Catalog()[0], player, gov) );
	// The issued count persists, so `limit 1` blocks a second issue.
	REQUIRE( DeductAllocation(policy, policy.Catalog()[0], player) );
	player.Conditions().Set("requisition issued: Outfit Scanner", 1);
	REQUIRE( !policy.RequirementsMet(policy.Catalog()[0], player, gov) );
}

// #endregion unit tests

} // namespace
