---
name: game-polish
description: Full from-scratch game UI/UX creation, architecture and polish skill across any engine or framework. Guides Stage 0 multi-screen information architecture, navigation flow graphs, 4-plane HUD allocation, 60-30-10 art bibles, reusable component kits and genre blueprints; Stage A monochrome greyboxing, 100% screen-area budgets and 4-band aspect-ratio geometry gates; and Stage B De-Webification, sculpted 9-slice architectural chrome, frame-breaking painted game art, fake-3D card parallax, tactile physics and perceptual/CVD QA. Use when creating a game UI/UX from scratch, designing, greyboxing, building, restyling, or reviewing any game UI or gameplay feedback.
license: MIT
metadata:
  author: nhnpro
  version: "8.1"
---

# game-polish

The full craft workflow a principal game UI/UX director and UI artist apply
in order: **Stage 0 system architecture, flow graph & art bible** (when
creating from scratch); **Stage A monochrome greybox, 100% space budgets &
multi-screen geometry**; **Stage B real painted game art, full-bleed world
framing, sculpted diegetic chrome, tactile springs & perceptual/CVD QA**.
Engine-agnostic rules valid in any engine or language; `examples/` are web
pages only because anyone can open them.

## Choose a profile (or fast-path)

Run `python3 scripts/route_checklists.py --profile <p> --cases <list> [--from-scratch] [--stage 0|A|B]`
to load ONLY the active stage's checklists (~550–700 tokens for Stage 0/A) and gate commands.

- **`greybox`** — Run **Stage 0** (if starting from scratch) + **Stage A
  (Steps 1–5)** only. Stop at Gate A and deliver verified `screen_flow.json`,
  monochrome playable skeleton, and W3C DTCG `art-handoff.json`.
- **`prototype`** — Run **Stage 0** (when from scratch) → **Stage A** fast
  pass → **Stage B** with core checklists (`ui/architecture-flow`,
  `cross-cutting/art-bible-kit`, `ui/greybox-gate`, `ui/any-screen`,
  `cross-cutting/{screen-budget,adaptive-layout,tactile-feel,no-overlap,
  colour,never-stuck,visual-craft,anti-slop}` + matched case/component/moment lists).
- **`ship`** — Run **Stage 0 → Stage A → Stage B** strictly (including
  `--stress`, `--zoom 200`, `--audit-focus`, `--audit-motion`, and all
  `cross-cutting/` lists including `visual-qa`, `input-and-focus`,
  `responsive`, `motion-timing`, `accessibility`, `localisation`, plus
  `audio` and `platform-cert` when applicable).
- **Single-component / moment-only tweak** — Skip Stage 0 & Steps 2–4; run
  targeted brief → edit → verify.

## The workflow (Three-Stage From-Scratch Pipeline)

### Stage 0 — Multi-Screen IA, HUD Planes & Art Bible (When Creating From Scratch)

#### 0A. Core Loop → Screen Flow Graph & Modal Stack
Map the core play, session and meta loops into the smallest viable screen
inventory (game-ui-architecture §1–§8; genre-blueprints §1–§9). Bootstrap
or author `screen_flow.json` (`schemas/screen_flow.schema.json`) and verify:
- `python3 scripts/init_game_ui.py --name "<Game>" --genre <card-battler|survivor|action-rpg|puzzle|shooter|brawler|hero-shooter|roguelike|auto-battler> --style <preset> --out <dir>`
- `python3 scripts/check_flow_graph.py <screen_flow.json>`
Enforce `launch -> corePlay <= 2` taps, `0` unreachable/dead-end screens,
`<= 5` Day-1 hub tabs (progressive unlocks), strict `L0–L6` Z-layers with
`maxSimultaneousBlocking == 1`, confirm guards on destructive edges,
unidirectional state-store binding, pooled burst UI and clean red-dot rules.

#### 0B. 4-Plane HUD Allocation, 60-30-10 Art Bible & Style Anchor
Assign every gameplay cue to its optimal Fagerholt & Lorentzon plane
(**Diegetic / Spatial / Meta / Non-Diegetic**) and foveal vs. peripheral
vision zone (`<= 4` active combat clusters; 10-second play-first FTUE;
world-anchored brawler, chunked hero-shooter & roguelike glossary/budget HUD
patterns) (hud-planes-cognition §1–§10). Lock the **60-30-10 palette**, **unified Style
Anchor** (medium, two-temperature light, patina), **shape grammar**,
**3-role typography** and **8-part Component Kit** in `art-handoff.json`
(art-bible-assets §1–§3; game-art-craft §10).

