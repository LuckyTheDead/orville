#!/usr/bin/env python3
"""Minimal sprite generator for Endless Sky Orville mod.
Fixes the TypeError by converting palette hex strings to RGB tuples.
Uses simple geometric shapes per race/template."""

import os
import sys
sys.path.insert(0, '.')

from PIL import Image, ImageDraw, ImageFont

# Race templates - simple geometric descriptions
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

# Palette definitions (hex -> RGB tuple converted)
PALETTES_RAW = {
    'union':     ("#344a4a", "#5a7a7a", "#8a9a9a", "#c0d0d0", "#e8f0f0"),
    'romulan':   ("#3a2a3a", "#5a3a5a", "#7a5a7a", "#a080a0", "#d0b0d0"),
    'klingon':   ("#3a1a1a", "#5a2a2a", "#7a3a3a", "#a05050", "#d08080"),
    'borg':      ("#2a3a2a", "#4a5a4a", "#6a7a6a", "#8a9a8a", "#b0c0b0"),
    'kaylon':    ("#2a1a2a", "#3a2a3a", "#5a4a5a", "#7a6a7a", "#a08a9a"),
    'moclan':    ("#3a2a1a", "#5a4a2a", "#7a6a3a", "#9a8a5a", "#c0b07a"),
    'krill':     ("#2a1a1a", "#3a2525", "#5a3a3a", "#7a5050", "#a07070"),
    'calivon':   ("#2a2a3a", "#3a3a5a", "#5a5a7a", "#7a7a9a", "#a0a0c0"),
}

# Convert hex strings to RGB tuples
PALETTES = {}
for k, v in PALETTES_RAW.items():
    def hex_to_rgb(h):
        h = h.lstrip('#')
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    PALETTES[k] = {
        'hull': hex_to_rgb(v[2]),  # middle color as hull
        'dark': hex_to_rgb(v[1]),
        'accent': hex_to_rgb(v[3]),
        'light': hex_to_rgb(v[4]),
        'bg': hex_to_rgb(v[0]),
    }

# SHIPS table (name -> (template, palette, scale, canvas_size))
SHIPS = {
    # Key ships mapped from session data
    'argosy': ('saucer', 'union', 1.0),
    'arrow': ('escort', 'union', 1.0),
    'boxwing': ('bird', 'klingon', 0.8),
    'bastion': ('station', 'borg', 1.0),
    'behemoth': ('cube', 'borg', 1.0),
    'barb': ('warbird', 'romulan', 0.7),
    'aerie': ('saucer', 'union', 1.0),
    'bactrian': ('warbird', 'romulan', 1.0),
    'bounder': ('warbird', 'romulan', 1.15),
    'bulk freighter': ('freighter', 'union', 1.15),
    'carrier': ('carrier', 'union', 1.2),
    'clipper': ('saucer', 'union', 1.0),
    'corvette': ('saucer', 'union', 0.95),
    'cruiser': ('saucer', 'union', 1.1),
    'cutthroat': ('krill', 'krill', 0.85),
    'dreadnought': ('moclan', 'moclan', 1.15),
    'freighter': ('freighter', 'union', 1.0),
    'frigate': ('saucer', 'union', 1.0),
    'fury': ('kaylon', 'kaylon', 0.9),
    'nighthawk': ('krill', 'krill', 1.0),
    'protector': ('moclan', 'moclan', 1.0),
    'shuttle': ('shuttle', 'union', 0.95),
    'wasp': ('drone', 'union', 0.95),
}

# Default canvas sizes per category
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

# Read all existing sprite files to find mappings
SRC_DIR = 'images/ship'

