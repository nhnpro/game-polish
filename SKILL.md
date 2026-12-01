---
name: game-polish
description: Enforces human-modeled, greybox-first game UI/UX architecture, 100% screen-area budgets, 4-band aspect-ratio redistribution, real-feel tactile craft, and gameplay feedback across any engine or framework using deterministic geometry gates and per-case pass/fail checklists. Use when designing, greyboxing, building, restyling, or reviewing any game UI (mobile/desktop HUD, menu, shop, popup, inventory, settings, result screen, lobby) or gameplay feedback (attack, hit, damage, jump, pickup, level-up, purchase, audio).
license: MIT
metadata:
  author: nhnpro
  version: "4.1"
---

# game-polish

The craft rules a senior game UI/UX designer and UI artist apply in
order: **structure, 100% space budgets and multi-screen geometry first
(Stage A monochrome greybox)**; **world-grounded art, game-card craft
and tactile springs second (Stage B skinning)**. Engine-agnostic rules
valid in any engine or language; `examples/` are web pages only because
anyone can open them.

## Choose a profile (or fast-path)

Run `python3 scripts/route_checklists.py --profile <p> --cases <list>`
to print the exact minimal checklist files, token budget and gate commands.

- **`greybox`** — Run **Stage A (Steps 1–5)** only. Stop at Gate A and
  deliver a verified monochrome playable skeleton + Art-Slot Handoff manifest.
- **`prototype`** — Run **Stage A (Steps 1–5)** fast pass → **Stage B
  (Steps 6–7)** with core checklists (`ui/greybox-gate`, `ui/any-screen`,
  `cross-cutting/{screen-budget,adaptive-layout,tactile-feel,no-overlap,
  colour,never-stuck,anti-slop}` + matched case/component/moment lists).
- **`ship`** — Run **Stage A (Steps 1–5)** strictly (including `--stress`
  strings & 200% text) → **Stage B (Steps 6–7)** with all applicable
  `cross-cutting/` lists (`visual-qa`, `input-and-focus`, `responsive`,
  `motion-timing`, `accessibility`, `localisation`, plus `audio` and
  `platform-cert` when applicable).
- **Single-component / moment-only tweak** (e.g., tune hit-stop or fix a
  focus ring) — Skip Steps 2–4 screen budgeting; run targeted brief →
  edit → verify.

## The workflow (Two-Stage Greybox-First Pipeline)

Never style and lay out in one pass — gradients and shadows mask broken
budgets, clipped text and jagged columns. (greybox-workflow §1–§10)

### Stage A — UX, 100% Space Budget & Greybox Skeleton (Monochrome Only)

#### 1. Frame & Triage (Empty Screen → Earn Every Pixel)
Resolve primary platform & orientation in order: **project docs/config →
ask user one brief question → Mobile-First default** (`390×844` portrait
or `844×390` landscape). Start from a blank safe screen and declare:
```
Profile: greybox | prototype | ship · Platform/Orientation: <resolved source>
Cases: <screens, components and moments, by checklist name>
Triage: Tier 1 (always visible + 1 primary CTA) · Tier 2 (compactable) · Tier 3 (deferred/cut)
Worst-case bounds: <+50% localized text · 999,999 digits · empty (0) · dense (50+)>
```

#### 2. Space Budget & Primary Blueprint (Canvas Math Before Code)
Declare one **Hero** per screen, a **100% safe-area budget** matched to
archetype (HUD chrome ≤ 15–20%; lobby Hero 45–60%; breathing room 20–35%
in menus), **4-band `W/H` aspect-ratio redistribution** (`<0.75` vertical
stack, `0.75–1.25` balanced 2-zone, `1.25–1.9` asymmetric 62/38 split,
`>1.9` landscape side rails or `21:9` center-clamped frame), button/card
ceilings (`44–56 dp` standard height, CTA `≤ 440 px` wide), overflow
policies, default focus, Back target, and a short **Flow-Tree container
blueprint** (ban sibling absolute coordinates).

#### 3. Build Primary Greybox (5-Value Monochrome Skeleton)
Build the real interactive UI on the primary canvas using **5 neutral
tokens only** (`#121212` bg, `#1E1E1E` surface, `#2C2C2C` card, `#555555`
border, `#F2F2F2`/`#A8A8A8` ink, `#FFFFFF` 3 px focus ring — or inverted
light-neutral ramp). **Zero gradients, drop shadows, textures or
particles.** Include real states, tabular digits, focus order, Back,
double-press guards, decoupled art slots (`[ICON:id]`, `[9SLICE:id]`),
and an optional W3C DTCG 2025.10 `art-handoff.json` validated via
`python3 scripts/export_tokens.py <handoff.json> --validate-handoff`.

