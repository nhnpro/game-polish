#!/usr/bin/env python3
"""Procedural Seamless UI Surface Texture & 9-Slice Chrome Baker for game-polish (v8.2).

Generates deterministic, tileable toroidal-fBm surface textures (PNG/JPEG) plus
optional supersampled transparent RGBA 9-slice panel frames, crested buttons,
medallions, gauge housings and dividers with exact sliceInsets in manifest.json.

Presets (8 themes x 4 seamless materials = 32 textures; +40 chrome sprites with --chrome):
  - dark-fantasy      : obsidian_stone, dark_vellum, hammered_gold, forged_iron
  - underworld-occult : underworld_slate, spectral_vellum, tarot_foil, antique_bronze
  - sci-fi-glass      : brushed_titanium, carbon_weave, holo_scan_glass, anodized_cyan
  - cozy-wood         : warm_parchment, carved_oak, woven_linen, burnished_copper
  - arcade-chunky     : matte_cardstock, halftone_canvas, painted_wood, enamel_gold
  - tactical-slate    : gunmetal_steel, canvas_ripstop, bunker_concrete, tactical_brass
  - hextech-brass     : hextech_slate, arcane_vellum, hextech_brass, piltover_steel
  - cyberpunk-noir    : crimson_carbon, blood_steel, kiroshi_scan, anodized_crimson

Usage:
  python3 scripts/bake_ui_textures.py --preset cyberpunk-noir --out ./ui-textures --chrome
  python3 scripts/bake_ui_textures.py --preset all --out ./ui-textures --size 256 --chrome --css-vars --json
"""
import argparse
import base64
import io
import json
import math
import os
import random
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    Image = ImageDraw = ImageFilter = None


def clamp(v, lo=0, hi=255):
    return lo if v < lo else (hi if v > hi else int(v))


def periodic_field(size, seed, octaves=((4, 4, 1.0), (10, 10, 0.55), (22, 22, 0.28))):
    """Deterministic seamlessly-tileable 2D toroidal fBm field in [-1, 1].

    Each octave is generated on a (gw x gh) random grid, tiled 3x3 before
    bicubic upscaling + wrapped Gaussian softening, then center-cropped to
    (size x size). This guarantees exact 4-edge seamless periodicity with zero
    sinusoidal checkerboard artifacts.
    """
    rng = random.Random(seed)
    acc = [[0.0] * size for _ in range(size)]
    norm = 0.0
    for spec in octaves:
        if len(spec) == 2:
            gw = gh = int(spec[0])
            amp = float(spec[1])
        else:
            gw, gh, amp = int(spec[0]), int(spec[1]), float(spec[2])
        gw = max(2, min(size, gw))
        gh = max(2, min(size, gh))
        base = Image.new("L", (gw, gh))
        base.putdata([rng.randint(0, 255) for _ in range(gw * gh)])
        wrap = Image.new("L", (gw * 3, gh * 3))
        for iy in range(3):
            for ix in range(3):
                wrap.paste(base, (ix * gw, iy * gh))
        up = wrap.resize((size * 3, size * 3), Image.Resampling.BICUBIC)
        blur_r = max(0.6, min(3.0, (size / max(gw, gh)) * 0.14))
        up = up.filter(ImageFilter.GaussianBlur(radius=blur_r))
        tile = up.crop((size, size, size * 2, size * 2))
        data = tile.tobytes()
        for y in range(size):
            row = acc[y]
            off = y * size
            for x in range(size):
                row[x] += ((data[off + x] / 127.5) - 1.0) * amp
        norm += amp
    inv_norm = 1.0 / (norm or 1.0)
    # Normalize variance smoothly into [-1, 1] while preserving organic contrast
    for y in range(size):
        row = acc[y]
        for x in range(size):
            v = row[x] * inv_norm * 1.45
            row[x] = -1.0 if v < -1.0 else (1.0 if v > 1.0 else v)
    return acc


def draw_wrapped_crack(dr, size, rng, color, highlight=None, segments=6, width=2):
    x, y = rng.uniform(0, size), rng.uniform(0, size)
    for _ in range(segments):
        nx = x + rng.uniform(-size * 0.14, size * 0.14)
        ny = y + rng.uniform(-size * 0.10, size * 0.10)
        for ox in (-size, 0, size):
            for oy in (-size, 0, size):
                dr.line([(x + ox, y + oy), (nx + ox, ny + oy)], fill=color, width=width)
                if highlight:
                    dr.line([(x + ox + 1, y + oy + 1), (nx + ox + 1, ny + oy + 1)], fill=highlight, width=1)
        x, y = nx % size, ny % size


def bake_stone(size, base_rgb, vein_rgb, hi_rgb, seed, cracks=8):
    rng = random.Random(seed)
    fld = periodic_field(size, seed, ((4, 4, 1.0), (9, 9, 0.62), (20, 20, 0.36), (42, 42, 0.18)))
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    for y in range(size):
        frow = fld[y]
        for x in range(size):
            n = frow[x] * 22.0 + rng.uniform(-4.5, 4.5)
            px[x, y] = (clamp(br + n * 0.92), clamp(bg + n * 1.0), clamp(bb + n * 1.08))
    dr = ImageDraw.Draw(im, "RGBA")
    for _ in range(cracks):
        draw_wrapped_crack(dr, size, rng, vein_rgb, highlight=hi_rgb, segments=5, width=2)
    return im


