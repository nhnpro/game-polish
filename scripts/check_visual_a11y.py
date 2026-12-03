#!/usr/bin/env python3
"""Perceptual Visual QA & Color-Vision Deficiency (CVD) Gate for game-polish.

Automates key [look] checks using pure Python + Pillow (zero external paid APIs):
  1. 8 px Gaussian Blur Squint-Test (hierarchy-actions §12) + focal luminance contrast check
  2. Greyscale Value-Hierarchy map (colour-contrast §15) + luminance dynamic-range check
  3. Machado (2009) 3x3 linear-RGB Color-Vision Deficiency simulations
     (deuteranopia, protanopia, tritanopia)
  4. 5-panel Visual QA Contact Sheet PNG output for every analyzed screenshot
  5. Semantic / rarity palette CIELAB Delta-E separability audit under normal & CVD vision

Usage:
  python3 scripts/check_visual_a11y.py [image.png ...] [--shots-dir DIR]
      [--out-dir DIR] [--palette name:#hex,name2:#hex] [--tokens dtcg.json]
      [--min-delta-e 12.0] [--min-luma-spread 35.0] [--json]
"""
import argparse
import glob
import json
import math
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter
except ImportError:
    Image = ImageDraw = ImageFilter = None


# Machado, Oliveira & Fernandes (2009) severity=1.0 simulation matrices in linear RGB
CVD_MATRICES = {
    "deuteranopia": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "protanopia": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "tritanopia": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}


def srgb_to_linear(c):
    v = c / 255.0
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def linear_to_srgb(v):
    v = max(0.0, min(1.0, v))
    c = 12.92 * v if v <= 0.0031308 else 1.055 * (v ** (1.0 / 2.4)) - 0.055
    return int(round(max(0.0, min(1.0, c)) * 255.0))


def parse_hex(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"Invalid hex color: #{h}")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def simulate_cvd_rgb(rgb, mode):
    r, g, b = (srgb_to_linear(c) for c in rgb)
    m = CVD_MATRICES[mode]
    nr = m[0][0] * r + m[0][1] * g + m[0][2] * b
    ng = m[1][0] * r + m[1][1] * g + m[1][2] * b
    nb = m[2][0] * r + m[2][1] * g + m[2][2] * b
    return (linear_to_srgb(nr), linear_to_srgb(ng), linear_to_srgb(nb))


def rgb_to_lab(rgb):
    r, g, b = (srgb_to_linear(c) for c in rgb)
    # sRGB D65 -> XYZ
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / 0.95047
    y = (0.2126729 * r + 0.7151522 * g + 0.0721750 * b) / 1.00000
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / 1.08883

    def f(t):
        return t ** (1.0 / 3.0) if t > 0.008856 else 7.787 * t + 16.0 / 116.0

    fx, fy, fz = f(x), f(y), f(z)
    return (116.0 * fy - 16.0, 500.0 * (fx - fy), 200.0 * (fy - fz))


def delta_e(rgb1, rgb2):
    l1, a1, b1 = rgb_to_lab(rgb1)
    l2, a2, b2 = rgb_to_lab(rgb2)
    return math.sqrt((l1 - l2) ** 2 + (a1 - a2) ** 2 + (b1 - b2) ** 2)


def audit_palette(palette_map, min_delta_e=12.0):
    names = list(palette_map.keys())
    pairs = []
    warnings = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            n1, n2 = names[i], names[j]
            c1, c2 = palette_map[n1], palette_map[n2]
            de_normal = round(delta_e(c1, c2), 1)
            cvd_scores = {}
            min_cvd = de_normal
            worst_mode = "normal"
            for mode in ("deuteranopia", "protanopia", "tritanopia"):
                de_m = round(delta_e(simulate_cvd_rgb(c1, mode), simulate_cvd_rgb(c2, mode)), 1)
                cvd_scores[mode] = de_m
                if de_m < min_cvd:
                    min_cvd = de_m
                    worst_mode = mode
            ok = min_cvd >= min_delta_e
            entry = {
                "pair": f"{n1} vs {n2}",
                "normalDeltaE": de_normal,
                "cvdDeltaE": cvd_scores,
                "minDeltaE": min_cvd,
                "worstMode": worst_mode,
                "ok": ok,
            }
            pairs.append(entry)
            if not ok:
                warnings.append(
                    f"{n1} vs {n2}: Delta-E={min_cvd} under {worst_mode} (< {min_delta_e}; add shape/icon/pattern cue)"
                )
    return {
        "colors": {k: f"#{v[0]:02x}{v[1]:02x}{v[2]:02x}" for k, v in palette_map.items()},
        "minDeltaEThreshold": min_delta_e,
        "pairs": pairs,
        "warnings": warnings,
        "ok": len(warnings) == 0,
    }


