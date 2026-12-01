#!/usr/bin/env python3
"""Engine-agnostic Unified Geometry Gate Report Validator (v4.0).

Validates JSON reports emitted by Web (check_web_runtime), Godot 4 (geometry_gate.gd),
Unity (GamePolishGeometryGate.cs), or Unreal (GamePolishSlateGateSpec.h) against the
canonical schemas/geometry_gate.schema.json contract and enforces quality policies.

Usage:
  python3 scripts/validate_gate_report.py <report.json>
      [--require-all-bands] [--max-btn-w 440] [--min-font 11.0]
      [--require-focus] [--require-motion] [--json]
"""
import argparse
import json
import re
import sys

VALID_ENGINES = {"web", "godot", "unity", "unreal", "custom"}
VALID_STAGES = {"greybox", "skinned"}
VALID_BANDS = {"portrait", "square", "landscape", "ultrawide"}
VP_RE = re.compile(r"^\d+x\d+$")


def validate_report(data, require_all_bands=False, max_btn_w=440, min_font=11.0, require_focus=False, require_motion=False):
    errors = []
    if not isinstance(data, dict):
        return {"ok": False, "errors": ["Root report must be a JSON object"]}

    if data.get("schemaVersion") != "4.0":
        errors.append(f"schemaVersion must be '4.0', got {data.get('schemaVersion')!r}")
    if data.get("engine") not in VALID_ENGINES:
        errors.append(f"engine must be one of {sorted(VALID_ENGINES)}, got {data.get('engine')!r}")
    if data.get("stage") not in VALID_STAGES:
        errors.append(f"stage must be one of {sorted(VALID_STAGES)}, got {data.get('stage')!r}")
    if not isinstance(data.get("target"), str) or not data["target"].strip():
        errors.append("target must be a non-empty string")
    if not isinstance(data.get("pass"), bool):
        errors.append("pass must be a boolean")

    vps = data.get("viewports")
    if not isinstance(vps, list) or not vps:
        errors.append("viewports must be a non-empty list")
        return {"ok": False, "errors": errors}

    seen_bands = set()
    all_vp_ok = True
    for i, row in enumerate(vps):
        prefix = f"viewports[{i}] ({row.get('viewport', '?')})"
        if not isinstance(row, dict):
            errors.append(f"{prefix}: row must be an object")
            all_vp_ok = False
            continue
        vp = row.get("viewport", "")
        if not isinstance(vp, str) or not VP_RE.match(vp):
            errors.append(f"{prefix}: invalid viewport format (want WxH)")
        band = row.get("ratioBand")
        if band not in VALID_BANDS:
            errors.append(f"{prefix}: invalid ratioBand {band!r}")
        else:
            seen_bands.add(band)

        for req_list in ("errors", "overlaps", "spills", "offscreen"):
            val = row.get(req_list)
            if not isinstance(val, list):
                errors.append(f"{prefix}: '{req_list}' must be a list")
            elif val:
                errors.append(f"{prefix}: non-empty {req_list} ({len(val)}): {val[:3]}")
                all_vp_ok = False

        if row.get("overflowX") is True:
            errors.append(f"{prefix}: horizontal overflow detected")
            all_vp_ok = False
        if row.get("ok") is not True:
            errors.append(f"{prefix}: viewport marked ok={row.get('ok')!r}")
            all_vp_ok = False

        mf = row.get("minFontPx")
        if mf is not None and float(mf) < min_font:
            errors.append(f"{prefix}: minFontPx={mf} < floor {min_font}")
            all_vp_ok = False

        bw = row.get("maxBtnW")
        if bw is not None and float(bw) > max_btn_w:
            errors.append(f"{prefix}: maxBtnW={bw}px > ceiling {max_btn_w}px")
            all_vp_ok = False

        fa = row.get("focusAudit")
        if require_focus and not isinstance(fa, dict):
            errors.append(f"{prefix}: missing required focusAudit")
            all_vp_ok = False
        elif isinstance(fa, dict) and not fa.get("ok"):
            errors.append(f"{prefix}: focusAudit failed (traps={fa.get('traps')}, obscured={fa.get('obscured')})")
            all_vp_ok = False

        ma = row.get("motionAudit")
        if require_motion and not isinstance(ma, dict):
            errors.append(f"{prefix}: missing required motionAudit")
            all_vp_ok = False
        elif isinstance(ma, dict) and not ma.get("ok"):
            errors.append(f"{prefix}: motionAudit failed (cls={ma.get('cls')}, maxFrameMs={ma.get('maxFrameMs')})")
            all_vp_ok = False

    if require_all_bands:
        missing = sorted(VALID_BANDS - seen_bands)
        if missing:
            errors.append(f"Missing required W/H aspect bands: {', '.join(missing)}")

    if data.get("pass") is False:
        errors.append("Report top-level pass=False")
    elif data.get("pass") is True and not all_vp_ok:
        errors.append("Inconsistent report: top-level pass=True but viewport checks failed")

    return {
        "ok": len(errors) == 0,
        "engine": data.get("engine"),
        "stage": data.get("stage"),
        "viewportCount": len(vps),
        "bandsCovered": sorted(seen_bands),
        "errors": errors,
    }


def main():
    ap = argparse.ArgumentParser(description="Validate unified v4.0 Geometry Gate JSON report from any engine")
    ap.add_argument("report", help="Path to gate report JSON")
    ap.add_argument("--require-all-bands", action="store_true", help="Require portrait, square, landscape, and ultrawide coverage")
    ap.add_argument("--max-btn-w", type=int, default=440)
    ap.add_argument("--min-font", type=float, default=11.0)
    ap.add_argument("--require-focus", action="store_true")
    ap.add_argument("--require-motion", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    data = json.load(open(args.report, encoding="utf-8"))
    res = validate_report(
        data,
        require_all_bands=args.require_all_bands,
        max_btn_w=args.max_btn_w,
        min_font=args.min_font,
        require_focus=args.require_focus,
        require_motion=args.require_motion,
    )
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        st = "PASS" if res["ok"] else "FAIL"
        print(f"  [{st}] engine={res.get('engine')} stage={res.get('stage')} viewports={res.get('viewportCount')} bands={res.get('bandsCovered')}")
        for e in res["errors"]:
            print(f"      error: {e}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
