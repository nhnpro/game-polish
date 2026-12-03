#!/usr/bin/env python3
"""Procedural Seamless UI Surface Texture Baker for game-polish (v7.5).

Generates deterministic, tileable organic surface textures (PNG/JPEG) plus an
engine-agnostic manifest.json (and optional CSS data-URI variables) using pure
Python + Pillow so Stage B UI panels, backdrops, cards and metallic frames never
look like flat plastic web gradients.

Presets (6 themes x 4 coordinated materials = 24 seamless textures):
  - dark-fantasy      : obsidian_stone, dark_vellum, hammered_gold, forged_iron
  - underworld-occult : underworld_slate, spectral_vellum, tarot_foil, antique_bronze
  - sci-fi-glass      : brushed_titanium, carbon_weave, holo_scan_glass, anodized_cyan
  - cozy-wood         : warm_parchment, carved_oak, woven_linen, burnished_copper
  - arcade-chunky     : matte_cardstock, halftone_canvas, painted_wood, enamel_gold
  - tactical-slate    : gunmetal_steel, canvas_ripstop, bunker_concrete, tactical_brass

Usage:
  python3 scripts/bake_ui_textures.py --preset dark-fantasy --out ./ui-textures
  python3 scripts/bake_ui_textures.py --preset all --out ./ui-textures --size 256 --css-vars --json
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
}


def encode_data_uri(im, fmt):
    buf = io.BytesIO()
    if fmt == "jpg":
        im.convert("RGB").save(buf, format="JPEG", quality=88, optimize=True)
        mime = "image/jpeg"
    else:
        im.save(buf, format="PNG", optimize=True)
        mime = "image/png"
    return f"data:{mime};base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def bake_presets(preset_names, out_dir, size=256, fmt="png", emit_css=False):
    if Image is None:
        raise RuntimeError("Pillow is not installed. Install with: pip install Pillow")
    os.makedirs(out_dir, exist_ok=True)
    ext = "jpg" if fmt == "jpg" else "png"
    entries = []
    css_lines = [":root {"]

    for preset in preset_names:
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

    manifest = {
        "schemaVersion": "1.0",
        "generator": "game-polish/bake_ui_textures.py",
        "presets": preset_names,
        "format": ext,
        "tileSize": size,
        "textures": entries,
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

    return {"outDir": out_dir, "manifest": manifest_path, "css": css_path, "count": len(entries), "textures": entries}


def main():
    ap = argparse.ArgumentParser(description="Bake seamless procedural UI textures for game-polish Stage B")
    ap.add_argument("--preset", choices=list(PRESETS.keys()) + ["all"], default="dark-fantasy")
    ap.add_argument("--out", required=True, help="Output directory for texture files and manifest.json")
    ap.add_argument("--size", type=int, default=256, help="Square tile size in pixels (default: 256)")
    ap.add_argument("--format", choices=("png", "jpg"), default="png")
    ap.add_argument("--css-vars", action="store_true", help="Also emit textures.css with embedded data-URI custom properties")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    chosen = list(PRESETS.keys()) if args.preset == "all" else [args.preset]
    res = bake_presets(chosen, args.out, size=max(64, min(1024, args.size)), fmt=args.format, emit_css=args.css_vars)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Baked {res['count']} seamless texture(s) into {res['outDir']} ({args.size}x{args.size} {args.format}):")
        for t in res["textures"]:
            print(f"  - [{t['preset']:17s}] {t['file']:36s} ({t['role']:8s}, {t['bytes']/1024:.1f} KB)")
        print(f"  manifest: {res['manifest']}")
        if res["css"]:
            print(f"  css vars: {res['css']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
