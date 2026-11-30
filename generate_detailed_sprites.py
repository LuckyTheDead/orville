#!/usr/bin/env python3
"""High-quality sprite generator for Endless Sky Orville mod.
Produces detailed geometric ship silhouettes matching original art style per faction."""

import os
import sys
import numpy as np
from scipy.ndimage import binary_erosion
from PIL import Image, ImageDraw
import math

# Faction palettes extracted from original sprites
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

# Canvas sizes per ship class (width, height)
CANVAS = {
    'shuttle': (110, 150),
    'fighter': (110, 150),
    'interceptor': (110, 150),
    'scout': (110, 150),
    'corvette': (140, 200),
    'frigate': (160, 220),
    'destroyer': (160, 220),
    'cruiser': (180, 250),
    'battlecruiser': (200, 280),
    'battleship': (220, 320),
    'carrier': (220, 320),
    'dreadnought': (220, 320),
    'freighter': (160, 220),
    'transport': (160, 220),
    'station': (200, 200),
    'drone': (80, 100),
}


class SpriteCanvas:
    def __init__(self, w, h):
        self.img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
        self.draw = ImageDraw.Draw(self.img)
        self.w = w
        self.h = h
        self.cx = w // 2
        self.cy = h // 2

    def save(self, path):
        self.img.save(path)

    # Basic drawing primitives
    def poly(self, points, fill, outline=None, width=1):
        self.draw.polygon(points, fill=fill, outline=outline, width=width)

    def ellipse(self, bbox, fill=None, outline=None, width=1):
        self.draw.ellipse(bbox, fill=fill, outline=outline, width=width)

    def rect(self, bbox, fill=None, outline=None, width=1):
        self.draw.rectangle(bbox, fill=fill, outline=outline, width=width)

    def line(self, points, fill, width=1):
        self.draw.line(points, fill=fill, width=width)

    # Ship shape builders
    def saucer_hull(self, scale, pal, detail=True):
        """Classic Union saucer - circular primary hull with engineering section"""
        r = int(35 * scale)
        cx, cy = self.cx, self.cy

        # Main saucer - layered for depth
        self.ellipse([cx-r, cy-r*0.6, cx+r, cy+r*0.6], fill=pal['hull_dark'])
        self.ellipse([cx-r+4, cy-r*0.6+4, cx+r-4, cy+r*0.6-4], fill=pal['hull_mid'])
        self.ellipse([cx-r+8, cy-r*0.6+8, cx+r-8, cy+r*0.6-8], fill=pal['hull_light'])

        if detail:
            # Saucer rim
            self.ellipse([cx-r, cy-r*0.6, cx+r, cy+r*0.6], outline=pal['accent'], width=2)
            # Central dome
            dome_r = int(r * 0.35)
            self.ellipse([cx-dome_r, cy-dome_r*0.7, cx+dome_r, cy+dome_r*0.7], fill=pal['hull_dark'])
            self.ellipse([cx-dome_r+3, cy-dome_r*0.7+3, cx+dome_r-3, cy+dome_r*0.7-3], fill=pal['hull_mid'])
            # Bridge window
            self.ellipse([cx-4, cy-6, cx+4, cy+2], fill=pal['window'])

            # Engineering hull (ventral)
            eng_w = int(r * 0.6)
            eng_h = int(r * 0.8)
            self.poly([
                (cx-eng_w, cy+r*0.4),
                (cx-eng_w//2, cy+r*0.4+eng_h),
                (cx+eng_w//2, cy+r*0.4+eng_h),
                (cx+eng_w, cy+r*0.4),
            ], fill=pal['hull_dark'])
            self.poly([
                (cx-eng_w+3, cy+r*0.4+3),
                (cx-eng_w//2+3, cy+r*0.4+eng_h-3),
                (cx+eng_w//2-3, cy+r*0.4+eng_h-3),
                (cx+eng_w-3, cy+r*0.4+3),
            ], fill=pal['hull_mid'])

            # Nacelles
            nac_x = int(r * 1.3)
            nac_y = cy - int(r * 0.2)
            nac_l = int(r * 1.2)
            nac_h = int(r * 0.35)
            for side in [-1, 1]:
                x = cx + side * nac_x
                x0 = min(x, x - side * nac_l)
                x1 = max(x, x - side * nac_l)
                self.rect([x0, nac_y-nac_h, x1, nac_y+nac_h], fill=pal['hull_mid'])
                self.rect([x0+2, nac_y-nac_h+2, x1-2, nac_y+nac_h-2], fill=pal['hull_light'])
                # Bussard collectors
                collector_x = x - side * nac_l
                self.ellipse([collector_x-4, nac_y-6, collector_x+4, nac_y+6], fill=pal['accent'])
                self.ellipse([collector_x-2, nac_y-3, collector_x+2, nac_y+3], fill=pal['eye_glow'] if 'eye_glow' in pal else pal['accent'])

            # Panel lines
            for i in range(-2, 3):
                ang = i * 0.3
                x1 = cx + int(r * 0.85 * math.sin(ang))
                y1 = cy + int(r * 0.5 * math.cos(ang))
                x2 = cx + int(r * 0.95 * math.sin(ang))
                y2 = cy + int(r * 0.55 * math.cos(ang))
                self.line([(x1, y1), (x2, y2)], fill=pal['panel'], width=1)

    def krill_warbird(self, scale, pal, detail=True):
        """Krill angular warbird - sharp triangular wings, pointed nose"""
        cx, cy = self.cx, self.cy
        w = int(50 * scale)
        h = int(60 * scale)

        # Main wing structure - sharp arrowhead
        wing_pts = [
            (cx, cy - h),           # Nose
            (cx - w, cy + h//2),    # Port wingtip
            (cx - w//3, cy + h//4), # Port inner
            (cx, cy + h//8),        # Center notch
            (cx + w//3, cy + h//4), # Starboard inner
            (cx + w, cy + h//2),    # Starboard wingtip
        ]
        self.poly(wing_pts, fill=pal['hull_dark'])
        inner_pts = [
            (cx, cy - h + 6),
            (cx - w + 8, cy + h//2 - 4),
            (cx - w//3 + 4, cy + h//4 - 2),
            (cx, cy + h//8 + 2),
            (cx + w//3 - 4, cy + h//4 - 2),
            (cx + w - 8, cy + h//2 - 4),
        ]
        self.poly(inner_pts, fill=pal['hull_mid'])
        inner2_pts = [
            (cx, cy - h + 12),
            (cx - w + 14, cy + h//2 - 8),
            (cx - w//3 + 7, cy + h//4 - 4),
            (cx, cy + h//8 + 4),
            (cx + w//3 - 7, cy + h//4 - 4),
            (cx + w - 14, cy + h//2 - 8),
        ]
        self.poly(inner2_pts, fill=pal['hull_light'])

        if detail:
            # Central spine
            self.poly([
                (cx-3, cy-h+10),
                (cx+3, cy-h+10),
                (cx+2, cy+h//2-10),
                (cx-2, cy+h//2-10),
            ], fill=pal['hull_dark'])

            # Cockpit
            self.ellipse([cx-8, cy-h+5, cx+8, cy-h+15], fill=pal['window'])
            self.ellipse([cx-6, cy-h+3, cx+6, cy-h+13], fill=pal['hull_dark'])

            # Engine exhausts
            for side in [-1, 1]:
                ex = cx + side * (w - 10)
                ey = cy + h//2 - 10
                ex0 = min(ex-2, ex+side*15)
                ex1 = max(ex-2, ex+side*15)
                self.rect([ex0, ey, ex1, ey+8], fill=pal['accent'])
                ex0 = min(ex-2, ex+side*10)
                ex1 = max(ex-2, ex+side*10)
                self.rect([ex0, ey+2, ex1, ey+6], fill=pal['window'])

            # Panel lines on wings
            for i in range(4):
                y = cy - h//2 + i * h//4
                x1 = cx - (w * (h//2 - y)) // (h//2)
                x2 = cx + (w * (h//2 - y)) // (h//2)
                self.line([(x1, y), (x2, y)], fill=pal['panel'], width=1)

    def krill_interceptor(self, scale, pal, detail=True):
        """Krill fast interceptor - sleek needle-nose with swept wings"""
        cx, cy = self.cx, self.cy
        w = int(35 * scale)
        h = int(55 * scale)

        # Needle nose with swept-back wings
        wing_pts = [
            (cx, cy - h),              # Sharp nose
            (cx - w, cy + h//3),       # Port wingtip (swept back)
            (cx - w//4, cy + h//6),    # Port wing root
            (cx, cy + h//10),          # Center body
            (cx + w//4, cy + h//6),    # Starboard wing root
            (cx + w, cy + h//3),       # Starboard wingtip
        ]
        self.poly(wing_pts, fill=pal['hull_dark'])

        inner_pts = [
            (cx, cy - h + 5),
            (cx - w + 6, cy + h//3 - 3),
            (cx - w//4 + 3, cy + h//6 - 2),
            (cx, cy + h//10 + 2),
            (cx + w//4 - 3, cy + h//6 - 2),
            (cx + w - 6, cy + h//3 - 3),
        ]
        self.poly(inner_pts, fill=pal['hull_mid'])

        inner2_pts = [
            (cx, cy - h + 9),
            (cx - w + 10, cy + h//3 - 6),
            (cx - w//4 + 5, cy + h//6 - 4),
            (cx, cy + h//10 + 4),
            (cx + w//4 - 5, cy + h//6 - 4),
            (cx + w - 10, cy + h//3 - 6),
        ]
        self.poly(inner2_pts, fill=pal['hull_light'])

        if detail:
            # Central spine
            self.poly([
                (cx-2, cy-h+8),
                (cx+2, cy-h+8),
                (cx+1, cy+h//3-8),
                (cx-1, cy+h//3-8),
            ], fill=pal['hull_dark'])

            # Cockpit - smaller, more forward
            self.ellipse([cx-5, cy-h+6, cx+5, cy-h+14], fill=pal['window'])
            self.ellipse([cx-3, cy-h+4, cx+3, cy-h+12], fill=pal['hull_dark'])

            # Twin engines (rear)
            for side in [-1, 1]:
                ex = cx + side * (w - 6)
                ey = cy + h//3 - 8
                ex0 = min(ex-1, ex+side*10)
                ex1 = max(ex-1, ex+side*10)
                self.rect([ex0, ey, ex1, ey+6], fill=pal['accent'])
                ex0 = min(ex-1, ex+side*7)
                ex1 = max(ex-1, ex+side*7)
                self.rect([ex0, ey+1, ex1, ey+5], fill=pal['window'])

            # Wing panel lines
            for i in range(3):
                y = cy - h//3 + i * h//5
                x1 = cx - (w * (h//3 - y)) // (h//3)
                x2 = cx + (w * (h//3 - y)) // (h//3)
                self.line([(x1, y), (x2, y)], fill=pal['panel'], width=1)

    def kaylon_sphere(self, scale, pal, detail=True):
        """Kaylon spherical ship with central eye"""
        cx, cy = self.cx, self.cy
        r = int(45 * scale)

        # Main sphere - layered
        self.ellipse([cx-r, cy-r, cx+r, cy+r], fill=pal['hull_dark'])
        self.ellipse([cx-r+4, cy-r+4, cx+r-4, cy+r-4], fill=pal['hull_mid'])
        self.ellipse([cx-r+8, cy-r+8, cx+r-8, cy+r-8], fill=pal['hull_light'])

        if detail:
            # Central eye - the defining Kaylon feature
            eye_r = int(r * 0.35)
            # Eye socket
            self.ellipse([cx-eye_r, cy-eye_r, cx+eye_r, cy+eye_r], fill=pal['hull_dark'])
            # Eye iris
            iris_r = int(eye_r * 0.7)
            self.ellipse([cx-iris_r, cy-iris_r, cx+iris_r, cy+iris_r], fill=pal['eye'])
            # Pupil
            pupil_r = int(iris_r * 0.4)
            self.ellipse([cx-pupil_r, cy-pupil_r, cx+pupil_r, cy+pupil_r], fill=(10, 10, 10))
            # Eye glow/reflection
            self.ellipse([cx-iris_r+4, cy-iris_r+4, cx-iris_r+10, cy-iris_r+10], fill=pal['eye_glow'])

            # Equatorial trench
            self.ellipse([cx-r, cy-3, cx+r, cy+3], fill=pal['hull_dark'])
            self.ellipse([cx-r+2, cy-2, cx+r-2, cy+2], fill=pal['accent'])

            # Hull plating segments
            for i in range(8):
                ang = i * math.pi / 4
                x1 = cx + int(r * 0.7 * math.cos(ang))
                y1 = cy + int(r * 0.7 * math.sin(ang))
                x2 = cx + int(r * 0.95 * math.cos(ang))
                y2 = cy + int(r * 0.95 * math.sin(ang))
                self.line([(x1, y1), (x2, y2)], fill=pal['panel'], width=2)

            # Weapon ports (small dots around equator)
            for i in range(12):
                ang = i * math.pi / 6
                x = cx + int(r * 0.85 * math.cos(ang))
                y = cy + int(r * 0.85 * math.sin(ang))
                self.ellipse([x-2, y-2, x+2, y+2], fill=pal['accent'])

    def moclan_warship(self, scale, pal, detail=True):
        """Moclan heavy warship - blocky, armored, gold/brown"""
        cx, cy = self.cx, self.cy
        w = int(55 * scale)
        h = int(45 * scale)

        # Main hull - rectangular with angled bow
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
            (cx - w//2 + 6, cy - h + 6),
            (cx - w//2 + 6, cy + h//2 - 4),
            (cx - w//4 + 4, cy + h - 6),
            (cx + w//4 - 4, cy + h - 6),
            (cx + w//2 - 6, cy + h//2 - 4),
            (cx + w//2 - 6, cy - h + 6),
        ]
        self.poly(inner_pts, fill=pal['hull_mid'])

        inner2_pts = [
            (cx - w//2 + 12, cy - h + 12),
            (cx - w//2 + 12, cy + h//2 - 8),
            (cx - w//4 + 8, cy + h - 12),
            (cx + w//4 - 8, cy + h - 12),
            (cx + w//2 - 12, cy + h//2 - 8),
            (cx + w//2 - 12, cy - h + 12),
        ]
        self.poly(inner2_pts, fill=pal['hull_light'])

        if detail:
            # Armor plates
            for i in range(5):
                y = cy - h + 20 + i * (h * 2) // 5
                x1 = cx - w//2 + 10 + abs(i-2)*3
                x2 = cx + w//2 - 10 - abs(i-2)*3
                self.line([(x1, y), (x2, y)], fill=pal['panel'], width=2)

            # Bridge
            self.rect([cx-12, cy-h+5, cx+12, cy-h+15], fill=pal['hull_dark'])
            self.rect([cx-8, cy-h+3, cx+8, cy-h+13], fill=pal['window'])

            # Heavy engines (4)
            for i, side in enumerate([-1, 1]):
                for j in [-1, 1]:
                    ex = cx + side * (w//2 + 5)
                    ey = cy + j * (h//3)
                    ex0 = min(ex, ex - side * 15)
                    ex1 = max(ex, ex - side * 15)
                    self.rect([ex0, ey-8, ex1, ey+8], fill=pal['hull_dark'])
                    ex0 = min(ex, ex - side * 12)
                    ex1 = max(ex, ex - side * 12)
                    self.rect([ex0, ey-5, ex1, ey+5], fill=pal['accent'])
                    # Exhaust
                    exhaust_x = ex - side * 15
                    self.ellipse([exhaust_x-4, ey-6, exhaust_x+4, ey+6], fill=pal['accent'])

            # Weapon hardpoints
            for side in [-1, 1]:
                x0 = min(cx+side*w//2-5, cx+side*w//2+10)
                x1 = max(cx+side*w//2-5, cx+side*w//2+10)
                y0 = cy-h//2
                y1 = cy-h//2+15
                self.rect([x0, y0, x1, y1], fill=pal['hull_mid'])
                self.ellipse([cx+side*w//2-2, cy-h//2+5, cx+side*w//2+8, cy-h//2+15], fill=pal['accent'])

    def calivon_organic(self, scale, pal, detail=True):
        """Calivon organic/crystalline design"""
        cx, cy = self.cx, self.cy
        r = int(40 * scale)

        # Organic curved shape
        pts = []
        for i in range(16):
            ang = i * 2 * math.pi / 16
            rad = r + int(8 * math.sin(ang * 3))
            pts.append((cx + int(rad * math.cos(ang)), cy + int(rad * math.sin(ang))))
        self.poly(pts, fill=pal['hull_dark'])

        pts2 = [(cx + int((r-6) * math.cos(i*2*math.pi/16)), cy + int((r-6) * math.sin(i*2*math.pi/16))) for i in range(16)]
        self.poly(pts2, fill=pal['hull_mid'])

        pts3 = [(cx + int((r-12) * math.cos(i*2*math.pi/16)), cy + int((r-12) * math.sin(i*2*math.pi/16))) for i in range(16)]
        self.poly(pts3, fill=pal['hull_light'])

        if detail:
            # Crystalline facets
            for i in range(8):
                ang = i * math.pi / 4
                x1 = cx + int(r * 0.5 * math.cos(ang))
                y1 = cy + int(r * 0.5 * math.sin(ang))
                x2 = cx + int(r * 0.9 * math.cos(ang))
                y2 = cy + int(r * 0.9 * math.sin(ang))
                self.line([(x1, y1), (x2, y2)], fill=pal['accent'], width=2)

            # Central core
            self.ellipse([cx-15, cy-15, cx+15, cy+15], fill=pal['hull_dark'])
            self.ellipse([cx-10, cy-10, cx+10, cy+10], fill=pal['window'])

            # Energy tendrils
            for i in range(6):
                ang = i * math.pi / 3
                x = cx + int(r * 1.1 * math.cos(ang))
                y = cy + int(r * 1.1 * math.sin(ang))
                self.ellipse([x-4, y-4, x+4, y+4], fill=pal['accent'])
                self.ellipse([x-2, y-2, x+2, y+2], fill=pal['window'])

    def motilali_insectoid(self, scale, pal, detail=True):
        """Motilali insectoid - segmented, organic curves"""
        cx, cy = self.cx, self.cy
        w = int(45 * scale)
        h = int(35 * scale)

        # Main body - segmented
        segments = 4
        for s in range(segments):
            seg_y = cy - h + s * (2*h) // segments
            seg_w = w - abs(s - 1.5) * w // 3
            seg_h = h // segments
            inset1 = min(4, seg_h // 2)
            inset2 = min(8, seg_h // 2)
            self.ellipse([cx-seg_w, seg_y-seg_h, cx+seg_w, seg_y+seg_h], fill=pal['hull_dark'])
            self.ellipse([cx-seg_w+inset1, seg_y-seg_h+inset1, cx+seg_w-inset1, seg_y+seg_h-inset1], fill=pal['hull_mid'])
            self.ellipse([cx-seg_w+inset2, seg_y-seg_h+inset2, cx+seg_w-inset2, seg_y+seg_h-inset2], fill=pal['hull_light'])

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
            (cx - w*2 + 6, cy - h + 4),
            (cx - w + 4, cy),
            (cx - w*2 + 6, cy + h - 4),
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
            (cx + w*2 - 6, cy - h + 4),
            (cx + w - 4, cy),
            (cx + w*2 - 6, cy + h - 4),
        ], fill=pal['hull_mid'])

        if detail:
            # Wing veins
            for side in [-1, 1]:
                for i in range(3):
                    x1 = cx
                    y1 = cy
                    x2 = cx + side * (w*2 - 10) * (i+1) // 4
                    y2 = cy + (h - 10) * (1 if i%2==0 else -1)
                    self.line([(x1, y1), (x2, y2)], fill=pal['accent'], width=1)

            # Head/cockpit
            self.ellipse([cx-10, cy-h-15, cx+10, cy-h+5], fill=pal['hull_dark'])
            self.ellipse([cx-6, cy-h-12, cx+6, cy-h+2], fill=pal['window'])

    def freighter_box(self, scale, pal, detail=True):
        """Blocky freighter/transport"""
        cx, cy = self.cx, self.cy
        w = int(40 * scale)
        h = int(70 * scale)

        # Main hull
        self.rect([cx-w, cy-h, cx+w, cy+h], fill=pal['hull_dark'])
        self.rect([cx-w+4, cy-h+4, cx+w-4, cy+h-4], fill=pal['hull_mid'])
        self.rect([cx-w+8, cy-h+8, cx+w-8, cy+h-8], fill=pal['hull_light'])

        if detail:
            # Cargo containers
            for i in range(6):
                y = cy - h + 20 + i * (2*h - 40) // 6
                self.rect([cx-w+10, y, cx-w+30, y+20], fill=pal['hull_mid'])
                self.rect([cx-w+12, y+2, cx-w+28, y+18], fill=pal['hull_light'])
                self.rect([cx+w-30, y, cx+w-10, y+20], fill=pal['hull_mid'])
                self.rect([cx+w-28, y+2, cx+w-12, y+18], fill=pal['hull_light'])

            # Bridge
            self.rect([cx-15, cy-h-15, cx+15, cy-h+5], fill=pal['hull_dark'])
            self.rect([cx-10, cy-h-12, cx+10, cy-h-2], fill=pal['window'])

            # Engines
            for side in [-1, 1]:
                ex0 = min(cx+side*(w+5), cx+side*(w+25))
                ex1 = max(cx+side*(w+5), cx+side*(w+25))
                self.rect([ex0, cy+h-20, ex1, cy+h+5], fill=pal['hull_dark'])
                self.ellipse([cx+side*(w+25)-5, cy+h-15, cx+side*(w+25)+5, cy+h+5], fill=pal['accent'])

            # Panel lines
            for i in range(4):
                y = cy - h + 15 + i * (2*h - 30) // 4
                self.line([(cx-w+5, y), (cx+w-5, y)], fill=pal['panel'], width=1)


# Ship definitions: (shape_function, palette, scale, canvas_key)
SHIPS = {
    # PLANETARY UNION - saucer/cruiser style, teal-blue palette
    'Shuttle': ('saucer_hull', 'union', 0.7, 'shuttle'),
    'Sparrow': ('saucer_hull', 'union', 0.8, 'fighter'),
    'Scout': ('saucer_hull', 'union', 0.85, 'scout'),
    'Dagger': ('saucer_hull', 'union', 0.9, 'interceptor'),
    'Flivver': ('saucer_hull', 'union', 0.9, 'interceptor'),
    'Wasp': ('saucer_hull', 'union', 0.6, 'drone'),
    'Rainmaker': ('saucer_hull', 'union', 1.0, 'fighter'),
    'Gunboat': ('saucer_hull', 'union', 0.95, 'corvette'),
    'Lance': ('saucer_hull', 'union', 1.05, 'corvette'),
    'Combat Drone': ('saucer_hull', 'union', 0.7, 'drone'),
    'Surveillance Drone': ('saucer_hull', 'union', 0.7, 'drone'),
    'Dropship': ('saucer_hull', 'union', 0.9, 'transport'),
    'Heavy Shuttle': ('saucer_hull', 'union', 0.85, 'shuttle'),
    'Arrow': ('saucer_hull', 'union', 0.95, 'interceptor'),
    'Aerie': ('saucer_hull', 'union', 1.0, 'corvette'),
    'Blackbird': ('saucer_hull', 'union', 1.0, 'corvette'),
    'Enforcer': ('saucer_hull', 'union', 1.05, 'corvette'),
    'Falcon': ('saucer_hull', 'union', 1.0, 'corvette'),
    'Finch': ('saucer_hull', 'union', 0.9, 'scout'),
    'Firebird': ('saucer_hull', 'union', 1.1, 'destroyer'),
    'Hawk': ('saucer_hull', 'union', 1.0, 'corvette'),
    'Jackal': ('saucer_hull', 'union', 0.9, 'interceptor'),
    'Osprey': ('saucer_hull', 'union', 0.85, 'scout'),
    'Quicksilver': ('saucer_hull', 'union', 1.1, 'destroyer'),
    'Saber': ('saucer_hull', 'union', 1.1, 'destroyer'),
    'Vanguard': ('saucer_hull', 'union', 1.2, 'cruiser'),
    'Corvette': ('saucer_hull', 'union', 1.0, 'corvette'),
    'Frigate': ('saucer_hull', 'union', 1.15, 'frigate'),
    'Cruiser': ('saucer_hull', 'union', 1.2, 'cruiser'),
    'Carrier': ('saucer_hull', 'union', 1.3, 'carrier'),
    'Auxiliary': ('saucer_hull', 'union', 1.2, 'cruiser'),
    'Argosy': ('saucer_hull', 'union', 1.0, 'transport'),
    'Clipper': ('saucer_hull', 'union', 1.1, 'transport'),
    'Freighter': ('freighter_box', 'union', 1.0, 'freighter'),
    'Bulk Freighter': ('freighter_box', 'union', 1.2, 'freighter'),
    'Container Transport': ('freighter_box', 'union', 1.15, 'freighter'),
    'Hauler': ('freighter_box', 'union', 1.0, 'freighter'),
    'Hauler II': ('freighter_box', 'union', 1.1, 'freighter'),
    'Hauler III': ('freighter_box', 'union', 1.2, 'freighter'),
    'Star Barge': ('freighter_box', 'union', 1.15, 'transport'),
    'Star Queen': ('saucer_hull', 'union', 1.25, 'carrier'),
    'Mule': ('saucer_hull', 'union', 0.9, 'freighter'),
    'Hogshead': ('freighter_box', 'union', 1.1, 'freighter'),
    'Scrapper': ('freighter_box', 'union', 0.95, 'freighter'),
    'Modified Argosy': ('saucer_hull', 'union', 1.05, 'transport'),

    # KRILL - angular warbird, dark purple palette
    'Cutthroat': ('krill_warbird', 'krill', 0.9, 'corvette'),
    'Nighthawk': ('krill_warbird', 'krill', 1.1, 'destroyer'),
    'Raven': ('krill_warbird', 'krill', 1.0, 'destroyer'),
    'Headhunter': ('krill_interceptor', 'krill', 0.95, 'interceptor'),
    'Barb': ('krill_warbird', 'krill', 0.8, 'interceptor'),
    'Boxwing': ('krill_warbird', 'krill', 0.85, 'corvette'),
    'Arrow': ('krill_warbird', 'krill', 1.0, 'corvette'),
    'Corvette': ('krill_warbird', 'krill', 0.95, 'corvette'),

    # KAYLON - sphere with eye, dark teal with red eye
    'Fury': ('kaylon_sphere', 'kaylon', 0.8, 'fighter'),
    'Skein': ('kaylon_sphere', 'kaylon', 1.0, 'corvette'),
    'Splinter': ('kaylon_sphere', 'kaylon', 1.0, 'corvette'),
    'Roost': ('kaylon_sphere', 'kaylon', 1.0, 'destroyer'),
    'Nest': ('kaylon_sphere', 'kaylon', 1.1, 'cruiser'),
    'Surveillance Drone': ('kaylon_sphere', 'kaylon', 0.6, 'drone'),
    'Behemoth': ('kaylon_sphere', 'kaylon', 1.5, 'dreadnought'),
    'Berserker': ('kaylon_sphere', 'kaylon', 0.9, 'frigate'),

    # MOCLAN - blocky armored, gold/brown
    'Bactrian': ('moclan_warship', 'moclan', 1.1, 'destroyer'),
    'Barb': ('moclan_warship', 'moclan', 0.8, 'corvette'),
    'Boxwing': ('moclan_warship', 'moclan', 0.85, 'corvette'),
    'Bulwark': ('moclan_warship', 'moclan', 1.1, 'cruiser'),
    'Dreadnought': ('moclan_warship', 'moclan', 1.3, 'dreadnought'),
    'Protector': ('moclan_warship', 'moclan', 1.0, 'cruiser'),
    'Sunder': ('moclan_warship', 'moclan', 1.1, 'battlecruiser'),
    'Valkyrie': ('moclan_warship', 'moclan', 1.0, 'battlecruiser'),
    'Bounder': ('moclan_warship', 'moclan', 1.15, 'destroyer'),
    'Monitor': ('moclan_warship', 'moclan', 1.0, 'station'),
    'Bastion': ('moclan_warship', 'moclan', 1.0, 'station'),

    # CALIVON - organic crystalline, blue-purple
    'Leviathan': ('calivon_organic', 'calivon', 1.3, 'battleship'),
    'Mammoth': ('calivon_organic', 'calivon', 1.1, 'battlecruiser'),
    'Manta': ('calivon_organic', 'calivon', 1.0, 'cruiser'),

    # MOTILALI - insectoid, green
    'Aphid': ('motilali_insectoid', 'motilali', 0.7, 'fighter'),
    'Grasshopper': ('motilali_insectoid', 'motilali', 0.8, 'interceptor'),
    'Centipede': ('motilali_insectoid', 'motilali', 1.0, 'corvette'),
}


SHAPE_FUNCS = {
    'saucer_hull': 'saucer_hull',
    'krill_warbird': 'krill_warbird',
    'krill_interceptor': 'krill_interceptor',
    'kaylon_sphere': 'kaylon_sphere',
    'moclan_warship': 'moclan_warship',
    'calivon_organic': 'calivon_organic',
    'motilali_insectoid': 'motilali_insectoid',
    'freighter_box': 'freighter_box',
}


def build_sprite(name, shape_func, pal_name, scale, canvas_key):
    pal = PALETTES[pal_name]
    cw, ch = CANVAS[canvas_key]
    canvas = SpriteCanvas(cw, ch)
    func = getattr(canvas, shape_func)
    func(scale, pal, detail=True)
    # Harden alpha for collision mask compatibility
    arr = np.array(canvas.img)
    arr[:,:,3] = np.where(arr[:,:,3] >= 140, 255, 0)
    # Remove isolated opaque pixels
    mask = arr[:,:,3] > 0
    eroded = binary_erosion(mask)
    arr[:,:,3] = np.where(mask & ~eroded, 0, arr[:,:,3])
    canvas.img = Image.fromarray(arr)
    safe_name = name.lower().replace(' ', '_').replace('-', '_')
    out_path = os.path.join('images/ship', safe_name + '.png')
    canvas.save(out_path)
    return out_path


def main():
    import numpy as np
    from scipy.ndimage import binary_erosion

    print(f"Generating {len(SHIPS)} faction-appropriate sprites...")

    for ship_name, (shape_key, pal_name, scale, canvas_key) in SHIPS.items():
        shape_func = SHAPE_FUNCS[shape_key]
        build_sprite(ship_name, shape_func, pal_name, scale, canvas_key)
        print(f"  {ship_name:25s} -> {shape_key:20s} {pal_name:10s} scale={scale}")

    # Copy special files (space in name -> underscore)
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
    for src, dst in special_copies:
        src_path = f'images/ship/{src}.png'
        dst_path = f'images/ship/{dst}.png'
        if os.path.exists(src_path):
            import shutil
            shutil.copy2(src_path, dst_path)
            print(f"  Copied {src} -> {dst}")

    # Copy Motilali from hai sprites
    for src, dst in [('hai aphid', 'aphid'), ('hai centipede', 'centipede'), ('hai grasshopper', 'grasshopper')]:
        src_path = f'images/ship/{src}.png'
        dst_path = f'images/ship/{dst}.png'
        if os.path.exists(src_path):
            import shutil
            shutil.copy2(src_path, dst_path)
            print(f"  Copied {src} -> {dst}")

    print("\nDone! All sprites regenerated with detailed faction styling.")


if __name__ == '__main__':
    main()