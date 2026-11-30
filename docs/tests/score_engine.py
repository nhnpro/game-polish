#!/usr/bin/env python3
"""Identical static scan of a text-based engine project (scripts + scenes) against [value] items."""
import os, re, sys
CHECKS = [
 ("Fixed-width digits on changing numbers", r"tnum|monospace|fixed.?width|tabular"),
 ("Zero-padded timer", r'%02d|pad_zeros|"%0'),
 ("Focus indicator styled", r'"focus"|StyleBox.*focus|theme_override_styles/focus|focus_style|has_focus\(\)'),
 ("Default focus set when a screen opens", r"grab_focus"),
 ("Explicit focus neighbours", r"focus_neighbor|focus_next|focus_previous"),
 ("Modal blocks input behind it", r"mouse_filter\s*=\s*(0|MOUSE_FILTER_STOP)|exclusive|set_input_as_handled|modal"),
 ("Disabled control explains why", r"(need|needs|not enough|more coins|short by)"),
 ("Double-activation guard", r"busy|_locked|in_flight|is_buying|guard|pending"),
 ("Safe area handled", r"get_display_safe_area|safe_area"),
 ("Reduced-motion option", r"reduced?[_ ]?motion"),
 ("Shake / flash intensity setting", r"shake_(scale|intensity|strength|amount)|flash_(scale|intensity)|setting.{0,30}shake"),
 ("Hit-stop", r"hit.?stop|hitstop|freeze_frames|time_scale"),
 ("Hit flash", r"flash"),
 ("Knockback", r"knock"),
 ("Impact particles", r"Particles|particle|shard|spark"),
 ("Shake via decaying trauma", r"trauma"),
 ("Damage number", r"damage.?(num|label|text|pop)|floating|float_text|spawn_number|_number\b|number_pop"),
 ("Health bar ghost segment", r"ghost|delayed|trail"),
 ("Sound on events", r"AudioStreamPlayer|AudioStreamGenerator"),
 ("Haptics", r"vibrate_handheld"),
 ("Enemy attack telegraphed", r"telegraph|wind.?up|windup|warn"),
 ("Eased tweens (not linear)", r"TRANS_(CUBIC|QUAD|QUINT|BACK|EXPO|SINE)|set_ease"),
 ("UI on real time during pause", r"PROCESS_MODE_ALWAYS|process_mode\s*=\s*3|ignore_time_scale|set_ignore_time_scale"),
 ("State changes before animation", None),
]
def load(root):
    out = []
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith((".gd", ".tscn", ".godot", ".tres")):
                out.append(open(os.path.join(d, f), encoding="utf-8", errors="replace").read())
    return "\n".join(out)
def state_before_anim(src):
    for m in re.finditer(r"func\s+\w*buy\w*\s*\([^)]*\)[^\n]*:\n((?:[ \t]+[^\n]*\n|\n)*)", src, re.I):
        body = m.group(1)
        mut = re.search(r"(coins|gold)\s*-=|\.buy\(", body)
        anim = re.search(r"create_tween|drain_coins|\.play\(|await\s+", body)
        if mut and (anim is None or mut.start() < anim.start()):
            return True
    return False

def score(root):
    s = load(root); res = []
    for name, rx in CHECKS:
        if rx is None:
            ok = state_before_anim(s)
        else:
            ok = bool(re.search(rx, s, re.I))
        res.append((name, ok))
    return res
if __name__ == "__main__":
    cols = [score(p) for p in sys.argv[1:]]
    for i, (name, _) in enumerate(cols[0]):
        print(f"{name:42s} " + "  ".join("pass" if c[i][1] else "FAIL" for c in cols))
    print(f"{'TOTAL':42s} " + "  ".join(f"{sum(ok for _, ok in c)}/{len(c)}" for c in cols))
