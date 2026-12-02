#!/usr/bin/env python3
"""Stage 0 Multi-Screen Navigation Flow & Modal Stack Validator for game-polish (v5.0).

Validates a game's screen_flow.json (schemas/screen_flow.schema.json) before greyboxing:
  1. Every screen is reachable from launchScreen (zero orphan/unreachable screens)
  2. Shortest path launchScreen -> corePlayScreen is <= max_play_depth (default 2 taps)
  3. Zero dead-end screens (every non-launch screen has a valid backTarget or outgoing edge)
  4. Every destructive transition routes through a 'confirm' screen or sets guardedByConfirm=true
  5. Strict Z-layer stack (L0-L6) and maxSimultaneousBlocking == 1 modal queue policy
  6. Hour-1 progressive disclosure cap (<= 5 initially unlocked hub tabs at unlockStage == 0)

Usage:
  python3 scripts/check_flow_graph.py <screen_flow.json>
      [--max-play-depth 2] [--max-day1-tabs 5] [--mermaid] [--json]
"""
import argparse
import collections
import json
import sys

VALID_LAYERS = {"L0", "L1", "L2", "L3", "L4", "L5", "L6"}
VALID_ROLES = {"launch", "hub", "gameplay", "menu", "sheet", "modal", "confirm", "system"}
VALID_PLANES = {"diegetic", "spatial", "meta", "non-diegetic"}


def audit_flow(data, max_play_depth=2, max_day1_tabs=5):
    errors = []
    warnings = []
    if not isinstance(data, dict):
        return {"ok": False, "errors": ["Root must be a JSON object"], "warnings": []}

    if data.get("schemaVersion") != "5.0":
        errors.append(f"schemaVersion must be '5.0', got {data.get('schemaVersion')!r}")

    mq = data.get("modalQueuePolicy") or {}
    if mq.get("maxSimultaneousBlocking") != 1:
        errors.append("modalQueuePolicy.maxSimultaneousBlocking must be 1 (never stack blocking modals)")

    screens = data.get("screens") or []
    if not isinstance(screens, list) or len(screens) < 2:
        errors.append("screens must declare at least 2 screens")
        return {"ok": False, "errors": errors, "warnings": warnings}

    by_id = {}
    for s in screens:
        sid = s.get("id")
        if not sid:
            errors.append("Screen entry missing 'id'")
            continue
        if sid in by_id:
            errors.append(f"Duplicate screen id '{sid}'")
        by_id[sid] = s
        if s.get("layer") not in VALID_LAYERS:
            errors.append(f"Screen '{sid}': invalid Z-layer {s.get('layer')!r} (want L0..L6)")
        if s.get("role") not in VALID_ROLES:
            errors.append(f"Screen '{sid}': invalid role {s.get('role')!r}")

    launch = data.get("launchScreen")
    core_play = data.get("corePlayScreen")
    if launch not in by_id:
        errors.append(f"launchScreen '{launch}' not found in screens[]")
    if core_play not in by_id:
        errors.append(f"corePlayScreen '{core_play}' not found in screens[]")

    # Validate edges, back targets & destructive guards
    adj = collections.defaultdict(list)
    for sid, s in by_id.items():
        bt = s.get("backTarget")
        if bt is not None:
            if bt not in by_id:
                errors.append(f"Screen '{sid}': backTarget '{bt}' does not exist")
            else:
                adj[sid].append(bt)
        trans = s.get("transitions") or []
        for t in trans:
            dst = t.get("to")
            if dst not in by_id:
                errors.append(f"Screen '{sid}': transition target '{dst}' does not exist")
                continue
            adj[sid].append(dst)
            if t.get("destructive"):
                dst_role = by_id[dst].get("role")
                if dst_role != "confirm" and not t.get("guardedByConfirm"):
                    errors.append(
                        f"Screen '{sid}' -> '{dst}' ({t.get('label')}): destructive transition must route through a 'confirm' modal or set guardedByConfirm=true"
                    )
        if sid != launch and not trans and not bt:
            errors.append(f"Screen '{sid}' is a dead end (no transitions and no backTarget)")
        if s.get("role") in ("modal", "sheet", "confirm", "menu") and not bt and not trans:
            errors.append(f"Overlay/menu '{sid}' must declare a backTarget or exit transition")

    # BFS reachability & launch -> corePlay depth
    dist = {}
    if launch in by_id:
        q = collections.deque([launch])
        dist[launch] = 0
        while q:
            cur = q.popleft()
            for nxt in adj[cur]:
                if nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    q.append(nxt)

    unreachable = [sid for sid in by_id if sid not in dist]
    if unreachable:
        errors.append(f"Unreachable orphan screen(s) from '{launch}': {', '.join(unreachable)}")

    play_depth = dist.get(core_play)
    if play_depth is None:
        errors.append(f"corePlayScreen '{core_play}' is unreachable from launchScreen '{launch}'")
    elif play_depth > max_play_depth:
        errors.append(f"Launch -> Core Play takes {play_depth} taps (exceeds budget <= {max_play_depth})")

    # Progressive disclosure Hour-1 hub tab cap
    day1_tabs = [sid for sid, s in by_id.items() if s.get("isHubTab") and int(s.get("unlockStage", 0)) == 0]
    if len(day1_tabs) > max_day1_tabs:
        errors.append(
            f"Too many Day-1/Hour-1 hub tabs ({len(day1_tabs)} > {max_day1_tabs}): {', '.join(day1_tabs)} — unlock meta tabs progressively"
        )

    # Validate optional HUD 4-plane table
    hud_planes = data.get("hudPlanes") or []
    foveal_urgent = 0
    for hp in hud_planes:
        if hp.get("plane") not in VALID_PLANES:
            errors.append(f"hudPlanes '{hp.get('id')}': invalid plane {hp.get('plane')!r}")
        if hp.get("visionZone") == "foveal":
            foveal_urgent += 1
    if foveal_urgent > 4:
        warnings.append(f"High foveal HUD load ({foveal_urgent} foveal cues > 4); consider moving secondary cues to peripheral plane")

    return {
        "schemaVersion": "5.0",
        "game": data.get("game"),
        "genre": data.get("genre"),
        "platform": data.get("platform"),
        "screenCount": len(by_id),
        "launchToPlayDepth": play_depth,
        "day1HubTabs": len(day1_tabs),
        "unreachable": unreachable,
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
    }


