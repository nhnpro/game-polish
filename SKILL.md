---
name: game-polish
description: Full from-scratch game UI/UX creation, architecture and polish skill across any engine or framework. Guides Stage 0 multi-screen information architecture, navigation flow graphs, 4-plane HUD allocation, 60-30-10 art bibles, reusable component kits and 10 genre blueprints; Stage A monochrome greyboxing, 100% screen-area budgets and 4-band aspect-ratio geometry gates; and Stage B De-Webification, sculpted 9-slice architectural chrome, frame-breaking painted game art, tactile physics and perceptual/CVD QA. Use when creating a game UI/UX from scratch, designing, greyboxing, building, restyling, or reviewing any game UI or gameplay feedback.
license: MIT
metadata:
  author: nhnpro
  version: "8.2"
---

# game-polish

The three-stage craft workflow of a principal game UI/UX director and UI artist.
Every rule is engine-agnostic (measurements, ratios, timings and behaviours
valid in any engine or framework); `examples/` use web pages only so anyone can
open and audit them directly.

| Stage | Objective | Hard Gate |
|---|---|---|
| **Stage 0 — Architecture** | Core loop → Screen Flow Graph, 4-Plane HUD, 60-30-10 Art Bible, Style Anchor & 8-Part Kit | `check_flow_graph.py` |
| **Stage A — Greybox** | 100% space budget, 5-value monochrome skeleton, 4-band `W/H` & PC↔Mobile relayout | `check_static.py --profile greybox` + Geometry Gate (`gate_a.json`) |
| **Stage B — Craft & Ship** | De-Webification, baked 9-slice chrome, painted game art, frame-breaking depth & feel | `check_static.py --profile ship` + `gate_b.json` + `check_stage_diff.py` + `check_visual_a11y.py` |

## Choose a profile

Route ONLY the active stage's checklists (~550–700 tokens) and gate commands:

```bash
python3 scripts/route_checklists.py --profile <greybox|prototype|ship> --cases <list> [--from-scratch] [--stage 0|A|B]
```

- **`greybox`** — Stage 0 (if from scratch) + Stage A only. Stop at Gate A with verified `screen_flow.json`, monochrome skeleton and DTCG `art-handoff.json`.
- **`prototype`** — Stage 0 → fast Stage A → Stage B core craft (`ui/architecture-flow`, `cross-cutting/{art-bible-kit,screen-budget,adaptive-layout,tactile-feel,no-overlap,colour,never-stuck,visual-craft,anti-slop}` + matched case lists).
- **`ship`** — Full Stage 0 → A → B with `--stress`, `--zoom 200`, `--audit-focus`, `--audit-motion`, perceptual/CVD QA and all applicable `cross-cutting/` lists.
- **Single-component / moment tweak** — Skip Stage 0 & greybox; run targeted brief → edit → verify.

## Workflow

### Stage 0 — Multi-Screen IA, HUD Planes & Art Bible *(from scratch)*

1. **Flow Graph & Modal Stack:** Map core, session and meta loops to the smallest viable screen inventory (`game-ui-architecture §1–§8`; `genre-blueprints §1–§10`). Scaffold and validate:
   ```bash
   python3 scripts/init_game_ui.py --name "<Game>" --genre <card-battler|survivor|action-rpg|puzzle|shooter|brawler|hero-shooter|roguelike|auto-battler|cyberpunk-rpg> --style <preset> --out <dir>
   python3 scripts/check_flow_graph.py <screen_flow.json>
   ```
   Enforce `launch -> play <= 2` taps, `0` dead ends, `<= 5` Day-1 hub tabs, strict `L0–L6` layers (`maxSimultaneousBlocking == 1`), confirm guards on destructive edges and pooled burst UI.
2. **4-Plane HUD & Art Bible:** Assign every cue to **Diegetic / Spatial / Meta / Non-Diegetic** and foveal vs. peripheral vision (`<= 4` active combat clusters; 10-second play-first FTUE; `hud-planes-cognition §1–§10`). Lock the **60-30-10 palette**, **Style Anchor** (medium, two-temperature light, patina), **shape grammar**, **3-role typography** and **8-part Component Kit** in `art-handoff.json` (`art-bible-assets §1–§3`; `game-art-craft §10`).

### Stage A — Space Budget & Monochrome Greybox

Never style and lay out in one pass—gradients and glow mask broken budgets and clipped copy (`greybox-workflow §1–§10`).

