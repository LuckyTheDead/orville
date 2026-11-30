/* RequisitionPanel.cpp
Copyright (c) 2026 by The Orville conversion project

Endless Sky is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later version.
*/

#include "RequisitionPanel.h"

#include "Command.h"
#include "Economy.h"
#include "Drawable.h"
#include "shader/FillShader.h"
#include "shader/SpriteShader.h"
#include "text/Alignment.h"
#include "text/DisplayText.h"
#include "text/Font.h"
#include "text/Truncate.h"
#include "text/FontSet.h"
#include "GameData.h"
#include "GameWindow.h"
#include "Government.h"
#include "Information.h"
#include "Interface.h"
#include "image/Sprite.h"
#include "Outfit.h"
#include "Planet.h"
#include "PlayerInfo.h"
#include "Screen.h"
#include "Ship.h"
#include "UI.h"

#include <algorithm>
#include <cstdio>
#include <memory>

using namespace std;

namespace {
constexpr int ROW_HEIGHT = 20;
std::weak_ptr<RequisitionPanel> openPanel;
}

void RequisitionPanel::Open(UI &ui, PlayerInfo &player, const Planet &planet)
{
	if(!openPanel.expired())
		return;
	auto panel = make_shared<RequisitionPanel>(player, planet);
	openPanel = panel;
	ui.Push(panel);
}

RequisitionPanel::RequisitionPanel(PlayerInfo &player, const Planet &planet)
	: player(player), gov(planet.GetGovernment())
{
	SetTrapAllEvents(false);
	Refresh();
}

void RequisitionPanel::Refresh() {
	entries.clear();
	if(!gov)
		return;
	for(const RequisitionEntry &e : gov->Economy().Catalog()) {
		Entry entry;
		entry.entry = &e;
		if(e.isShip) {
			entry.shipModel = GameData::Ships().Get(e.name);
			if(!entry.shipModel || !entry.shipModel->IsValid())
				continue;
		} else if(!e.isSupplies) {
			entry.outfit = GameData::Outfits().Get(e.name);
			if(!entry.outfit || !entry.outfit->IsDefined())
				continue;
		}
		entry.issued = static_cast<int>(player.Conditions().Get("requisition issued: " + e.name));
		const int64_t arrival = player.Conditions().Get("requisition arrival: " + e.name);
		entry.arrival = arrival;
		entry.eligible = gov->Economy().RequirementsMet(e, player, *gov) && arrival <= 0;
		if(arrival > 0)
			entry.status = "Transit " + to_string(arrival - player.GetDate().DaysSinceEpoch()) + "d";
		else if(entry.eligible)
			entry.status = "Eligible";
		else if(e.limit > 0 && entry.issued >= e.limit)
			entry.status = "Limit";
		else if(e.allocation > 0 && gov->Economy().HasAllocation()
				&& gov->Economy().Allocation(player) < e.allocation)
			entry.status = "Need " + to_string(e.allocation);
		else
			entry.status = "Locked";
		entries.push_back(entry);
	}

	// Build the delivery queue from every government's pending arrivals.
	queue.clear();
	const int64_t today = player.GetDate().DaysSinceEpoch();
	for(const auto &it : GameData::Governments()) {
		const Government &g = it.second;
		for(const RequisitionEntry &e : g.Economy().Catalog()) {
			const int64_t arrival = player.Conditions().Get("requisition arrival: " + e.name);
			if(arrival > today) {
				QueueItem item;
				item.name = e.name;
				item.days = static_cast<int>(arrival - today);
				queue.push_back(item);
			}
		}
	}

	const int count = static_cast<int>(VisibleIndices().size());
	selected = clamp(selected, 0, max(0, count - 1));
	// Reset the detail cache so the newly selected row is described.
	detailFor = -1;
}

vector<int> RequisitionPanel::VisibleIndices() const {
	vector<int> result;
	for(int i = 0; i < static_cast<int>(entries.size()); ++i) {
		const RequisitionEntry &e = *entries[i].entry;
		const bool wantShips = (tab == Tab::SHIPS && e.isShip);
		const bool wantOutfits = (tab == Tab::OUTFITS && !e.isShip && !e.isSupplies);
		const bool wantSupplies = (tab == Tab::SUPPLIES && e.isSupplies);
		if(wantShips || wantOutfits || wantSupplies)
			result.push_back(i);
	}
	return result;
}

