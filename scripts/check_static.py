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
    for p in files:
        rel = os.path.relpath(p, base)
        with open(p, encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
        corpus.append("\n".join(lines))
        for idx, l in enumerate(lines, 1):
            if EMOJI_RE.search(l):
                emoji_hits.append(f"{rel}:{idx}")
            if LOREM_RE.search(l):
                lorem_hits.append(f"{rel}:{idx}")
            if INDIGO_SLOP_RE.search(l):
                indigo_hits.append(f"{rel}:{idx}")
            if PURE_BW_BG_RE.search(l):
                bw_hits.append(f"{rel}:{idx}")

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
