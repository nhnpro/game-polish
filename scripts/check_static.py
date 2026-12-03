#!/usr/bin/env python3
"""Engine-agnostic static pre-audit helper for game UI and gameplay feedback.

Scans a game file or directory for mechanical [value] checks (slop tells and
required craft mechanisms) and prints pass/fail evidence with file:line citations.

Usage:
  python3 scripts/check_static.py <file-or-dir> [--json] [--profile greybox|prototype|ship]
"""
import json, os, re, sys

EXTS = {
    ".html", ".htm", ".css", ".js", ".mjs", ".ts", ".tsx", ".jsx",
    ".gd", ".tscn", ".tres", ".cs", ".cpp", ".h", ".lua", ".py", ".rs",
}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".godot", "Library", "Temp", "Build", "dist"}

EMOJI_RE = re.compile(r"[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2B55]")
LOREM_RE = re.compile(r"\b(lorem ipsum|dolor sit amet|placeholder text|todo: replace)\b", re.I)
INDIGO_SLOP_RE = re.compile(r"#6366f1\b|linear-gradient\([^)]*(#6366f1|#4f46e5|#7c3aed)[^)]*(#3b82f6|#2563eb|#06b6d4)", re.I)
PURE_BW_BG_RE = re.compile(r"(background(?:-color)?\s*:\s*)(#000(?:000)?|#fff(?:fff)?|black|white)\b", re.I)
CSS_BLOCK_RE = re.compile(r"([^{}@/]+?)\{([^{}]+)\}", re.S)
CLIP_POLY_RE = re.compile(r"clip-path\s*:\s*polygon\(", re.I)
VISIBLE_BORDER_RE = re.compile(r"(?:^|;)\s*border(?:-(?:top|bottom|left|right))?\s*:\s*(?!0(?:\D|$)|none\b)[^;]*\b[1-9]\d*(?:\.\d+)?px\b", re.I)
SVG_BLOCK_RE = re.compile(r"<svg\b[^>]*>.*?</svg>", re.I | re.S)
SVG_URL_REF_RE = re.compile(r"url\(\s*#([A-Za-z_][\w-]*)\s*\)")
SVG_ID_DEF_RE = re.compile(r"""\bid\s*=\s*["']([A-Za-z_][\w-]*)["']""")
NATIVE_SELECT_RE = re.compile(r"<select\b", re.I)
KEBAB_BTN_RE = re.compile(r"<button\b[^>]*>\s*(?:\.\.\.|…|⋮|⋯|•••)\s*</button>", re.I)
PILL_RADIUS_RE = re.compile(r"border-radius\s*:\s*(?:9999?px|99px|50px)\b", re.I)
ROBOTIC_STATUS_RE = re.compile(r">\s*(?:Active|Inactive|Fog Locked|Unrevealed)\s*<")

PRESENCE_CHECKS = [
    ("fixed_width_digits", "typography-numbers §2", "prototype",
     r"tabular-nums|font-variant-numeric|ui-monospace|monospace|tnum|fixed.?width"),
    ("focus_indicator", "focus-navigation §2", "prototype",
     r":focus-visible|:focus\b|StyleBox.*focus|theme_override_styles/focus|has_focus|focusRing|focus_ring"),
    ("pressed_state", "states §1", "prototype",
     r":active\b|pressed|button_down|OnPointerDown|pointerdown"),
    ("double_press_guard", "responsiveness §5", "prototype",
     r"\b(busy|locked|inFlight|in_flight|cooldown|isAttacking|canAttack|debounce|pending|is_buying|guard)\b"),
    ("reduced_motion", "accessibility §1", "ship",
     r"prefers-reduced-motion|reduced?[_ -]?motion"),
    ("safe_area", "touch-responsive §4", "ship",
     r"safe-area-inset|get_display_safe_area|safe_area|Screen\.safeArea"),
]


def iter_files(target):
    if os.path.isfile(target):
        yield target
        return
    for dp, dirs, files in os.walk(target):
        dirs[:] = [d for d in sorted(dirs) if d not in SKIP_DIRS]
        for f in sorted(files):
            if os.path.splitext(f)[1].lower() in EXTS:
                yield os.path.join(dp, f)


