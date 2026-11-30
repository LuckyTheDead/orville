/* Economy.h
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#pragma once

#include "ConditionSet.h"
#include "DataNode.h"

#include <string>
#include <vector>

class Government;
class PlayerInfo;
class Ship;
class Outfit;

// The economic model a government applies to its markets and services.
// MARKET is the historical Endless Sky behavior and the default for any
// government without an explicit economy definition.
enum class EconomyModel {
	MARKET,
	POST_SCARCITY,
	CENTRAL_ALLOCATION,
	STATE_CONTROLLED,
	BARTER,
};

// A single requisitionable item (a ship model or an outfit) plus the
// conditions under which it may be allocated. Requirements are stored as a
// raw data node and evaluated against the player's conditions at request
// time, so mission progression, licenses, and reputation all work through
// the ordinary condition system.
struct RequisitionEntry {
	std::string name;
	bool isShip = true;
	bool isSupplies = false;
	std::string description;
	// Short label shown as a tag in the requisition list (e.g. "Survey",
	// "Escort", "Patrol"). Empty means derive one from the item kind.
	std::string category;
	// Flavor line shown in the request flow: the quartermaster's note on
	// what this allocation is for and how it is expected to be used.
	std::string justification;
	int count = 1;
	// Days between an approved requisition and its delivery (0 = instant).
	int delay = 0;
	// Allocation cost in the government's allocation resource (0 = free).
	// Allocation is earned through service to the government, not bought.
	int allocation = 0;
	DataNode requirements;
	double reputation = 0.;
	bool hasReputation = false;
	// Maximum number of times this entry may be issued to one player
	// (0 = unlimited). Issued counts persist in player conditions.
	int limit = 0;
};

// The economic policy of one government. Owned by Government; parsed from
// `economy` blocks in government data files.
class EconomyPolicy {
public:
	EconomyPolicy() = default;

	// Parse an `economy "..."` node (model token + child settings).
	void Load(const DataNode &node);

	EconomyModel Model() const { return model; }
	bool IsMarket() const { return model == EconomyModel::MARKET; }
	bool IsPostScarcity() const { return model == EconomyModel::POST_SCARCITY; }
	bool IsCentralAllocation() const { return model == EconomyModel::CENTRAL_ALLOCATION; }
	bool IsStateControlled() const { return model == EconomyModel::STATE_CONTROLLED; }
	bool IsBarter() const { return model == EconomyModel::BARTER; }

	// Per-transaction flags (all default to conventional market behavior).
	bool necessitiesFree = false;
	bool repairsFree = false;
	bool fuelFree = false;
	// Post-scarcity postings: crew serve by choice and draw no daily salary.
	bool crewSalariesFree = false;
	bool missionPaymentsPaid = true;
	bool consumerMarketEnabled = true;
	bool shipAcquisitionAllocation = false;
	bool outfitAcquisitionAllocation = false;
	bool salesEnabled = true;
	double priceMultiplier = 1.;

	const std::vector<RequisitionEntry> &Catalog() const { return catalog; }
	bool HasRequisitionCatalog() const { return !catalog.empty(); }

	// Name of the condition that stores the player's allocation balance for
	// this government (e.g. "union allocation"). Empty means this government
	// does not use an allocation resource; requisitions are then free.
	const std::string &AllocationName() const { return allocationName; }
	bool HasAllocation() const { return !allocationName.empty(); }
	// The player's current allocation balance for this government.
	int64_t Allocation(const PlayerInfo &player) const;

	// The player's current exchange balance at this government. This is the
	// same condition as Allocation(): post-scarcity and allocation economies
	// use it as an issued allocation, while market and state-controlled
	// governments use it as the per-government exchange resource that
	// replaces a universal credit balance. Zero when the government has no
	// exchange resource, which means it does not trade with the player.
	int64_t Exchange(const PlayerInfo &player) const;

	// Spend `amount` from the player's exchange balance at this government.
	// Returns false, leaving the balance untouched, when the government has
	// no exchange resource or the player cannot cover the cost.
	bool Spend(PlayerInfo &player, int64_t amount) const;

	// Add `amount` to the player's exchange balance at this government.
	// No-op when the government has no exchange resource.
	void Earn(PlayerInfo &player, int64_t amount) const;

	// Whether this government trades with the player at all. A government
	// without an exchange resource is a controlled-access market: it neither
	// sells to nor buys from off-worlders.
	bool TradesWithPlayer() const { return HasAllocation(); }

	// Whether the player may buy the given item outright (false means it
	// must go through requisition/allocation instead).
	bool CanPurchaseShip(const PlayerInfo &player, const Government &gov) const;
	bool CanPurchaseOutfit(const PlayerInfo &player, const Government &gov) const;

	// Effective price multiplier for purchases under this policy.
	double PriceMultiplier() const { return priceMultiplier; }

	// Whether basic commodities cost nothing for this player here.
	// (Supply limits in the trading system still apply.)
	bool AreNecessitiesFree(const Government &gov) const;

	// Whether crew on ships posted by this government draw a daily salary.
	bool AreCrewSalariesFree() const { return crewSalariesFree; }

	// Whether a requisition entry's requirements are met by this player.
	bool RequirementsMet(const RequisitionEntry &entry, const PlayerInfo &player,
		const Government &gov) const;

private:
	EconomyModel model = EconomyModel::MARKET;
	std::vector<RequisitionEntry> catalog;
	// Condition name for this government's allocation balance (empty = none).
	std::string allocationName;
};

// Issue an approved requisition entry to the player (ships join the fleet,
// outfits install or go to cargo, supplies load into cargo). Returns true
// when the item was delivered and records the issued count.
bool IssueRequisition(const RequisitionEntry &entry, PlayerInfo &player, std::string &message);

// Deduct an entry's allocation cost from the player's balance. Returns false
// (and leaves the balance untouched) when the player cannot cover the cost.
bool DeductAllocation(const EconomyPolicy &policy, const RequisitionEntry &entry, PlayerInfo &player);

EconomyModel EconomyModelFromString(const std::string &name);
const char *EconomyModelName(EconomyModel model);
