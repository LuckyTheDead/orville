#!/usr/bin/env python3
"""Comprehensive sprite generator for Endless Sky Orville mod.
Maps each ship to its correct faction with unique template + palette."""

import os
import sys
from PIL import Image, ImageDraw

# Race templates - geometric descriptions
TEMPLATES = {
    'saucer': lambda c, cx, cy, s, pal: c.ellipse(cx - 20*s, cy - 15*s, cx + 20*s, cy + 15*s, pal['hull'], outline=pal['accent'], width=2),
    'escort': lambda c, cx, cy, s, pal: c.ellipse(cx - 12*s, cy - 8*s, cx + 12*s, cy + 8*s, pal['hull'], outline=pal['dark'], width=1),
    'bird': lambda c, cx, cy, s, pal: c.polygon([(cx, cy-10*s), (cx-20*s, cy+10*s), (cx, cy+5*s), (cx+20*s, cy+10*s)], fill=pal['hull'], outline=pal['accent']),
    'warbird': lambda c, cx, cy, s, pal: c.polygon([(cx, cy-12*s), (cx-22*s, cy+12*s), (cx, cy+6*s), (cx+22*s, cy+12*s)], fill=pal['hull'], outline=pal['dark']),
    'cube': lambda c, cx, cy, s, pal: c.rect(cx-15*s, cy-15*s, cx+15*s, cy+15*s, pal['hull'], outline=pal['accent'], width=3),
    'sphere': lambda c, cx, cy, s, pal: c.ellipse(cx-10*s, cy-10*s, cx+10*s, cy+10*s, pal['hull'], outline=pal['dark'], width=2),
    'probe': lambda c, cx, cy, s, pal: c.ellipse(cx-6*s, cy-6*s, cx+6*s, cy+6*s, pal['hull'], outline=pal['dark'], width=1),
    'freighter': lambda c, cx, cy, s, pal: c.rect(cx-18*s, cy-10*s, cx+18*s, cy+10*s, pal['hull'], outline=pal['accent'], width=2),
    'kaylon': lambda c, cx, cy, s, pal: c.ellipse(cx-15*s, cy-18*s, cx+15*s, cy+18*s, pal['hull'], outline=pal['dark'], width=2),
    'moclan': lambda c, cx, cy, s, pal: c.ellipse(cx-16*s, cy-12*s, cx+16*s, cy+12*s, pal['hull'], outline=pal['accent'], width=2),
    'krill': lambda c, cx, cy, s, pal: c.polygon([(cx, cy-14*s), (cx-18*s, cy+14*s), (cx, cy+6*s), (cx+18*s, cy+14*s)], fill=pal['hull'], outline=pal['dark']),
    'calivon': lambda c, cx, cy, s, pal: c.ellipse(cx-14*s, cy-16*s, cx+14*s, cy+16*s, pal['hull'], outline=pal['accent'], width=2),
    'shuttle': lambda c, cx, cy, s, pal: c.ellipse(cx-8*s, cy-6*s, cx+8*s, cy+6*s, pal['hull'], outline=pal['dark'], width=1),
    'drone': lambda c, cx, cy, s, pal: c.ellipse(cx-5*s, cy-5*s, cx+5*s, cy+5*s, pal['hull'], outline=pal['dark'], width=1),
    'carrier': lambda c, cx, cy, s, pal: c.ellipse(cx-22*s, cy-16*s, cx+22*s, cy+16*s, pal['hull'], outline=pal['accent'], width=3),
    'station': lambda c, cx, cy, s, pal: c.rect(cx-20*s, cy-20*s, cx+20*s, cy+20*s, pal['hull'], outline=pal['dark'], width=3),
}

# Palette definitions (hex -> RGB)
PALETTES_RAW = {
    'union':     ("#344a4a", "#5a7a7a", "#8a9a9a", "#c0d0d0", "#e8f0f0"),
    'romulan':   ("#3a2a3a", "#5a3a5a", "#7a5a7a", "#a080a0", "#d0b0d0"),
    'klingon':   ("#3a1a1a", "#5a2a2a", "#7a3a3a", "#a05050", "#d08080"),
    'borg':      ("#2a3a2a", "#4a5a4a", "#6a7a6a", "#8a9a8a", "#b0c0b0"),
    'kaylon':    ("#2a1a2a", "#3a2a3a", "#5a4a5a", "#7a6a7a", "#a08a9a"),
    'moclan':    ("#3a2a1a", "#5a4a2a", "#7a6a3a", "#9a8a5a", "#c0b07a"),
    'krill':     ("#2a1a1a", "#3a2525", "#5a3a3a", "#7a5050", "#a07070"),
    'calivon':   ("#2a2a3a", "#3a3a5a", "#5a5a7a", "#7a7a9a", "#a0a0c0"),
    'motilali':  ("#2a3a1a", "#3a5a2a", "#5a7a4a", "#7a9a6a", "#a0c08a"),
}