1. **Frame & Budget:** Resolve platform & orientation (**docs/config → ask briefly → Mobile-First default** `390×844` / `844×390`). Declare one **Hero**, 100% safe-area budget (HUD chrome `<= 15–20%`; lobby Hero `45–60%`; menu breathing room `20–35%`), 4-band `W/H` redistribution (`<0.75`, `0.75–1.25`, `1.25–1.9`, `>1.9`), PC↔Mobile topology inversion when input ergonomics flip (`adaptive-responsive §13`), button caps (`44–56 dp` tall, CTA `<= 440 px` wide) and Flow-Tree containers.
2. **Build Monochrome Skeleton:** Use **5 neutral values only** (`#121212`, `#1E1E1E`, `#2C2C2C`, `#555555`, `#F2F2F2`/`#A8A8A8`, `#FFFFFF` 3 px focus ring)—zero gradients, shadows or textures. Include real states, tabular digits, focus order, Back, double-press guards, decoupled art slots (`[ICON:id]`, `[9SLICE:id]`) and DTCG validation (`scripts/export_tokens.py <handoff.json> --validate-handoff`).
3. **Geometry Gate A (Loop Until 100% PASS):** Sweep all 4 `W/H` bands (`320×568` to `1920×820`) + `--stress` (`1.5×` strings, `999,999` digits). Require `0` overlaps, `0` spills/clips, `0` off-screen controls and `<= 1 px` input-switch shift:
   ```bash
   python3 scripts/check_static.py <path> --profile greybox
   python3 scripts/check_web_runtime.py <target> --hero "<sel>" --stage greybox --stress --report gate_a.json
   python3 scripts/validate_gate_report.py gate_a.json --require-all-bands
   ```

### Stage B — De-Webification, Painted Art, Tactile Feel & Perceptual QA

1. **Bake Textures & Sculpted Chrome:** Export engine tokens (`scripts/export_tokens.py`) and bake seamless surface tiles + transparent RGBA 9-slice chrome (`scripts/bake_ui_textures.py --preset <theme> --out ./ui-textures --chrome` across 8 presets: `dark-fantasy`, `underworld-occult`, `sci-fi-glass`, `cozy-wood`, `arcade-chunky`, `tactical-slate`, `hextech-brass`, `cyberpunk-noir`).
2. **De-Webify & Stage Real Art:** Destroy web-app anatomy (zero native dropdowns, kebab circles, pill-badge spam, persistent top navbars over combat/rituals, flat pill bars or robotic `Active`/`Inactive` card labels). Bleed painted worlds edge-to-edge behind floating chrome (BMS 70/30 visual rest; `<= 2` portrait lower control layers), supply cohesive painted art (`>= 50%` coverage on cards/boons/gear—never clipart), stage **frame-breaking Z-pop silhouettes** with intact 9-slice moldings, mute secondary borders behind one focal point and wire tactile springs, pooled particles and audio (`game-art-craft §1–§15`; `slop-tells §28–§30`; `tactile-ui-feel §15–§18`). **Non-Regression Invariant:** art and fonts may never break Stage A geometry or size ceilings.
3. **Final Regression & Perceptual QA:** Run full gates and inspect every `[look]` render/contact sheet directly (never mark uninspected `[look]` items as pass; `visual-qa-protocol §1–§8`):
   ```bash
   python3 scripts/check_static.py <path> --profile <prototype|ship>
   python3 scripts/check_web_runtime.py <target> --hero "<sel>" --stage skinned --stress --audit-focus --audit-motion --walk-screens --shots ./shots --report gate_b.json
   python3 scripts/check_stage_diff.py gate_a.json gate_b.json
   python3 scripts/check_visual_a11y.py --shots-dir ./shots --out-dir ./qa_sheets --tokens <handoff.json>
   ```

## Checklist routing

All checklists live under `checklists/` (`*.md`). Prefer `scripts/route_checklists.py --stage 0|A|B`, or open directly:

| Task | Checklists |
|---|---|
| From-scratch multi-screen flow / art bible | `ui/architecture-flow` `cross-cutting/art-bible-kit` `ui/greybox-gate` |
| Stage A skeleton & responsive budgets | `ui/greybox-gate` `cross-cutting/screen-budget` `cross-cutting/adaptive-layout` |
| HUD, vitals, timers, minimap, scanner | `ui/hud` `components/bar-meter-timer` `components/text-and-numbers` `components/icon` |
| Title screen, main menu, pause, settings | `ui/menus` `ui/settings` `components/button` `components/controls` |
| Modals, dialogue, Holocall, toasts, results | `ui/popup-dialog` `ui/level-result` `components/panel-card` `moments/win-lose` |
| Store, economy, currency, rewards, pass | `ui/shop-purchase` `ui/reward-claim` `moments/purchase-build-open` `moments/pickup-currency-levelup` |
| Inventory, cyberware, skill tree, lobby | `ui/inventory-lists` `ui/multiplayer-lobby` `ui/loading-empty-error` `components/controls` |
| Onboarding, FTUE, loading, empty/error | `ui/tutorial-ftue` `ui/loading-empty-error` |
| Combat, movement, parry, puzzle moments | `moments/any-moment` + matched `moments/{attack-melee,attack-ranged,hit-landed,take-damage,death-respawn,block-parry-charge-ability,jump-land-dash,turn-based-puzzle}` |
| Audio & console / handheld cert | `cross-cutting/audio` `cross-cutting/platform-cert` |