def scan(target, profile="ship"):
    files = list(iter_files(target))
    if not files:
        raise FileNotFoundError(f"No scannable source files found at {target}")

    base = os.path.dirname(target) if os.path.isfile(target) else target
    findings = []
    corpus = []

    emoji_hits, lorem_hits, indigo_hits, bw_hits = [], [], [], []
    clipped_border_hits, cross_svg_hits = [], []
    native_ctrl_hits, pill_selectors, robotic_status_hits = [], [], []
    for p in files:
        rel = os.path.relpath(p, base)
        ext = os.path.splitext(p)[1].lower()
        with open(p, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
        lines = text.splitlines()
        corpus.append(text)
        for idx, l in enumerate(lines, 1):
            if EMOJI_RE.search(l):
                emoji_hits.append(f"{rel}:{idx}")
            if LOREM_RE.search(l):
                lorem_hits.append(f"{rel}:{idx}")
            if INDIGO_SLOP_RE.search(l):
                indigo_hits.append(f"{rel}:{idx}")
            if PURE_BW_BG_RE.search(l):
                bw_hits.append(f"{rel}:{idx}")

        if ext in (".html", ".htm", ".css"):
            css_sources = [text] if ext == ".css" else re.findall(r"<style\b[^>]*>(.*?)</style>", text, re.I | re.S)
            for css in css_sources:
                for m in CSS_BLOCK_RE.finditer(css):
                    sel = " ".join(m.group(1).strip().split())
                    body = m.group(2)
                    if CLIP_POLY_RE.search(body) and VISIBLE_BORDER_RE.search(body):
                        clipped_border_hits.append(f"{rel} ({sel[:42]})")
                    if PILL_RADIUS_RE.search(body):
                        pill_selectors.append(f"{rel} ({sel[:36]})")

        if ext in (".html", ".htm"):
            for m in NATIVE_SELECT_RE.finditer(text):
                line_no = text.count("\n", 0, m.start()) + 1
                native_ctrl_hits.append(f"{rel}:{line_no} (<select>)")
            for m in KEBAB_BTN_RE.finditer(text):
                line_no = text.count("\n", 0, m.start()) + 1
                native_ctrl_hits.append(f"{rel}:{line_no} (kebab button)")
            for m in ROBOTIC_STATUS_RE.finditer(text):
                line_no = text.count("\n", 0, m.start()) + 1
                robotic_status_hits.append(f"{rel}:{line_no}")
            for m in SVG_BLOCK_RE.finditer(text):
                svg = m.group(0)
                refs = set(SVG_URL_REF_RE.findall(svg))
                if not refs:
                    continue
                defs = set(SVG_ID_DEF_RE.findall(svg))
                missing = sorted(refs - defs)
                if missing:
                    line_no = text.count("\n", 0, m.start()) + 1
                    cross_svg_hits.append(f"{rel}:{line_no} (#{', #'.join(missing)})")

    def add(check_id, ref, ok, detail, severity="fail"):
        findings.append({
            "id": check_id, "ref": ref,
            "status": "PASS" if ok else ("WARN" if severity == "warn" else "FAIL"),
            "detail": detail,
        })

    add("no_emoji_icons", "icons §1 / slop-tells §2", not emoji_hits,
        "none found" if not emoji_hits else f"emoji found at {', '.join(emoji_hits[:5])}")
    add("no_placeholder_copy", "slop-tells §5", not lorem_hits,
        "none found" if not lorem_hits else f"placeholder text at {', '.join(lorem_hits[:5])}")
    if profile != "greybox":
        add("no_default_indigo_slop", "slop-tells §6", not indigo_hits,
            "none found" if not indigo_hits else f"default indigo/gradient at {', '.join(indigo_hits[:5])}")
        add("no_pure_black_white_bg", "slop-tells §23", not bw_hits,
            "none found" if not bw_hits else f"pure black/white background at {', '.join(bw_hits[:5])}",
            severity="warn")
        art_sev = "fail" if profile == "ship" else "warn"
        add("no_clipped_border_buttons", "game-art-craft §12", not clipped_border_hits,
            "none found" if not clipped_border_hits else f"clip-path polygon chops border in {', '.join(clipped_border_hits[:4])}",
            severity=art_sev)
        add("self_contained_svg_fills", "game-art-craft §12", not cross_svg_hits,
            "all inline SVG url(#id) fills locally defined" if not cross_svg_hits else f"cross-SVG url(#id) ref missing local def at {', '.join(cross_svg_hits[:4])}",
            severity=art_sev)
        add("no_native_web_controls", "slop-tells §28 / game-art-craft §13", not native_ctrl_hits,
            "none found" if not native_ctrl_hits else f"native web-app control in Stage B: {', '.join(native_ctrl_hits[:4])}",
            severity=art_sev)
        add("no_pill_badge_spam", "slop-tells §28 / game-art-craft §13", len(pill_selectors) <= 4,
            f"{len(pill_selectors)} pill-radius selector(s) (<= 4)" if len(pill_selectors) <= 4 else f"pill-badge spam ({len(pill_selectors)} > 4): {', '.join(pill_selectors[:4])}",
            severity=art_sev)
        add("no_robotic_status_badges", "slop-tells §30 / game-art-craft §14", len(robotic_status_hits) < 3,
            "state expressed visually without status-badge spam" if len(robotic_status_hits) < 3 else f"robotic status text repeated {len(robotic_status_hits)}x at {', '.join(robotic_status_hits[:4])}",
            severity=art_sev)

    full = "\n".join(corpus)
    for cid, ref, tier, rx in PRESENCE_CHECKS:
        if profile in ("greybox", "prototype") and tier == "ship":
            continue
        m = re.search(rx, full, re.I)
        add(cid, ref, bool(m),
            f"matched '{m.group(0)}'" if m else "no matching pattern found in scanned files")

    failed = any(f["status"] == "FAIL" for f in findings)
    return {"target": target, "profile": profile, "files_scanned": len(files), "findings": findings, "failed": failed}


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    target = argv[0]
    as_json = "--json" in argv[1:]
    profile = "ship"
    if "--profile" in argv[1:]:
        idx = argv.index("--profile")
        if idx + 1 < len(argv):
            profile = argv[idx + 1]
    report = scan(target, profile=profile)
    if as_json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Static pre-audit ({report['profile']}, {report['files_scanned']} file(s)):")
        for f in report["findings"]:
            print(f"  [{f['status']}] {f['id']} ({f['ref']}): {f['detail']}")
    return 1 if report["failed"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
