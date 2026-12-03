#!/usr/bin/env python3
"""Deterministic Checklist Micro-Router & Token-Budget Helper for game-polish (v6.0).

Helps any coding agent (especially fast/small models) open ONLY the exact checklists
needed for the active profile, stage (0, A, B, or all) and game UI/gameplay cases,
plus outputs the exact verification commands without context bloat.

Usage:
  python3 scripts/route_checklists.py --profile prototype --cases hud,popup,level-up
  python3 scripts/route_checklists.py --profile ship --cases lobby,shop --from-scratch --stage 0
  python3 scripts/route_checklists.py --profile ship --cases lobby,shop --stage B --audio --json
  python3 scripts/route_checklists.py --list-cases
"""
import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PROTOTYPE_CROSS = [
    "cross-cutting/screen-budget.md",
    "cross-cutting/adaptive-layout.md",
    "cross-cutting/tactile-feel.md",
    "cross-cutting/no-overlap.md",
    "cross-cutting/colour.md",
    "cross-cutting/never-stuck.md",
    "cross-cutting/visual-craft.md",
    "cross-cutting/anti-slop.md",
]

SHIP_EXTRA_CROSS = [
    "cross-cutting/visual-qa.md",
    "cross-cutting/input-and-focus.md",
    "cross-cutting/responsive.md",
    "cross-cutting/motion-timing.md",
    "cross-cutting/accessibility.md",
    "cross-cutting/localisation.md",
]

STAGE_0_ONLY = {"ui/architecture-flow.md", "cross-cutting/art-bible-kit.md"}
STAGE_A_CORE = ("ui/greybox-gate.md", "cross-cutting/screen-budget.md", "cross-cutting/adaptive-layout.md")

CASE_MAP = {
    "scratch": ["ui/architecture-flow.md", "cross-cutting/art-bible-kit.md", "ui/greybox-gate.md"],
    "architecture": ["ui/architecture-flow.md"],
    "art-bible": ["cross-cutting/art-bible-kit.md"],
    "craft": ["cross-cutting/visual-craft.md"],
    "greybox": ["ui/greybox-gate.md", "cross-cutting/screen-budget.md", "cross-cutting/adaptive-layout.md"],
    "hud": ["ui/hud.md", "components/bar-meter-timer.md", "components/text-and-numbers.md", "components/icon.md"],
    "menu": ["ui/menus.md", "components/button.md"],
    "title": ["ui/menus.md", "components/button.md"],
    "pause": ["ui/menus.md", "components/button.md"],
    "settings": ["ui/settings.md", "components/controls.md"],
    "popup": ["ui/popup-dialog.md", "components/panel-card.md", "components/button.md"],
    "dialog": ["ui/popup-dialog.md", "components/panel-card.md", "components/button.md"],
    "toast": ["ui/popup-dialog.md", "components/panel-card.md"],
    "shop": ["ui/shop-purchase.md", "moments/purchase-build-open.md", "components/button.md"],
    "inventory": ["ui/inventory-lists.md", "components/controls.md"],
    "lobby": ["ui/menus.md", "ui/inventory-lists.md", "components/button.md", "components/panel-card.md"],
    "multiplayer": ["ui/multiplayer-lobby.md", "ui/loading-empty-error.md"],
    "reward": ["ui/reward-claim.md", "moments/pickup-currency-levelup.md"],
    "result": ["ui/level-result.md", "ui/popup-dialog.md", "moments/win-lose.md"],
    "tutorial": ["ui/tutorial-ftue.md"],
    "loading": ["ui/loading-empty-error.md"],
    "button": ["components/button.md", "components/text-and-numbers.md", "components/icon.md"],
    "card": ["components/panel-card.md", "components/controls.md"],
    "melee": ["moments/any-moment.md", "moments/attack-melee.md", "moments/hit-landed.md"],
    "ranged": ["moments/any-moment.md", "moments/attack-ranged.md", "moments/hit-landed.md"],
    "damage": ["moments/any-moment.md", "moments/take-damage.md"],
    "death": ["moments/any-moment.md", "moments/death-respawn.md"],
    "ability": ["moments/any-moment.md", "moments/block-parry-charge-ability.md"],
    "movement": ["moments/any-moment.md", "moments/jump-land-dash.md"],
    "puzzle": ["moments/any-moment.md", "moments/turn-based-puzzle.md"],
    "level-up": ["moments/any-moment.md", "moments/pickup-currency-levelup.md", "components/panel-card.md"],
    "pickup": ["moments/any-moment.md", "moments/pickup-currency-levelup.md"],
    "purchase": ["moments/any-moment.md", "moments/purchase-build-open.md"],
}