def to_mermaid(data):
    lines = ["flowchart LR"]
    for s in data.get("screens", []):
        sid = s["id"].replace("-", "_")
        lbl = f"{s['name']} [{s['layer']}]"
        lines.append(f'    {sid}["{lbl}"]')
    for s in data.get("screens", []):
        src = s["id"].replace("-", "_")
        for t in s.get("transitions", []):
            dst = t["to"].replace("-", "_")
            lbl = t.get("label", "").replace('"', "'")
            lines.append(f'    {src} -->|"{lbl}"| {dst}')
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Validate Stage 0 screen_flow.json navigation graph")
    ap.add_argument("flow", help="Path to screen_flow.json")
    ap.add_argument("--max-play-depth", type=int, default=2)
    ap.add_argument("--max-day1-tabs", type=int, default=5)
    ap.add_argument("--mermaid", action="store_true", help="Print Mermaid flowchart of the screen graph")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    with open(args.flow, encoding="utf-8") as fh:
        data = json.load(fh)

    res = audit_flow(data, max_play_depth=args.max_play_depth, max_day1_tabs=args.max_day1_tabs)
    if args.mermaid:
        sys.stdout.write(to_mermaid(data))
        return 0 if res["ok"] else 1
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        st = "PASS" if res["ok"] else "FAIL"
        print(
            f"  [{st}] {res.get('game')} ({res.get('genre')} / {res.get('platform')}) "
            f"| screens={res['screenCount']} | launch->play={res['launchToPlayDepth']} taps "
            f"| day1Tabs={res['day1HubTabs']}"
        )
        for w in res["warnings"]:
            print(f"      warn: {w}")
        for e in res["errors"]:
            print(f"      error: {e}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
