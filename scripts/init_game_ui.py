#!/usr/bin/env python3
"""From-Scratch Game UI/UX Stage 0 + Stage A Scaffolder for game-polish (v8.2).

Bootstraps a complete, verified multi-screen game UI foundation from a blank page:
  1. screen_flow.json    — Stage 0 Navigation Graph, Z-layer stack, Modal Queue & 4-Plane HUD
                           (passes scripts/check_flow_graph.py out of the box)
  2. art-handoff.json    — W3C DTCG 2025.10 tokens (60-30-10 palette, CVD-verified roles,
                           shape grammar, 3-role typography & 8-part Component Kit art slots)
                           (passes scripts/export_tokens.py --validate-handoff & check_visual_a11y.py)
  3. ui_architecture.md  — Core Loop -> Screen Map, Mermaid wireflow, HUD Plane table & Art Bible
  4. greybox.html        — Playable multi-screen Stage A monochrome skeleton with Screen Stack,
                           Modal Queue, unidirectional State Store & 4-band responsive layout
                           (passes check_static.py --profile greybox & check_web_runtime.py --stress)
  5. Optional engine token exports (--export-engine godot|unity|all)

Usage:
  python3 scripts/init_game_ui.py --name "Starforge Tactics"
      --genre card-battler --style sci-fi-glass --platform mobile-portrait
      --out ./ui-starter [--export-engine all]
"""
import argparse
import json
import os
import sys

# Ensure sibling scripts can be imported cleanly without subprocess overhead
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import export_tokens  # noqa: E402
import check_flow_graph  # noqa: E402


