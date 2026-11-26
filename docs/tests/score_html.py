#!/usr/bin/env python3
"""Crude, identical static scan of a single-file HTML game against [value] items.
Presence of a technique is not proof it is done well; absence is a reliable fail."""
import re, sys
CHECKS = [
 ("Fixed-width digits on changing numbers", r"tabular-nums|font-variant-numeric|ui-monospace|monospace"),
 ("Zero-padded timer", r"padStart"),
 ("Visible focus indicator styled", r":focus-visible|:focus\b"),
 ("Pressed state on buttons", r":active"),
 ("Default focus set when a screen opens", r"\.focus\("),
 ("Modal traps focus or blocks background", r"inert|aria-modal|trap"),
 ("Disabled control explains why", r"(need|needs|not enough|short|more coins|can.t afford)"),
 ("Double-activation guard", r"busy|locked|inFlight|cooldown|isAttacking|canAttack|debounce|pending"),
 ("Safe-area insets", r"safe-area-inset"),
 ("Reduced-motion respected", r"prefers-reduced-motion"),
 ("Shake / flash intensity setting", r"(shake|flash).{0,40}(setting|intensity|option|slider|/100)|(setting|intensity|option).{0,40}(shake|flash)"),
 ("Hit-stop (freeze on contact)", r"hit.?stop|hitstop|freeze|hitPause"),
 ("Hit flash", r"flash"),
 ("Knockback", r"knock|push|recoil"),
 ("Impact particles", r"particle|spark|shard|debris"),
 ("Screen shake via decaying value", r"trauma|shake"),
 ("Damage number", r"damage.?(num|text|pop)|floater|floating|floatText|popNum|spawnNum"),
 ("Health bar ghost segment", r"ghost|lag|trail.{0,20}(hp|health)|delayed"),
 ("Sound on events", r"AudioContext|new Audio"),
 ("Haptics", r"vibrate"),
 ("Enemy attack telegraphed", r"telegraph|windup|wind-up|warn"),
 ("No emoji used as icons", None),
 ("Balanced heading lines", r"text-wrap"),
 ("Count-up on totals", r"count.?up|tween|animateNumber|lerp"),
]
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐⭕]")
def score(path):
    s = open(path, encoding="utf-8").read()
    out = []
    for name, rx in CHECKS:
        ok = (not EMOJI.search(s)) if rx is None else bool(re.search(rx, s, re.I))
        out.append((name, ok))
    return out
if __name__ == "__main__":
    cols = [score(p) for p in sys.argv[1:]]
    for i, (name, _) in enumerate(cols[0]):
        print(f"{name:45s} " + "  ".join("pass" if c[i][1] else "FAIL" for c in cols))
    print(f"{'TOTAL':45s} " + "  ".join(f"{sum(ok for _, ok in c)}/{len(c)}" for c in cols))