int RequisitionPanel::CountFor(Tab which) const {
	int count = 0;
	for(const Entry &e : entries) {
		const RequisitionEntry &r = *e.entry;
		if(which == Tab::SHIPS && r.isShip)
			++count;
		else if(which == Tab::OUTFITS && !r.isShip && !r.isSupplies)
			++count;
		else if(which == Tab::SUPPLIES && r.isSupplies)
			++count;
	}
	return count;
}

string RequisitionPanel::CategoryOf(const Entry &e) const {
	if(!e.entry->category.empty())
		return e.entry->category;
	if(e.entry->isShip)
		return "Hull";
	if(e.entry->isSupplies)
		return "Stores";
	return "Outfit";
}

string RequisitionPanel::DescribeRequirements(const Entry &e) const {
	string text;
	if(e.entry->hasReputation)
		text += "reputation " + to_string(static_cast<int>(e.entry->reputation))
			+ (gov->Reputation() >= e.entry->reputation ? " (met)" : " (required)") + "; ";
	// List the raw condition lines so players can see exactly what is needed.
	for(const DataNode &child : e.entry->requirements) {
		for(int i = 0; i < child.Size(); ++i) {
			if(i)
				text += " ";
			text += child.Token(i);
		}
		text += "; ";
	}
	if(e.entry->limit > 0)
		text += "issued " + to_string(e.issued) + " of " + to_string(e.entry->limit);
	return text;
}

string RequisitionPanel::DescribeSpecs(const Entry &e) const {
	if(e.entry->isShip && e.shipModel) {
		const Ship &s = *e.shipModel;
		return "mass " + to_string(static_cast<int>(s.Attributes().Mass()))
			+ ", hull " + to_string(static_cast<int>(s.Attributes().Get("hull")))
			+ ", shields " + to_string(static_cast<int>(s.Attributes().Get("shields")))
			+ ", cargo " + to_string(static_cast<int>(s.Attributes().Get("cargo space")))
			+ ", outfit space " + to_string(static_cast<int>(s.Attributes().Get("outfit space")));
	}
	if(e.entry->isSupplies)
		return to_string(e.entry->count) + " tons allocated to cargo.";
	if(e.outfit) {
		return e.outfit->Category() + ", mass " + to_string(static_cast<int>(e.outfit->Mass()));
	}
	return "";
}

void RequisitionPanel::RequestSelected() {
	const vector<int> visible = VisibleIndices();
	if(selected < 0 || selected >= static_cast<int>(visible.size()))
		return;
	Entry &e = entries[visible[selected]];
	if(e.arrival > 0) {
		message = "That requisition is already in transit.";
		return;
	}
	if(!e.eligible) {
		message = "You are not eligible to requisition this " + string(e.entry->isShip ? "ship" : "outfit") + ".";
		return;
	}
	// Pay the allocation cost up front; eligibility already confirmed the
	// balance, so a failure here means the balance changed underneath us.
	if(!DeductAllocation(gov->Economy(), *e.entry, player)) {
		message = "Not enough allocation to cover this request.";
		Refresh();
		return;
	}
	const string key = "requisition issued: " + e.entry->name;
	if(e.entry->delay > 0) {
		// Approved requisitions take time to build and deliver.
		player.Conditions().Set("requisition arrival: " + e.entry->name,
			player.GetDate().DaysSinceEpoch() + e.entry->delay);
		message = "Request approved. Delivering in " + to_string(e.entry->delay) + " day(s).";
		Refresh();
		return;
	}
	string issued;
	if(IssueRequisition(*e.entry, player, issued))
		message = issued;
	else
		message = "Requisition failed.";
	Refresh();
}