def build_sprite(name, template_name, pal_name, scale=1.0):
    pal = PALETTES[pal_name]
    tpl = TEMPLATES[template_name]
    
    # Default canvas size
    cw, ch = CANVAS_DEFAULTS.get(template_name, (140, 200))
    
    # Create canvas
    canvas = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    draw = ImageDraw.Draw(canvas)
    
    cx, cy = cw / 2, ch / 2
    
    # Call template
    # The template functions expect (draw, cx, cy, scale, pal_dict)
    # We'll call them with the draw object directly
    # But our templates use a Canvas abstraction. Let's adapt:
    
    # Since we don't have the full Canvas abstraction, we'll use a simpler approach:
    # Draw the geometric shape directly based on the template
    if template_name == 'saucer':
        r = 20 * scale
        draw.ellipse([cx-r, cy-r*0.75, cx+r, cy+r*0.75], fill=pal['hull'], outline=pal['accent'], width=max(1, int(2*scale)))
    elif template_name == 'escort':
        r = 12 * scale
        draw.ellipse([cx-r, cy-r*0.6, cx+r, cy+r*0.6], fill=pal['hull'], outline=pal['dark'], width=max(1, int(1*scale)))
    elif template_name == 'bird':
        pts = [(cx, cy-10*scale), (cx-20*scale, cy+10*scale), (cx, cy+5*scale), (cx+20*scale, cy+10*scale)]
        draw.polygon(pts, fill=pal['hull'], outline=pal['accent'])
    elif template_name == 'warbird':
        pts = [(cx, cy-12*scale), (cx-22*scale, cy+12*scale), (cx, cy+6*scale), (cx+22*scale, cy+12*scale)]
        draw.polygon(pts, fill=pal['hull'], outline=pal['dark'])
    elif template_name == 'cube':
        s = 15 * scale
        draw.rectangle([cx-s, cy-s, cx+s, cy+s], fill=pal['hull'], outline=pal['accent'], width=max(1, int(3*scale)))
    elif template_name == 'sphere':
        r = 10 * scale
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=pal['hull'], outline=pal['dark'], width=max(1, int(2*scale)))
    elif template_name == 'freighter':
        draw.rectangle([cx-18*scale, cy-10*scale, cx+18*scale, cy+10*scale], fill=pal['hull'], outline=pal['accent'], width=max(1, int(2*scale)))
    elif template_name == 'carrier':
        r = 22 * scale
        draw.ellipse([cx-r, cy-r*0.7, cx+r, cy+r*0.7], fill=pal['hull'], outline=pal['accent'], width=max(1, int(3*scale)))
    elif template_name == 'krill':
        pts = [(cx, cy-14*scale), (cx-18*scale, cy+14*scale), (cx, cy+6*scale), (cx+18*scale, cy+14*scale)]
        draw.polygon(pts, fill=pal['hull'], outline=pal['dark'])
    elif template_name == 'moclan':
        r = 16 * scale
        draw.ellipse([cx-r, cy-r*0.75, cx+r, cy+r*0.75], fill=pal['hull'], outline=pal['accent'], width=max(1, int(2*scale)))
    elif template_name == 'kaylon':
        r = 15 * scale
        draw.ellipse([cx-r, cy-r*1.2, cx+r, cy+r*1.2], fill=pal['hull'], outline=pal['dark'], width=max(1, int(2*scale)))
    elif template_name == 'shuttle':
        r = 8 * scale
        draw.ellipse([cx-r, cy-r*0.75, cx+r, cy+r*0.75], fill=pal['hull'], outline=pal['dark'], width=max(1, int(1*scale)))
    elif template_name == 'drone':
        r = 5 * scale
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=pal['hull'], outline=pal['dark'], width=max(1, int(1*scale)))
    elif template_name == 'station':
        s = 20 * scale
        draw.rectangle([cx-s, cy-s, cx+s, cy+s], fill=pal['hull'], outline=pal['dark'], width=max(1, int(3*scale)))
    elif template_name == 'probe':
        r = 6 * scale
        draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=pal['hull'], outline=pal['dark'], width=max(1, int(1*scale)))
    else:
        # Default: simple circle
        r = 15 * scale
        draw.ellipse([cx-r, cy-r*0.6, cx+r, cy+r*0.6], fill=pal['hull'], outline=pal['dark'], width=1)
    
    # Save
    out_path = os.path.join(SRC_DIR, name + '.png')
    canvas.save(out_path)
    return out_path

def regenerate_all():
    made = []
    # Regenerate for all entries in SHIPS
    for ship_name, (tpl, pal, sc) in SHIPS.items():
        # Find existing sprite file
        sprite_name = f"ship/{ship_name.lower().replace(' ', '_').replace('-', '_')}"
        # Try common naming patterns
        possible_names = [
            ship_name,
            ship_name.lower(),
            ship_name.lower().replace(' ', '_'),
            ship_name.lower().replace(' ', '-'),
        ]
        # Check which file exists
        found_file = None
        for pn in possible_names:
            for f in os.listdir(SRC_DIR):
                if f.startswith(pn) and f.endswith('.png'):
                    found_file = f
                    break
            if found_file:
                break
        
        # Always regenerate with unique art
        out_path = build_sprite(ship_name, tpl, pal, sc)
        made.append((ship_name, tpl, pal))
    
    print(f"Regenerated {len(made)} sprites.")
    # Show variety
    templates_used = set(tpl for _, tpl, _ in made)
    palettes_used = set(pal for _, _, pal in made)
    print(f"Templates: {templates_used}")
    print(f"Palettes: {palettes_used}")

if __name__ == '__main__':
    # Regenerate all sprites in images/ship/ to ensure they look different
    regenerate_all()
    
    # Regenerate any remaining unmatched sprites with distinct basic shapes
    for f in os.listdir(SRC_DIR):
        if not f.endswith('.png') or f.startswith('asteroid') or f.startswith('archon'):
            continue
        # Check if this file was already regenerated (it should have the correct size)
        # Actually, for unmatched files, just regenerate with a basic shape based on hash
        name = f.replace('.png', '')
        # Use file name to pick template and palette
        hash_val = hash(name) % 14
        templates_list = list(TEMPLATES.keys())
        palettes_list = list(PALETTES.keys())
        tpl_name = templates_list[hash_val % len(templates_list)]
        pal_name = palettes_list[(hash_val // len(templates_list)) % len(palettes_list)]
        build_sprite(name, tpl_name, pal_name, 1.0)
    
    print("Done regenerating all sprites.")
