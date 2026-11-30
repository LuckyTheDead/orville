/* CrewPanel.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "CrewPanel.h"

#include "Color.h"
#include "text/Font.h"
#include "text/FontSet.h"
#include "text/Format.h"
#include "GameData.h"
#include "Information.h"
#include "Interface.h"
#include "PlayerInfo.h"
#include "Rectangle.h"
#include "shader/FillShader.h"
#include "Screen.h"
#include "Ship.h"
#include "UI.h"

#include <algorithm>

using namespace std;



CrewPanel::CrewPanel(PlayerInfo &player)
	: player(player)
{
	SetTrapAllEvents(false);
}



void CrewPanel::Step()
{
	DoHelp("crew");
	if(messageDays > 0 && --messageDays == 0)
		message.clear();
	// Keep the selection inside the roster as it changes.
	if(selected >= static_cast<int>(player.Crew().size()))
		selected = max(0, static_cast<int>(player.Crew().size()) - 1);
}



void CrewPanel::Draw()
{
	const Font &font = FontSet::Get(14);
	const Color &bright = *GameData::Colors().Get("bright");
	const Color &dim = *GameData::Colors().Get("medium");

	const vector<CrewMember> roster(player.Crew().begin(), player.Crew().end());
	const Ship *flagship = player.Flagship();

	// Summary line: headcount, the flagship's own complement, and the
	// department counts that missions and requisitions can read.
	const Point top(40, 50);
	font.Draw("Shipboard Roster", top, bright);
	string summary = "Total crew: " + to_string(roster.size());
	if(flagship)
		summary += "    Flagship complement: " + to_string(flagship->Crew())
			+ " / " + to_string(static_cast<int>(flagship->Attributes().Get("bunks")));
	summary += "    Injured: " + to_string(player.Conditions().Get("crew injured"));
	font.Draw(summary, top + Point(0, 22), dim);

	// Department strip: headcount plus the mechanical bonus that department
	// currently grants, so the roster always shows what it is worth.
	Point dept = top + Point(0, 50);
	for(const CrewRole role : CrewRoles())
	{
		const string name = CrewRoleName(role);
		string label = name + ": " + to_string(player.CrewInRole(role));
		const int effect = player.CrewEffects().Get(role);
		if(effect)
			label += " (+" + to_string(effect) + "%)";
		font.Draw(label, dept, dim);
		dept.X() += 150;
	}

	// Column headers.
	const Point head(40, 150);
	font.Draw("Name", head, dim);
	font.Draw("Department", head + Point(170, 0), dim);
	font.Draw("Skill", head + Point(300, 0), dim);
	font.Draw("Exp", head + Point(350, 0), dim);
	font.Draw("Assignment", head + Point(410, 0), dim);
	font.Draw("Status", head + Point(560, 0), dim);

	// Rows.
	FillShader::Fill(Rectangle(Point(40, 165), Point(Screen::Right() - 60, Screen::Bottom() - 110)),
		*GameData::Colors().Get("shop side panel background"));
	int y = 175;
	int index = 0;
	for(const CrewMember &member : roster)
	{
		const bool isSelected = (index == selected);
		const Color &color = member.IsAvailable()
			? (isSelected ? *GameData::Colors().Get("bright") : bright) : dim;
		string assignment = member.assignment.empty()
			? "Unassigned" : (member.assignment == "flagship" ? "Flagship" : "Ship");
		string status;
		if(!member.alive)
			status = "Lost";
		else if(member.injured)
			status = "Injured, " + to_string(member.injuryDays) + "d";
		else
			status = "Fit";
		if(member.alive && member.fatigue >= 70)
			status += ", exhausted";
		// Social state: who this officer stands closest to, so a bond or a
		// grudge is visible without opening another screen.
		string otherName;
		int relation = 0;
		if(member.alive && StrongestRelation(member, otherName, relation))
		{
			const CrewMember *other = player.FindCrew(otherName);
			if(other)
				status += (relation >= 0 ? ", close to " : ", rival of ") + other->DisplayName();
		}
		string skill(1 + min(4, max(0, member.skill - 1)), '*');

		font.Draw(member.DisplayName(), Point(50, y), color);
		font.Draw(member.RoleName(), Point(220, y), color);
		font.Draw(skill, Point(360, y), color);
		font.Draw(to_string(member.experience), Point(400, y), color);
		font.Draw(assignment, Point(450, y), color);
		font.Draw(status, Point(600, y), color);
		y += 20;
		++index;
	}
	if(roster.empty())
		font.Draw("No crew on the roster. Hire a department below.", Point(50, 180), dim);

	// Hiring row: one key per department.
	Point hireRow(40, Screen::Bottom() - 85);
	font.Draw("Hire:", hireRow, dim);
	int slot = 0;
	for(const CrewRole role : CrewRoles())
	{
		string label = "[" + to_string(slot + 1) + "] " + CrewRoleName(role);
		font.Draw(label, hireRow + Point(50 + slot * 120, 0), bright);
		++slot;
	}

	// Footer help.
	const Point help(40, Screen::Bottom() - 55);
	font.Draw("Up/Down select   A/D assign   H hire   X dismiss   L leave", help, dim);
	if(!message.empty())
		font.Draw(message, Point(Screen::Right() * .5, Screen::Bottom() - 30), bright);
}



bool CrewPanel::KeyDown(SDL_Keycode key, Uint16 mod, const Command &command, bool isNewPress)
{
	if(!isNewPress)
		return false;

	const int size = static_cast<int>(player.Crew().size());
	if((key == SDLK_DOWN || key == SDLK_UP))
		Move(key == SDLK_DOWN ? 1 : -1);
	else if(key == 'a')
		CycleAssignment(1);
	else if(key == 'd')
		CycleAssignment(-1);
	else if(key == 'h')
		Hire(CrewRole::Science);
	else if(key >= '1' && key <= '6')
		Hire(CrewRoles().at(static_cast<size_t>(key - '1')));
	else if(key == 'x')
	{
		if(size)
		{
			const vector<CrewMember> roster(player.Crew().begin(), player.Crew().end());
			const string name = roster[selected].DisplayName();
			if(player.DismissCrew(roster[selected].id))
			{
				message = "Dismissed " + name + ".";
				messageDays = 4;
			}
		}
	}
	else if(key == 'l' || key == 'p')
	{
		GetUI().Pop(this);
		return true;
	}
	else
		return false;
	return true;
}



void CrewPanel::Move(int delta)
{
	const int size = static_cast<int>(player.Crew().size());
	if(!size)
		return;
	selected = (selected + delta + size) % size;
}



void CrewPanel::CycleAssignment(int delta)
{
	const vector<CrewMember> roster(player.Crew().begin(), player.Crew().end());
	if(roster.empty())
		return;
	CrewMember &member = const_cast<CrewMember &>(roster[selected]);

	// Build the assignment list: "", "flagship", then each ship's UUID.
	vector<string> options;
	options.emplace_back("");
	options.emplace_back("flagship");
	for(const shared_ptr<Ship> &ship : player.Ships())
		options.push_back(ship->UUID().ToString());

	int index = 0;
	for(int i = 0; i < static_cast<int>(options.size()); ++i)
		if(options[i] == member.assignment)
		{
			index = i;
			break;
		}
	index = (index + delta + static_cast<int>(options.size())) % static_cast<int>(options.size());
	player.AssignCrew(member.id, options[index]);
	member.assignment = options[index];
	message = member.assignment.empty()
		? member.DisplayName() + " is unassigned."
		: member.DisplayName() + " assigned to "
			+ (member.assignment == "flagship" ? "the flagship." : "a ship.");
	messageDays = 4;
}



void CrewPanel::Hire(CrewRole role)
{
	if(player.HireCrew(role))
	{
		message = "Joined: " + player.Crew().back().DisplayName()
			+ " (" + CrewRoleName(role) + ").";
		messageDays = 4;
	}
	else
	{
		message = "The roster is full.";
		messageDays = 4;
	}
}