void RequisitionPanel::UpdateDetail() {
	const vector<int> visible = VisibleIndices();
	if(selected == detailFor || selected < 0 || selected >= static_cast<int>(visible.size()))
		return;
	detailFor = selected;
	// Wrap to the real details box width, so the description and the
	// quartermaster's note never overflow into the neighbouring panels.
	const Interface *ui = GameData::Interfaces().Get("requisition");
	const int detailW = static_cast<int>(ui->GetBox("details").Width()) - 16;
	detailWrapWidth = detailW;
	for(WrappedText *w : {&detailText, &detailJustification, &detailSpecs, &detailReqs}) {
		w->SetAlignment(Alignment::LEFT);
		w->SetWrapWidth(detailW);
		w->SetFont(FontSet::Get(14));
		w->SetLineHeight(17);
	}
	const Entry &e = entries[visible[selected]];
	detailText.Wrap(e.entry->description);
	detailJustification.Wrap(e.entry->justification);
	detailSpecs.Wrap(DescribeSpecs(e));
	detailReqs.Wrap(DescribeRequirements(e));
}

void RequisitionPanel::SetTab(Tab newTab) {
	if(tab == newTab)
		return;
	tab = newTab;
	selected = 0;
	scroll = 0;
	detailFor = -1;
	message.clear();
}

void RequisitionPanel::Step() {
	DoHelp("requisition");
	UpdateDetail();
}