### Stage A — UX, 100% Space Budget & Greybox Skeleton (Monochrome Only)

Never style and lay out in one pass — gradients and shadows mask broken
budgets, clipped text and jagged columns. (greybox-workflow §1–§10)

#### 1. Frame & Triage (Empty Screen → Earn Every Pixel)
Resolve primary platform & orientation (**project docs/config → ask user
briefly → Mobile-First default** `390×844` / `844×390`). Declare profile,
cases, Tier-1/2/3 cut list, and worst-case bounds (`+50%` strings, `999,999`
digits, empty `0`, dense `50+`).

#### 2. Space Budget & Primary Blueprint (Canvas Math Before Code)
Declare one **Hero** per screen, a **100% safe-area budget** (HUD chrome
≤ 15–20%; lobby Hero 45–60%; menu breathing room 20–35%), **4-band `W/H`
redistribution** (`<0.75`, `0.75–1.25`, `1.25–1.9`, `>1.9`), button caps
(`44–56 dp` tall, CTA `≤ 440 px` wide), overflow/focus/Back rules, and a
Flow-Tree container blueprint (ban sibling absolute coordinates).

#### 3. Build Primary Greybox (5-Value Monochrome Skeleton)
Build the interactive UI using **5 neutral tokens only** (`#121212`,
`#1E1E1E`, `#2C2C2C`, `#555555`, `#F2F2F2`/`#A8A8A8`, `#FFFFFF` 3 px focus
ring) — **zero gradients, shadows, textures or particles.** Include real
states, tabular digits, focus order, Back, double-press guards, decoupled
art slots (`[ICON:id]`, `[9SLICE:id]`), and DTCG validation via
`python3 scripts/export_tokens.py <handoff.json> --validate-handoff`.

#### 4. Responsive Test & Relayout / Restructure
Sweep all 4 `W/H` bands (`320×568`, `390×844`, `390×664`, `844×390`,
`768×1024`, `1440×900`, `1920×820`) plus `--stress` (`1.5×` strings,
`999,999` digits). Relayout/restructure where topology breaks; never shrink
text below readable floors.

#### 5. Greybox Geometry Gate & Checkpoint
Run deterministic gates and `checklists/ui/greybox-gate.md`:
- `python3 scripts/check_static.py <path> --profile greybox`
- Runtime Geometry Gate (web `scripts/check_web_runtime.py`/`.mjs`, or native adapters in `scripts/adapters/` emitting `schemas/geometry_gate.schema.json`):
  `python3 scripts/check_web_runtime.py <target> --hero "<sel>" --stage greybox --stress --report gate_a.json`
- `python3 scripts/validate_gate_report.py gate_a.json --require-all-bands`
Require `0` overlaps, `0` spills/clips, `0` off-screen controls and `≤ 1 px`
input-switch shift across every viewport. **Loop Step 4 ↔ 5 until 100% PASS.**

### Stage B — Painted Game Art, Sculpted Framing, Feel & Final Audit

#### 6. De-Webification, Sculpted 9-Slice Chrome, Painted Art & Tactile Pass
Export engine tokens (`scripts/export_tokens.py`), bake seamless textures &
sculpted 9-slice chrome (`scripts/bake_ui_textures.py --preset <theme> --out ./ui-textures --chrome`),
**destroy web-app anatomy** (zero native dropdowns, kebab circles, pill-badge
spam, persistent top navbars over combat/modal/ritual screens, flat pill
bars or robotic `Active`/`Inactive` card labels), **kill boxed Hero
containers** (bleed painted environments & characters edge-to-edge behind
floating chrome with BMS 70/30 areas of rest and `<= 2` portrait lower
control layers), author or generate cohesive **real painted art** (`>= 50%`
coverage on collectible cards/boons/gear, never primitive clipart), stage
**mandatory container-breaking Z-pop silhouettes** (overlapping portraits,
pop-scaled focus cards, protruding crests) paired with intact 9-slice
architectural moldings, muted secondary edges behind one focal point,
arced physical card hands, spring depress, pooled particles and audio
(game-art-craft §1–§15; art-bible-assets §4–§7; visual-language §20–§24;
tactile-ui-feel §15–§18). **Non-Regression Invariant:** art and fonts may
never break Stage A geometry or size ceilings.

