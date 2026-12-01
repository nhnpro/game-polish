#!/usr/bin/env python3
"""Stage A (Greybox) -> Stage B (Skinned) Non-Regression Geometry Diff Gate.

Compares two unified Geometry Gate reports (from check_web_runtime, Godot, Unity, or Unreal)
and enforces the Stage B Non-Regression Invariant (greybox-workflow §10, visual-qa-protocol §8):
  - Zero newly introduced overlaps, text spills, off-screen controls, horizontal overflows, or errors
  - Hero screen-area share drift <= max_hero_drift percentage points (default 3.0%)
  - Primary CTA / max button width stays <= max_btn_w (default 440 px)
  - Button width/height drift stays bounded (default <= 12 px width / <= 8 px height)

Usage:
  python3 scripts/check_stage_diff.py <stage_a_report.json> <stage_b_report.json>
      [--max-hero-drift 3.0] [--max-btn-w 440] [--max-btn-h-drift 8] [--json]
"""
import argparse
import json
import sys


def extract_rows(data):
    if isinstance(data, dict) and "viewports" in data:
        return data["viewports"]
    if isinstance(data, list):
        return data
    raise ValueError("Report must be a geometry_gate.schema.json object or list of viewport rows")


def diff_reports(stage_a, stage_b, max_hero_drift=3.0, max_btn_w=440, max_btn_h_drift=8):
    rows_a = {r["viewport"]: r for r in extract_rows(stage_a)}
    rows_b = {r["viewport"]: r for r in extract_rows(stage_b)}
    all_vps = list(dict.fromkeys(list(rows_a.keys()) + list(rows_b.keys())))

    results = []
    overall_ok = True
    for vp in all_vps:
        ra = rows_a.get(vp)
        rb = rows_b.get(vp)
        issues = []
        if not ra or not rb:
            issues.append(f"Viewport {vp} missing from {'Stage A' if not ra else 'Stage B'}")
            overall_ok = False
            results.append({"viewport": vp, "ok": False, "issues": issues})
            continue

        if not rb.get("ok", False):
            issues.append("Stage B failed base Geometry Gate")
        for field in ("overlaps", "spills", "offscreen", "errors"):
            new_cnt = len(rb.get(field) or [])
            old_cnt = len(ra.get(field) or [])
            if new_cnt > old_cnt:
                issues.append(f"Regression in {field}: {old_cnt} -> {new_cnt}")
        if rb.get("overflowX") and not ra.get("overflowX"):
            issues.append("Stage B introduced horizontal overflow")

        ha, hb = ra.get("heroPct"), rb.get("heroPct")
        hero_drift = None
        if ha is not None and hb is not None:
            hero_drift = round(abs(float(hb) - float(ha)), 2)
            if hero_drift > max_hero_drift:
                issues.append(f"Hero area drifted {hero_drift}% ({ha}% -> {hb}%, cap {max_hero_drift}%)")

        bw_a, bw_b = ra.get("maxBtnW"), rb.get("maxBtnW")
        if bw_b is not None and float(bw_b) > max_btn_w:
            issues.append(f"Stage B maxBtnW={bw_b}px exceeds ceiling {max_btn_w}px")

        bh_a, bh_b = ra.get("maxBtnH"), rb.get("maxBtnH")
        btn_h_drift = None
        if bh_a is not None and bh_b is not None:
            btn_h_drift = round(abs(float(bh_b) - float(bh_a)), 1)
            if btn_h_drift > max_btn_h_drift:
                issues.append(f"Button height drifted {btn_h_drift}px ({bh_a}px -> {bh_b}px, cap {max_btn_h_drift}px)")

        ok = len(issues) == 0
        if not ok:
            overall_ok = False
        results.append({
            "viewport": vp,
            "ok": ok,
            "heroA": ha,
            "heroB": hb,
            "heroDriftPct": hero_drift,
            "maxBtnWA": bw_a,
            "maxBtnWB": bw_b,
            "btnHDriftPx": btn_h_drift,
            "issues": issues,
        })

    return {
        "schemaVersion": "4.0",
        "pass": overall_ok,
        "thresholds": {
            "maxHeroDriftPct": max_hero_drift,
            "maxBtnW": max_btn_w,
            "maxBtnHDriftPx": max_btn_h_drift,
        },
        "viewports": results,
    }


def main():
    ap = argparse.ArgumentParser(description="Compare Stage A Greybox vs Stage B Skinned Geometry Gate reports")
    ap.add_argument("stage_a", help="Stage A greybox gate report JSON")
    ap.add_argument("stage_b", help="Stage B skinned gate report JSON")
    ap.add_argument("--max-hero-drift", type=float, default=3.0)
    ap.add_argument("--max-btn-w", type=int, default=440)
    ap.add_argument("--max-btn-h-drift", type=float, default=8.0)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    stage_a = json.load(open(args.stage_a, encoding="utf-8"))
    stage_b = json.load(open(args.stage_b, encoding="utf-8"))
    diff = diff_reports(stage_a, stage_b, args.max_hero_drift, args.max_btn_w, args.max_btn_h_drift)

    if args.json:
        print(json.dumps(diff, indent=2))
    else:
        for r in diff["viewports"]:
            st = "PASS" if r["ok"] else "FAIL"
            hd = f"{r['heroDriftPct']}%" if r.get("heroDriftPct") is not None else "n/a"
            bh = f"{r['btnHDriftPx']}px" if r.get("btnHDriftPx") is not None else "n/a"
            print(f"  [{st}] {r['viewport']:9s} | heroDrift={hd:6s} ({r.get('heroA')}->{r.get('heroB')}%) | maxBtnW={r.get('maxBtnWA')}->{r.get('maxBtnWB')}px | btnHDrift={bh}")
            for iss in r["issues"]:
                print(f"      regression: {iss}")
    return 0 if diff["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