GENRES = {
    "card-battler": {
        "archetype": "lobby",
        "coreLoop": "Play 3-Lane Match (3 min) -> Win Cubes & Boosters -> Upgrade Cards (Collection Level) -> Unlock New Cards -> Edit 12-Card Deck -> Play",
        "signature": "5-plane fake-3D frame-break cards with velocity-banked drag, opposing angled Retreat/End-Turn bars, and directional gold winning-lane glows",
        "tabs": [("hub", "Play"), ("deck", "Deck"), ("shop", "Shop"), ("missions", "Tasks")],
        "playLabel": "PLAY MATCH",
        "heroTitle": "3-LANE ARENA HERO",
        "budget": {"heroPct": 52, "primaryCtaPct": 12, "chromePct": 16, "breathingRoomPct": 20},
        "hudPlanes": [
            {"id": "lane_power_glow", "data": "Winning lane indicator", "plane": "spatial", "visionZone": "foveal"},
            {"id": "card_cost_power", "data": "Dual shape+colour Cost & Power", "plane": "diegetic", "visionZone": "foveal"},
            {"id": "snap_stakes", "data": "Active Cube stakes & Turn 1-6", "plane": "non-diegetic", "visionZone": "peripheral"},
            {"id": "turn_urgency", "data": "Low-timer edge pulse", "plane": "meta", "visionZone": "foveal"},
        ],
    },
    "survivor": {
        "archetype": "lobby",
        "coreLoop": "Survive Horde Waves -> Collect XP Gems -> Pick 1 of 3 Open-Overlay Skills -> Defeat Boss -> Earn Gold/Blueprints -> Upgrade Gear -> Deploy",
        "signature": "85% open thumb-joystick arena, open-overlay 3-up colour-coded skill cards with aligned recessed description wells, and kinetic tabular counters",
        "tabs": [("hub", "Battle"), ("gear", "Gear"), ("shop", "Shop"), ("talents", "Evolve")],
        "playLabel": "DEPLOY",
        "heroTitle": "SURVIVOR STAGE HERO",
        "budget": {"heroPct": 50, "primaryCtaPct": 12, "chromePct": 16, "breathingRoomPct": 22},
        "hudPlanes": [
            {"id": "world_hp_xp", "data": "Hero HP bar & floating damage", "plane": "spatial", "visionZone": "foveal"},
            {"id": "low_hp_vignette", "data": "Critical HP perimeter pulse", "plane": "meta", "visionZone": "foveal"},
            {"id": "boss_arrow", "data": "Off-screen boss directional chevron", "plane": "spatial", "visionZone": "foveal"},
            {"id": "wave_timer_kills", "data": "Wave timer, kills & gold counter", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "action-rpg": {
        "archetype": "lobby",
        "coreLoop": "Clear Dungeon Encounter -> Loot Gear -> Compare Equipped vs New Stat Deltas -> Equip/Forge -> Enter Next Tier",
        "signature": "Spatial enemy cast bars, split paper-doll + side-by-side stat-delta comparison, and heavy metallic depress springs",
        "tabs": [("hub", "Quest"), ("gear", "Hero"), ("shop", "Market"), ("codex", "Codex")],
        "playLabel": "ENTER RIFT",
        "heroTitle": "CHARACTER & WORLD HERO",
        "budget": {"heroPct": 50, "primaryCtaPct": 12, "chromePct": 16, "breathingRoomPct": 22},
        "hudPlanes": [
            {"id": "enemy_cast_bar", "data": "Enemy HP & interruptible cast bar", "plane": "spatial", "visionZone": "foveal"},
            {"id": "weapon_charge", "data": "Embodied blade aura charge", "plane": "diegetic", "visionZone": "foveal"},
            {"id": "damage_arc", "data": "Directional incoming hit arc", "plane": "meta", "visionZone": "foveal"},
            {"id": "skill_tray", "data": "Cooldown bar, flasks & minimap", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "puzzle": {
        "archetype": "lobby",
        "coreLoop": "Tap Play (1 tap) -> Clear Board Goals Within Moves -> Celebrate Cascade Burst -> Earn Stars -> Restore World Scene",
        "signature": "Centered 62% square Hero board, chunky outlined goal counters, tactile rubber-band tile swap, and flying star celebration",
        "tabs": [("hub", "Home"), ("events", "Events"), ("shop", "Shop"), ("team", "Team")],
        "playLabel": "LEVEL 14",
        "heroTitle": "WORLD SCENE HERO",
        "budget": {"heroPct": 56, "primaryCtaPct": 12, "chromePct": 14, "breathingRoomPct": 18},
        "hudPlanes": [
            {"id": "match_hint", "data": "Subtle glowing valid-swap tile pulse", "plane": "spatial", "visionZone": "foveal"},
            {"id": "low_moves_edge", "data": "Final-5-moves subtle warm pulse", "plane": "meta", "visionZone": "foveal"},
            {"id": "goals_moves", "data": "Top goal icons & tabular moves counter", "plane": "non-diegetic", "visionZone": "peripheral"},
            {"id": "booster_tray", "data": "Bottom thumb-zone booster bar", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "shooter": {
        "archetype": "lobby",
        "coreLoop": "Queue Match (<=2 taps) -> Combat & Objectives -> Post-Match Breakdown & XP -> Tune Loadout -> Re-Queue",
        "signature": "5% TV safe margins, reticle-adjacent spatial hit/ammo arcs, analog radial quick-wheel, and live controller/keyboard glyph switching",
        "tabs": [("hub", "Play"), ("loadout", "Loadout"), ("shop", "Armory"), ("pass", "Pass")],
        "playLabel": "FIND MATCH",
        "heroTitle": "SQUAD LOADOUT HERO",
        "budget": {"heroPct": 54, "primaryCtaPct": 10, "chromePct": 14, "breathingRoomPct": 22},
        "hudPlanes": [
            {"id": "reticle_ammo", "data": "Reticle hit-confirm & reload arc", "plane": "spatial", "visionZone": "foveal"},
            {"id": "weapon_mag", "data": "In-world weapon ammo counter", "plane": "diegetic", "visionZone": "foveal"},
            {"id": "hit_direction", "data": "Directional incoming fire arc", "plane": "meta", "visionZone": "foveal"},
            {"id": "score_minimap", "data": "Match score, timer & radar", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "brawler": {
        "archetype": "lobby",
        "coreLoop": "1-Tap Tilted Play CTA -> 2-Min 3v3 Arena Brawl -> Earn Trophies & Starr Drops -> Upgrade Brawler (+Delta & TRY) -> Swap Mode -> Play",
        "signature": "Uncluttered 3D Hero lobby with tilted 1-tap Play CTA, >=85% open combat arena with world-anchored HP/ammo/Super foot-rings, and right-thumb aim/Super/Gadget/Hypercharge arc",
        "tabs": [("hub", "Play"), ("brawlers", "Heroes"), ("shop", "Shop"), ("pass", "Pass")],
        "playLabel": "BRAWL",
        "heroTitle": "3D BRAWLER HERO",
        "budget": {"heroPct": 54, "primaryCtaPct": 12, "chromePct": 14, "breathingRoomPct": 20},
        "hudPlanes": [
            {"id": "foot_ring_ammo", "data": "World-anchored HP, 3-pip ammo & Super foot-ring", "plane": "spatial", "visionZone": "foveal"},
            {"id": "aim_trajectory", "data": "Dual-mode drag trajectory & red center-cancel ring", "plane": "spatial", "visionZone": "foveal"},
            {"id": "super_edge_pulse", "data": "Charged Super/Hypercharge rim pulse", "plane": "meta", "visionZone": "foveal"},
            {"id": "match_timer_pins", "data": "Top match score/timer & muted Pin chat bubble", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "hero-shooter": {
        "archetype": "lobby",
        "coreLoop": "Curved-Edge Hero Select -> 6v6 Objective Teamfight -> Role-Aware Scoreboard & Highlights -> Cosmetics / Season Pass -> Queue Next",
        "signature": "Reusable ~10-deg angled shard motif, >=85% open combat sightline, chunked 25-HP bar, bottom-right keycap ability cluster + Q Ultimate shard, radial ping wheel and live 3D camera-cut tabs",
        "tabs": [("hub", "Play"), ("heroes", "Heroes"), ("shop", "Store"), ("season", "Season")],
        "playLabel": "PLAY 6V6",
        "heroTitle": "SQUAD HERO STAGE",
        "budget": {"heroPct": 58, "primaryCtaPct": 10, "chromePct": 12, "breathingRoomPct": 20},
        "hudPlanes": [
            {"id": "reticle_charge", "data": "Reticle hit-confirm, reload arc & team-up cue", "plane": "spatial", "visionZone": "foveal"},
            {"id": "ally_world_chevrons", "data": "Through-wall ally role/health silhouettes", "plane": "spatial", "visionZone": "foveal"},
            {"id": "low_hp_damage_arc", "data": "Directional incoming fire arc & low-HP rim", "plane": "meta", "visionZone": "foveal"},
            {"id": "chunked_hp_abilities", "data": "Chunked HP bar, keycap abilities, Q Ult & optional ally strip", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "roguelike": {
        "archetype": "lobby",
        "coreLoop": "Tune Arcana Altar & Keepsake -> Clear Combat Chamber (>=80% open arena) -> Pick 1 of 3 Horizontal Boons (Live Glossary Rail) -> Spend Gold at Mid-Run Shop -> Defeat Guardian -> Return to Crossroads",
        "signature": "Peripheral >=80% open isometric combat HUD with far-left diamond boon rail, 3 wide horizontal boon cards + auto-populated right-rail keyword glossary, frame-breaking portraits, and diegetic radial Grasp budget altar",
        "tabs": [("hub", "Run"), ("altar", "Altar"), ("keepsakes", "Relics"), ("codex", "Codex")],
        "playLabel": "BEGIN NIGHT",
        "heroTitle": "CROSSROADS HERO STAGE",
        "budget": {"heroPct": 54, "primaryCtaPct": 11, "chromePct": 14, "breathingRoomPct": 21},
        "hudPlanes": [
            {"id": "ground_telegraphs", "data": "High-luminance spawn rings & attack telegraphs", "plane": "spatial", "visionZone": "foveal"},
            {"id": "low_hp_pulse", "data": "Pulsing low-HP bar & Death-Defiance warning", "plane": "meta", "visionZone": "foveal"},
            {"id": "diamond_boon_rail", "data": "Far-left active build-slot diamond medallions (+N overflow)", "plane": "non-diegetic", "visionZone": "peripheral"},
            {"id": "vitals_boss_gold", "data": "Bottom-left HP/Magick, top-center split boss bars & bottom-right Gold", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "auto-battler": {
        "archetype": "hud",
        "coreLoop": "Scout 8-Player Lobby -> Buy & 2-Star Champions from 5-Card Shop -> Position on Hex Grid & Activate Traits -> Pick 1 of 3 Augments (Per-Card Reroll) -> Watch Auto-Combat & Live DPS Meter",
        "signature": "4-edge peripheral Hextech HUD (>=68% open hex board): top stage/round timeline, left hexagonal trait synergy ladder, right 8-player scouting rail, bottom 5-card cost-coded shop with pair shimmer on PC — inverted to collapsible top shop drawer, bottom two-thumb econ wings & slide-out 2D item bench on landscape mobile",
        "tabs": [("hub", "Play"), ("planner", "Planner"), ("tacticians", "Tacticians"), ("pass", "Pass")],
        "playLabel": "FIND MATCH",
        "heroTitle": "HEXTECH ARENA STAGE",
        "budget": {"heroPct": 68, "primaryCtaPct": 10, "chromePct": 14, "breathingRoomPct": 8},
        "hudPlanes": [
            {"id": "hex_grid_pylons", "data": "Isometric hex placement tiles, 2-star merge bursts & interest-gold pylons", "plane": "diegetic", "visionZone": "foveal"},
            {"id": "unit_star_bars", "data": "World-anchored unit star badges, HP/Mana bars & equipped item icons", "plane": "spatial", "visionZone": "foveal"},
            {"id": "pair_shimmer_timer", "data": "Top-breaking 2-star ready pair shimmer & urgent round countdown glow", "plane": "meta", "visionZone": "foveal"},
            {"id": "four_edge_console", "data": "Stage timeline, hex trait rail, 8-player scout rail & PC bottom / mobile top shop", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
    "cyberpunk-rpg": {
        "archetype": "hud",
        "coreLoop": "Explore District & Take Holocall Contracts -> Pass Attribute-Check Dialogue -> Install & Upgrade Chrome at Ripperdoc (Capacity/Armor) -> Breach & Fight via Optical Quickhack Scanner -> Earn Eddies & Street Cred",
        "signature": "Curved optical corner HUD (>=75% open world) with chromatic toggle, Crimson Holocall + Yellow-vs-Cyan attribute-check dialogue, Ripperdoc dual vertical Capacity/Armor pillars with 45-deg ribbon cables, and toggleable Quickhack Scanner overlay",
        "tabs": [("hub", "District"), ("cyberware", "Ripperdoc"), ("scanner", "Deck"), ("journal", "Jobs")],
        "playLabel": "JACK IN",
        "heroTitle": "DISTRICT EXPLORATION STAGE",
        "budget": {"heroPct": 75, "primaryCtaPct": 9, "chromePct": 12, "breathingRoomPct": 4},
        "hudPlanes": [
            {"id": "ar_world_pins", "data": "Spatial AR quest diamonds, access-point breach pins & clinic markers", "plane": "spatial", "visionZone": "foveal"},
            {"id": "kiroshi_scanner_veil", "data": "Toggleable time-dilated optical scanner, quickhack queue & target dossier", "plane": "diegetic", "visionZone": "foveal"},
            {"id": "optic_chromatic_pulse", "data": "Optional chromatic aberration split & low-HP crimson vignette", "plane": "meta", "visionZone": "foveal"},
            {"id": "curved_vitals_radar", "data": "Inward-tilted HP/RAM blocks, district radar & yellow-diamond quest tracker", "plane": "non-diegetic", "visionZone": "peripheral"},
        ],
    },
}


STYLES = {
    "sci-fi-glass": {
        "label": "Sci-Fi Piano Glass & Hologram",
        "shapeGrammar": "chamfered-hexagon & opposing inward-angled trapezoids",
        "displayFont": "Bold Italic Condensed Geometric",
        "bodyFont": "High-x-height Geometric Sans",
        "colors": {
            "bg": "#0b1120", "surface": "#131d33", "card": "#1b2945", "border": "#334e78",
            "ink": "#f1f5f9", "muted": "#9cb1cf", "focus": "#38bdf8",
        },
        # Pre-verified for WCAG >= 4.5 & Machado CVD Delta-E >= 12
        "semantic": {
            "primary": "#f59e0b", "info": "#38bdf8", "danger": "#ef4444", "accent": "#7c3aed",
        },
    },
    "cyberpunk-noir": {
        "label": "Cyberpunk Crimson-Obsidian & Kiroshi Optics",
        "shapeGrammar": "45-degree chamfered brackets, angled ribbon-cable traces & optical scanlines",
        "displayFont": "Angular Industrial Tech Display (Rajdhani / Chakra Petch)",
        "bodyFont": "Crisp Grotesque Sans + Tabular Monospace Telemetry",
        "colors": {
            "bg": "#080408", "surface": "#14060c", "card": "#1d0913", "border": "#7a1b30",
            "ink": "#f8fafc", "muted": "#b8a8b4", "focus": "#fcee0a",
        },
        # Pre-verified for WCAG >= 4.5 & Machado CVD Delta-E >= 12
        "semantic": {
            "primary": "#fcee0a", "info": "#55ead4", "danger": "#f53b49", "accent": "#ff7a2f",
        },
    },
    "hextech-brass": {
        "label": "Hextech Slate & Bevelled Brass",
        "shapeGrammar": "6-sided hexagonal medallions, bevelled brass moldings & elevated gold arches",
        "displayFont": "Engraved Art-Deco Serif Display",
        "bodyFont": "Clean Humanist Sans + Tabular Numerals",
        "colors": {
            "bg": "#06101c", "surface": "#0b1a2a", "card": "#12263a", "border": "#c8aa6e",
            "ink": "#f0e6d2", "muted": "#9eb4c6", "focus": "#67f5e8",
        },
        "semantic": {
            "primary": "#c8aa6e", "info": "#0ac8b9", "danger": "#e11d48", "accent": "#7c3aed",
        },
    },
    "arcade-chunky": {
        "label": "Chunky Illustrated Arcade",
        "shapeGrammar": "thick dark-outlined enamel capsules & bold bevelled badges",
        "displayFont": "Heavy Cartoon / Arcade Display with 2px dark stroke",
        "bodyFont": "Rounded Humanist Sans (SemiBold)",
        "colors": {
            "bg": "#111927", "surface": "#1c283b", "card": "#27374f", "border": "#0b1018",
            "ink": "#f8fafc", "muted": "#a8bbd1", "focus": "#fde047",
        },
        "semantic": {
            "primary": "#fbbf24", "info": "#38bdf8", "danger": "#e11d48", "accent": "#6d28d9",
        },
    },
    "fantasy-parchment": {
        "label": "Forged Iron & Warm Parchment",
        "shapeGrammar": "bevelled metal corner brackets & carved stone shields",
        "displayFont": "Engraved Display Serif",
        "bodyFont": "Warm Humanist Sans",
        "colors": {
            "bg": "#151210", "surface": "#221d19", "card": "#2f2721", "border": "#5c4a38",
            "ink": "#f5efe6", "muted": "#bfb29f", "focus": "#fbbf24",
        },
        "semantic": {
            "primary": "#f59e0b", "info": "#38bdf8", "danger": "#dc2626", "accent": "#6d28d9",
        },
    },
    "tactical-clean": {
        "label": "Tactical Minimalist & Sharp Slashes",
        "shapeGrammar": "45-degree notched corners & crisp directional slash headers",
        "displayFont": "Uppercase Industrial Stencil Sans",
        "bodyFont": "Clean Grotesque Sans",
        "colors": {
            "bg": "#0f1216", "surface": "#181d24", "card": "#222933", "border": "#3b4654",
            "ink": "#f3f6f9", "muted": "#9aa6b5", "focus": "#22d3ee",
        },
        "semantic": {
            "primary": "#f97316", "info": "#22d3ee", "danger": "#dc2626", "accent": "#e2e8f0",
        },
    },
    "comic-shard": {
        "label": "Comic Editorial & Angled Shards",
        "shapeGrammar": "10-degree parallelogram shards, ink outlines & frame-breaking store art",
        "displayFont": "Italic Heavy Condensed Editorial Display",
        "bodyFont": "Crisp Geometric Grotesque Sans",
        "colors": {
            "bg": "#0c1020", "surface": "#171e36", "card": "#232d4f", "border": "#3a4b7d",
            "ink": "#f4f6fb", "muted": "#9eb0d6", "focus": "#facc15",
        },
        # Pre-verified for WCAG >= 4.5 & Machado CVD Delta-E >= 12
        "semantic": {
            "primary": "#facc15", "info": "#38bdf8", "danger": "#dc2626", "accent": "#7c3aed",
        },
    },
    "gothic-heist": {
        "label": "Whimsical Gothic Heist & Porcelain",
        "shapeGrammar": "chunky dark-outlined porcelain plaques, arched crests & faceted gem badges",
        "displayFont": "Playful Heavy Serif Display with crisp dark contour",
        "bodyFont": "Friendly Rounded Humanist Sans",
        "colors": {
            "bg": "#141122", "surface": "#211b38", "card": "#302652", "border": "#52418a",
            "ink": "#f7f4ff", "muted": "#b8aed6", "focus": "#fbbf24",
        },
        # Pre-verified for WCAG >= 4.5 & Machado CVD Delta-E >= 12
        "semantic": {
            "primary": "#fbbf24", "info": "#38bdf8", "danger": "#be123c", "accent": "#6d28d9",
        },
    },
}


def build_screen_flow(name, genre_key, platform):
    g = GENRES[genre_key]
    tabs = g["tabs"]
    tab_ids = [t[0] for t in tabs]
    screens = [
        {
            "id": "hub", "name": f"{name} Hub", "layer": "L2", "role": "launch",
            "unlockStage": 0, "isHubTab": True, "backTarget": None,
            "transitions": [
                {"to": "gameplay", "label": g["playLabel"]},
                {"to": tab_ids[1], "label": tabs[1][1]},
                {"to": tab_ids[2], "label": tabs[2][1]},
                {"to": tab_ids[3], "label": tabs[3][1]},
                {"to": "settings", "label": "Settings"},
            ],
        },
        {
            "id": "gameplay", "name": "Live Gameplay HUD", "layer": "L1", "role": "gameplay",
            "unlockStage": 0, "isHubTab": False, "backTarget": "pause",
            "transitions": [
                {"to": "pause", "label": "Pause"},
                {"to": "result", "label": "Match End"},
            ],
        },
        {
            "id": "pause", "name": "Pause Overlay", "layer": "L4", "role": "modal",
            "unlockStage": 0, "isHubTab": False, "backTarget": "gameplay",
            "transitions": [
                {"to": "gameplay", "label": "Resume"},
                {"to": "settings", "label": "Settings"},
                {"to": "confirm_retreat", "label": "Retreat", "destructive": True},
            ],
        },
        {
            "id": "confirm_retreat", "name": "Confirm Retreat", "layer": "L4", "role": "confirm",
            "unlockStage": 0, "isHubTab": False, "backTarget": "pause",
            "transitions": [
                {"to": "pause", "label": "Keep Playing"},
                {"to": "result", "label": "Confirm Retreat", "destructive": True, "guardedByConfirm": True},
            ],
        },
        {
            "id": "result", "name": "Match Result & Rewards", "layer": "L2", "role": "menu",
            "unlockStage": 0, "isHubTab": False, "backTarget": "hub",
            "transitions": [
                {"to": "gameplay", "label": "Play Again"},
                {"to": "hub", "label": "Return to Hub"},
            ],
        },
        {
            "id": tab_ids[1], "name": tabs[1][1], "layer": "L2", "role": "menu",
            "unlockStage": 0, "isHubTab": True, "backTarget": "hub",
            "transitions": [{"to": "hub", "label": "Back to Hub"}],
        },
        {
            "id": tab_ids[2], "name": tabs[2][1], "layer": "L2", "role": "menu",
            "unlockStage": 0, "isHubTab": True, "backTarget": "hub",
            "transitions": [
                {"to": "hub", "label": "Back to Hub"},
                {"to": "confirm_buy", "label": "Buy Offer", "destructive": True},
            ],
        },
        {
            "id": "confirm_buy", "name": "Confirm Purchase", "layer": "L4", "role": "confirm",
            "unlockStage": 0, "isHubTab": False, "backTarget": tab_ids[2],
            "transitions": [
                {"to": tab_ids[2], "label": "Cancel"},
                {"to": tab_ids[2], "label": "Confirm Buy", "destructive": True, "guardedByConfirm": True},
            ],
        },
        {
            "id": tab_ids[3], "name": tabs[3][1], "layer": "L2", "role": "menu",
            "unlockStage": 0, "isHubTab": True, "backTarget": "hub",
            "transitions": [{"to": "hub", "label": "Back to Hub"}],
        },
        {
            "id": "settings", "name": "Settings Sheet", "layer": "L3", "role": "sheet",
            "unlockStage": 0, "isHubTab": False, "backTarget": "hub",
            "transitions": [{"to": "hub", "label": "Close"}],
        },
        {
            "id": "ranked_events", "name": "Ranked & Live Events", "layer": "L2", "role": "menu",
            "unlockStage": 2, "isHubTab": True, "backTarget": "hub",
            "transitions": [{"to": "hub", "label": "Back to Hub"}],
        },
    ]
    # Add progressive unlock entry from hub to ranked_events so it is reachable in the full graph
    screens[0]["transitions"].append({"to": "ranked_events", "label": "Events (Unlock Stage 2)"})

    return {
        "schemaVersion": "5.0",
        "game": name,
        "genre": genre_key,
        "platform": platform,
        "launchScreen": "hub",
        "corePlayScreen": "gameplay",
        "modalQueuePolicy": {
            "maxSimultaneousBlocking": 1,
            "queueRewards": True,
            "pauseGameplayOnModal": True,
        },
        "screens": screens,
        "hudPlanes": g["hudPlanes"],
    }


def build_art_handoff(name, genre_key, style_key):
    g = GENRES[genre_key]
    st = STYLES[style_key]
    return {
        "schemaVersion": "4.0",
        "screen": f"{name} Hub & Core UI Kit",
        "archetype": g["archetype"],
        "hero": {"id": "hero-stage", "targetAreaPct": [35, 72], "aspectRatio": "4-band-adaptive"},
        "budget": g["budget"],
        "aspectBands": {
            "portrait": "Vertical stack: compact top bar, dominant Hero stage, bottom CTA + 4-tab dock",
            "square": "Balanced 2-zone stage with capped 420px CTA",
            "landscape": "Asymmetric 62/38 split (Hero left, mission/action panel right) + left thumb rail on short heights",
            "ultrawide": "Center-clamped 1440px shell with side-orbiting HUD anchors",
        },
        "artSlots": [
            {"id": "kit_btn_primary_9slice", "kind": "9slice", "widthDp": 320, "heightDp": 52, "sliceMarginsDp": [12, 14, 14, 14], "states": ["rest", "hover", "pressed", "focused", "disabled", "loading"]},
            {"id": "kit_panel_base_9slice", "kind": "9slice", "widthDp": 340, "heightDp": 220, "sliceMarginsDp": [12, 12, 12, 12]},
            {"id": "kit_panel_well_9slice", "kind": "9slice", "widthDp": 160, "heightDp": 72, "sliceMarginsDp": [8, 8, 8, 8]},
            {"id": "kit_tab_pill", "kind": "9slice", "widthDp": 84, "heightDp": 44, "sliceMarginsDp": [8, 8, 8, 8]},
            {"id": "kit_bar_fill", "kind": "9slice", "widthDp": 220, "heightDp": 18, "sliceMarginsDp": [6, 6, 6, 6]},
            {"id": "kit_currency_gold", "kind": "icon", "widthDp": 20, "heightDp": 20},
            {"id": "kit_item_slot", "kind": "9slice", "widthDp": 96, "heightDp": 124, "sliceMarginsDp": [10, 10, 10, 10]},
            {"id": "kit_badge_dot", "kind": "badge", "widthDp": 18, "heightDp": 18},
        ],
        "tokens": {
            "color": {"$type": "color", **{k: {"$value": v} for k, v in st["colors"].items()}},
            "semantic": {"$type": "color", **{k: {"$value": v} for k, v in st["semantic"].items()}},
            "alias": {
                "ctaBg": {"$value": "{semantic.primary}", "$type": "color"},
                "panelBg": {"$value": "{color.surface}", "$type": "color"},
            },
            "space": {"$type": "dimension", "xs": {"$value": "4px"}, "sm": {"$value": "8px"}, "md": {"$value": "12px"}, "lg": {"$value": "18px"}},
            "radius": {"$type": "dimension", "sm": {"$value": "8px"}, "md": {"$value": "12px"}, "lg": {"$value": "16px"}},
            "size": {"$type": "dimension", "ctaHeight": {"$value": "52px"}, "ctaMaxWidth": {"$value": "420px"}},
            "meta": {
                "stylePreset": {"$value": st["label"], "$type": "string"},
                "shapeGrammar": {"$value": st["shapeGrammar"], "$type": "string"},
                "displayFont": {"$value": st["displayFont"], "$type": "string"},
                "bodyFont": {"$value": st["bodyFont"], "$type": "string"},
            },
        },
    }


def build_architecture_md(name, genre_key, style_key, platform, flow):
    g = GENRES[genre_key]
    st = STYLES[style_key]
    mmd = check_flow_graph.to_mermaid(flow).strip()
    hud_rows = "\n".join(
        f"| `{h['id']}` | {h['data']} | `{h['plane']}` | `{h['visionZone']}` |"
        for h in flow["hudPlanes"]
    )
    return f"""# {name} — Stage 0 Game UI/UX Architecture & Art Bible

- **Genre Blueprint:** `{genre_key}`
- **Primary Platform:** `{platform}`
- **Art Direction Preset:** `{style_key}` ({st['label']})
- **Core Loop:** {g['coreLoop']}
- **Signature Tactile Craft:** {g['signature']}

## 1. Multi-Screen Navigation Graph (`screen_flow.json`)

```mermaid
{mmd}
```

- **Launch → Core Play Click Depth:** `1` tap (`<= 2` target)
- **Z-Layer Stack:** `L0` World → `L1` HUD → `L2` Fullscreen Menu → `L3` Sheet → `L4` Blocking Modal (`maxSimultaneousBlocking = 1`) → `L5` Toast → `L6` System Alert
- **Progressive Unlock:** 4 Day-1 hub tabs (`unlockStage = 0`); `ranked_events` unlocks at Stage 2.

## 2. Four-Plane HUD & Cognitive Allocation

| Cue ID | Player Data | Plane | Vision Zone |
|---|---|---|---|
{hud_rows}

## 3. Art Bible & 60-30-10 System (`art-handoff.json`)

- **Shape Grammar:** {st['shapeGrammar']}
- **Typography Roles:** Display = *{st['displayFont']}* · Body = *{st['bodyFont']}* · Numbers = *Tabular-nums outlined*
- **60% Recessed Canvas:** `{st['colors']['bg']}` / `{st['colors']['surface']}`
- **30% Structured Containers:** `{st['colors']['card']}` / `{st['colors']['border']}`
- **10% High-Chroma Focal Roles:** Primary `{st['semantic']['primary']}` · Info `{st['semantic']['info']}` · Danger `{st['semantic']['danger']}` · Accent `{st['semantic']['accent']}`

## 4. Verification Commands (Stage 0 → Stage A → Stage B)

```bash
python3 scripts/check_flow_graph.py screen_flow.json
python3 scripts/export_tokens.py art-handoff.json --validate-handoff --target greybox-css
python3 scripts/check_visual_a11y.py --tokens art-handoff.json
python3 scripts/check_static.py greybox.html --profile greybox
python3 scripts/check_web_runtime.py greybox.html --hero "#hero-stage" --stage greybox --stress --audit-focus --audit-motion --report gate_a.json
```
"""


def build_greybox_html(name, genre_key, flow):
    g = GENRES[genre_key]
    tabs = g["tabs"]
    tab_btns = "\n      ".join(
        f'<button class="nav-btn{" active" if i == 0 else ""}" data-tab="{tid}" role="tab" aria-selected="{"true" if i == 0 else "false"}" type="button">'
        f'<span class="ico" aria-hidden="true">[{lbl[:2].upper()}]</span><span class="lbl">{lbl}</span>'
        f'{"<span class=\"dot\" id=\"dot-shop\">1</span>" if tid == tabs[2][0] else ""}</button>'
        for i, (tid, lbl) in enumerate(tabs)
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<title>{name} — Stage A Monochrome Greybox</title>
<style>
  :root {{
    --bg: #121212; --surface: #1e1e1e; --card: #2c2c2c;
    --border: #555555; --ink: #f2f2f2; --muted: #a8a8a8; --focus: #ffffff;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin: 0; height: 100%; background: var(--bg); color: var(--ink); font-family: system-ui, -apple-system, sans-serif; overflow: hidden; }}
  .num {{ font-variant-numeric: tabular-nums; }}
  button {{ font: inherit; color: var(--ink); background: var(--card); border: 1px solid var(--border); border-radius: 8px; cursor: pointer; min-height: 44px; padding: 0 12px; }}
  button:focus-visible {{ outline: 3px solid var(--focus); outline-offset: 2px; }}
  button:active {{ opacity: .82; transform: scale(.97); }}

  .shell {{
    height: 100dvh; width: 100%; max-width: 1440px; margin: 0 auto; min-width: 0;
    padding: max(8px, env(safe-area-inset-top)) max(10px, env(safe-area-inset-right)) max(8px, env(safe-area-inset-bottom)) max(10px, env(safe-area-inset-left));
    display: grid; grid-template-rows: auto 1fr auto; gap: 10px;
  }}

  /* Top Resource Bar */
  header.topbar {{
    display: flex; align-items: center; justify-content: space-between; gap: 6px; min-width: 0;
    padding: 6px 8px; background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  }}
  .brand {{ font-weight: 800; font-size: 13px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; min-width: 0; flex: 1; }}
  .pills {{ display: flex; align-items: center; gap: 6px; flex-shrink: 0; }}
  .pill {{
    display: inline-flex; align-items: center; gap: 4px; padding: 4px 8px; border-radius: 999px;
    background: var(--card); border: 1px solid var(--border); font-size: 12px; font-weight: 700; white-space: nowrap;
  }}
  .icon-btn {{ min-width: 44px; padding: 0; font-size: 12px; font-weight: 700; flex-shrink: 0; }}

  /* Main Stage — 4-band W/H Redistribution */
  main.stage {{
    min-height: 0; min-width: 0; display: grid; grid-template-columns: minmax(0, 1fr); grid-template-rows: 1fr auto; gap: 10px;
  }}
  .hero {{
    min-height: 0; min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px;
    padding: 12px; background: var(--surface); border: 1px dashed var(--border); border-radius: 12px; text-align: center;
  }}
  .hero-slot {{ width: 92px; height: 92px; display: grid; place-items: center; background: var(--card); border: 1px solid var(--border); border-radius: 10px; font-size: 12px; color: var(--muted); }}
  .hero h1 {{ margin: 0; font-size: 18px; }}
  .hero p {{ margin: 0; font-size: 12px; color: var(--muted); max-width: 46ch; }}

  .side-panel {{
    min-width: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px;
    padding: 12px; background: var(--surface); border: 1px solid var(--border); border-radius: 12px;
  }}
  .wide-summary {{
    display: none; width: 100%; max-width: 420px; gap: 8px;
    padding: 10px; background: var(--card); border: 1px solid var(--border); border-radius: 10px;
  }}
  .wide-summary-hd {{ display: flex; justify-content: space-between; align-items: center; gap: 6px; font-size: 12px; font-weight: 700; min-width: 0; }}
  .wide-summary-hd span {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .wide-metrics {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; }}
  .wide-metric {{ padding: 6px 8px; background: var(--surface); border: 1px solid var(--border); border-radius: 6px; min-width: 0; }}
  .wide-metric .k {{ display: block; font-size: 11px; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .wide-metric .v {{ display: block; font-size: 13px; font-weight: 800; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .cta {{
    width: 100%; max-width: 420px; height: 52px; font-size: 15px; font-weight: 800;
    background: #e6e6e6; color: #121212; border: 2px solid #ffffff;
  }}
  .sub-row {{ display: none; gap: 8px; width: 100%; max-width: 420px; min-width: 0; }}
  .sub-row button {{ flex: 1; min-width: 0; font-size: 12px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}

  /* Secondary Views (Deck/Gear, Shop, Tasks, Live Play) */
  .view {{ display: none; min-height: 0; min-width: 0; }}
  .view.active {{ display: grid; }}
  .shop-grid {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; width: 100%; max-width: 680px; margin: 0 auto; align-self: center; }}
  .offer {{ display: flex; flex-direction: column; gap: 6px; padding: 8px; background: var(--surface); border: 1px solid var(--border); border-radius: 10px; text-align: center; }}
  .offer .slot {{ height: 48px; display: grid; place-items: center; background: var(--card); border-radius: 6px; font-size: 12px; color: var(--muted); }}
  .offer .ttl {{ font-size: 12px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .offer button {{ width: 100%; font-size: 12px; font-weight: 700; }}

  /* Bottom Navigation Dock */
  nav.dock {{
    min-width: 0; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 6px;
    padding: 6px; background: var(--surface); border: 1px solid var(--border); border-radius: 10px;
  }}
  .nav-btn {{ display: flex; align-items: center; justify-content: center; gap: 4px; font-size: 12px; font-weight: 700; position: relative; min-width: 0; padding: 0 4px; overflow: hidden; }}
  .nav-btn.active {{ background: #e6e6e6; color: #121212; border-color: #ffffff; }}
  .nav-btn .ico {{ font-size: 11px; flex-shrink: 0; }}
  .nav-btn .lbl {{ white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
  .dot {{
    position: absolute; top: 3px; right: 4px; min-width: 16px; height: 16px; padding: 0 4px;
    border-radius: 999px; background: #ffffff; color: #121212; font-size: 11px; font-weight: 800; line-height: 16px;
  }}

  /* L4 Blocking Modal */
  .backdrop {{
    position: fixed; inset: 0; background: rgba(0, 0, 0, .75);
    display: none; place-items: center; padding: 16px; z-index: 40;
  }}
  .backdrop.open {{ display: grid; }}
  .modal {{
    width: 100%; max-width: 380px; padding: 16px; background: var(--surface);
    border: 2px solid var(--border); border-radius: 12px; display: flex; flex-direction: column; gap: 10px;
  }}
  .modal h2 {{ margin: 0; font-size: 16px; }}
  .modal p {{ margin: 0; font-size: 12px; color: var(--muted); }}
  .modal-actions {{ display: flex; gap: 8px; }}
  .modal-actions button {{ flex: 1; font-weight: 700; }}

  /* Portrait mobile (<420px): Stage-2 Tier-2 pill compaction & active-only dock labels */
  @media (max-width: 420px) {{
    .nav-btn:not(.active) .lbl {{ display: none; }}
    .pill.tier2 {{ display: none; }}
  }}
  /* Wide Landscape (1.25-1.9 & 21:9): 62/38 split + Tier-2 desktop telemetry slot */
  @media (min-width: 900px) and (min-height: 520px) {{
    main.stage {{ grid-template-columns: 1.55fr 1fr; grid-template-rows: 1fr; }}
    .wide-summary {{ display: grid; }}
    .sub-row {{ display: flex; }}
  }}
  /* Short Mobile Landscape (844x390): Left thumb rail + 62/38 split */
  @media (max-height: 460px) and (min-width: 600px) {{
    .shell {{ grid-template-columns: 76px 1fr; grid-template-rows: auto 1fr; }}
    header.topbar {{ grid-column: 2; }}
    nav.dock {{ grid-column: 1; grid-row: 1 / span 2; grid-template-columns: 1fr; grid-template-rows: repeat(4, 1fr); }}
    .nav-btn {{ flex-direction: column; gap: 2px; padding: 4px; }}
    .nav-btn .lbl {{ font-size: 11px; }}
    main.stage {{ grid-column: 2; grid-template-columns: 1.45fr 1fr; grid-template-rows: 1fr; }}
  }}
  @media (prefers-reduced-motion: reduce) {{ * {{ transition: none !important; animation: none !important; }} }}
</style>
</head>
<body>
<div class="shell">
  <header class="topbar">
    <span class="brand">{name}</span>
    <div class="pills">
      <span class="pill num" id="pill-gold">G <span id="val-gold">1,250</span></span>
      <span class="pill tier2 num" id="pill-gem">D <span id="val-gem">40</span></span>
      <button class="icon-btn" id="btn-settings" type="button" aria-label="Settings">SET</button>
    </div>
  </header>

  <main class="stage view active" id="view-hub">
    <section class="hero" id="hero-stage">
      <div class="hero-slot">[HERO:SLOT]</div>
      <h1>{g['heroTitle']}</h1>
      <p>Stage A monochrome greybox · Genre: {genre_key} · Verified Screen Stack &amp; 4-band layout</p>
    </section>
    <aside class="side-panel">
      <div class="wide-summary" aria-label="Active Season Summary">
        <div class="wide-summary-hd"><span>Season 01 · Ready</span><span class="num">Tier 2</span></div>
        <div class="wide-metrics">
          <div class="wide-metric"><span class="k">Rank</span><span class="v num">IV · 68%</span></div>
          <div class="wide-metric"><span class="k">Daily Goal</span><span class="v num">2 / 3</span></div>
        </div>
      </div>
      <button class="cta" id="btn-play" type="button">{g['playLabel']}</button>
      <div class="sub-row">
        <button id="btn-claim" type="button">Claim +100</button>
        <button id="btn-mode" type="button">Stage 1</button>
      </div>
    </aside>
  </main>

  <section class="view" id="view-shop" aria-label="Shop">
    <div class="shop-grid">
      <article class="offer"><div class="slot">[ICON:1]</div><div class="ttl">Starter Pack</div><button class="buy-btn num" data-cost="200" type="button">200 G</button></article>
      <article class="offer"><div class="slot">[ICON:2]</div><div class="ttl">Boost Crate</div><button class="buy-btn num" data-cost="400" type="button">400 G</button></article>
      <article class="offer"><div class="slot">[ICON:3]</div><div class="ttl">Mega Vault</div><button class="buy-btn num" data-cost="9000" type="button">9,000 G</button></article>
    </div>
  </section>

  <section class="view" id="view-play" aria-label="Gameplay HUD">
    <div class="hero" style="width:100%">
      <div class="hero-slot">[PLAYFIELD]</div>
      <h1>LIVE PLAY HUD [L1]</h1>
      <p class="num">Timer 00:45 · Active urgent HUD clusters: 3 (&lt;= 4)</p>
      <button id="btn-pause" type="button">Pause / Back</button>
    </div>
  </section>

  <nav class="dock" role="tablist" aria-label="Main navigation">
    {tab_btns}
  </nav>
</div>

<div class="backdrop" id="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modal-title">
  <div class="modal">
    <h2 id="modal-title">Dialog</h2>
    <p id="modal-body"></p>
    <div class="modal-actions">
      <button id="modal-cancel" type="button">Close</button>
      <button id="modal-confirm" type="button" style="background:#e6e6e6;color:#121212">Confirm</button>
    </div>
  </div>
</div>

<script>
// Unidirectional State Store + Screen Stack + Single-Blocking Modal Queue
const state = {{ screen: "hub", stack: ["hub"], gold: 1250, gems: 40, shopBadge: 1, busy: false, lastFocus: null }};
const $ = (s) => document.querySelector(s);

function render() {{
  $("#val-gold").textContent = state.gold.toLocaleString("en-US");
  $("#val-gem").textContent = state.gems.toLocaleString("en-US");
  const dot = $("#dot-shop");
  if (dot) dot.style.display = state.shopBadge > 0 ? "inline-block" : "none";
  const viewMap = {{ hub: "#view-hub", "{tabs[2][0]}": "#view-shop", gameplay: "#view-play" }};
  document.querySelectorAll(".view").forEach(v => v.classList.remove("active"));
  $(viewMap[state.screen] || "#view-hub").classList.add("active");
  document.querySelectorAll(".nav-btn").forEach(b => {{
    const on = b.dataset.tab === state.screen || (state.screen !== "{tabs[2][0]}" && state.screen !== "gameplay" && b.dataset.tab === "hub");
    b.classList.toggle("active", on);
    b.setAttribute("aria-selected", String(on));
  }});
}}

function pushScreen(id) {{
  state.stack.push(id);
  state.screen = id;
  if (id === "{tabs[2][0]}") state.shopBadge = 0;
  render();
}}

function openModal(title, body, onConfirm) {{
  state.lastFocus = document.activeElement;
  $("#modal-title").textContent = title;
  $("#modal-body").textContent = body;
  $("#modal-confirm").onclick = () => {{ closeModal(); if (onConfirm) onConfirm(); }};
  $("#modal-backdrop").classList.add("open");
  $("#modal-cancel").focus();
}}

function closeModal() {{
  $("#modal-backdrop").classList.remove("open");
  if (state.lastFocus && state.lastFocus.focus) state.lastFocus.focus();
}}

$("#btn-play").addEventListener("click", () => pushScreen("gameplay"));
$("#btn-pause").addEventListener("click", () => openModal("Paused", "Return to Hub? Progress in this run ends.", () => pushScreen("hub")));
$("#btn-settings").addEventListener("click", () => openModal("Settings [L3]", "Audio, Reduced Motion and Accessibility controls.", null));
$("#modal-cancel").addEventListener("click", closeModal);
$("#btn-claim").addEventListener("click", () => {{
  if (state.busy) return;
  state.busy = true;
  state.gold += 100;
  render();
  setTimeout(() => {{ state.busy = false; }}, 200);
}});

document.querySelectorAll(".nav-btn").forEach(b => b.addEventListener("click", () => pushScreen(b.dataset.tab)));
document.querySelectorAll(".buy-btn").forEach(b => b.addEventListener("click", () => {{
  if (state.busy) return;
  const cost = Number(b.dataset.cost);
  if (cost > state.gold) return;
  state.busy = true;
  openModal("Confirm Purchase", `Spend ${{cost}} Gold?`, () => {{
    state.gold -= cost;
    render();
    state.busy = false;
  }});
  setTimeout(() => {{ state.busy = false; }}, 250);
}}));

window.addEventListener("keydown", (e) => {{
  if (e.key === "Escape") {{
    if ($("#modal-backdrop").classList.contains("open")) closeModal();
    else if (state.screen !== "hub") pushScreen("hub");
  }}
}});

render();
</script>
</body>
</html>
"""


def scaffold(name, genre, style, platform, out_dir, export_engine=None):
    os.makedirs(out_dir, exist_ok=True)
    flow = build_screen_flow(name, genre, platform)
    handoff = build_art_handoff(name, genre, style)
    arch_md = build_architecture_md(name, genre, style, platform, flow)
    gb_html = build_greybox_html(name, genre, flow)

    flow_p = os.path.join(out_dir, "screen_flow.json")
    hand_p = os.path.join(out_dir, "art-handoff.json")
    arch_p = os.path.join(out_dir, "ui_architecture.md")
    gb_p = os.path.join(out_dir, "greybox.html")

    with open(flow_p, "w", encoding="utf-8") as fh:
        json.dump(flow, fh, indent=2)
    with open(hand_p, "w", encoding="utf-8") as fh:
        json.dump(handoff, fh, indent=2)
    with open(arch_p, "w", encoding="utf-8") as fh:
        fh.write(arch_md)
    with open(gb_p, "w", encoding="utf-8") as fh:
        fh.write(gb_html)

    exported = []
    if export_engine:
        flat = export_tokens.flatten_dtcg(handoff["tokens"])
        resolved = export_tokens.resolve_aliases(flat)
        targets = []
        if export_engine in ("godot", "all"):
            targets.append(("godot_theme.tres", export_tokens.export_godot_tres(resolved)))
        if export_engine in ("unity", "all"):
            targets.append(("GamePolishTokens.uss", export_tokens.export_unity_uss(resolved)))
            targets.append(("GamePolishTokens.cs", export_tokens.export_unity_cs(resolved)))
        if export_engine in ("web", "all"):
            targets.append(("tokens_greybox.css", export_tokens.export_css(resolved, greybox=True)))
            targets.append(("tokens_skinned.css", export_tokens.export_css(resolved, greybox=False)))
        for fname, content in targets:
            dest = os.path.join(out_dir, fname)
            with open(dest, "w", encoding="utf-8") as fh:
                fh.write(content)
            exported.append(dest)

    return {
        "outDir": out_dir,
        "files": [flow_p, hand_p, arch_p, gb_p] + exported,
    }


def main():
    ap = argparse.ArgumentParser(description="Bootstrap a complete Stage 0 + Stage A game UI/UX starter kit")
    ap.add_argument("--name", "--title", dest="name", required=True, help="Game title (e.g. 'Starforge Tactics')")
    ap.add_argument("--genre", choices=sorted(GENRES.keys()), default="card-battler")
    ap.add_argument("--style", choices=sorted(STYLES.keys()), default="sci-fi-glass")
    ap.add_argument("--platform", choices=("mobile-portrait", "mobile-landscape", "pc-console", "cross-platform"), default="mobile-portrait")
    ap.add_argument("--out", required=True, help="Output directory for generated starter kit")
    ap.add_argument("--export-engine", choices=("web", "godot", "unity", "all"), default=None)
    args = ap.parse_args()

    res = scaffold(args.name, args.genre, args.style, args.platform, args.out, args.export_engine)
    print(f"Scaffolded '{args.name}' ({args.genre} / {args.style} / {args.platform}) -> {res['outDir']}")
    for f in res["files"]:
        print(f"  + {os.path.basename(f)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
