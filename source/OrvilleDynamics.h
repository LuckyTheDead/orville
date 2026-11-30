#ifndef ORVILLEDYNAMICS_H
#define ORVILLEDYNAMICS_H

#include <string>

class System;

namespace OrvilleDynamics {
    // Faction supply drift: each participating government's specialty goods are
    // mean-reverted toward a home baseline once per day, so regional prices
    // differ by faction and move as inter-system trade depletes or restocks
    // them. Called from PlayerInfo::AdvanceDate; a no-op for commodities the
    // system does not trade.
    void UpdateEconomy(System &system);
}

#endif
