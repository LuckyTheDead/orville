#include "OrvilleDynamics.h"
#include "System.h"
#include "Government.h"

#include <algorithm>
#include <string>
#include <utility>
#include <vector>

namespace OrvilleDynamics {
namespace {
// Faction specialty goods and their home-region supply targets (tons).
// StepEconomy() already decays supply and adds noise daily; this hook
// mean-reverts each faction's specialties toward a home baseline, so
// regional prices actually differ by faction and drift over time as
// inter-system trade depletes or restocks them. SetSupply() is a no-op
// for commodities a system does not trade, so the table is safe to run
// against every system.
const std::vector<std::pair<std::string, std::vector<std::pair<std::string, double>>>> FACTION_GOODS = {
	{"Republic", {{"Union Rations", 420.}, {"Drive Components", 380.}, {"Medical Supplies", 340.}}},
	{"Moclan", {{"Moclan Alloys", 420.}, {"Moclan Biotech", 380.}}},
	{"Kaylon", {{"Kaylon Processors", 420.}, {"Kaylon Memories", 300.}}},
	{"Krill", {{"Avis Scriptures", 380.}, {"Krill Relics", 320.}}},
	{"Wanderer", {{"Motilali Relics", 360.}, {"Motilali Spices", 360.}}},
	{"Coalition", {{"Xelayan Mission Supplies", 300.}}},
	{"Calivon", {{"Calivon Specimens", 340.}, {"Calivon Collectibles", 300.}}},
	{"Successor", {{"Calivon Specimens", 340.}, {"Calivon Collectibles", 300.}}},
};
constexpr double REVERT_RATE = 0.08;
} // namespace

void UpdateEconomy(System &system) {
	const Government *gov = system.GetGovernment();
	if(!gov)
		return;
	const std::string &key = gov->TrueName();
	for(const auto &entry : FACTION_GOODS) {
		if(entry.first != key)
			continue;
		for(const auto &goods : entry.second) {
			// No supply guard: SetSupply() no-ops for goods this system
			// does not trade, and a depleted (zero/negative) stock should
			// still mean-revert upward.
			const double supply = system.Supply(goods.first);
			double next = supply + (goods.second - supply) * REVERT_RATE;
			next = std::clamp(next, 0., goods.second * 2.);
			if(next != supply)
				system.SetSupply(goods.first, next);
		}
	}
}

} // namespace OrvilleDynamics