CASE_ALIASES = {
    "from-scratch": "scratch",
    "ia": "architecture",
    "flow": "architecture",
    "wireflow": "architecture",
    "art": "art-bible",
    "tokens": "art-bible",
    "visual-craft": "craft",
    "huds": "hud",
    "menus": "menu",
    "modals": "popup",
    "modal": "popup",
    "dialogs": "popup",
    "toasts": "toast",
    "shops": "shop",
    "store": "shop",
    "storefront": "shop",
    "inventories": "inventory",
    "lists": "inventory",
    "list": "inventory",
    "deck": "inventory",
    "collection": "inventory",
    "lobbies": "lobby",
    "hub": "lobby",
    "rewards": "reward",
    "results": "result",
    "tutorials": "tutorial",
    "ftue": "tutorial",
    "onboarding": "tutorial",
    "empty": "loading",
    "error": "loading",
    "errors": "loading",
    "buttons": "button",
    "cards": "card",
    "panel": "card",
    "panels": "card",
    "combat": "melee",
    "abilities": "ability",
    "skills": "ability",
    "pickups": "pickup",
    "purchases": "purchase",
}


def route(profile, cases, audio=False, console=False, from_scratch=False, stage="all", root=ROOT):
    selected = []

    def add(rel):
        if rel not in selected:
            selected.append(rel)

    unknown = []
    resolved_cases = []
    for raw in cases:
        key = raw.strip().lower()
        if not key:
            continue
        key = CASE_ALIASES.get(key, key)
        if key not in CASE_MAP:
            unknown.append(raw.strip().lower())
            continue
        resolved_cases.append(key)

    if stage == "0":
        add("ui/architecture-flow.md")
        add("cross-cutting/art-bible-kit.md")
    elif stage == "A":
        for rel in STAGE_A_CORE:
            add(rel)
    elif stage == "B":
        add("ui/any-screen.md")
        for rel in PROTOTYPE_CROSS:
            add(rel)
        if profile == "ship":
            for rel in SHIP_EXTRA_CROSS:
                add(rel)
        for key in resolved_cases:
            for rel in CASE_MAP[key]:
                if rel in STAGE_0_ONLY or rel == "ui/greybox-gate.md":
                    continue
                add(rel)
        if audio:
            add("cross-cutting/audio.md")
        if console:
            add("cross-cutting/platform-cert.md")
    else:
        if from_scratch:
            add("ui/architecture-flow.md")
            add("cross-cutting/art-bible-kit.md")

        if profile == "greybox":
            for rel in STAGE_A_CORE:
                add(rel)
        else:
            add("ui/greybox-gate.md")
            add("ui/any-screen.md")
            for rel in PROTOTYPE_CROSS:
                add(rel)
            if profile == "ship":
                for rel in SHIP_EXTRA_CROSS:
                    add(rel)

        for key in resolved_cases:
            for rel in CASE_MAP[key]:
                if profile == "greybox" and rel.startswith("moments/"):
                    continue
                add(rel)

        if audio and profile != "greybox":
            add("cross-cutting/audio.md")
        if console and profile != "greybox":
            add("cross-cutting/platform-cert.md")

    files = []
    total_lines = 0
    total_items = 0
    for rel in selected:
        full = os.path.join(root, "checklists", rel)
        if not os.path.exists(full):
            raise FileNotFoundError(f"Routed checklist missing: checklists/{rel}")
        with open(full, encoding="utf-8") as fh:
            lines = fh.read().splitlines()
        items = sum(1 for l in lines if l.startswith("- [ ]"))
        total_lines += len(lines)
        total_items += items
        files.append({"path": f"checklists/{rel}", "lines": len(lines), "items": items})

    stage_0_cmds = []
    want_stage_0 = stage == "0" or (stage == "all" and (from_scratch or "scratch" in resolved_cases or "architecture" in resolved_cases))
    if want_stage_0:
        stage_0_cmds = [
            "python3 scripts/init_game_ui.py --name \"<Game>\" --genre <card-battler|survivor|action-rpg|puzzle|shooter|brawler|hero-shooter|roguelike|auto-battler> --style <sci-fi-glass|arcade-chunky|fantasy-parchment|tactical-clean|comic-shard|gothic-heist> --out ./ui-starter",
            "python3 scripts/check_flow_graph.py ./ui-starter/screen_flow.json",
            "python3 scripts/export_tokens.py ./ui-starter/art-handoff.json --validate-handoff --target greybox-css",
        ]

    stage_a_cmds = []
    if stage in ("A", "all"):
        stage_a_cmds = [
            "python3 scripts/check_static.py <stage_a_path> --profile greybox",
            "python3 scripts/check_web_runtime.py <stage_a_html> --hero \"<sel>\" --stage greybox --stress --report gate_a.json",
            "python3 scripts/validate_gate_report.py gate_a.json --require-all-bands",
        ]

    stage_b_cmds = []
    if stage == "B" or (stage == "all" and profile != "greybox"):
        zoom_flag = " --zoom 200" if profile == "ship" else ""
        stage_b_cmds = [
            "python3 scripts/bake_ui_textures.py --preset <dark-fantasy|underworld-occult|sci-fi-glass|cozy-wood|arcade-chunky|tactical-slate|hextech-brass> --out ./ui-textures --chrome --css-vars",
            f"python3 scripts/check_static.py <stage_b_path> --profile {profile}",
            "python3 scripts/check_contrast.py <fg:bg ...>",
            f"python3 scripts/check_web_runtime.py <stage_b_html> --hero \"<sel>\" --stage skinned --stress{zoom_flag} --audit-focus --audit-motion --walk-screens --shots ./shots --report gate_b.json",
            "python3 scripts/check_stage_diff.py gate_a.json gate_b.json",
            "python3 scripts/check_visual_a11y.py --shots-dir ./shots --out-dir ./qa_sheets --tokens art-handoff.json",
        ]

    return {
        "profile": profile,
        "stage": stage,
        "cases": cases,
        "fromScratch": from_scratch,
        "unknownCases": unknown,
        "checklistCount": len(files),
        "totalItems": total_items,
        "totalLines": total_lines,
        "estimatedTokens": int(total_lines * 14),
        "checklists": files,
        "stage0Commands": stage_0_cmds,
        "stageACommands": stage_a_cmds,
        "stageBCommands": stage_b_cmds,
    }