#### 4. Responsive Test & Relayout / Restructure
Sweep all 4 `W/H` ratio bands (`320×568`, `390×844`, `390×664` browser
chrome, `844×390` short landscape, `768×1024` tablet, `1440×900` desktop,
`1920×820` `21:9`) plus stress data (`1.5×` strings, `999,999` digits).
**Relayout and restructure** wherever topology breaks (compact labels,
morph bars to side rails, split 2-pane, flip vertical stacks to 62/38
splits, keep 3-choice drafts side-by-side down to `~350 px`); never fix
crushing by shrinking text below readable floors.

#### 5. Greybox Geometry Gate & Checkpoint
Run deterministic checks and `checklists/ui/greybox-gate.md`:
- `python3 scripts/check_static.py <path> --profile greybox`
- Runtime Geometry Gate (web `scripts/check_web_runtime.py` / `.mjs`, or native adapters in `scripts/adapters/` emitting `schemas/geometry_gate.schema.json`):
  `python3 scripts/check_web_runtime.py <target> --hero "<sel>" --stage greybox --stress --report gate_a.json`
- `python3 scripts/validate_gate_report.py gate_a.json --require-all-bands`
Require `0` sibling overlaps (text, labels, toasts, buttons), `0` text
spill/clipping, `0` off-screen controls, `≤ 1 px` input-switch shift, and
budget/anti-bloat compliance across every viewport. **Loop Step 4 ↔ Step 5
until 100% PASS.** Stop here for `greybox` profile or artist handoff.

### Stage B — Art Skinning, Game Feel & Final Audit (After Gate A Passes)

#### 6. Art Direction, Game Craft & Tactile Pass
Declare world direction (materials, single light source, palette roles,
type roles, tactile signature) and skin the verified Stage A slots (export
engine tokens via `scripts/export_tokens.py` when using DTCG manifests):
layered materiality, colour-coded game cards (zero SaaS rarity-pill
soup), spring depress/rebound, gliding tab pills, kinetic counters,
pooled particles, hit-stop and audio. **Non-Regression Invariant:** art
and fonts may never break Stage A geometry or size ceilings.

#### 7. Final Regression, Perceptual Visual QA & Honest Report
Re-run `check_static.py --profile <prototype|ship>`, `check_contrast.py`
(WCAG 2.1 + APCA Lc), and the full runtime + perceptual gates:
- `python3 scripts/check_web_runtime.py <target> --hero "<sel>" --stage skinned --stress --audit-focus --audit-motion --shots ./shots --report gate_b.json` (plus `--zoom 200` for `ship`)
- `python3 scripts/check_stage_diff.py gate_a.json gate_b.json` (Hero drift ≤ 3%, zero new defects)
- `python3 scripts/check_visual_a11y.py --shots-dir ./shots --out-dir ./qa_sheets --tokens <handoff.json>` (8 px squint blur, greyscale value spread, Machado CVD & ΔE ≥ 12)
Then verify matched checklists (`[value]` from scripts/code; `[look]` from
inspected renders/contact sheets — **never mark uninspected `[look]` as pass**;
visual-qa-protocol §1–§8):
```
Profile & checklists run: <profile · names>
Pre-audit, geometry diff & visual QA: <commands + summary across all viewports>
Fixed during Gate A / Stage B: <defects caught and changed>
Not verified — needs a human look: <[look] items not inspected live>
Not applicable / Open questions: <skipped sections & owner choices>
```

## Which checklists to open

All paths live under `checklists/` and end in `.md`. Use
`scripts/route_checklists.py` or open `ui/greybox-gate` + `ui/any-screen`
for any UI (plus the `cross-cutting/` lists for your profile, always
including `screen-budget`, `adaptive-layout`, `tactile-feel`, and
`visual-qa` for `ship`) and `moments/any-moment` for any gameplay event.
Open `references/` (`## Contents` TOC in every file) whenever you need
numbers, reasons or wrong-to-right examples.