def extract_dtcg_colors(tokens_path):
    """Extract semantic/rarity/accent color tokens from a W3C DTCG 2025.10 JSON file."""
    data = json.load(open(tokens_path, encoding="utf-8"))
    flat = {}

    def walk(node, prefix):
        if isinstance(node, dict):
            if "$value" in node:
                t = node.get("$type", "")
                val = node["$value"]
                if isinstance(val, str) and val.startswith("#") and (t == "color" or not t):
                    flat[prefix] = val
                return
            for k, v in node.items():
                if k.startswith("$"):
                    continue
                walk(v, f"{prefix}.{k}" if prefix else k)

    walk(data, "")
    # Focus on semantic / rarity / status roles (skip pure neutral backgrounds to avoid false pair collisions)
    picked = {}
    for k, v in flat.items():
        kl = k.lower()
        if any(tag in kl for tag in ("semantic.", "status.", "rarity.", "accent.", "role.")):
            try:
                picked[k] = parse_hex(v)
            except ValueError:
                pass
    if not picked:
        for k, v in list(flat.items())[:8]:
            try:
                picked[k] = parse_hex(v)
            except ValueError:
                pass
    return picked


def apply_cvd_image(img_rgb, mode):
    """Apply Machado 3x3 linear-RGB CVD transform cleanly via PIL color matrix."""
    # Convert to linear-approximated RGB via 256-entry LUT, apply 3x3 matrix, convert back
    lin_lut = [int(round(srgb_to_linear(i) * 255.0)) for i in range(256)]
    srgb_lut = [linear_to_srgb(i / 255.0) for i in range(256)]
    lin_img = img_rgb.point(lin_lut * 3)
    m = CVD_MATRICES[mode]
    mat12 = (
        m[0][0], m[0][1], m[0][2], 0.0,
        m[1][0], m[1][1], m[1][2], 0.0,
        m[2][0], m[2][1], m[2][2], 0.0,
    )
    sim_lin = lin_img.convert("RGB", mat12)
    return sim_lin.point(srgb_lut * 3)


def percentile_from_hist(hist, pct):
    total = sum(hist)
    if total == 0:
        return 0.0
    target = total * (pct / 100.0)
    acc = 0
    for val, cnt in enumerate(hist):
        acc += cnt
        if acc >= target:
            return float(val)
    return 255.0


def audit_image(path, out_dir=None, min_luma_spread=35.0):
    if Image is None:
        raise RuntimeError("Pillow is not installed. Install with: pip install Pillow")
    im = Image.open(path).convert("RGB")
    w, h = im.size
    squint = im.filter(ImageFilter.GaussianBlur(radius=8))
    grey = im.convert("L")
    deut = apply_cvd_image(im, "deuteranopia")
    trit = apply_cvd_image(im, "tritanopia")

    # 1. Greyscale luminance dynamic range (p95 - p05)
    g_hist = grey.histogram()
    p05 = percentile_from_hist(g_hist, 5)
    p50 = percentile_from_hist(g_hist, 50)
    p95 = percentile_from_hist(g_hist, 95)
    luma_spread = round(p95 - p05, 1)

    # 2. Squint-test focal saliency: compare top-5% vs median blurred luminance + focal highlight concentration
    sq_hist = squint.convert("L").histogram()
    sq_p05 = percentile_from_hist(sq_hist, 5)
    sq_p50 = percentile_from_hist(sq_hist, 50)
    sq_p95 = percentile_from_hist(sq_hist, 95)
    squint_focal_contrast = round(max(abs(sq_p95 - sq_p50), abs(sq_p50 - sq_p05)), 1)
    sq_total = max(1, sum(sq_hist))
    hi_thresh = int(round(sq_p50 + 0.65 * max(1.0, sq_p95 - sq_p50)))
    focal_highlight_pct = round(100.0 * sum(sq_hist[min(255, max(0, hi_thresh)):]) / sq_total, 1)

    # 3. Distinct-value collapse check under CVD (deuteranopia luminance spread vs original)
    d_hist = deut.convert("L").histogram()
    deut_spread = round(percentile_from_hist(d_hist, 95) - percentile_from_hist(d_hist, 5), 1)
    cvd_retention = round(deut_spread / max(1.0, luma_spread), 2)

    contact_sheet = None
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        # Scale panels to max height 360 px for lightweight, crisp contact sheets
        scale = min(1.0, 360.0 / max(1, h))
        pw, ph = max(80, int(round(w * scale))), max(80, int(round(h * scale)))
        panels = [
            ("Original", im.resize((pw, ph), Image.Resampling.LANCZOS)),
            ("8px Squint", squint.resize((pw, ph), Image.Resampling.LANCZOS)),
            ("Greyscale", grey.convert("RGB").resize((pw, ph), Image.Resampling.LANCZOS)),
            ("Deuteranopia", deut.resize((pw, ph), Image.Resampling.LANCZOS)),
            ("Tritanopia", trit.resize((pw, ph), Image.Resampling.LANCZOS)),
        ]
        gap = 8
        header_h = 26
        sheet = Image.new("RGB", (len(panels) * pw + (len(panels) + 1) * gap, ph + header_h + gap * 2), (18, 22, 28))
        draw = ImageDraw.Draw(sheet)
        for idx, (label, panel) in enumerate(panels):
            x = gap + idx * (pw + gap)
            draw.text((x + 4, 6), label, fill=(235, 240, 246))
            sheet.paste(panel, (x, header_h + gap))
        stem = os.path.splitext(os.path.basename(path))[0]
        contact_sheet = os.path.join(out_dir, f"{stem}_qa_sheet.png")
        sheet.save(contact_sheet, optimize=True)

    issues = []
    warnings = []
    if luma_spread < min_luma_spread:
        issues.append(f"Low greyscale value spread ({luma_spread} < {min_luma_spread}); hierarchy reads flat")
    if squint_focal_contrast < 18.0:
        issues.append(f"Weak 8px squint focal contrast ({squint_focal_contrast} < 18.0); Hero/CTA does not pop")
    if cvd_retention < 0.75:
        issues.append(f"Deuteranopia luminance retention too low ({cvd_retention} < 0.75)")
    if focal_highlight_pct > 55.0:
        warnings.append(f"Diffused focal highlights ({focal_highlight_pct}% > 55%); mute secondary chrome so one anchor leads")

    return {
        "image": path,
        "size": f"{w}x{h}",
        "lumaSpread": luma_spread,
        "medianLuma": round(p50, 1),
        "squintFocalContrast": squint_focal_contrast,
        "focalHighlightPct": focal_highlight_pct,
        "deuteranopiaLumaRetention": cvd_retention,
        "contactSheet": contact_sheet,
        "warnings": warnings,
        "issues": issues,
        "ok": len(issues) == 0,
    }


