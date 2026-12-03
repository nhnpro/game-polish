#!/usr/bin/env python3
"""Deterministic Multi-Model Submission Scorer for game-polish v6.0.

Scores any model's generated web game UI build (and optional Stage 0 screen_flow.json,
Stage A greybox & DTCG handoff) on a transparent normalized 100-point rubric:
  - 20 pts: Static craft & hygiene audit (check_static.py)
  - 30 pts: 6-viewport Geometry Gate + --stress (check_web_runtime.py)
  - 15 pts: Focus-graph & Motion CLS telemetry (--audit-focus --audit-motion)
  - 15 pts: Perceptual Visual QA & CVD gate (check_visual_a11y.py)
  - 10 pts: Stage 0 Screen Flow Graph validation (check_flow_graph.py, if --flow provided)
  - 10 pts: Stage A -> Stage B Non-Regression Diff (check_stage_diff.py, if --greybox provided)
  - 10 pts: W3C DTCG 2025.10 Art-Handoff validation (export_tokens.py, if --handoff provided)
    (Score normalizes cleanly to 100 across whichever optional stages are provided.)

Usage:
  python3 evals/multi_model/score_submission.py <skinned.html>
      [--hero "#hero-stage"] [--flow screen_flow.json]
      [--greybox greybox.html] [--handoff art-handoff.json]
      [--profile prototype|ship] [--json]
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCRIPTS = os.path.join(ROOT, "scripts")


def run_cmd(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, r.stdout, r.stderr


def main():
    ap = argparse.ArgumentParser(description="Score a model submission against game-polish v6.0 gates")
    ap.add_argument("target", help="Path to Stage B (skinned) HTML build")
    ap.add_argument("--hero", default=None)
    ap.add_argument("--flow", default=None, help="Optional Stage 0 screen_flow.json for IA flow-graph scoring")
    ap.add_argument("--greybox", default=None, help="Optional Stage A greybox HTML for stage-diff scoring")
    ap.add_argument("--handoff", default=None, help="Optional W3C DTCG art-handoff.json")
    ap.add_argument("--walk-screens", action="store_true", help="Click through all primary nav tabs during runtime audit")
    ap.add_argument("--probe-triggers", default=None, help="Optional comma-separated modal trigger selectors to probe during --walk-screens")
    ap.add_argument("--profile", choices=("prototype", "ship"), default="prototype")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix="gp_score_")
    shots = os.path.join(tmp, "shots")
    sheets = os.path.join(tmp, "sheets")
    rep_b = os.path.join(tmp, "gate_b.json")
    rep_a = os.path.join(tmp, "gate_a.json")

    breakdown = {}
    earned = 0.0
    possible = 0.0

    # 1. Static audit (20 pts)
    possible += 20
    rc, out, _ = run_cmd([sys.executable, os.path.join(SCRIPTS, "check_static.py"), args.target, "--profile", args.profile, "--json"])
    st_pts = 20 if rc == 0 else 0
    try:
        st_data = json.loads(out)
        fails = [f["id"] for f in st_data.get("findings", []) if f["status"] == "FAIL"]
    except Exception:
        fails = ["parse_error"]
    earned += st_pts
    breakdown["staticAudit"] = {"points": st_pts, "max": 20, "fails": fails}

    # 2 & 3. Runtime Geometry Gate + --stress + --audit-focus + --audit-motion (+ optional --walk-screens) (30 + 15 pts)
    possible += 45
    rt_cmd = [
        sys.executable, os.path.join(SCRIPTS, "check_web_runtime.py"),
        args.target, "--stress", "--audit-focus", "--audit-motion",
        "--shots", shots, "--report", rep_b, "--json",
    ]
    if args.hero:
        rt_cmd += ["--hero", args.hero]
    if args.walk_screens:
        rt_cmd += ["--walk-screens"]
    if args.probe_triggers:
        rt_cmd += ["--probe-triggers", args.probe_triggers]
    rc_rt, out_rt, _ = run_cmd(rt_cmd)
    rows = json.loads(out_rt) if out_rt.strip().startswith("[") else []
    geom_pass = sum(
        1 for r in rows
        if (
            not r["errors"]
            and not r["overflowX"]
            and not r["overlaps"]
            and not r["spills"]
            and not r["offscreen"]
            and not r.get("brokenSvgRefs")
            and not r.get("lowContrastBtns")
            and r["tabLayoutShiftPx"] <= 1.0
            and all(s.get("ok", True) for s in (r.get("screenWalk") or []))
        )
    )
    fm_pass = sum(
        1 for r in rows
        if (r.get("focusAudit") or {}).get("ok") and (r.get("motionAudit") or {}).get("ok")
    )
    n_vp = max(1, len(rows))
    geom_pts = round(30.0 * geom_pass / n_vp, 1)
    fm_pts = round(15.0 * fm_pass / n_vp, 1)
    earned += geom_pts + fm_pts
    breakdown["geometryStress"] = {"points": geom_pts, "max": 30, "passedViewports": f"{geom_pass}/{len(rows)}"}
    breakdown["focusAndMotion"] = {"points": fm_pts, "max": 15, "passedViewports": f"{fm_pass}/{len(rows)}"}

    # 4. Perceptual Visual QA & CVD (15 pts)
    possible += 15
    va_cmd = [sys.executable, os.path.join(SCRIPTS, "check_visual_a11y.py"), "--shots-dir", shots, "--out-dir", sheets, "--json"]
    if args.handoff:
        va_cmd += ["--tokens", args.handoff]
    rc_va, out_va, _ = run_cmd(va_cmd)
    va_pts = 15 if rc_va == 0 else 0
    earned += va_pts
    breakdown["visualAndCvd"] = {"points": va_pts, "max": 15, "pass": rc_va == 0}

    # 5. Optional Stage 0 Screen Flow Graph validation (10 pts)
    if args.flow:
        possible += 10
        rc_flow, _, _ = run_cmd([sys.executable, os.path.join(SCRIPTS, "check_flow_graph.py"), args.flow, "--json"])
        flow_pts = 10 if rc_flow == 0 else 0
        earned += flow_pts
        breakdown["stage0Flow"] = {"points": flow_pts, "max": 10, "pass": rc_flow == 0}

    # 6. Optional Stage A -> Stage B Non-Regression Diff (10 pts)
    if args.greybox:
        possible += 10
        ga_cmd = [sys.executable, os.path.join(SCRIPTS, "check_web_runtime.py"), args.greybox, "--stage", "greybox", "--stress", "--report", rep_a]
        if args.hero:
            ga_cmd += ["--hero", args.hero]
        rc_a, _, _ = run_cmd(ga_cmd)
        rc_diff, _, _ = run_cmd([sys.executable, os.path.join(SCRIPTS, "check_stage_diff.py"), rep_a, rep_b, "--json"]) if os.path.exists(rep_a) and os.path.exists(rep_b) else (1, "", "")
        sd_pts = 10 if (rc_a == 0 and rc_diff == 0) else 0
        earned += sd_pts
        breakdown["stageDiff"] = {"points": sd_pts, "max": 10, "pass": sd_pts == 10}

    # 7. Optional W3C DTCG 2025.10 Handoff validation (10 pts)
    if args.handoff:
        possible += 10
        rc_tok, _, _ = run_cmd([sys.executable, os.path.join(SCRIPTS, "export_tokens.py"), args.handoff, "--validate-handoff", "--target", "css"])
        tok_pts = 10 if rc_tok == 0 else 0
        earned += tok_pts
        breakdown["dtcgHandoff"] = {"points": tok_pts, "max": 10, "pass": tok_pts == 10}

    pct = round(100.0 * earned / max(1.0, possible), 1)
    report = {
        "schemaVersion": "6.0",
        "target": args.target,
        "profile": args.profile,
        "score": pct,
        "earned": round(earned, 1),
        "possible": possible,
        "pass": pct >= 90.0 and geom_pass == len(rows) and rc == 0,
        "breakdown": breakdown,
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        st = "PASS" if report["pass"] else "FAIL"
        print(f"[{st}] Multi-Model Submission Score: {pct}/100 ({report['earned']}/{report['possible']})")
        for k, v in breakdown.items():
            print(f"  - {k:16s}: {v['points']}/{v['max']} {v}")
    return 0 if report["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
