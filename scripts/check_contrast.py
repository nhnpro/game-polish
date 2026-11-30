#!/usr/bin/env python3
"""Compute WCAG 2.1 contrast ratio and APCA Lc for foreground/background hex pairs.

Usage:
  python3 scripts/check_contrast.py "#f3f6f9:#243447" "#ffffff:#3ca55c:large"
  python3 scripts/check_contrast.py --json pairs.json

Pair format:  FG:BG[:standard|large|ui|high]
  standard  -> WCAG >= 4.5:1, APCA |Lc| >= 60 (default)
  large     -> WCAG >= 3.0:1, APCA |Lc| >= 45
  ui        -> WCAG >= 3.0:1, APCA |Lc| >= 30
  high      -> WCAG >= 7.0:1, APCA |Lc| >= 75

JSON format: [{"name": "Primary btn", "fg": "#14202b", "bg": "#72e088", "role": "standard"}]
"""
import json, math, re, sys

THRESHOLDS = {
    "standard": (4.5, 60.0),
    "large": (3.0, 45.0),
    "ui": (3.0, 30.0),
    "high": (7.0, 75.0),
}


def parse_hex(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"Invalid hex colour: {h!r}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def wcag_luminance(rgb):
    def lin(c):
        s = c / 255.0
        return s / 12.92 if s <= 0.04045 else ((s + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def wcag_ratio(fg_hex, bg_hex):
    l1, l2 = wcag_luminance(parse_hex(fg_hex)), wcag_luminance(parse_hex(bg_hex))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def apca_lc(fg_hex, bg_hex):
    """APCA-W3 0.0.98G-4g perceptual lightness contrast (signed Lc)."""
    def y_srgb(rgb):
        r, g, b = ((c / 255.0) ** 2.4 for c in rgb)
        y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
        return y if y >= 0.022 else y + (0.022 - y) ** 1.414

    yt = y_srgb(parse_hex(fg_hex))
    yb = y_srgb(parse_hex(bg_hex))
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:  # dark text on light bg (normal polarity)
        sapc = (yb ** 0.56 - yt ** 0.57) * 1.14
        return 0.0 if sapc < 0.1 else (sapc - 0.027) * 100.0
    else:        # light text on dark bg (reverse polarity)
        sapc = (yb ** 0.65 - yt ** 0.62) * 1.14
        return 0.0 if sapc > -0.1 else (sapc + 0.027) * 100.0


def evaluate_pairs(pairs):
    results = []
    failed = False
    for item in pairs:
        name = item.get("name") or f"{item['fg']} on {item['bg']}"
        role = item.get("role", "standard").lower()
        if role not in THRESHOLDS:
            raise ValueError(f"Unknown role {role!r}; choose from {sorted(THRESHOLDS)}")
        min_wcag, min_apca = THRESHOLDS[role]
        ratio = wcag_ratio(item["fg"], item["bg"])
        lc = apca_lc(item["fg"], item["bg"])
        wcag_ok = ratio >= min_wcag
        apca_ok = abs(lc) >= min_apca
        ok = wcag_ok and apca_ok
        if not ok:
            failed = True
        results.append({
            "name": name, "fg": item["fg"], "bg": item["bg"], "role": role,
            "wcag": round(ratio, 2), "wcag_min": min_wcag, "wcag_pass": wcag_ok,
            "apca_lc": round(lc, 1), "apca_min": min_apca, "apca_pass": apca_ok,
            "pass": ok,
        })
    return results, failed


def main(argv):
    pairs = []
    as_json = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--json" and i + 1 < len(argv):
            pairs.extend(json.load(open(argv[i + 1], encoding="utf-8")))
            i += 2
        elif a == "--format-json":
            as_json = True
            i += 1
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            parts = a.split(":")
            if len(parts) not in (2, 3):
                sys.stderr.write(f"Expected FG:BG[:role], got {a!r}\n")
                return 2
            pairs.append({
                "fg": parts[0], "bg": parts[1],
                "role": parts[2] if len(parts) == 3 else "standard",
            })
            i += 1
    if not pairs:
        print(__doc__)
        return 2

    results, failed = evaluate_pairs(pairs)
    if as_json:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            status = "PASS" if r["pass"] else "FAIL"
            print(
                f"[{status}] {r['name']} ({r['role']}): "
                f"WCAG {r['wcag']:.2f}:1 (min {r['wcag_min']}:1) | "
                f"APCA Lc {r['apca_lc']:+.1f} (min |{r['apca_min']:.0f}|)"
            )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