def main():
    ap = argparse.ArgumentParser(description="Perceptual Visual QA & CVD Gate for game-polish")
    ap.add_argument("images", nargs="*", help="Screenshot PNG/JPG paths to inspect")
    ap.add_argument("--shots-dir", default=None, help="Directory of screenshots to inspect")
    ap.add_argument("--out-dir", default=None, help="Directory to save 5-panel Visual QA contact sheets")
    ap.add_argument("--palette", default=None, help="Comma-separated name:#hex semantic/rarity pairs")
    ap.add_argument("--tokens", default=None, help="W3C DTCG 2025.10 tokens.json path for CVD palette check")
    ap.add_argument("--min-delta-e", type=float, default=12.0, help="Minimum CIELAB Delta-E under CVD (default 12.0)")
    ap.add_argument("--min-luma-spread", type=float, default=35.0, help="Minimum p95-p05 greyscale spread (default 35.0)")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    img_paths = list(args.images)
    if args.shots_dir:
        for ext in ("*.png", "*.jpg", "*.jpeg", "*.webp"):
            img_paths.extend(sorted(glob.glob(os.path.join(args.shots_dir, ext))))
    img_paths = [p for p in img_paths if not p.endswith("_qa_sheet.png")]

    palette_map = {}
    if args.tokens:
        palette_map.update(extract_dtcg_colors(args.tokens))
    if args.palette:
        for item in args.palette.split(","):
            item = item.strip()
            if not item or ":" not in item:
                continue
            k, v = item.split(":", 1)
            palette_map[k.strip()] = parse_hex(v.strip())

    if not img_paths and not palette_map:
        ap.print_help()
        return 2

    image_results = [audit_image(p, out_dir=args.out_dir, min_luma_spread=args.min_luma_spread) for p in img_paths]
    palette_result = audit_palette(palette_map, min_delta_e=args.min_delta_e) if palette_map else None

    overall_ok = all(r["ok"] for r in image_results) and (palette_result["ok"] if palette_result else True)
    report = {
        "schemaVersion": "4.0",
        "pass": overall_ok,
        "images": image_results,
        "palette": palette_result,
    }

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for r in image_results:
            st = "PASS" if r["ok"] else "FAIL"
            sheet_s = f" | sheet={r['contactSheet']}" if r["contactSheet"] else ""
            print(
                f"  [{st}] {os.path.basename(r['image']):20s} ({r['size']}) "
                f"| lumaSpread={r['lumaSpread']} | squintContrast={r['squintFocalContrast']} "
                f"| cvdRetention={r['deuteranopiaLumaRetention']}{sheet_s}"
            )
            for iss in r["issues"]:
                print(f"      issue: {iss}")
        if palette_result:
            st = "PASS" if palette_result["ok"] else "FAIL"
            print(f"  [{st}] Palette CVD audit ({len(palette_result['colors'])} roles, minDeltaE>={args.min_delta_e})")
            for w in palette_result["warnings"]:
                print(f"      warning: {w}")
    return 0 if overall_ok else 1


if __name__ == "__main__":
    sys.exit(main())
