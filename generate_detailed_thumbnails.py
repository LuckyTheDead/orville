#!/usr/bin/env python3
"""High-quality thumbnail generator for Endless Sky Orville mod.
Produces detailed ship icons matching main sprite style per faction."""

import os
import sys
import numpy as np
from scipy.ndimage import binary_erosion
from PIL import Image, ImageDraw
import math

# Faction palettes (same as main sprites)
PALETTES = {
    'union': {
        'hull_dark': (28, 33, 37),
        'hull_mid': (50, 57, 64),
        'hull_light': (51, 58, 65),
        'accent': (90, 146, 171),
        'panel': (126, 132, 139),
        'window': (180, 200, 220),
    },
    'krill': {
        'hull_dark': (20, 15, 23),
        'hull_mid': (27, 20, 30),
        'hull_light': (73, 61, 79),
        'accent': (110, 90, 120),
        'panel': (50, 40, 55),
        'window': (140, 120, 150),
    },
    'kaylon': {
        'hull_dark': (28, 33, 37),
        'hull_mid': (50, 57, 64),
        'hull_light': (51, 58, 65),
        'accent': (90, 146, 171),
        'eye': (220, 40, 40),
        'eye_glow': (255, 80, 80),
        'panel': (70, 76, 83),
        'window': (100, 150, 180),
    },
    'moclan': {
        'hull_dark': (35, 30, 25),
        'hull_mid': (41, 35, 29),
        'hull_light': (115, 101, 87),
        'accent': (160, 130, 90),
        'panel': (80, 70, 55),
        'window': (180, 150, 100),
    },
    'calivon': {
        'hull_dark': (25, 25, 40),
        'hull_mid': (50, 50, 80),
        'hull_light': (90, 90, 140),
        'accent': (120, 120, 200),
        'panel': (70, 70, 110),
        'window': (150, 150, 220),
    },
    'motilali': {
        'hull_dark': (30, 45, 20),
        'hull_mid': (60, 90, 40),
        'hull_light': (100, 150, 60),
        'accent': (140, 200, 80),
        'panel': (80, 120, 50),
        'window': (160, 200, 100),
    },
}

# Thumbnail canvas sizes (w, h) - landscape for shipyard
THUMB_CANVAS = {
    'fighter': (150, 120),
    'corvette': (180, 130),
    'frigate': (200, 140),
    'destroyer': (220, 150),
    'cruiser': (250, 160),
    'battlecruiser': (280, 170),
    'battleship': (300, 180),
    'carrier': (300, 180),
    'dreadnought': (300, 180),
    'transport': (180, 130),
    'freighter': (220, 140),
    'station': (200, 150),
    'drone': (120, 90),
}