#### 7. Final Regression, Perceptual Visual QA & Honest Report
Re-run `check_static.py --profile <prototype|ship>`, `check_contrast.py`,
and the full runtime + perceptual gates:
- `python3 scripts/check_web_runtime.py <target> --hero "<sel>" --stage skinned --stress --audit-focus --audit-motion --walk-screens --shots ./shots --report gate_b.json` (plus `--zoom 200` for `ship`)
- `python3 scripts/check_stage_diff.py gate_a.json gate_b.json` (Hero drift ≤ 3%)
- `python3 scripts/check_visual_a11y.py --shots-dir ./shots --out-dir ./qa_sheets --tokens <handoff.json>`
Go through matched checklists (`[value]` from scripts/code; `[look]` from
inspected renders/contact sheets — **never mark uninspected `[look]` as pass**;
visual-qa-protocol §1–§8) and report honestly.

## Which checklists to open

All paths live under `checklists/` and end in `.md`. Use
`scripts/route_checklists.py --stage 0|A|B` or open `ui/architecture-flow` +
`cross-cutting/art-bible-kit` (Stage 0), `ui/greybox-gate` (Stage A),
`ui/any-screen` + `cross-cutting/visual-craft` (Stage B), and
`moments/any-moment` for gameplay events.

| You are building | Open |
|---|---|
| New game UI/UX from scratch / multi-screen flow | `ui/architecture-flow` `cross-cutting/art-bible-kit` `ui/greybox-gate` |
| Stage A structural skeleton / art handoff | `ui/greybox-gate` `cross-cutting/screen-budget` `cross-cutting/adaptive-layout` |
| HUD, health, ammo, minimap, timers | `ui/hud` `components/bar-meter-timer` `components/text-and-numbers` `components/icon` |
| Title screen, main menu, pause | `ui/menus` `components/button` |
| Options, settings | `ui/settings` `components/controls` |
| Confirm, alert, offer, modal, dialogue, toast | `ui/popup-dialog` `components/panel-card` `components/button` |
| Store, offers, virtual currency, spending | `ui/shop-purchase` `moments/purchase-build-open` `components/button` |
| Inventory, skill tree, map, leaderboard, lobby | `ui/inventory-lists` `components/controls` (add `ui/multiplayer-lobby` if online) |
| Online matchmaking, multiplayer lobby, net HUD | `ui/multiplayer-lobby` `ui/loading-empty-error` |
| Reward, daily tasks, battle pass | `ui/reward-claim` `moments/pickup-currency-levelup` |
| Level start, revive, win, lose, boss intro | `ui/level-result` `ui/popup-dialog` `moments/win-lose` |
| Tutorial, onboarding, hints | `ui/tutorial-ftue` |
| Anything that loads, saves or can be empty | `ui/loading-empty-error` |
| Any button, text, number, icon, interact prompt | `components/button` `components/text-and-numbers` `components/icon` |
| Any panel, card, tooltip, tab bar, slider | `components/panel-card` `components/controls` |
| Melee/ranged attack, hit, damage, death | `moments/attack-melee` `moments/attack-ranged` `moments/hit-landed` `moments/take-damage` `moments/death-respawn` |
| Block, parry, ability, jump, dash, puzzle | `moments/block-parry-charge-ability` `moments/jump-land-dash` `moments/turn-based-puzzle` |
| Pickup, XP, level-up, chest, purchase | `moments/pickup-currency-levelup` `moments/purchase-build-open` |
| UI or gameplay sound / console & handheld PC | `cross-cutting/audio` `cross-cutting/platform-cert` |

## Non-negotiables