void RequisitionPanel::Draw() {
	const Font &font = FontSet::Get(14);
	const Font &bigFont = FontSet::Get(18);
	const Color &bright = *GameData::Colors().Get("bright");
	const Color &dim = *GameData::Colors().Get("dim");
	const Color &medium = *GameData::Colors().Get("medium");

	// Game-styled chrome: opaque backdrop, then a panel of our own so the
	// requisition office does not inherit the planet dialog's lower gray
	// box (which nothing here uses).
	FillShader::Fill(Point(0., 0.), Point(Screen::Width(), Screen::Height()), Color(0.04, 0.05, 0.08, 1.));
	const double panelHW = min(380., Screen::Width() / 2. - 6.);
	const double panelHH = min(306., Screen::Height() / 2. - 6.);
	FillShader::Fill(Rectangle::FromCorner(Point(-panelHW, -panelHH), Point(2. * panelHW, 2. * panelHH)),
		Color(0.22, 0.26, 0.33, 1.));
	FillShader::Fill(Rectangle::FromCorner(Point(-panelHW + 1., -panelHH + 1.),
		Point(2. * panelHW - 2., 2. * panelHH - 2.)), Color(0.09, 0.11, 0.15, 1.));
	const Interface *ui = GameData::Interfaces().Get("requisition");
	Information info;
	ui->Draw(info, this);

	const Rectangle headerBox = ui->GetBox("header");
	const Rectangle tabsBox = ui->GetBox("tabs");
	const Rectangle listBox = ui->GetBox("list");
	const Rectangle detailsBox = ui->GetBox("details");
	const Rectangle recordBox = ui->GetBox("record");
	const Rectangle listHeaderBox = ui->GetBox("list header");
	const Rectangle dividerBox = ui->GetBox("divider");
	const Rectangle statusRuleBox = ui->GetBox("status rule");

	// ---- Chrome: rules and dividers that make the office read as a
	// ledger rather than a stack of text. Everything is drawn in "dim"
	// so the bright text stays the only thing that shouts.
	FillShader::Fill(Rectangle::FromCorner(listHeaderBox.TopLeft(), Point(listHeaderBox.Width(), 1.)), dim);
	FillShader::Fill(Rectangle::FromCorner(dividerBox.TopLeft(), Point(dividerBox.Width(), dividerBox.Height())), dim);
	FillShader::Fill(Rectangle::FromCorner(statusRuleBox.TopLeft(), Point(statusRuleBox.Width(), 1.)), dim);

	// ---- Header: the government and the office ----
	Point point = headerBox.TopLeft() + Point(10, 4);
	bigFont.Draw({gov ? gov->DisplayName() : "Requisition Office",
			{static_cast<int>(headerBox.Width()) - 20, Alignment::LEFT, Truncate::MIDDLE}},
			point, bright);
	point.Y() += 22;
	font.Draw("Requisition & Allocation Office", point, dim);

	// ---- Service record: the captain's standing with this government ----
	{
		Point rec = recordBox.TopLeft() + Point(10, 4);
		const int recW = static_cast<int>(recordBox.Width()) - 20;
		font.Draw("Service Record", rec, dim);
		const int labelW = static_cast<int>(font.Width("Service Record")) + 14;
		string captain = player.FirstName();
		if(!player.LastName().empty())
			captain += (captain.empty() ? "" : " ") + player.LastName();
		string line = "Capt. " + (captain.empty() ? string("—") : captain);
		if(gov) {
			// Union officer ranks are tracked numerically ("union rank") and
			// displayed by name; the Council registers captains, not ships.
			static const char *RANK_NAMES[6] = {
				"Ensign", "Lieutenant Junior Grade", "Lieutenant",
				"Lieutenant Commander", "Commander", "Captain"
			};
			int rank = static_cast<int>(player.Conditions().Get("union rank"));
			if(rank >= 0 && rank < 6)
				line += string("   Rank ") + RANK_NAMES[rank];
			line += "   Reputation " + to_string(static_cast<int>(gov->Reputation()));
			if(gov->Economy().HasAllocation())
				line += "   Allocation " + to_string(gov->Economy().Allocation(player));
		}
		int issued = 0;
		for(const Entry &e : entries)
			issued += e.issued;
		line += "   Issued " + to_string(issued);
		font.Draw({line, {recW - labelW, Alignment::LEFT, Truncate::MIDDLE}},
				rec + Point(labelW, 0), bright);
	}

	// ---- Tabs: Ships / Outfits / Supplies, each with a live count ----
	{
		const vector<Tab> tabs = {Tab::SHIPS, Tab::OUTFITS, Tab::SUPPLIES};
		const char *labels[3] = {"Ships", "Outfits", "Supplies"};
		const int counts[3] = {
			CountFor(Tab::SHIPS), CountFor(Tab::OUTFITS), CountFor(Tab::SUPPLIES)
		};
		const int tabWidth = static_cast<int>(tabsBox.Width() / 3);
		Point tabPoint = tabsBox.TopLeft();
		for(int i = 0; i < 3; ++i) {
			const Rectangle tabRect = Rectangle::FromCorner(tabPoint, Point(tabWidth, tabsBox.Height()));
			const bool active = (tab == tabs[i]);
			if(active)
				FillShader::Fill(tabRect, Color(0.20, 0.24, 0.30, 1.));
			const string label = string(labels[i]) + " (" + to_string(counts[i]) + ")";
			font.Draw({label, {tabWidth - 16, Alignment::LEFT, Truncate::MIDDLE}},
				tabPoint + Point(8, 6), active ? bright : dim);
			AddZone(tabRect, [this, i, tabs]() { SetTab(tabs[i]); });
			tabPoint.X() += tabWidth;
		}
	}

	// ---- Catalog: the entries this government will allocate ----
	const vector<int> visible = VisibleIndices();
	const int listRows = max(4, (static_cast<int>(listBox.Height()) - ROW_HEIGHT) / ROW_HEIGHT);
	scroll = clamp(scroll, 0, max(0, static_cast<int>(visible.size()) - listRows));
	if(selected < scroll)
		scroll = selected;
	if(selected >= scroll + listRows)
		scroll = selected - listRows + 1;

	point = listBox.TopLeft() + Point(8, 5);
	font.Draw({"#", {16, Alignment::LEFT}}, point, dim);
	font.Draw({"Item", {138, Alignment::LEFT}}, point + Point(26, 0), dim);
	font.Draw({"Type", {52, Alignment::LEFT}}, point + Point(168, 0), dim);
	font.Draw({"Alloc", {24, Alignment::LEFT}}, point + Point(224, 0), dim);
	font.Draw({"Status", {58, Alignment::LEFT}}, point + Point(252, 0), dim);
	point.Y() += ROW_HEIGHT;

	if(visible.empty()) {
		font.Draw("Nothing is allocated in this category.", point + Point(2, 3), dim);
	} else {
		for(int row = 0; row < listRows && scroll + row < static_cast<int>(visible.size()); ++row) {
			const int i = visible[scroll + row];
			const Entry &e = entries[i];
			const bool isSel = (i == visible[selected]);
			const Rectangle rowRect = Rectangle::FromCorner(point, Point(listBox.Width() - 8, ROW_HEIGHT));
			if(isSel)
				FillShader::Fill(rowRect, Color(0.20, 0.24, 0.30, 1.));
			// Thumbnail icon, as in the shops.
			const Drawable *thumbnail = nullptr;
			if(e.entry->isShip && e.shipModel)
				thumbnail = &e.shipModel->Thumbnail();
			else if(!e.entry->isSupplies && e.outfit)
				thumbnail = &e.outfit->Thumbnail();
			if(thumbnail) {
				const Sprite *sprite = thumbnail->GetSprite();
				if(sprite && sprite->IsLoaded()) {
					const float scale = 22.f / max(static_cast<float>(sprite->Width()), static_cast<float>(sprite->Height()));
					SpriteShader::Draw(sprite, point + Point(12., ROW_HEIGHT / 2 + 2), scale, nullptr, thumbnail->GetFrame());
				}
			}
			const string name = e.entry->isShip ? e.shipModel->DisplayModelName()
				: e.entry->isSupplies ? e.entry->name : e.outfit->DisplayName();
			font.Draw({to_string(scroll + row + 1) + ".", {16, Alignment::LEFT}},
					point + Point(2, 3), isSel ? bright : dim);
			font.Draw({name, {138, Alignment::LEFT, Truncate::MIDDLE}},
					point + Point(26, 3), isSel ? bright : medium);
			font.Draw({CategoryOf(e), {52, Alignment::LEFT, Truncate::MIDDLE}},
					point + Point(168, 3), dim);
			if(e.entry->allocation > 0)
				font.Draw({to_string(e.entry->allocation), {24, Alignment::LEFT}},
						point + Point(224, 3),
						(!gov->Economy().HasAllocation() || gov->Economy().Allocation(player) >= e.entry->allocation)
							? bright : dim);
			else
				font.Draw({"free", {24, Alignment::LEFT}}, point + Point(224, 3), dim);
			font.Draw({e.status, {58, Alignment::LEFT, Truncate::MIDDLE}},
					point + Point(252, 3), e.eligible ? medium : dim);
			AddZone(rowRect, [this, i, visible]() {
				selected = static_cast<int>(lower_bound(visible.begin(), visible.end(), i) - visible.begin());
			});
			point.Y() += ROW_HEIGHT;
		}
	}

	// ---- Detail: the selected entry, its note, and its specifications ----
	const int detailW = static_cast<int>(detailsBox.Width()) - 16;
	// The text is wrapped when the selection changes, but rewrap here too so
	// the layout can never drift from the box it is drawn in.
	if(detailWrapWidth != detailW) {
		for(WrappedText *w : {&detailText, &detailJustification, &detailSpecs, &detailReqs})
			w->Rewrap();
		detailWrapWidth = detailW;
	}
	for(WrappedText *w : {&detailText, &detailJustification, &detailSpecs, &detailReqs}) {
		w->SetAlignment(Alignment::LEFT);
		w->SetWrapWidth(detailW);
		w->SetFont(font);
		w->SetLineHeight(17);
	}
	Point detail = detailsBox.TopLeft() + Point(8, 5);
	if(selected >= 0 && selected < static_cast<int>(visible.size())) {
		const Entry &e = entries[visible[selected]];
		const string name = e.entry->isShip ? e.shipModel->DisplayModelName()
			: e.entry->isSupplies ? e.entry->name : e.outfit->DisplayName();
		font.Draw({name, {detailW, Alignment::LEFT, Truncate::MIDDLE}}, detail, bright);
		detail.Y() += 17;
		font.Draw({"Type: " + CategoryOf(e), {detailW, Alignment::LEFT, Truncate::MIDDLE}}, detail, medium);
		detail.Y() += 17;
		string cost = "Allocation: ";
		if(e.entry->allocation > 0) {
			cost += to_string(e.entry->allocation);
			if(gov->Economy().HasAllocation())
				cost += " (balance " + to_string(gov->Economy().Allocation(player)) + ")";
		} else
			cost += "free";
		font.Draw({cost, {detailW, Alignment::LEFT, Truncate::MIDDLE}}, detail, e.eligible ? bright : dim);
		detail.Y() += 17;
		font.Draw({"Status: " + e.status, {detailW, Alignment::LEFT, Truncate::MIDDLE}},
				detail, e.eligible ? bright : dim);
		detail.Y() += 17;
		detailText.Draw(detail, bright);
		detail.Y() += detailText.Height() + 2;
		if(!e.entry->justification.empty()) {
			detailJustification.Draw(detail, dim);
			detail.Y() += detailJustification.Height() + 2;
		}
		// Specification table: label on the left, value on the right.
		auto spec = [&](const string &label, const string &value, const Color &c) {
			font.Draw({label, {70, Alignment::LEFT}}, detail, dim);
			font.Draw({value, {detailW - 70, Alignment::LEFT, Truncate::MIDDLE}},
					detail + Point(70, 0), c);
			detail.Y() += 17;
		};
		if(e.entry->isShip && e.shipModel) {
			const Ship &s = *e.shipModel;
			spec("Mass", to_string(static_cast<int>(s.Attributes().Mass())), medium);
			spec("Hull", to_string(static_cast<int>(s.Attributes().Get("hull"))), medium);
			spec("Shields", to_string(static_cast<int>(s.Attributes().Get("shields"))), medium);
		} else if(e.entry->isSupplies) {
			spec("Quantity", to_string(e.entry->count) + " tons", medium);
			spec("Delivery", e.entry->delay > 0 ? to_string(e.entry->delay) + " days" : "immediate", medium);
		} else if(e.outfit) {
			spec("Category", e.outfit->Category(), medium);
			spec("Mass", to_string(static_cast<int>(e.outfit->Mass())), medium);
		}
	}

	// ---- Status line: pending deliveries and the quartermaster's reply ----
	{
		const int statusY = static_cast<int>(detailsBox.Bottom()) + 8;
		FillShader::Fill(Rectangle::FromCorner(Point(-360., statusY - 4.), Point(720., 1.)), dim);
		Point q = Point(-350, statusY + 2);
		const int qW = 700;
		if(queue.empty()) {
			font.Draw({"No pending deliveries. Approved requisitions appear here until they arrive.",
					{qW, Alignment::LEFT, Truncate::MIDDLE}}, q, dim);
		} else {
			string line = "Pending deliveries: ";
			for(int i = 0; i < static_cast<int>(queue.size()); ++i) {
				if(i)
					line += ", ";
				line += queue[i].name + " (" + to_string(queue[i].days) + "d)";
			}
			font.Draw({line, {qW, Alignment::LEFT, Truncate::MIDDLE}}, q, medium);
		}
		if(!message.empty())
			font.Draw({message, {qW, Alignment::LEFT, Truncate::MIDDLE}},
					q + Point(0., 20.), bright);
	}
}

