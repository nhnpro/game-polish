#!/usr/bin/env python3
"""Seeded-bug perturbation benchmark for game-polish deterministic audit scripts.

Takes a clean baseline HTML game fixture, verifies 0 false positives, then injects
10 isolated single-bug polish regressions (one per run) and verifies that the
bundled pre-audit validators detect 100% of them.

Usage:
  python3 evals/perturbation/run_perturbation_eval.py
"""
import json, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
STATIC = os.path.join(ROOT, "scripts", "check_static.py")
CONTRAST = os.path.join(ROOT, "scripts", "check_contrast.py")

CLEAN_HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Clean Game</title><style>
:root { --bg: #172029; --panel: #243447; --ink: #f3f6f9; --accent: #f0b429; }
body { background: var(--bg); color: var(--ink); padding-top: env(safe-area-inset-top); }
.timer { font-variant-numeric: tabular-nums; }
button:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
button:active { transform: translateY(2px); }
@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
</style></head><body>
<div class="timer" id="t">01:00</div>
<button id="buy" type="button">Buy upgrade</button>
<script>
let busy = false;
document.getElementById('buy').addEventListener('click', () => { if (busy) return; busy = true; });
</script></body></html>
"""

STATIC_PERTURBATIONS = [
    ("emoji_icon_injected", "no_emoji_icons",
     lambda s: s.replace("Buy upgrade", "⚔️ Buy upgrade")),
    ("placeholder_lorem_injected", "no_placeholder_copy",
     lambda s: s.replace("Buy upgrade", "Lorem ipsum")),
    ("default_indigo_slop_injected", "no_default_indigo_slop",
     lambda s: s.replace("#f0b429", "#6366f1")),
    ("pure_black_bg_injected", "no_pure_black_white_bg",
     lambda s: s.replace("background: var(--bg)", "background: #000000")),
    ("missing_fixed_width_digits", "fixed_width_digits",
     lambda s: s.replace("font-variant-numeric: tabular-nums;", "")),
    ("missing_focus_indicator", "focus_indicator",
     lambda s: s.replace("button:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }", "")),
    ("missing_pressed_state", "pressed_state",
     lambda s: s.replace("button:active { transform: translateY(2px); }", "")),
    ("missing_double_press_guard", "double_press_guard",
     lambda s: s.replace("busy", "flag")),
    ("missing_reduced_motion", "reduced_motion",
     lambda s: s.replace("@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }", "")),
    ("missing_safe_area", "safe_area",
     lambda s: s.replace("padding-top: env(safe-area-inset-top);", "")),
    ("native_select_web_control", "no_native_web_controls",
     lambda s: s.replace("</button>", "</button><select><option>All</option></select>")),
    ("pill_badge_spam_injected", "no_pill_badge_spam",
     lambda s: s.replace("</style>", ".p1{border-radius:999px}.p2{border-radius:999px}.p3{border-radius:999px}.p4{border-radius:999px}.p5{border-radius:999px}</style>")),
    ("robotic_status_badges_injected", "no_robotic_status_badges",
     lambda s: s.replace("</button>", "</button><span>Active</span><span>Active</span><span>Inactive</span>")),
]

CONTRAST_CASES = [
    ("clean_high_contrast", "#f3f6f9:#243447:standard", True),
    ("perturbed_low_contrast_green_btn", "#ffffff:#72e088:standard", False),
    ("perturbed_low_contrast_muted_grey", "#6c7886:#243447:standard", False),
]


def run_static(html):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "index.html")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(html)
        r = subprocess.run([sys.executable, STATIC, p, "--json"], capture_output=True, text=True)
        return r.returncode, json.loads(r.stdout)


def main():
    failures = []
    # 1. Verify clean baseline has 0 FAIL / 0 WARN
    rc, rep = run_static(CLEAN_HTML)
    bad_clean = [f for f in rep["findings"] if f["status"] != "PASS"]
    if rc != 0 or bad_clean:
        failures.append(f"Clean baseline had false positives: {bad_clean}")

    # 2. Verify all 10 static perturbations are detected on the exact target check
    detected = 0
    for name, expected_id, mutate in STATIC_PERTURBATIONS:
        _, prep = run_static(mutate(CLEAN_HTML))
        statuses = {f["id"]: f["status"] for f in prep["findings"]}
        st = statuses.get(expected_id)
        ok = st in ("FAIL", "WARN")
        if ok:
            detected += 1
        else:
            failures.append(f"Missed perturbation '{name}': expected {expected_id} to FAIL/WARN, got {st}")

    # 3. Verify contrast checks catch low-contrast perturbations and pass clean pair
    contrast_ok = 0
    for name, pair, expect_pass in CONTRAST_CASES:
        r = subprocess.run([sys.executable, CONTRAST, pair], capture_output=True, text=True)
        passed = (r.returncode == 0)
        if passed == expect_pass:
            contrast_ok += 1
        else:
            failures.append(f"Contrast case '{name}' ({pair}): expected pass={expect_pass}, got {passed}")

    total_cases = len(STATIC_PERTURBATIONS) + len(CONTRAST_CASES)
    total_ok = detected + contrast_ok
    print(f"Perturbation benchmark: {total_ok}/{total_cases} checks matched "
          f"(static recall {detected}/{len(STATIC_PERTURBATIONS)}, "
          f"contrast {contrast_ok}/{len(CONTRAST_CASES)}, clean false-positives: {len(bad_clean)})")
    if failures:
        for f in failures:
            print("  ERROR:", f)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