def main():
    ap = argparse.ArgumentParser(description="Deterministic checklist micro-router for game-polish")
    ap.add_argument("--profile", choices=("greybox", "prototype", "ship"), default="prototype")
    ap.add_argument("--stage", choices=("all", "0", "A", "B"), default="all", help="Scope checklists and commands to a single stage (0, A, B) to minimize token load")
    ap.add_argument("--cases", default="", help="Comma-separated case names (see --list-cases)")
    ap.add_argument("--from-scratch", action="store_true", help="Include Stage 0 multi-screen IA, Art Bible & scaffolding commands")
    ap.add_argument("--audio", action="store_true", help="Include cross-cutting/audio.md")
    ap.add_argument("--console", action="store_true", help="Include cross-cutting/platform-cert.md")
    ap.add_argument("--list-cases", action="store_true", help="Print supported case keys and exit")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.list_cases:
        print("Supported --cases keys:", ", ".join(sorted(CASE_MAP.keys())))
        return 0

    cases = [c.strip() for c in args.cases.split(",") if c.strip()]
    res = route(args.profile, cases, audio=args.audio, console=args.console, from_scratch=args.from_scratch, stage=args.stage)
    if res["unknownCases"]:
        sys.stderr.write(f"Unknown case(s): {', '.join(res['unknownCases'])}\n")
        return 2

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Profile: {res['profile']} | Stage: {res['stage']} | Checklists: {res['checklistCount']} | Items: {res['totalItems']} | ~{res['estimatedTokens']} tokens")
        print("Open:")
        for f in res["checklists"]:
            print(f"  - {f['path']} ({f['items']} items)")
        if res["stage0Commands"]:
            print("Stage 0 (From Scratch):")
            for c in res["stage0Commands"]:
                print(f"  $ {c}")
        if res["stageACommands"]:
            print("Stage A Gate:")
            for c in res["stageACommands"]:
                print(f"  $ {c}")
        if res["stageBCommands"]:
            print("Stage B Gate:")
            for c in res["stageBCommands"]:
                print(f"  $ {c}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