class ThumbCanvas:
    def __init__(self, w, h):
        self.img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        self.draw = ImageDraw.Draw(self.img)
        self.w = w
        self.h = h
        self.cx = w // 2
        self.cy = h // 2

    def save(self, path):
        self.img.save(path)

    def poly(self, points, fill, outline=None, width=1):
        self.draw.polygon(points, fill=fill, outline=outline, width=width)

    def ellipse(self, bbox, fill=None, outline=None, width=1):
        self.draw.ellipse(bbox, fill=fill, outline=outline, width=width)

    def rect(self, bbox, fill=None, outline=None, width=1):
        self.draw.rectangle(bbox, fill=fill, outline=outline, width=width)

    def line(self, points, fill, width=1):
        self.draw.line(points, fill=fill, width=width)

    # Union saucer
    def union_saucer(self, scale, pal):
        cx, cy = self.cx, self.cy
        r = int(min(self.w, self.h) * 0.35 * scale)

        # Main saucer
        self.ellipse([cx-r, cy-r*0.5, cx+r, cy+r*0.5], fill=pal['hull_dark'])
        self.ellipse([cx-r+2, cy-r*0.5+2, cx+r-2, cy+r*0.5-2], fill=pal['hull_mid'])
        self.ellipse([cx-r+4, cy-r*0.5+4, cx+r-4, cy+r*0.5-4], fill=pal['hull_light'])

        # Rim
        self.ellipse([cx-r, cy-r*0.5, cx+r, cy+r*0.5], outline=pal['accent'], width=2)

        # Central dome
        dome_r = int(r * 0.3)
        self.ellipse([cx-dome_r, cy-dome_r*0.6, cx+dome_r, cy+dome_r*0.6], fill=pal['hull_dark'])
        self.ellipse([cx-dome_r+2, cy-dome_r*0.6+2, cx+dome_r-2, cy+dome_r*0.6-2], fill=pal['hull_mid'])

        # Bridge
        self.ellipse([cx-3, cy-4, cx+3, cy+2], fill=pal['window'])

        # Engineering (ventral)
        eng_w = int(r * 0.5)
        eng_h = int(r * 0.5)
        self.poly([
            (cx-eng_w, cy+r*0.3),
            (cx-eng_w//2, cy+r*0.3+eng_h),
            (cx+eng_w//2, cy+r*0.3+eng_h),
            (cx+eng_w, cy+r*0.3),
        ], fill=pal['hull_dark'])
        self.poly([
            (cx-eng_w+2, cy+r*0.3+2),
            (cx-eng_w//2+2, cy+r*0.3+eng_h-2),
            (cx+eng_w//2-2, cy+r*0.3+eng_h-2),
            (cx+eng_w-2, cy+r*0.3+2),
        ], fill=pal['hull_mid'])

        # Nacelles
        nac_x = int(r * 1.2)
        nac_y = cy - int(r * 0.1)
        nac_l = int(r * 1.0)
        nac_h = int(r * 0.25)
        for side in [-1, 1]:
            x = cx + side * nac_x
            x0 = min(x, x - side * nac_l)
            x1 = max(x, x - side * nac_l)
            self.rect([x0, nac_y-nac_h, x1, nac_y+nac_h], fill=pal['hull_mid'])
            self.rect([x0+2, nac_y-nac_h+2, x1-2, nac_y+nac_h-2], fill=pal['hull_light'])
            collector_x = x - side * nac_l
            self.ellipse([collector_x-3, nac_y-4, collector_x+3, nac_y+4], fill=pal['accent'])
            self.ellipse([collector_x-1, nac_y-2, collector_x+1, nac_y+2], fill=pal['window'])

    # Krill warbird
    def krill_warbird(self, scale, pal):
        cx, cy = self.cx, self.cy
        w = int(self.w * 0.45 * scale)
        h = int(self.h * 0.6 * scale)

        wing_pts = [
            (cx, cy - h),
            (cx - w, cy + h//2),
            (cx - w//3, cy + h//4),
            (cx, cy + h//8),
            (cx + w//3, cy + h//4),
            (cx + w, cy + h//2),
        ]
        self.poly(wing_pts, fill=pal['hull_dark'])

        inner_pts = [
            (cx, cy - h + 4),
            (cx - w + 6, cy + h//2 - 3),
            (cx - w//3 + 3, cy + h//4 - 2),
            (cx, cy + h//8 + 2),
            (cx + w//3 - 3, cy + h//4 - 2),
            (cx + w - 6, cy + h//2 - 3),
        ]
        self.poly(inner_pts, fill=pal['hull_mid'])

        inner2_pts = [
            (cx, cy - h + 8),
            (cx - w + 10, cy + h//2 - 6),
            (cx - w//3 + 5, cy + h//4 - 4),
            (cx, cy + h//8 + 4),
            (cx + w//3 - 5, cy + h//4 - 4),
            (cx + w - 10, cy + h//2 - 6),
        ]
        self.poly(inner2_pts, fill=pal['hull_light'])

        # Cockpit
        self.ellipse([cx-6, cy-h+6, cx+6, cy-h+14], fill=pal['window'])
        self.ellipse([cx-4, cy-h+4, cx+4, cy-h+12], fill=pal['hull_dark'])

        # Engines
        for side in [-1, 1]:
            ex = cx + side * (w - 8)
            ey = cy + h//2 - 8
            ex0 = min(ex-2, ex+side*12)
            ex1 = max(ex-2, ex+side*12)
            self.rect([ex0, ey, ex1, ey+6], fill=pal['accent'])
            ex0 = min(ex-2, ex+side*8)
            ex1 = max(ex-2, ex+side*8)
            self.rect([ex0, ey+1, ex1, ey+5], fill=pal['window'])

    # Kaylon sphere with eye
    def kaylon_sphere(self, scale, pal):
        cx, cy = self.cx, self.cy
        r = int(min(self.w, self.h) * 0.35 * scale)

        self.ellipse([cx-r, cy-r, cx+r, cy+r], fill=pal['hull_dark'])
        self.ellipse([cx-r+2, cy-r+2, cx+r-2, cy+r-2], fill=pal['hull_mid'])
        self.ellipse([cx-r+4, cy-r+4, cx+r-4, cy+r-4], fill=pal['hull_light'])

        # Central eye
        eye_r = int(r * 0.3)
        self.ellipse([cx-eye_r, cy-eye_r, cx+eye_r, cy+eye_r], fill=pal['hull_dark'])
        iris_r = int(eye_r * 0.7)
        self.ellipse([cx-iris_r, cy-iris_r, cx+iris_r, cy+iris_r], fill=pal['eye'])
        pupil_r = int(iris_r * 0.4)
        self.ellipse([cx-pupil_r, cy-pupil_r, cx+pupil_r, cy+pupil_r], fill=(10, 10, 10))
        self.ellipse([cx-iris_r+3, cy-iris_r+3, cx-iris_r+7, cy-iris_r+7], fill=pal['eye_glow'])

        # Equatorial trench
        self.ellipse([cx-r, cy-2, cx+r, cy+2], fill=pal['hull_dark'])
        self.ellipse([cx-r+1, cy-1, cx+r-1, cy+1], fill=pal['accent'])

    # Moclan warship
    def moclan_warship(self, scale, pal):
        cx, cy = self.cx, self.cy
        w = int(self.w * 0.5 * scale)
        h = int(self.h * 0.45 * scale)

        hull_pts = [
            (cx - w//2, cy - h),
            (cx - w//2, cy + h//2),
            (cx - w//4, cy + h),
            (cx + w//4, cy + h),
            (cx + w//2, cy + h//2),
            (cx + w//2, cy - h),
        ]
        self.poly(hull_pts, fill=pal['hull_dark'])

        inner_pts = [
            (cx - w//2 + 4, cy - h + 4),
            (cx - w//2 + 4, cy + h//2 - 3),
            (cx - w//4 + 3, cy + h - 4),
            (cx + w//4 - 3, cy + h - 4),
            (cx + w//2 - 4, cy + h//2 - 3),
            (cx + w//2 - 4, cy - h + 4),
        ]
        self.poly(inner_pts, fill=pal['hull_mid'])

        inner2_pts = [
            (cx - w//2 + 8, cy - h + 8),
            (cx - w//2 + 8, cy + h//2 - 6),
            (cx - w//4 + 6, cy + h - 8),
            (cx + w//4 - 6, cy + h - 8),
            (cx + w//2 - 8, cy + h//2 - 6),
            (cx + w//2 - 8, cy - h + 8),
        ]
        self.poly(inner2_pts, fill=pal['hull_light'])

        # Armor plates
        for i in range(4):
            y = cy - h + 12 + i * (h * 2) // 5
            x1 = cx - w//2 + 8 + abs(i-1.5)*2
            x2 = cx + w//2 - 8 - abs(i-1.5)*2
            self.line([(x1, y), (x2, y)], fill=pal['panel'], width=2)

        # Bridge
        self.rect([cx-8, cy-h+8, cx+8, cy-h+16], fill=pal['hull_dark'])
        self.rect([cx-5, cy-h+6, cx+5, cy-h+14], fill=pal['window'])

        # Engines (4)
        for side in [-1, 1]:
            for j in [-1, 1]:
                ex = cx + side * (w//2 + 4)
                ey = cy + j * (h//3)
                ex0 = min(ex, ex - side * 10)
                ex1 = max(ex, ex - side * 10)
                self.rect([ex0, ey-5, ex1, ey+5], fill=pal['hull_dark'])
                ex0 = min(ex, ex - side * 8)
                ex1 = max(ex, ex - side * 8)
                self.rect([ex0, ey-3, ex1, ey+3], fill=pal['accent'])
                exhaust_x = ex - side * 10
                self.ellipse([exhaust_x-3, ey-4, exhaust_x+3, ey+4], fill=pal['accent'])

    # Calivon organic
    def calivon_organic(self, scale, pal):
        cx, cy = self.cx, self.cy
        r = int(min(self.w, self.h) * 0.35 * scale)

        pts = []
        for i in range(12):
            ang = i * 2 * math.pi / 12
            rad = r + int(6 * math.sin(ang * 3))
            pts.append((cx + int(rad * math.cos(ang)), cy + int(rad * math.sin(ang))))
        self.poly(pts, fill=pal['hull_dark'])

        pts2 = [(cx + int((r-4) * math.cos(i*2*math.pi/12)), cy + int((r-4) * math.sin(i*2*math.pi/12))) for i in range(12)]
        self.poly(pts2, fill=pal['hull_mid'])

        pts3 = [(cx + int((r-8) * math.cos(i*2*math.pi/12)), cy + int((r-8) * math.sin(i*2*math.pi/12))) for i in range(12)]
        self.poly(pts3, fill=pal['hull_light'])

        # Crystalline facets
        for i in range(6):
            ang = i * math.pi / 3
            x1 = cx + int(r * 0.4 * math.cos(ang))
            y1 = cy + int(r * 0.4 * math.sin(ang))
            x2 = cx + int(r * 0.85 * math.cos(ang))
            y2 = cy + int(r * 0.85 * math.sin(ang))
            self.line([(x1, y1), (x2, y2)], fill=pal['accent'], width=2)

        # Core
        self.ellipse([cx-10, cy-10, cx+10, cy+10], fill=pal['hull_dark'])
        self.ellipse([cx-6, cy-6, cx+6, cy+6], fill=pal['window'])

    # Motilali insectoid
    def motilali_insectoid(self, scale, pal):
        cx, cy = self.cx, self.cy
        w = int(self.w * 0.45 * scale)
        h = int(self.h * 0.35 * scale)

        segments = 3
        for s in range(segments):
            seg_y = cy - h + s * (2*h) // segments
            seg_w = w - abs(s - 1) * w // 2
            seg_h = h // segments
            self.ellipse([cx-seg_w, seg_y-seg_h, cx+seg_w, seg_y+seg_h], fill=pal['hull_dark'])
            self.ellipse([cx-seg_w+3, seg_y-seg_h+3, cx+seg_w-3, seg_y+seg_h-3], fill=pal['hull_mid'])
            self.ellipse([cx-seg_w+6, seg_y-seg_h+6, cx+seg_w-6, seg_y+seg_h-6], fill=pal['hull_light'])

        # Wings
        wing_pts = [
            (cx, cy),
            (cx - w*2, cy - h),
            (cx - w, cy),
            (cx - w*2, cy + h),
        ]
        self.poly(wing_pts, fill=pal['hull_dark'])
        self.poly([
            (cx, cy),
            (cx - w*2 + 4, cy - h + 3),
            (cx - w + 3, cy),
            (cx - w*2 + 4, cy + h - 3),
        ], fill=pal['hull_mid'])

        wing_pts2 = [
            (cx, cy),
            (cx + w*2, cy - h),
            (cx + w, cy),
            (cx + w*2, cy + h),
        ]
        self.poly(wing_pts2, fill=pal['hull_dark'])
        self.poly([
            (cx, cy),
            (cx + w*2 - 4, cy - h + 3),
            (cx + w - 3, cy),
            (cx + w*2 - 4, cy + h - 3),
        ], fill=pal['hull_mid'])

        # Wing veins
        for side in [-1, 1]:
            for i in range(2):
                x2 = cx + side * (w*2 - 6) * (i+1) // 3
                y2 = cy + (h - 6) * (1 if i==0 else -1)
                self.line([(cx, cy), (x2, y2)], fill=pal['accent'], width=1)

        # Head
        self.ellipse([cx-7, cy-h-10, cx+7, cy-h+4], fill=pal['hull_dark'])
        self.ellipse([cx-4, cy-h-8, cx+4, cy-h+2], fill=pal['window'])

    # Freighter/transport box
    def freighter_box(self, scale, pal):
        cx, cy = self.cx, self.cy
        w = int(self.w * 0.35 * scale)
        h = int(self.h * 0.6 * scale)

        self.rect([cx-w, cy-h, cx+w, cy+h], fill=pal['hull_dark'])
        self.rect([cx-w+3, cy-h+3, cx+w-3, cy+h-3], fill=pal['hull_mid'])
        self.rect([cx-w+6, cy-h+6, cx+w-6, cy+h-6], fill=pal['hull_light'])

        # Cargo containers
        for i in range(4):
            y = cy - h + 12 + i * (2*h - 24) // 4
            self.rect([cx-w+6, y, cx-w+18, y+14], fill=pal['hull_mid'])
            self.rect([cx-w+8, y+2, cx-w+16, y+12], fill=pal['hull_light'])
            self.rect([cx+w-18, y, cx+w-6, y+14], fill=pal['hull_mid'])
            self.rect([cx+w-16, y+2, cx+w-8, y+12], fill=pal['hull_light'])

        # Bridge
        self.rect([cx-10, cy-h-10, cx+10, cy-h+2], fill=pal['hull_dark'])
        self.rect([cx-6, cy-h-8, cx+6, cy-h], fill=pal['window'])

        # Engines
        for side in [-1, 1]:
            ex0 = min(cx+side*(w+3), cx+side*(w+15))
            ex1 = max(cx+side*(w+3), cx+side*(w+15))
            self.rect([ex0, cy+h-12, ex1, cy+h+4], fill=pal['hull_dark'])
            self.ellipse([cx+side*(w+15)-4, cy+h-8, cx+side*(w+15)+4, cy+h+4], fill=pal['accent'])


SHAPE_FUNCS = {
    'union_saucer': 'union_saucer',
    'krill_warbird': 'krill_warbird',
    'kaylon_sphere': 'kaylon_sphere',
    'moclan_warship': 'moclan_warship',
    'calivon_organic': 'calivon_organic',
    'motilali_insectoid': 'motilali_insectoid',
    'freighter_box': 'freighter_box',
}

# Ship -> (shape, palette, scale, canvas_key)
THUMB_SHIPS = {
    # UNION
    'Shuttle': ('union_saucer', 'union', 0.7, 'fighter'),
    'Sparrow': ('union_saucer', 'union', 0.8, 'fighter'),
    'Scout': ('union_saucer', 'union', 0.85, 'fighter'),
    'Dagger': ('union_saucer', 'union', 0.9, 'fighter'),
    'Flivver': ('union_saucer', 'union', 0.9, 'fighter'),
    'Wasp': ('union_saucer', 'union', 0.6, 'drone'),
    'Rainmaker': ('union_saucer', 'union', 1.0, 'fighter'),
    'Gunboat': ('union_saucer', 'union', 0.95, 'corvette'),
    'Lance': ('union_saucer', 'union', 1.05, 'corvette'),
    'Combat Drone': ('union_saucer', 'union', 0.7, 'drone'),
    'Surveillance Drone': ('kaylon_sphere', 'kaylon', 0.6, 'drone'),
    'Dropship': ('union_saucer', 'union', 0.9, 'transport'),
    'Heavy Shuttle': ('union_saucer', 'union', 0.85, 'fighter'),
    'Arrow': ('union_saucer', 'union', 0.95, 'fighter'),
    'Aerie': ('union_saucer', 'union', 1.0, 'corvette'),
    'Blackbird': ('union_saucer', 'union', 1.0, 'corvette'),
    'Enforcer': ('union_saucer', 'union', 1.05, 'corvette'),
    'Falcon': ('union_saucer', 'union', 1.0, 'corvette'),
    'Finch': ('union_saucer', 'union', 0.9, 'fighter'),
    'Firebird': ('union_saucer', 'union', 1.1, 'destroyer'),
    'Hawk': ('union_saucer', 'union', 1.0, 'corvette'),
    'Jackal': ('union_saucer', 'union', 0.9, 'fighter'),
    'Osprey': ('union_saucer', 'union', 0.85, 'fighter'),
    'Quicksilver': ('union_saucer', 'union', 1.1, 'destroyer'),
    'Saber': ('union_saucer', 'union', 1.1, 'destroyer'),
    'Vanguard': ('union_saucer', 'union', 1.2, 'cruiser'),
    'Corvette': ('krill_warbird', 'krill', 1.0, 'corvette'),
    'Frigate': ('union_saucer', 'union', 1.15, 'frigate'),
    'Cruiser': ('union_saucer', 'union', 1.2, 'cruiser'),
    'Carrier': ('union_saucer', 'union', 1.3, 'carrier'),
    'Auxiliary': ('union_saucer', 'union', 1.2, 'cruiser'),
    'Argosy': ('union_saucer', 'union', 1.0, 'transport'),
    'Clipper': ('union_saucer', 'union', 1.1, 'transport'),
    'Freighter': ('freighter_box', 'union', 1.0, 'freighter'),
    'Bulk Freighter': ('freighter_box', 'union', 1.2, 'freighter'),
    'Container Transport': ('freighter_box', 'union', 1.15, 'freighter'),
    'Hauler': ('freighter_box', 'union', 1.0, 'freighter'),
    'Hauler II': ('freighter_box', 'union', 1.1, 'freighter'),
    'Hauler III': ('freighter_box', 'union', 1.2, 'freighter'),
    'Star Barge': ('freighter_box', 'union', 1.15, 'transport'),
    'Star Queen': ('union_saucer', 'union', 1.25, 'carrier'),
    'Mule': ('freighter_box', 'union', 0.9, 'freighter'),
    'Hogshead': ('freighter_box', 'union', 1.1, 'freighter'),
    'Scrapper': ('freighter_box', 'union', 0.95, 'freighter'),
    'Modified Argosy': ('union_saucer', 'union', 1.05, 'transport'),

    # KRILL
    'Cutthroat': ('krill_warbird', 'krill', 0.9, 'corvette'),
    'Nighthawk': ('krill_warbird', 'krill', 1.1, 'destroyer'),
    'Raven': ('krill_warbird', 'krill', 1.0, 'destroyer'),
    'Headhunter': ('krill_warbird', 'krill', 1.0, 'destroyer'),
    'Barb': ('krill_warbird', 'krill', 0.8, 'corvette'),
    'Boxwing': ('krill_warbird', 'krill', 0.85, 'corvette'),

    # KAYLON
    'Fury': ('kaylon_sphere', 'kaylon', 0.8, 'fighter'),
    'Skein': ('kaylon_sphere', 'kaylon', 1.0, 'corvette'),
    'Splinter': ('kaylon_sphere', 'kaylon', 1.0, 'corvette'),
    'Roost': ('kaylon_sphere', 'kaylon', 1.0, 'destroyer'),
    'Nest': ('kaylon_sphere', 'kaylon', 1.1, 'cruiser'),
    'Surveillance Drone': ('kaylon_sphere', 'kaylon', 0.6, 'drone'),
    'Behemoth': ('kaylon_sphere', 'kaylon', 1.5, 'dreadnought'),
    'Berserker': ('kaylon_sphere', 'kaylon', 0.9, 'frigate'),

    # MOCLAN
    'Bactrian': ('moclan_warship', 'moclan', 1.1, 'destroyer'),
    'Bulwark': ('moclan_warship', 'moclan', 1.1, 'cruiser'),
    'Dreadnought': ('moclan_warship', 'moclan', 1.3, 'dreadnought'),
    'Protector': ('moclan_warship', 'moclan', 1.0, 'cruiser'),
    'Sunder': ('moclan_warship', 'moclan', 1.1, 'battlecruiser'),
    'Valkyrie': ('moclan_warship', 'moclan', 1.0, 'battlecruiser'),
    'Bounder': ('moclan_warship', 'moclan', 1.15, 'destroyer'),
    'Monitor': ('moclan_warship', 'moclan', 1.0, 'station'),
    'Bastion': ('moclan_warship', 'moclan', 1.0, 'station'),

    # CALIVON
    'Leviathan': ('calivon_organic', 'calivon', 1.3, 'battleship'),
    'Mammoth': ('calivon_organic', 'calivon', 1.1, 'battlecruiser'),
    'Manta': ('calivon_organic', 'calivon', 1.0, 'cruiser'),

    # MOTILALI
    'Aphid': ('motilali_insectoid', 'motilali', 0.7, 'fighter'),
    'Grasshopper': ('motilali_insectoid', 'motilali', 0.8, 'fighter'),
    'Centipede': ('motilali_insectoid', 'motilali', 1.0, 'corvette'),
}


def build_thumb(name, shape_key, pal_name, scale, canvas_key):
    pal = PALETTES[pal_name]
    cw, ch = THUMB_CANVAS[canvas_key]
    canvas = ThumbCanvas(cw, ch)
    func = getattr(canvas, shape_key)
    func(scale, pal)

    # Harden alpha
    arr = np.array(canvas.img)
    arr[:,:,3] = np.where(arr[:,:,3] >= 140, 255, 0)
    mask = arr[:,:,3] > 0
    eroded = binary_erosion(mask)
    arr[:,:,3] = np.where(mask & ~eroded, 0, arr[:,:,3])
    canvas.img = Image.fromarray(arr)

    safe_name = name.lower().replace(' ', '_').replace('-', '_')
    out_path = os.path.join('images/thumbnail', safe_name + '.png')
    canvas.save(out_path)
    return out_path


def main():
    print(f"Generating {len(THUMB_SHIPS)} detailed faction thumbnails...")

    for ship_name, (shape_key, pal_name, scale, canvas_key) in THUMB_SHIPS.items():
        shape_func = SHAPE_FUNCS[shape_key]
        build_thumb(ship_name, shape_func, pal_name, scale, canvas_key)
        print(f"  {ship_name:25s} -> {shape_key:20s} {pal_name:10s} scale={scale}")

    # Copy special mappings ONLY for ships not in THUMB_SHIPS
    special_copies = [
        ('class c freighter', 'class_c_freighter'),
        ('star barge', 'star_barge'),
        ('star queen', 'star_queen'),
        ('heavy shuttle', 'heavy_shuttle'),
        ('surveillance drone', 'surveillance_drone'),
        ('combat drone', 'combat_drone'),
        ('bulk freighter', 'bulk_freighter'),
        ('container transport', 'container_transport'),
        ('hauler ii', 'hauler_ii'),
        ('hauler iii', 'hauler_iii'),
        ('modified argosy', 'modified_argosy'),
    ]
    generated_names = {n.lower().replace(' ', '_').replace('-', '_') for n in THUMB_SHIPS}
    for src, dst in special_copies:
        if dst in generated_names:
            continue
        src_path = f'images/thumbnail/{src}.png'
        dst_path = f'images/thumbnail/{dst}.png'
        if os.path.exists(src_path):
            import shutil
            shutil.copy2(src_path, dst_path)
            print(f"  Copied {src} -> {dst}")

    # Motilali from hai (only if not generated)
    for src, dst in [('hai aphid', 'aphid'), ('hai centipede', 'centipede'), ('hai grasshopper', 'grasshopper')]:
        if dst in generated_names:
            continue
        src_path = f'images/thumbnail/{src}.png'
        dst_path = f'images/thumbnail/{dst}.png'
        if os.path.exists(src_path):
            import shutil
            shutil.copy2(src_path, dst_path)
            print(f"  Copied {src} -> {dst}")

    # Nighthawk, Valkyrie, Raven from pirate/m variants (only if not generated)
    for src, dst in [('pirate nighthawk', 'nighthawk'), ('pirate valkyrie', 'valkyrie'), ('mravene', 'raven')]:
        if dst in generated_names:
            continue
        src_path = f'images/thumbnail/{src}.png'
        dst_path = f'images/thumbnail/{dst}.png'
        if os.path.exists(src_path):
            import shutil
            shutil.copy2(src_path, dst_path)
            print(f"  Copied {src} -> {dst}")

    print("\nDone! All thumbnails regenerated with detailed faction styling.")


if __name__ == '__main__':
    main()