bool RequisitionPanel::KeyDown(SDL_Keycode key, Uint16 mod, const Command &command, bool isNewPress) {
	if(key == SDLK_UP)
		selected = max(0, selected - 1);
	else if(key == SDLK_DOWN)
		selected = min(static_cast<int>(VisibleIndices().size()) - 1, selected + 1);
	else if(key == SDLK_TAB)
		SetTab(tab == Tab::SHIPS ? Tab::OUTFITS : (tab == Tab::OUTFITS ? Tab::SUPPLIES : Tab::SHIPS));
	else if(key == SDLK_LEFT) {
		if(tab == Tab::OUTFITS) SetTab(Tab::SHIPS);
		else if(tab == Tab::SUPPLIES) SetTab(Tab::OUTFITS);
	} else if(key == SDLK_RIGHT) {
		if(tab == Tab::SHIPS) SetTab(Tab::OUTFITS);
		else if(tab == Tab::OUTFITS) SetTab(Tab::SUPPLIES);
	} else if(key == SDLK_RETURN || key == SDLK_KP_ENTER || key == SDLK_SPACE || key == 'q')
		RequestSelected();
	else if(key == SDLK_ESCAPE || key == 'l') {
		GetUI().Pop(this);
		return true;
	} else
		return false;
	return true;
}