# Convert hex strings to RGB tuples
PALETTES = {}
for k, v in PALETTES_RAW.items():
    def hex_to_rgb(h):
        h = h.lstrip('#')
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    PALETTES[k] = {
        'hull': hex_to_rgb(v[2]),
        'dark': hex_to_rgb(v[1]),
        'accent': hex_to_rgb(v[3]),
        'light': hex_to_rgb(v[4]),
        'bg': hex_to_rgb(v[0]),
    }

# SHIP -> (template, palette, scale) mapping by faction
# Based on ships.txt display names and fleets.txt fleet compositions
SHIP_FACTIONS = {
    # PLANETARY UNION (Republic) - saucer/escort/freighter/carrier templates, union palette
    'Aerie': ('saucer', 'union', 1.0),
    'Argosy': ('saucer', 'union', 1.0),
    'Arrow': ('escort', 'union', 1.0),  # Union interceptor
    'Auxiliary': ('saucer', 'union', 1.0),
    'Blackbird': ('saucer', 'union', 1.0),
    'Bulk Freighter': ('freighter', 'union', 1.15),
    'Carrier': ('carrier', 'union', 1.2),
    'Clipper': ('saucer', 'union', 1.0),
    'Combat Drone': ('drone', 'union', 0.9),
    'Container Transport': ('freighter', 'union', 1.1),
    'Corvette': ('saucer', 'union', 0.95),
    'Cruiser': ('saucer', 'union', 1.1),
    'Dagger': ('escort', 'union', 0.9),
    'Dropship': ('shuttle', 'union', 1.0),
    'Enforcer': ('saucer', 'union', 1.0),
    'Falcon': ('saucer', 'union', 0.95),
    'Finch': ('saucer', 'union', 0.9),
    'Firebird': ('saucer', 'union', 1.0),
    'Flivver': ('saucer', 'union', 0.85),
    'Freighter': ('freighter', 'union', 1.0),
    'Frigate': ('saucer', 'union', 1.0),
    'Gunboat': ('escort', 'union', 0.9),
    'Hauler': ('freighter', 'union', 1.0),
    'Hauler II': ('freighter', 'union', 1.1),
    'Hauler III': ('freighter', 'union', 1.2),
    'Hawk': ('saucer', 'union', 0.95),
    'Heavy Shuttle': ('shuttle', 'union', 1.0),
    'Hogshead': ('freighter', 'union', 1.1),
    'Jackal': ('escort', 'union', 0.85),
    'Lance': ('saucer', 'union', 1.05),
    'Mule': ('freighter', 'union', 0.9),
    'Osprey': ('escort', 'union', 0.85),
    'Quicksilver': ('saucer', 'union', 1.0),
    'Rainmaker': ('saucer', 'union', 1.0),
    'Saber': ('saucer', 'union', 1.0),
    'Scout': ('escort', 'union', 0.8),
    'Scrapper': ('freighter', 'union', 0.95),
    'Shuttle': ('shuttle', 'union', 0.95),
    'Sparrow': ('escort', 'union', 0.8),  # Small Union fighter
    'Star Barge': ('freighter', 'union', 1.2),
    'Star Queen': ('carrier', 'union', 1.15),
    'Vanguard': ('saucer', 'union', 1.2),
    'Wasp': ('drone', 'union', 0.8),

    # MOCLAN (Free Worlds) - moclan/warbird templates, moclan palette (gold/brown)
    'Bactrian': ('warbird', 'moclan', 1.15),
    'Barb': ('warbird', 'moclan', 0.7),  # Used by Krill in fleets but Moclan display name
    'Bastion': ('station', 'moclan', 1.0),
    'Behemoth': ('cube', 'moclan', 1.2),
    'Berserker': ('sphere', 'moclan', 1.1),
    'Bounder': ('warbird', 'moclan', 1.15),
    'Boxwing': ('bird', 'moclan', 0.8),  # Bird-of-prey shape
    'Bulwark': ('warbird', 'moclan', 1.1),
    'Dreadnought': ('moclan', 'moclan', 1.2),
    'Protector': ('moclan', 'moclan', 1.0),
    'Sunder': ('moclan', 'moclan', 1.1),
    'Valkyrie': ('warbird', 'moclan', 1.0),

    # KAYLON (Ka'het) - kaylon/sphere/cube templates, kaylon palette (purple-pink)
    'Fury': ('kaylon', 'kaylon', 0.9),
    'Nest': ('sphere', 'kaylon', 1.2),
    'Roost': ('sphere', 'kaylon', 1.0),
    'Skein': ('kaylon', 'kaylon', 1.0),
    'Splinter': ('kaylon', 'kaylon', 0.9),
    'Surveillance Drone': ('drone', 'kaylon', 0.8),
    'Behemoth': ('cube', 'kaylon', 1.2),  # Kaylon capital ship
    'Berserker': ('sphere', 'kaylon', 1.1),  # Kaylon berserker

    # KRILL (Planetary Union Corporate) - krill/warbird templates, krill palette (red-brown)
    'Cutthroat': ('krill', 'krill', 0.85),
    'Nighthawk': ('krill', 'krill', 1.1),
    'Raven': ('krill', 'krill', 1.0),
    'Headhunter': ('warbird', 'krill', 0.95),
    # Krill fleet ships (from fleets.txt)
    'Arrow': ('krill', 'krill', 1.0),  # Override: Krill uses Arrow
    'Barb': ('krill', 'krill', 0.8),   # Override: Krill uses Barb
    'Boxwing': ('warbird', 'krill', 0.8),  # Override: Krill uses Boxwing (Bird-of-Prey)
    'Corvette': ('krill', 'krill', 0.9), # Override: Krill uses Corvette

    # MOTILALI (Wanderer) - bird/warbird templates, motilali palette (green)
    'Aphid': ('bird', 'motilali', 0.7),
    'Centipede': ('warbird', 'motilali', 0.9),
    'Grasshopper': ('bird', 'motilali', 0.8),

    # CALIVON (Quarg) - calivon/saucer templates, calivon palette (blue-purple)
    'Leviathan': ('calivon', 'calivon', 1.2),
    'Mammoth': ('calivon', 'calivon', 1.1),
    'Manta': ('calivon', 'calivon', 1.0),

    # OTHER / NEUTRAL
    'Modified Argosy': ('saucer', 'union', 1.05),
    'Monitor': ('station', 'moclan', 0.9),
}