1. **Architect multi-screen IA, HUD planes & Component Kit before Screen #1.** Map core loop to screens (`launch -> play <= 2`), pass `check_flow_graph.py`, assign 4 HUD planes (`<= 4` urgent clusters), lock 60-30-10 palette + Style Anchor + 8-part Component Kit. (game-ui-architecture §1–§8; hud-planes-cognition §1–§9; art-bible-assets §1–§3; genre-blueprints §1–§7)
2. **Greybox & Geometry Gate before art.** Triage empty screen, budget 100%, pass monochrome multi-screen + stress gate before skinning; never regress Stage A geometry in Stage B. (greybox-workflow §1–§5, §8, §10)
3. **Budget all 100% around one Hero across 4 `W/H` bands.** Archetype splits, 3 tiers, Fitts CTAs, wide caps (`CTA ≤ 440 px`) & side-orbit HUDs, 3-up game cards with locked X/Y rails & colour-coded headers, 20–35% menu breathing room. (screen-budget-proportion §1–§5, §7, §8, §13–§16)
4. **Auto-responsive across every screen size.** 4-stage compaction, landscape side rails, portrait bottom sheets, tablet 2-pane, verified across 6 viewports. (adaptive-responsive §1, §2, §5, §12)
5. **Centre by eye, not by box.** Cap-height centring; centroid shift on triangles/arrows. (optical-alignment §1, §6)
6. **Numbers that change do not move.** Fixed-width digits, reserved max slot, zero-padded time. (typography-numbers §1–§3)
7. **Nothing overlaps, spills, clips or runs off screen**, across all siblings, stress text and 200% zoom; active toasts clear on transitions; nothing pressable moves on its own. (layout-overlap §1–§5, §12, §15)
8. **Nested corners are concentric.** Inner radius = outer radius − gap; short radius/spacing scale. (radius-spacing §1, §4, §5)
9. **Colour is chosen, limited and never alone.** 60-30-10 discipline, 4.5:1 WCAG + APCA + CVD ΔE ≥ 12, second cue always. (colour-contrast §1, §3, §6, §7, §17)
10. **Every element and screen has every applicable state.** Rest, hover, pressed, focused, selected, disabled with reason, loading; plus empty/error/offline. (states §1, §9)
11. **Focus is always visible and always somewhere** on keyboard/controller/remote: default focus, thick ring, full d-pad operation, zero traps. (focus-navigation §1–§3, §8)
12. **One primary action per screen**; destructive actions require confirm or undo. (hierarchy-actions §1, §5)
13. **The player never feels stuck.** Answers within 100 ms; waits show progress; busy buttons ignore repeats; bursts pool objects. (responsiveness §1–§5, §13)
14. **Every gameplay event has layered feedback sized to importance.** (game-feel §2, §6)
15. **Real painted game art, never primitive vector clipart or emoji.** Cohesive painted characters, scenes, cards and icons sharing one Style Anchor. (icons §1–§3; art-bible-assets §4, §7; game-art-craft §3, §10)
16. **Text fits its place.** Platform min size, translation growth, overflow policy, balanced headings, parameterized templates. (typography-numbers §15, §16, §22, §27, §35)
17. **Real-feel tactile UI, never a dead flat form.** Single-light materiality, spring depress/rebound, gliding tabs, 5-plane fake-3D parallax, zero-lag puzzle cascades, dual-stick brawler & camera-cut tabs, kinetic counters, blocked micro-shake. (tactile-ui-feel §1–§4, §8–§12, §15–§18)
18. **De-Webify Stage B: sculpted 9-slice chrome, frame-breaking depth & visual state.** Destroy SaaS navbars, native dropdowns, pill-badge spam, caged rectangles and robotic `Active`/`Inactive` card labels; bleed full-screen worlds, stage overlapping focal portraits & pop-scaled cards, mute secondary borders and use baked 9-slice architectural frames. (touch-responsive §1, §4, §21; slop-tells §1, §28–§30; visual-language §1, §20–§24; game-art-craft §1–§15)

## About the numbers

Every rule in `references/` cites its provenance: platform standards (WCAG,
XAG, Apple HIG, Steamworks, Android Adaptive, EU CPC, W3C DTCG 2025.10),
empirical studies (`arXiv:2505.09904`, `arXiv:2603.14724`, `arXiv:2604.26148`),
consensus, or `(tuning start)` / `(unverified)` ranges. All URLs live in `sources.md`.
