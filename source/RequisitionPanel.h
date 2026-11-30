/* RequisitionPanel.h
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#pragma once

#include "Panel.h"
#include "Economy.h"
#include "text/WrappedText.h"

#include <string>
#include <vector>

class Government;
class Outfit;
class Planet;
class PlayerInfo;
class Ship;
class UI;

// A requisition screen for governments with an allocation economy (e.g. the
// Planetary Union). Presents the government's requisition catalog as a
// quartermaster's service record: the player's allocation balance and
// reputation, the catalog grouped by tab, a delivery queue for approved
// requests, and a request flow with the quartermaster's note for each item.
class RequisitionPanel : public Panel {
public:
	RequisitionPanel(PlayerInfo &player, const Planet &planet);

	// Push a requisition screen unless one is already open (no stacking).
	static void Open(UI &ui, PlayerInfo &player, const Planet &planet);

	virtual void Step() override;
	virtual void Draw() override;

protected:
	virtual bool KeyDown(SDL_Keycode key, Uint16 mod, const Command &command, bool isNewPress) override;

private:
	enum class Tab { SHIPS, OUTFITS, SUPPLIES };

	struct Entry {
		const RequisitionEntry *entry;
		const Ship *shipModel = nullptr;
		const Outfit *outfit = nullptr;
		bool eligible = false;
		int issued = 0;
		int64_t arrival = 0;
		std::string status;
	};

	struct QueueItem {
		std::string name;
		int days;
	};

	void Refresh();
	void RequestSelected();
	void UpdateDetail();
	void SetTab(Tab tab);
	std::string DescribeRequirements(const Entry &e) const;
	std::string DescribeSpecs(const Entry &e) const;
	std::string CategoryOf(const Entry &e) const;
	std::vector<int> VisibleIndices() const;
	int CountFor(Tab tab) const;

	PlayerInfo &player;
	const Government *gov;
	std::vector<Entry> entries;
	Tab tab = Tab::SHIPS;
	int selected = 0;
	int scroll = 0;
	std::string message;
	WrappedText detailText;
	WrappedText detailJustification;
	WrappedText detailSpecs;
	WrappedText detailReqs;
	int detailFor = -1;
	int detailWrapWidth = -1;
	std::vector<QueueItem> queue;
};