# Default canvas sizes per template
CANVAS_DEFAULTS = {
    'saucer': (150, 230),
    'escort': (140, 210),
    'bird': (160, 210),
    'warbird': (150, 210),
    'cube': (240, 240),
    'sphere': (180, 180),
    'freighter': (230, 380),
    'carrier': (230, 330),
    'krill': (160, 220),
    'moclan': (180, 260),
    'kaylon': (160, 240),
    'shuttle': (100, 150),
    'drone': (100, 120),
    'station': (220, 220),
    'probe': (130, 160),
}

SRC_DIR = 'images/ship'

class Canvas:
    def __init__(self, draw):
        self.draw = draw
    def ellipse(self, x1, y1, x2, y2, fill, outline=None, width=1):
        self.draw.ellipse([x1, y1, x2, y2], fill=fill, outline=outline, width=width)
    def polygon(self, points, fill, outline=None):
        self.draw.polygon(points, fill=fill, outline=outline)
    def rect(self, x1, y1, x2, y2, fill, outline=None, width=1):
        self.draw.rectangle([x1, y1, x2, y2], fill=fill, outline=outline, width=width)

def build_sprite(name, template_name, pal_name, scale=1.0):
    pal = PALETTES[pal_name]
    tpl = TEMPLATES[template_name]

    cw, ch = CANVAS_DEFAULTS.get(template_name, (140, 200))
    canvas = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    c = Canvas(draw)

    cx, cy = cw / 2, ch / 2
    tpl(c, cx, cy, scale, pal)

    out_path = os.path.join(SRC_DIR, name + '.png')
    canvas.save(out_path)
    return out_path

def main():
    # Get list of existing sprite files
    existing_files = {f.replace('.png', '') for f in os.listdir(SRC_DIR) if f.endswith('.png')}

    print(f"Found {len(existing_files)} existing sprite files")
    print(f"Mapping {len(SHIP_FACTIONS)} ships...")

    # Regenerate all mapped ships
    for ship_name, (tpl, pal, sc) in SHIP_FACTIONS.items():
        # Normalize filename
        safe_name = ship_name.lower().replace(' ', '_').replace('-', '_')
        build_sprite(safe_name, tpl, pal, sc)
        print(f"  {ship_name:25s} -> {tpl:10s} {pal:10s} scale={sc}")

    # For any remaining sprite files not in mapping, assign based on name hash
    # but with diverse palettes
    templates_list = list(TEMPLATES.keys())
    palettes_list = list(PALETTES.keys())

    for f in sorted(existing_files):
        safe_f = f.lower().replace(' ', '_').replace('-', '_')
        if safe_f not in [s.lower().replace(' ', '_').replace('-', '_') for s in SHIP_FACTIONS]:
            if f.startswith('asteroid') or f.startswith('archon'):
                continue
            # Assign based on hash for variety
            hash_val = hash(f)
            tpl_name = templates_list[hash_val % len(templates_list)]
            pal_name = palettes_list[(hash_val // len(templates_list)) % len(palettes_list)]
            build_sprite(f, tpl_name, pal_name, 1.0)
            print(f"  {f:25s} -> {tpl_name:10s} {pal_name:10s} (hashed)")

    print("\nDone regenerating all sprites.")

if __name__ == '__main__':
    main()