| You are building | Open |
|---|---|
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
| Melee swing, shooting | `moments/attack-melee` or `moments/attack-ranged`, + `moments/hit-landed` |
| Player gets hit, enemy attacks | `moments/take-damage` |
| Death, respawn, enemy death | `moments/death-respawn` |
| Block, parry, charge, ability, cooldown | `moments/block-parry-charge-ability` |
| Jump, land, dash, dodge | `moments/jump-land-dash` |
| Card play, tile match, puzzle | `moments/turn-based-puzzle` |
| Pickup, coin, XP, level-up, combo | `moments/pickup-currency-levelup` |
| Chest, door, checkpoint, build, place | `moments/purchase-build-open` |
| UI or gameplay sound | `cross-cutting/audio` |
| Handheld PC (Steam Deck) or console release | `cross-cutting/platform-cert` |

## Non-negotiables

1. **Greybox & Geometry Gate before art.** Resolve platform, triage empty screen, budget 100%, pass monochrome multi-screen + stress gate before skinning; never regress Stage A geometry in Stage B. (greybox-workflow §1–§5, §8, §10)
2. **Budget all 100% around one Hero and redistribute across 4 `W/H` bands.** Match archetype splits (HUD ≤ 15–20%, lobby Hero 45–60%), 3 visual tiers, Fitts CTAs, `<0.75` / `0.75–1.25` / `1.25–1.9` / `>1.9` axis flips, wide-screen caps (`CTA ≤ 440 px`) & side-orbit HUDs, 3-up game cards down to `~350 px` with locked X/Y rails & colour-coded headers, and 20–35% menu breathing room. (screen-budget-proportion §1–§5, §7, §8, §13–§16)
3. **Auto-responsive across every screen size.** 4-stage compaction (shrink, abbreviate, icon-only, fold), landscape side rails, portrait bottom sheets, tablet 2-pane, verified across 6 viewports. (adaptive-responsive §1, §2, §5, §12)
4. **Centre by eye, not by box.** Cap-height text centring; centroid shift on triangles/arrows. (optical-alignment §1, §6)
5. **Numbers that change do not move.** Fixed-width digits, reserved max slot, zero-padded time. (typography-numbers §1–§3)
6. **Nothing overlaps, spills, clips or runs off screen**, across all siblings, extreme ratios, stress text and 200% zoom; active toasts clear on transitions; nothing pressable moves on its own. (layout-overlap §1–§5, §12, §15)
7. **Nested corners are concentric.** Inner radius = outer radius − gap; short radius/spacing scale. (radius-spacing §1, §4, §5)
8. **Colour is chosen, limited and never alone.** One meaning per colour, 4.5:1 WCAG + APCA contrast, second cue always. (colour-contrast §1, §3, §6, §7, §17)
9. **Every element and screen has every applicable state.** Rest, hover, pressed, focused, selected, disabled with reason, loading; plus empty/error/offline. (states §1, §9)
10. **Focus is always visible and always somewhere** on keyboard/controller/remote: default focus, thick ring, full d-pad operation. (focus-navigation §1–§3, §8)
11. **One primary action per screen**; destructive actions require confirm or undo. (hierarchy-actions §1, §5)
12. **The player never feels stuck.** Answers within 100 ms; waits show progress; busy buttons ignore repeats; bursts pool objects. (responsiveness §1–§5, §13)
13. **Every gameplay event has layered feedback sized to importance.** Big moments stay big because small ones stay small. (game-feel §2, §6)
14. **Icons are drawn, one family, one stroke weight. No emoji.** (icons §1–§3)
15. **Text fits its place.** Platform min size, translation growth, overflow policy, balanced headings, parameterized templates. (typography-numbers §15, §16, §22, §27, §35)
16. **Real-feel tactile UI, never a dead flat form.** Single-light materiality, spring depress/rebound, gliding tabs, multi-plane fake-3D card parallax + frame-break/foil, kinetic counters, reward bursts, blocked micro-shake. (tactile-ui-feel §1–§4, §8–§12, §15)
17. **It fits the device & looks like this game.** Safe areas, platform touch targets, dynamic viewport height, thumb zones, unified shape grammar, dual shape+colour stats & directional state glows. (touch-responsive §1, §4, §21; slop-tells §1; visual-language §1, §20, §21)

## About the numbers

Every rule in `references/` cites its provenance: platform standards
(WCAG, XAG, Apple HIG, Steamworks, Android Adaptive, EU CPC), empirical
studies (`arXiv:2505.09904`, `arXiv:2603.14724`), consensus, or
`(tuning start)` / `(unverified)` starting ranges. All URLs live in `sources.md`.