def bake_vellum(size, base_rgb, fiber_rgba, seed, weave_x=5, weave_y=4):
    rng = random.Random(seed)
    fld = periodic_field(size, seed, ((4, 4, 1.0), (10, 10, 0.55), (24, 24, 0.28)))
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    for y in range(size):
        frow = fld[y]
        wy = 1.4 if (y % weave_y == 0) else (-0.8 if y % weave_y == 2 else 0.0)
        for x in range(size):
            wx = 1.2 if (x % weave_x == 0) else 0.0
            n = frow[x] * 15.0 + wx + wy + rng.uniform(-3.2, 3.2)
            px[x, y] = (clamp(br + n), clamp(bg + n * 0.97), clamp(bb + n * 0.92))
    dr = ImageDraw.Draw(im, "RGBA")
    for _ in range(max(90, size // 2)):
        x, y = rng.randint(0, size - 1), rng.randint(0, size - 1)
        ln = rng.randint(4, 14)
        dy = rng.randint(-1, 1)
        for ox in (0, -size):
            for oy in (0, -size, size):
                dr.line([(x + ox, y + oy), (x + ox + ln, y + oy + dy)], fill=fiber_rgba, width=1)
    return im


def bake_metal(size, base_rgb, seed, hammered=True, vertical_sheen=True):
    rng = random.Random(seed)
    brush = periodic_field(size, seed + 17, ((3, 28, 0.65), (6, 56, 0.35)))
    ham_fld = periodic_field(size, seed, ((6, 6, 0.7), (13, 13, 0.5), (26, 26, 0.25))) if hammered else None
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    inv = math.tau / size
    for y in range(size):
        band = math.sin(y * inv) * 18.0 if vertical_sheen else 0.0
        brow = brush[y]
        hrow = ham_fld[y] if ham_fld else None
        for x in range(size):
            ham = hrow[x] * 13.0 if hrow else 0.0
            n = band + brow[x] * 8.5 + ham + rng.uniform(-2.4, 2.4)
            px[x, y] = (clamp(br + n), clamp(bg + n * 0.91), clamp(bb + n * 0.74))
    return im


def bake_wood(size, base_rgb, ring_rgb, seed):
    rng = random.Random(seed)
    warp = periodic_field(size, seed, ((3, 3, 1.0), (6, 6, 0.45)))
    fibers = periodic_field(size, seed + 31, ((4, 24, 0.75), (8, 48, 0.45), (16, 72, 0.22)))
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    rr, rg, rb = ring_rgb
    inv = math.tau / size
    for y in range(size):
        wrow = warp[y]
        frow = fibers[y]
        for x in range(size):
            rings = math.sin(y * inv * 3.0 + wrow[x] * 2.6 + frow[x] * 0.7)
            t = max(0.0, min(1.0, ((rings + 1.0) * 0.32) + ((frow[x] + 1.0) * 0.22)))
            n = frow[x] * 7.5 + rng.uniform(-2.8, 2.8)
            px[x, y] = (
                clamp(br * (1 - t * 0.48) + rr * (t * 0.48) + n),
                clamp(bg * (1 - t * 0.48) + rg * (t * 0.48) + n * 0.92),
                clamp(bb * (1 - t * 0.48) + rb * (t * 0.48) + n * 0.85),
            )
    return im


def bake_weave(size, base_rgb, cell, accent_delta, seed):
    rng = random.Random(seed)
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    for y in range(size):
        for x in range(size):
            bx, by = (x // cell) % 2, (y // cell) % 2
            lx, ly = x % cell, y % cell
            if bx == by:
                pat = accent_delta if lx < cell - 1 else -accent_delta
            else:
                pat = accent_delta * 0.7 if ly < cell - 1 else -accent_delta
            n = pat + rng.uniform(-2.2, 2.2)
            px[x, y] = (clamp(br + n), clamp(bg + n), clamp(bb + n * 1.05))
    return im


def bake_tarot(size, base_rgb, speck_rgba, seed):
    rng = random.Random(seed)
    fld = periodic_field(size, seed, ((4, 4, 1.0), (11, 11, 0.55), (24, 24, 0.28)))
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    for y in range(size):
        frow = fld[y]
        for x in range(size):
            diag = 2.2 if ((x + y) % 6 == 0) else 0.0
            n = frow[x] * 14.0 + diag + rng.uniform(-3.2, 3.2)
            px[x, y] = (clamp(br + n), clamp(bg + n * 1.08), clamp(bb + n * 1.12))
    dr = ImageDraw.Draw(im, "RGBA")
    for _ in range(max(75, size // 2)):
        x, y = rng.randint(2, size - 3), rng.randint(2, size - 3)
        dr.ellipse([x, y, x + 1, y + 1], fill=speck_rgba)
    return im


def bake_halftone(size, base_rgb, dot_rgba, step, seed):
    rng = random.Random(seed)
    im = bake_vellum(size, base_rgb, (255, 255, 255, 10), seed, weave_x=8, weave_y=8)
    dr = ImageDraw.Draw(im, "RGBA")
    for y in range(0, size, step):
        off = (step // 2) if ((y // step) % 2) else 0
        for x in range(0, size, step):
            cx, cy = (x + off) % size, y
            r = 1 if rng.random() > 0.35 else 2
            dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=dot_rgba)
    return im


def bake_scan_glass(size, base_rgb, line_rgba, seed):
    rng = random.Random(seed)
    fld = periodic_field(size, seed, ((4, 4, 1.0), (10, 10, 0.45)))
    im = Image.new("RGB", (size, size), base_rgb)
    px = im.load()
    br, bg, bb = base_rgb
    for y in range(size):
        frow = fld[y]
        scan = 3.8 if (y % 4 == 0) else 0.0
        for x in range(size):
            n = frow[x] * 11.0 + scan + rng.uniform(-2.0, 2.0)
            px[x, y] = (clamp(br + n * 0.8), clamp(bg + n * 1.0), clamp(bb + n * 1.18))
    dr = ImageDraw.Draw(im, "RGBA")
    for y in range(0, size, 16):
        dr.line([(0, y), (size, y)], fill=line_rgba, width=1)
    return im


PRESETS = {
    "dark-fantasy": [
        ("obsidian_stone", "backdrop", 0.95, lambda sz: bake_stone(sz, (18, 15, 13), (6, 5, 4, 130), (210, 174, 118, 20), 101, cracks=9)),
        ("dark_vellum", "panel", 0.92, lambda sz: bake_vellum(sz, (30, 24, 20), (245, 214, 138, 16), 102)),
        ("hammered_gold", "metal", 1.0, lambda sz: bake_metal(sz, (194, 145, 58), 103, hammered=True)),
        ("forged_iron", "metal", 0.95, lambda sz: bake_metal(sz, (44, 41, 40), 104, hammered=True)),
    ],
    "underworld-occult": [
        ("underworld_slate", "backdrop", 0.95, lambda sz: bake_stone(sz, (14, 21, 28), (5, 8, 12, 125), (94, 234, 212, 22), 201, cracks=10)),
        ("spectral_vellum", "panel", 0.92, lambda sz: bake_vellum(sz, (22, 29, 39), (167, 243, 208, 14), 202)),
        ("tarot_foil", "card", 0.94, lambda sz: bake_tarot(sz, (21, 31, 43), (167, 243, 208, 42), 203)),
        ("antique_bronze", "metal", 1.0, lambda sz: bake_metal(sz, (176, 132, 66), 204, hammered=True)),
    ],
    "sci-fi-glass": [
        ("brushed_titanium", "panel", 0.94, lambda sz: bake_metal(sz, (30, 41, 59), 301, hammered=False)),
        ("carbon_weave", "backdrop", 0.95, lambda sz: bake_weave(sz, (15, 23, 38), 6, 5.5, 302)),
        ("holo_scan_glass", "card", 0.88, lambda sz: bake_scan_glass(sz, (17, 30, 49), (56, 189, 248, 22), 303)),
        ("anodized_cyan", "metal", 1.0, lambda sz: bake_metal(sz, (42, 118, 152), 304, hammered=False)),
    ],
    "cozy-wood": [
        ("warm_parchment", "panel", 0.96, lambda sz: bake_vellum(sz, (238, 226, 202), (146, 108, 62, 24), 401)),
        ("carved_oak", "backdrop", 0.96, lambda sz: bake_wood(sz, (108, 72, 42), (62, 38, 20), 402)),
        ("woven_linen", "card", 0.94, lambda sz: bake_weave(sz, (218, 204, 180), 4, 4.5, 403)),
        ("burnished_copper", "metal", 1.0, lambda sz: bake_metal(sz, (194, 116, 68), 404, hammered=True)),
    ],
    "arcade-chunky": [
        ("matte_cardstock", "panel", 0.95, lambda sz: bake_vellum(sz, (38, 46, 74), (250, 204, 21, 16), 501)),
        ("halftone_canvas", "backdrop", 0.95, lambda sz: bake_halftone(sz, (27, 36, 64), (96, 165, 250, 26), 10, 502)),
        ("painted_wood", "card", 0.96, lambda sz: bake_wood(sz, (156, 98, 52), (112, 62, 28), 503)),
        ("enamel_gold", "metal", 1.0, lambda sz: bake_metal(sz, (226, 174, 48), 504, hammered=False)),
    ],
    "tactical-slate": [
        ("gunmetal_steel", "panel", 0.95, lambda sz: bake_metal(sz, (42, 48, 54), 601, hammered=True)),
        ("canvas_ripstop", "backdrop", 0.96, lambda sz: bake_weave(sz, (34, 40, 38), 8, 4.0, 602)),
        ("bunker_concrete", "card", 0.95, lambda sz: bake_stone(sz, (52, 56, 58), (24, 26, 28, 110), (180, 186, 190, 18), 603, cracks=6)),
        ("tactical_brass", "metal", 1.0, lambda sz: bake_metal(sz, (164, 136, 68), 604, hammered=False)),
    ],
    "hextech-brass": [
        ("hextech_slate", "backdrop", 0.96, lambda sz: bake_stone(sz, (10, 22, 36), (4, 10, 18, 130), (10, 200, 185, 22), 701, cracks=7)),
        ("arcane_vellum", "panel", 0.94, lambda sz: bake_vellum(sz, (15, 32, 46), (200, 170, 110, 16), 702)),
        ("hextech_brass", "metal", 1.0, lambda sz: bake_metal(sz, (192, 158, 92), 703, hammered=False)),
        ("piltover_steel", "card", 0.95, lambda sz: bake_metal(sz, (24, 46, 62), 704, hammered=False)),
    ],
    "cyberpunk-noir": [
        ("crimson_carbon", "backdrop", 0.96, lambda sz: bake_weave(sz, (16, 6, 12), 6, 5.0, 801)),
        ("blood_steel", "panel", 0.94, lambda sz: bake_metal(sz, (34, 14, 24), 802, hammered=False)),
        ("kiroshi_scan", "card", 0.90, lambda sz: bake_scan_glass(sz, (20, 8, 16), (85, 234, 212, 24), 803)),
        ("anodized_crimson", "metal", 1.0, lambda sz: bake_metal(sz, (176, 32, 58), 804, hammered=False)),
    ],
}


CHROME_THEMES = {
    "dark-fantasy": {
        "style": "gothic",
        "metal_rgb": (196, 148, 62),
        "hi_rgba": (254, 232, 168, 225),
        "lo_rgba": (58, 38, 16, 235),
        "ink_rgba": (14, 11, 9, 255),
        "well_rgba": (20, 16, 14, 238),
        "accent_rgba": (232, 178, 76, 240),
        "cta_rgb": (196, 134, 42),
    },
    "underworld-occult": {
        "style": "greek",
        "metal_rgb": (178, 142, 74),
        "hi_rgba": (244, 224, 164, 225),
        "lo_rgba": (44, 34, 18, 235),
        "ink_rgba": (8, 13, 18, 255),
        "well_rgba": (13, 19, 27, 236),
        "accent_rgba": (78, 232, 196, 235),
        "cta_rgb": (168, 128, 56),
    },
    "sci-fi-glass": {
        "style": "scifi",
        "metal_rgb": (64, 96, 124),
        "hi_rgba": (125, 226, 255, 220),
        "lo_rgba": (14, 24, 38, 235),
        "ink_rgba": (8, 14, 24, 255),
        "well_rgba": (14, 24, 40, 224),
        "accent_rgba": (56, 206, 252, 245),
        "cta_rgb": (36, 128, 168),
    },
    "cozy-wood": {
        "style": "wood",
        "metal_rgb": (148, 96, 52),
        "hi_rgba": (244, 208, 152, 220),
        "lo_rgba": (64, 38, 18, 235),
        "ink_rgba": (44, 26, 12, 255),
        "well_rgba": (238, 226, 202, 246),
        "accent_rgba": (204, 126, 74, 240),
        "cta_rgb": (194, 118, 56),
    },
    "arcade-chunky": {
        "style": "arcade",
        "metal_rgb": (228, 174, 46),
        "hi_rgba": (255, 244, 182, 240),
        "lo_rgba": (118, 72, 12, 240),
        "ink_rgba": (18, 24, 44, 255),
        "well_rgba": (30, 40, 68, 242),
        "accent_rgba": (96, 184, 255, 245),
        "cta_rgb": (232, 168, 36),
    },
    "tactical-slate": {
        "style": "tactical",
        "metal_rgb": (118, 124, 128),
        "hi_rgba": (214, 222, 226, 210),
        "lo_rgba": (28, 32, 36, 235),
        "ink_rgba": (12, 14, 16, 255),
        "well_rgba": (28, 33, 36, 238),
        "accent_rgba": (198, 164, 78, 240),
        "cta_rgb": (168, 138, 62),
    },
    "hextech-brass": {
        "style": "hextech",
        "metal_rgb": (192, 158, 92),
        "hi_rgba": (244, 232, 200, 235),
        "lo_rgba": (68, 50, 22, 235),
        "ink_rgba": (7, 16, 28, 255),
        "well_rgba": (10, 22, 36, 238),
        "accent_rgba": (10, 200, 185, 245),
        "cta_rgb": (22, 92, 114),
    },
    "cyberpunk-noir": {
        "style": "scifi",
        "metal_rgb": (198, 42, 68),
        "hi_rgba": (252, 238, 10, 235),
        "lo_rgba": (48, 8, 20, 240),
        "ink_rgba": (8, 4, 8, 255),
        "well_rgba": (18, 6, 13, 236),
        "accent_rgba": (85, 234, 212, 245),
        "cta_rgb": (235, 218, 14),
    },
}


def _chamfer_poly(x0, y0, x1, y1, c):
    return [
        (x0 + c, y0), (x1 - c, y0), (x1, y0 + c), (x1, y1 - c),
        (x1 - c, y1), (x0 + c, y1), (x0, y1 - c), (x0, y0 + c),
    ]


def _crest_poly(x0, y0, x1, y1, notch):
    my = (y0 + y1) / 2.0
    return [
        (x0 + notch, y0), (x1 - notch, y0), (x1, my),
        (x1 - notch, y1), (x0 + notch, y1), (x0, my),
    ]


def _apply_metal_mask(canvas, mask_l, metal_im):
    tex = metal_im.resize(canvas.size, Image.Resampling.BILINEAR).convert("RGBA")
    tex.putalpha(mask_l)
    return Image.alpha_composite(canvas, tex)


def _draw_corner_studs(dr, w, h, inset, style, theme):
    hi, lo, ink, acc = theme["hi_rgba"], theme["lo_rgba"], theme["ink_rgba"], theme["accent_rgba"]
    pts = [(inset, inset), (w - inset, inset), (w - inset, h - inset), (inset, h - inset)]
    for cx, cy in pts:
        if style == "greek":
            # Greek stepped palmette corner block + emerald/gold inlay diamond
            dr.rectangle([cx - 18, cy - 18, cx + 18, cy + 18], fill=ink, outline=hi, width=3)
            dr.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=lo, outline=acc, width=2)
            dr.polygon([(cx, cy - 7), (cx + 7, cy), (cx, cy + 7), (cx - 7, cy)], fill=hi)
        elif style == "hextech":
            # Art-Deco Hextech beveled brass hex rivet with arcane cyan crystal core
            r = 15
            hex_pts = [(cx + r * math.cos(math.radians(60 * i - 30)), cy + r * math.sin(math.radians(60 * i - 30))) for i in range(6)]
            dr.polygon(hex_pts, fill=ink, outline=hi, width=3)
            r2 = 7
            core_pts = [(cx + r2 * math.cos(math.radians(60 * i - 30)), cy + r2 * math.sin(math.radians(60 * i - 30))) for i in range(6)]
            dr.polygon(core_pts, fill=acc, outline=hi, width=1)
        elif style == "scifi":
            # Crisp 45-degree illuminated bracket + bolt
            dr.polygon([(cx - 14, cy - 14), (cx + 14, cy - 14), (cx + 14, cy + 6), (cx + 6, cy + 14), (cx - 14, cy + 14)], fill=ink, outline=acc, width=3)
            dr.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=hi)
        elif style == "tactical":
            # Hex armor bolt
            r = 12
            hex_pts = [(cx + r * math.cos(math.radians(60 * i + 30)), cy + r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
            dr.polygon(hex_pts, fill=lo, outline=hi, width=2)
            dr.line([(cx - 5, cy), (cx + 5, cy)], fill=ink, width=3)
        elif style == "wood":
            # Burnished copper corner clasp
            dr.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=acc, outline=ink, width=3)
            dr.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=hi, outline=lo, width=2)
        else:
            # Hammered gothic/arcade diamond boss rivet
            dr.polygon([(cx, cy - 16), (cx + 16, cy), (cx, cy + 16), (cx - 16, cy)], fill=ink, outline=hi, width=3)
            dr.polygon([(cx, cy - 9), (cx + 9, cy), (cx, cy + 9), (cx - 9, cy)], fill=acc, outline=lo, width=2)
            dr.ellipse([cx - 3, cy - 5, cx + 1, cy - 1], fill=hi)


def bake_panel_frame_9slice(preset, seed):
    """256x256 RGBA sculpted architectural 9-slice panel frame (sliceInsets: 48px)."""
    theme = CHROME_THEMES[preset]
    style = theme["style"]
    S = 512  # 2x supersample
    metal = bake_metal(256, theme["metal_rgb"], seed, hammered=(style in ("gothic", "greek", "wood")))
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    c = 38 if style in ("gothic", "scifi", "tactical", "hextech") else (14 if style == "greek" else 28)

    # 1. Outer dark forged outline silhouette
    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon(_chamfer_poly(8, 8, S - 8, S - 8, c + 4), fill=theme["ink_rgba"])

    # 2. Sculpted metallic outer molding masked with real hammered/brushed metal texture
    ring_mask = Image.new("L", (S, S), 0)
    mdr = ImageDraw.Draw(ring_mask)
    mdr.polygon(_chamfer_poly(14, 14, S - 14, S - 14, c), fill=255)
    mdr.polygon(_chamfer_poly(40, 40, S - 40, S - 40, max(6, c - 14)), fill=0)
    im = _apply_metal_mask(im, ring_mask, metal)

    # 3. Recessed interior well + bevel lines
    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon(_chamfer_poly(40, 40, S - 40, S - 40, max(6, c - 14)), fill=theme["well_rgba"])
    # Directional top-left highlight & bottom-right shadow along molding
    outer_pts = _chamfer_poly(16, 16, S - 16, S - 16, c)
    dr.line(outer_pts[:3], fill=theme["hi_rgba"], width=4)
    dr.line([outer_pts[7], outer_pts[0]], fill=theme["hi_rgba"], width=4)
    dr.line(outer_pts[3:7], fill=theme["lo_rgba"], width=4)

    # Inner recessed trim hairline
    inner_pts = _chamfer_poly(46, 46, S - 46, S - 46, max(4, c - 16))
    dr.polygon(inner_pts, outline=theme["ink_rgba"], width=4)
    dr.polygon(_chamfer_poly(52, 52, S - 52, S - 52, max(4, c - 18)), outline=(*theme["accent_rgba"][:3], 95), width=2)

    # Greek meander fret notches along top & bottom rails for underworld-occult
    if style == "greek":
        for x in range(88, S - 88, 28):
            dr.rectangle([x, 22, x + 14, 34], outline=theme["ink_rgba"], width=2)
            dr.rectangle([x + 4, 25, x + 10, 31], fill=theme["hi_rgba"])
            dr.rectangle([x, S - 34, x + 14, S - 22], outline=theme["ink_rgba"], width=2)
            dr.rectangle([x + 4, S - 31, x + 10, S - 25], fill=theme["lo_rgba"])
    elif style == "scifi":
        for x in range(110, S - 110, 24):
            dr.rectangle([x, 22, x + 12, 28], fill=theme["accent_rgba"])
    elif style == "hextech":
        # Art-Deco central filigree chevron inlay on top & bottom brass rails
        dr.polygon([(S // 2, 16), (S // 2 + 26, 27), (S // 2, 38), (S // 2 - 26, 27)], fill=theme["ink_rgba"], outline=theme["hi_rgba"], width=2)
        dr.polygon([(S // 2, 21), (S // 2 + 12, 27), (S // 2, 33), (S // 2 - 12, 27)], fill=theme["accent_rgba"])

    _draw_corner_studs(dr, S, S, 36, style, theme)
    return im.resize((256, 256), Image.Resampling.LANCZOS)


def bake_button_crest_9slice(preset, seed):
    """256x96 RGBA sculpted metallic crested CTA button frame (sliceInsets: [44, 24, 44, 24])."""
    theme = CHROME_THEMES[preset]
    style = theme["style"]
    W, H = 512, 192
    metal = bake_metal(256, theme["cta_rgb"], seed, hammered=(style in ("gothic", "greek", "wood")))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    notch = 46 if style in ("gothic", "greek", "scifi", "hextech") else 28

    # Outer forged border + bottom depth lip
    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon(_crest_poly(8, 16, W - 8, H - 4, notch + 2), fill=(0, 0, 0, 145))
    dr.polygon(_crest_poly(8, 8, W - 8, H - 12, notch + 2), fill=theme["ink_rgba"])

    # Textured metallic crest body
    body_mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(body_mask).polygon(_crest_poly(16, 16, W - 16, H - 20, notch), fill=255)
    im = _apply_metal_mask(im, body_mask, metal)

    # Top specular bevel, bottom dark lip, inner hairline & flanking rivets
    dr = ImageDraw.Draw(im, "RGBA")
    top_bevel = [(16 + notch, 20), (W - 16 - notch, 20), (W - 26, H // 2 - 4), (W - 16 - notch, 36), (16 + notch, 36), (26, H // 2 - 4)]
    dr.polygon(top_bevel, fill=(255, 250, 232, 72))
    bot_bevel = [(16 + notch, H - 38), (W - 16 - notch, H - 38), (W - 26, H // 2 + 8), (W - 16 - notch, H - 22), (16 + notch, H - 22), (26, H // 2 + 8)]
    dr.polygon(bot_bevel, fill=(10, 8, 6, 95))
    dr.polygon(_crest_poly(24, 24, W - 24, H - 28, max(16, notch - 8)), outline=theme["hi_rgba"], width=3)

    # Flanking end rivets
    for rx in (52, W - 52):
        ry = H // 2 - 2
        dr.polygon([(rx, ry - 12), (rx + 12, ry), (rx, ry + 12), (rx - 12, ry)], fill=theme["ink_rgba"], outline=theme["hi_rgba"], width=3)
        dr.ellipse([rx - 4, ry - 4, rx + 4, ry + 4], fill=theme["hi_rgba"])

    return im.resize((256, 96), Image.Resampling.LANCZOS)


def bake_medallion_frame(preset, seed):
    """160x160 RGBA beveled diamond/hex/octagonal icon medallion with transparent center socket."""
    theme = CHROME_THEMES[preset]
    style = theme["style"]
    S = 320
    cx = cy = S // 2
    metal = bake_metal(256, theme["metal_rgb"], seed, hammered=(style != "hextech"))
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))

    def shape_pts(r):
        if style == "hextech":
            return [(cx + r * math.cos(math.radians(60 * i - 30)), cy + r * math.sin(math.radians(60 * i - 30))) for i in range(6)]
        if style in ("greek", "gothic"):
            return [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
        if style in ("scifi", "tactical"):
            return [(cx + r * math.cos(math.radians(45 * i + 22.5)), cy + r * math.sin(math.radians(45 * i + 22.5))) for i in range(8)]
        return [(cx + r * math.cos(math.radians(30 * i)), cy + r * math.sin(math.radians(30 * i))) for i in range(12)]

    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon(shape_pts(148), fill=theme["ink_rgba"])

    ring_mask = Image.new("L", (S, S), 0)
    mdr = ImageDraw.Draw(ring_mask)
    mdr.polygon(shape_pts(140), fill=255)
    mdr.polygon(shape_pts(104), fill=0)
    im = _apply_metal_mask(im, ring_mask, metal)

    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon(shape_pts(136), outline=theme["hi_rgba"], width=4)
    dr.polygon(shape_pts(108), outline=theme["ink_rgba"], width=5)
    dr.polygon(shape_pts(118), outline=(*theme["accent_rgba"][:3], 150), width=2)

    # Four cardinal finials protruding cleanly
    for ang in (0, 90, 180, 270):
        px = cx + 132 * math.cos(math.radians(ang))
        py = cy + 132 * math.sin(math.radians(ang))
        dr.polygon([(px, py - 10), (px + 10, py), (px, py + 10), (px - 10, py)], fill=theme["ink_rgba"], outline=theme["hi_rgba"], width=3)
        dr.ellipse([px - 4, py - 4, px + 4, py + 4], fill=theme["accent_rgba"])

    # Clear transparent center socket so icon art layers cleanly behind the metallic bezel
    cut = Image.new("L", (S, S), 255)
    ImageDraw.Draw(cut).polygon(shape_pts(103), fill=0)
    alpha = Image.composite(im.getchannel("A"), Image.new("L", (S, S), 0), cut)
    im.putalpha(alpha)

    return im.resize((160, 160), Image.Resampling.LANCZOS)


def bake_bar_frame_9slice(preset, seed):
    """256x44 RGBA sculpted gauge/HP bar housing with forged end-caps and transparent inner channel."""
    theme = CHROME_THEMES[preset]
    style = theme["style"]
    W, H = 512, 88
    metal = bake_metal(256, theme["metal_rgb"], seed, hammered=False)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    notch = 24 if style in ("gothic", "greek", "scifi", "tactical") else 14

    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon(_crest_poly(6, 10, W - 6, H - 10, notch + 4), fill=theme["ink_rgba"])

    ring_mask = Image.new("L", (W, H), 0)
    mdr = ImageDraw.Draw(ring_mask)
    mdr.polygon(_crest_poly(12, 16, W - 12, H - 16, notch), fill=255)
    mdr.polygon(_crest_poly(30, 30, W - 30, H - 30, max(6, notch - 10)), fill=0)
    im = _apply_metal_mask(im, ring_mask, metal)

    dr = ImageDraw.Draw(im, "RGBA")
    dr.line([(12 + notch, 18), (W - 12 - notch, 18)], fill=theme["hi_rgba"], width=3)
    dr.line([(12 + notch, H - 18), (W - 12 - notch, H - 18)], fill=theme["lo_rgba"], width=3)
    # Subtle quarter notch ticks along top rail
    for frac in (0.25, 0.5, 0.75):
        tx = int(36 + (W - 72) * frac)
        dr.line([(tx, 16), (tx, 30)], fill=theme["ink_rgba"], width=3)
        dr.line([(tx + 2, 18), (tx + 2, 28)], fill=theme["hi_rgba"], width=2)

    # Punch transparent inner channel so live fill bars sit cleanly inside the bezel
    cut = Image.new("L", (W, H), 255)
    ImageDraw.Draw(cut).polygon(_crest_poly(32, 32, W - 32, H - 32, max(4, notch - 11)), fill=0)
    alpha = Image.composite(im.getchannel("A"), Image.new("L", (W, H), 0), cut)
    im.putalpha(alpha)

    return im.resize((256, 44), Image.Resampling.LANCZOS)


def bake_divider_ornament(preset, seed):
    """320x24 RGBA tapered metallic divider with central diamond/filigree finial."""
    theme = CHROME_THEMES[preset]
    W, H = 640, 48
    cy = H // 2
    metal = bake_metal(256, theme["metal_rgb"], seed, hammered=False)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    mask = Image.new("L", (W, H), 0)
    mdr = ImageDraw.Draw(mask)
    # Tapered horizontal spear/blade rule
    mdr.polygon([(12, cy), (W // 2 - 22, cy - 4), (W // 2 + 22, cy - 4), (W - 12, cy), (W // 2 + 22, cy + 4), (W // 2 - 22, cy + 4)], fill=255)
    # Central finial diamond + flanking pips
    mdr.polygon([(W // 2, cy - 18), (W // 2 + 22, cy), (W // 2, cy + 18), (W // 2 - 22, cy)], fill=255)
    for ox in (-42, 42):
        mdr.polygon([(W // 2 + ox, cy - 8), (W // 2 + ox + 10, cy), (W // 2 + ox, cy + 8), (W // 2 + ox - 10, cy)], fill=255)

    im = _apply_metal_mask(im, mask, metal)
    dr = ImageDraw.Draw(im, "RGBA")
    dr.polygon([(W // 2, cy - 15), (W // 2 + 19, cy), (W // 2, cy + 15), (W // 2 - 19, cy)], outline=theme["hi_rgba"], width=3)
    dr.polygon([(W // 2, cy - 7), (W // 2 + 9, cy), (W // 2, cy + 7), (W // 2 - 9, cy)], fill=theme["accent_rgba"])
    return im.resize((320, 24), Image.Resampling.LANCZOS)


CHROME_SPECS = [
    ("panel_frame_9slice", "frame-9slice", [48, 48, 48, 48], bake_panel_frame_9slice),
    ("button_crest_9slice", "button-9slice", [44, 24, 44, 24], bake_button_crest_9slice),
    ("medallion_frame", "medallion", None, bake_medallion_frame),
    ("bar_frame_9slice", "bar-9slice", [28, 12, 28, 12], bake_bar_frame_9slice),
    ("divider_ornament", "divider", None, bake_divider_ornament),
]


def encode_data_uri(im, fmt):
    buf = io.BytesIO()
    if fmt == "jpg":
        im.convert("RGB").save(buf, format="JPEG", quality=88, optimize=True)
        mime = "image/jpeg"
    else:
        im.save(buf, format="PNG", optimize=True)
        mime = "image/png"
    return f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def bake_presets(preset_names, out_dir, size=256, fmt="png", emit_css=False, include_chrome=False):
    if Image is None:
        raise RuntimeError("Pillow is not installed. Install with: pip install Pillow")
    os.makedirs(out_dir, exist_ok=True)
    ext = "jpg" if fmt == "jpg" else "png"
    entries = []
    chrome_entries = []
    css_lines = [":root {"]

    for p_idx, preset in enumerate(preset_names):
        for name, role, rec_opacity, fn in PRESETS[preset]:
            im = fn(size)
            fname = f"{preset}__{name}.{ext}" if len(preset_names) > 1 else f"{name}.{ext}"
            fpath = os.path.join(out_dir, fname)
            if ext == "jpg":
                im.convert("RGB").save(fpath, format="JPEG", quality=88, optimize=True)
            else:
                im.save(fpath, format="PNG", optimize=True)
            entries.append({
                "preset": preset,
                "name": name,
                "role": role,
                "file": fname,
                "size": f"{size}x{size}",
                "tileable": True,
                "recommendedOpacity": rec_opacity,
                "bytes": os.path.getsize(fpath),
            })
            if emit_css:
                var_name = f"--tex-{preset}-{name}".replace("_", "-") if len(preset_names) > 1 else f"--tex-{name}".replace("_", "-")
                css_lines.append(f'  {var_name}: url("{encode_data_uri(im, ext)}");')

        if include_chrome:
            for c_idx, (cname, crole, insets, cfn) in enumerate(CHROME_SPECS):
                cim = cfn(preset, 900 + p_idx * 20 + c_idx)
                cfname = f"{preset}__{cname}.png" if len(preset_names) > 1 else f"{cname}.png"
                cfpath = os.path.join(out_dir, cfname)
                cim.save(cfpath, format="PNG", optimize=True)
                centry = {
                    "preset": preset,
                    "name": cname,
                    "role": crole,
                    "file": cfname,
                    "size": f"{cim.width}x{cim.height}",
                    "alpha": True,
                    "bytes": os.path.getsize(cfpath),
                }
                if insets:
                    centry["sliceInsets"] = insets
                chrome_entries.append(centry)
                if emit_css:
                    cvar = f"--chrome-{preset}-{cname}".replace("_", "-") if len(preset_names) > 1 else f"--chrome-{cname}".replace("_", "-")
                    css_lines.append(f'  {cvar}: url("{encode_data_uri(cim, "png")}");')

    manifest = {
        "schemaVersion": "1.1",
        "generator": "game-polish/bake_ui_textures.py",
        "presets": preset_names,
        "format": ext,
        "tileSize": size,
        "textures": entries,
        "chrome": chrome_entries,
    }
    manifest_path = os.path.join(out_dir, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)

    css_path = None
    if emit_css:
        css_lines.append("}")
        css_path = os.path.join(out_dir, "textures.css")
        with open(css_path, "w", encoding="utf-8") as fh:
            fh.write("\n".join(css_lines) + "\n")

    return {
        "outDir": out_dir,
        "manifest": manifest_path,
        "css": css_path,
        "count": len(entries),
        "chromeCount": len(chrome_entries),
        "textures": entries,
        "chrome": chrome_entries,
    }


def main():
    ap = argparse.ArgumentParser(description="Bake seamless procedural UI textures and sculpted 9-slice chrome for game-polish Stage B")
    ap.add_argument("--preset", choices=list(PRESETS.keys()) + ["all"], default="dark-fantasy")
    ap.add_argument("--out", required=True, help="Output directory for texture files and manifest.json")
    ap.add_argument("--size", type=int, default=256, help="Square tile size in pixels (default: 256)")
    ap.add_argument("--format", choices=("png", "jpg"), default="png")
    ap.add_argument("--chrome", action="store_true", help="Also bake transparent RGBA 9-slice panel frames, crested buttons, medallions, gauge frames and dividers")
    ap.add_argument("--css-vars", action="store_true", help="Also emit textures.css with embedded data-URI custom properties")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    chosen = list(PRESETS.keys()) if args.preset == "all" else [args.preset]
    res = bake_presets(
        chosen,
        args.out,
        size=max(64, min(1024, args.size)),
        fmt=args.format,
        emit_css=args.css_vars,
        include_chrome=args.chrome,
    )
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Baked {res['count']} seamless texture(s) and {res['chromeCount']} sculpted chrome sprite(s) into {res['outDir']}:")
        for t in res["textures"]:
            print(f"  - [tex   :{t['preset']:17s}] {t['file']:40s} ({t['role']:10s}, {t['bytes']/1024:.1f} KB)")
        for c in res["chrome"]:
            sl = f" slice={c['sliceInsets']}" if "sliceInsets" in c else ""
            print(f"  - [chrome:{c['preset']:17s}] {c['file']:40s} ({c['role']:13s}, {c['size']}{sl})")
        print(f"  manifest: {res['manifest']}")
        if res["css"]:
            print(f"  css vars: {res['css']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
