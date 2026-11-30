/* CrewPanel.h
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#pragma once

#include "Panel.h"

#include "Crew.h"

class PlayerInfo;



// The shipboard roster. Drawn as a tab of the planet panel: view every member,
// hire by department, assign to the flagship or a specific hull, and dismiss.
class CrewPanel : public Panel {
public:
	explicit CrewPanel(PlayerInfo &player);

	virtual void Step() override;
	virtual void Draw() override;


protected:
	virtual bool KeyDown(SDL_Keycode key, Uint16 mod, const Command &command, bool isNewPress) override;


private:
	// Advance the selection, wrapping.
	void Move(int delta);
	// Cycle the selected member's assignment: unassigned -> flagship -> hulls.
	void CycleAssignment(int delta);
	// Hire into the given department.
	void Hire(CrewRole role);

	PlayerInfo &player;

	int selected = 0;
	// Set when a message should be shown for a few seconds.
	std::string message;
	int messageDays = 0;
};
