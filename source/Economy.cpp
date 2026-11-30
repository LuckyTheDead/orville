/* Economy.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "Economy.h"
#include "GameData.h"
#include "Government.h"
#include "Outfit.h"
#include "PlayerInfo.h"
#include "Ship.h"

using namespace std;

EconomyModel EconomyModelFromString(const string &name) {
	if(name == "post-scarcity" || name == "post scarcity")
		return EconomyModel::POST_SCARCITY;
	if(name == "central-allocation" || name == "central allocation")
		return EconomyModel::CENTRAL_ALLOCATION;
	if(name == "state-controlled" || name == "state controlled")
		return EconomyModel::STATE_CONTROLLED;
	if(name == "barter")
		return EconomyModel::BARTER;
	return EconomyModel::MARKET;
}

const char *EconomyModelName(EconomyModel model) {
	switch(model) {
		case EconomyModel::POST_SCARCITY: return "post-scarcity";
		case EconomyModel::CENTRAL_ALLOCATION: return "central-allocation";
		case EconomyModel::STATE_CONTROLLED: return "state-controlled";
		case EconomyModel::BARTER: return "barter";
		case EconomyModel::MARKET: return "market";
	}
	return "market";
}

void EconomyPolicy::Load(const DataNode &node) {
	if(node.Size() >= 2)
		model = EconomyModelFromString(node.Token(1));

	// Defaults implied by the model; explicit lines below override.
	switch(model) {
		case EconomyModel::POST_SCARCITY:
			necessitiesFree = true;
			repairsFree = true;
			fuelFree = true;
			crewSalariesFree = true;
			break;
		case EconomyModel::CENTRAL_ALLOCATION:
			consumerMarketEnabled = false;
			shipAcquisitionAllocation = true;
			outfitAcquisitionAllocation = true;
			salesEnabled = false;
			break;
		case EconomyModel::BARTER:
			consumerMarketEnabled = false;
			salesEnabled = false;
			break;
		default:
			break;
	}

	for(const DataNode &child : node) {
		const string &key = child.Token(0);
		if(key == "necessities" && child.Size() >= 2 && child.Token(1) == "free")
			necessitiesFree = true;
		else if(key == "repairs" && child.Size() >= 2 && child.Token(1) == "free")
			repairsFree = true;
		else if(key == "fuel" && child.Size() >= 2 && child.Token(1) == "free")
			fuelFree = true;
		else if(key == "mission" && child.Size() >= 2 && child.Token(1) == "payments")
			missionPaymentsPaid = child.Size() < 3 || child.Token(2) != "unpaid";
		else if(key == "crew" && child.Size() >= 2 && child.Token(1) == "salaries")
			crewSalariesFree = child.Size() < 3 || child.Token(2) != "paid";
		else if(key == "consumer" && child.Size() >= 2 && child.Token(1) == "market")
			consumerMarketEnabled = child.Size() < 3 || child.Token(2) != "disabled";
		else if(key == "ship" && child.Size() >= 2 && child.Token(1) == "acquisition")
			shipAcquisitionAllocation = child.Size() < 3 || child.Token(2) != "market";
		else if(key == "outfit" && child.Size() >= 2 && child.Token(1) == "acquisition")
			outfitAcquisitionAllocation = child.Size() < 3 || child.Token(2) != "market";
		else if(key == "sales" && child.Size() >= 2)
			salesEnabled = child.Token(1) != "disabled";
		else if(key == "price" && child.Size() >= 3 && child.Token(1) == "multiplier")
			priceMultiplier = child.Value(2);
		else if(key == "allocation" && child.Size() >= 3 && child.Token(1) == "name")
			allocationName = child.Token(2);
		else if(key == "requisition") {
			for(const DataNode &grand : child) {
				const string &kind = grand.Token(0);
				if((kind == "ship" || kind == "outfit" || kind == "supplies") && grand.Size() >= 2) {
					RequisitionEntry entry;
					entry.name = grand.Token(1);
					entry.isShip = (kind == "ship");
					entry.isSupplies = (kind == "supplies");
					if(entry.isSupplies && grand.Size() >= 3)
						entry.count = static_cast<int>(grand.Value(2));
					if(!entry.isShip && !entry.isSupplies)
						entry.delay = 1;
					else if(!entry.isSupplies)
						entry.delay = 2;
					for(const DataNode &req : grand) {
						if(req.Token(0) == "requires")
							entry.requirements = req;
						else if(req.Token(0) == "description" && req.Size() >= 2)
							entry.description = req.Token(1);
						else if(req.Token(0) == "justification" && req.Size() >= 2)
							entry.justification = req.Token(1);
						else if(req.Token(0) == "category" && req.Size() >= 2)
							entry.category = req.Token(1);
						else if(req.Token(0) == "allocation" && req.Size() >= 2)
							entry.allocation = static_cast<int>(req.Value(1));
						else if(req.Token(0) == "reputation" && req.Size() >= 2) {
							entry.reputation = req.Value(1);
							entry.hasReputation = true;
						} else if(req.Token(0) == "limit" && req.Size() >= 2) {
							entry.limit = static_cast<int>(req.Value(1));
						} else if(req.Token(0) == "delay" && req.Size() >= 2) {
							entry.delay = static_cast<int>(req.Value(1));
						}
					}
					catalog.push_back(std::move(entry));
				}
			}
		}
	}
}

bool EconomyPolicy::CanPurchaseShip(const PlayerInfo &player, const Government &gov) const {
	(void)player; (void)gov;
	if(!consumerMarketEnabled)
		return false;
	return !shipAcquisitionAllocation;
}

bool EconomyPolicy::CanPurchaseOutfit(const PlayerInfo &player, const Government &gov) const {
	(void)player; (void)gov;
	if(!consumerMarketEnabled)
		return false;
	return !outfitAcquisitionAllocation;
}

bool EconomyPolicy::AreNecessitiesFree(const Government &gov) const {
	(void)gov;
	return necessitiesFree;
}

int64_t EconomyPolicy::Allocation(const PlayerInfo &player) const {
	if(allocationName.empty())
		return 0;
	return player.Conditions().Get(allocationName);
}

int64_t EconomyPolicy::Exchange(const PlayerInfo &player) const {
	return Allocation(player);
}

bool EconomyPolicy::Spend(PlayerInfo &player, int64_t amount) const {
	if(amount <= 0)
		return true;
	if(allocationName.empty())
		return false;
	const int64_t balance = player.Conditions().Get(allocationName);
	if(balance < amount)
		return false;
	player.Conditions().Set(allocationName, balance - amount);
	return true;
}

void EconomyPolicy::Earn(PlayerInfo &player, int64_t amount) const {
	if(amount == 0 || allocationName.empty())
		return;
	player.Conditions().Set(allocationName, player.Conditions().Get(allocationName) + amount);
}

bool EconomyPolicy::RequirementsMet(const RequisitionEntry &entry, const PlayerInfo &player,
		const Government &gov) const {
	if(entry.limit > 0 && player.Conditions().Get("requisition issued: " + entry.name) >= entry.limit)
		return false;
	if(entry.hasReputation && gov.Reputation() < entry.reputation)
		return false;
	if(entry.allocation > 0 && HasAllocation() && Allocation(player) < entry.allocation)
		return false;
	if(entry.requirements.Size() > 0) {
		ConditionSet set(entry.requirements, &player.Conditions());
		if(!set.Test())
			return false;
	}
	return true;
}

bool DeductAllocation(const EconomyPolicy &policy, const RequisitionEntry &entry, PlayerInfo &player) {
	if(entry.allocation <= 0)
		return true;
	if(policy.AllocationName().empty())
		return true;
	const int64_t balance = policy.Allocation(player);
	if(balance < entry.allocation)
		return false;
	player.Conditions().Set(policy.AllocationName(), balance - entry.allocation);
	return true;
}

bool IssueRequisition(const RequisitionEntry &entry, PlayerInfo &player, string &message) {
	const string key = "requisition issued: " + entry.name;
	const int issued = static_cast<int>(player.Conditions().Get(key));
	if(entry.isShip) {
		const Ship *model = GameData::Ships().Get(entry.name);
		if(!model || !model->IsValid())
			return false;
		const Ship *ship = player.GiftShip(model, model->DisplayModelName(), "");
		if(!ship)
			return false;
		player.Conditions().Set(key, issued + 1);
		message = "Requisition delivered: " + ship->DisplayModelName() + ".";
		return true;
	}
	if(entry.isSupplies) {
		int added = player.Cargo().Add(entry.name, entry.count);
		if(added <= 0)
			return false;
		player.Conditions().Set(key, issued + 1);
		message = "Requisition delivered: " + to_string(added) + " tons of " + entry.name + ".";
		return true;
	}
	const Outfit *outfit = GameData::Outfits().Get(entry.name);
	if(!outfit || !outfit->IsDefined())
		return false;
	// Commissions (licenses) are granted, not installed: the Union issues a
	// captain's commission, it does not bolt it into the hull.
	const string &outfitName = outfit->TrueName();
	if(outfitName.size() > 8 && outfitName.ends_with(" License"))
	{
		player.AddLicense(outfitName.substr(0, outfitName.size() - 8));
		player.Conditions().Set(key, issued + 1);
		message = "Commission granted: " + outfit->DisplayName() + ".";
		return true;
	}
	Ship *flagship = player.Flagship();
	if(!flagship)
		return false;
	player.Conditions().Set(key, issued + 1);
	if(flagship->Attributes().CanAdd(*outfit, 1) > 0)
		flagship->AddOutfit(outfit, 1);
	else
		player.Cargo().Add(outfit, 1);
	message = "Requisition delivered: " + outfit->DisplayName() + ".";
	return true;
}