## Twelve architectural laws

### Architecture & Budget
1. **System before screen.** Map the core loop (`launch -> play <= 2`), pass `check_flow_graph.py`, allocate 4 HUD planes (`<= 4` urgent clusters) and lock one 60-30-10 Style Anchor + 8-part Kit before Screen #1 (`game-ui-architecture §1–§8`; `hud-planes-cognition §1–§10`; `art-bible-assets §1–§3`; `genre-blueprints §1–§10`).
2. **Greybox before paint.** Pass monochrome multi-screen + stress Geometry Gate A before skinning; Stage B may never regress Stage A geometry or Hero area (`<= 3%` drift) (`greybox-workflow §1–§10`).
3. **Budget all 100% across 4 bands.** Anchor one Hero per screen, cap wide CTAs (`<= 440 px`), hold 20–35% menu breathing room, and **invert topology across PC ↔ Mobile** rather than shrinking desktop chrome (`screen-budget-proportion §1–§16`; `adaptive-responsive §1–§13`).
4. **One primary action; never stuck.** One primary CTA per screen, confirm/undo on destructive edges, `< 100 ms` feedback, visible progress on waits, double-press guards and pooled burst UI (`hierarchy-actions §1, §5`; `responsiveness §1–§5, §13`).

### Geometry, Typography & Accessibility
5. **Zero overlap, zero spill, concentric geometry.** Across siblings, `+50%` stress copy and `200%` zoom, nothing overlaps, clips or runs off screen; nested corners stay concentric (`inner = outer − gap`); centre optically by eye (`layout-overlap §1–§15`; `radius-spacing §1, §4, §5`; `optical-alignment §1, §6`).
6. **Stable digits & fitted text.** Tabular fixed-width numerals with reserved max slots, zero-padded timers, readable platform floors and parameterized strings (`typography-numbers §1–§3, §15–§35`).
7. **Accessible colour, states & focus.** `>= 4.5:1` WCAG + APCA + Machado CVD `ΔE >= 12` with a non-colour second cue; full state coverage (rest, hover, pressed, focused, selected, disabled with reason, loading/empty/error); thick focus ring with zero traps (`colour-contrast §1–§17`; `states §1, §9`; `focus-navigation §1–§8`).

### Game Art Craft & Feel
8. **De-Webify Stage B.** Destroy SaaS navbars, native dropdowns, pill-badge spam, caged Hero boxes and robotic `Active`/`Inactive` card labels; express state through illumination, patina and visual hierarchy (`slop-tells §1, §28–§30`; `touch-responsive §1, §4, §21`).
9. **Real painted art, never clipart.** Cohesive painted characters, scenes, cards and emblems sharing one Style Anchor—never primitive vector clipart or emoji (`icons §1–§3`; `art-bible-assets §4, §7`; `game-art-craft §3, §10`).
10. **Sculpted chrome & frame-breaking depth.** Bleed worlds edge-to-edge behind baked 9-slice architectural frames, stage deliberate Z-pop silhouettes (protruding portraits, pop-scaled focus cards, elevated crests) and mute secondary edges behind one focal point (`visual-language §1, §20–§24`; `game-art-craft §1–§15`).
11. **Tactile physicality & layered feel.** Single-light materiality, spring depress/rebound, 5-plane fake-3D card parallax, kinetic counters, blocked micro-shake and importance-scaled audio/VFX (`tactile-ui-feel §1–§18`; `game-feel §2, §6`).
12. **Evidence-backed QA.** Cite scripts/code for `[value]` items and directly inspected renders/contact sheets for `[look]` items; report uninspected items honestly (`visual-qa-protocol §1–§8`).

## Provenance

Every rule in `references/` cites platform standards (WCAG, XAG, Apple HIG, Steamworks, Android Adaptive, EU CPC, W3C DTCG 2025.10), empirical studies (`arXiv:2505.09904`, `arXiv:2603.14724`, `arXiv:2604.26148`), consensus, or `(tuning start)` ranges. Full URLs live in `sources.md`.
