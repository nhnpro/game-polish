# game-polish (v8.2)

An open [Agent Skills](https://agentskills.io)-compatible skill for AI
coding agents. It takes agents **from a blank page to shippable game
UI/UX and gameplay feedback**: Stage 0 multi-screen information
architecture, navigation flow graphs, 4-plane HUD allocation, 60-30-10
art bibles, unified Style Anchors, reusable component kits and **10 genre
blueprints**; Stage A monochrome greyboxing, 100% screen-area budgets,
4-band aspect-ratio geometry gates and **PC ↔ Mobile topology inversion**;
Stage B **De-Webification** (destroying SaaS navbars, pill-badge spam,
native dropdowns and empty icon boxes), **baked sculpted 9-slice
architectural chrome**, real painted game art with **mandatory
frame-breaking silhouettes**, multi-plane fake-3D cards, tactile
controls and perceptual/CVD QA.

Core rules are 100% engine-agnostic (measurements, ratios, timings and
behaviours valid in any engine or framework), paired with unified
schemas, a **from-scratch project scaffolder** (`10` genres × `8` styles),
a **procedural seamless texture & sculpted 9-slice chrome baker** (`8`
themes × `9` assets), and drop-in native Geometry Gate adapters for
**Web**, **Godot 4**, **Unity 6/7**, and **Unreal Engine 5**.

## Live Interactive Demos

> **Try all demos live in your browser (GitHub Pages):** **[https://nhnpro.github.io/game-polish/](https://nhnpro.github.io/game-polish/)**
> - [TFT PC (`1440×810`)](https://nhnpro.github.io/game-polish/?demo=tft-pc) · [TFT Mobile (`844×390`)](https://nhnpro.github.io/game-polish/?demo=tft-mobile) · [Cyberpunk 2D RPG](https://nhnpro.github.io/game-polish/?demo=cyberpunk) · [Sanctum Roguelike (`v8.0`)](https://nhnpro.github.io/game-polish/?demo=sanctum) · [Ironcrown RPG (`390×844`)](https://nhnpro.github.io/game-polish/?demo=ironcrown) · [Craft Gallery](https://nhnpro.github.io/game-polish/?demo=gallery)

## Showcase

### 1. 2D Cyberpunk RPG (*Cyberpunk 2077 2.0* Tuned) — *NEON VEIL // SECTOR 09* (`15/15` Ship Static + `0`-Defect Walk)

Researched and tuned directly from *Cyberpunk 2077* Update 2.0/2.1 UI architecture: **crimson-obsidian + coral-red + ice-cyan + acid-yellow** color grammar, **Kiroshi Optics curved corner HUD** (`perspective` vitals, segmented Cyberdeck RAM, Kabuki radar, yellow-diamond mission tracker & Update 2.1 `[C]` Optic FX toggle), full-bleed painted Night City Kabuki alley with **Crimson Holocall portrait & Yellow-Story vs. Cyan-Intel attribute-check dialogue**, **Ripperdoc 2.0** (far-left vertical Cyberware Capacity w/ Edgerunner Overclock zone + Armor pillar, 45° ribbon cables, Tier 3–5+ upgrades), and **Arasaka Deck 2D Combat** with Sandevistan slash trails and a toggleable **`[TAB]` Kiroshi Quickhack Scanner**:

![NEON VEIL // SECTOR 09 — 2D Cyberpunk 2077-inspired RPG street exploration with painted Kabuki alley, curved Kiroshi HUD, crimson Holocall feed and Yellow/Cyan attribute-check dialogue](docs/images/cyberpunk-street-hero.jpg)

| Ripperdoc 2.0 (Vertical Capacity & Armor Gauges + 45° Ribbon Cables) | Arasaka Deck 2D Combat + `[TAB]` Kiroshi Quickhack Scanner Overlay |
|---|---|
| ![NEON VEIL Ripperdoc 2.0 cyberware loadout with far-left vertical Cyberware Capacity and Armor pillars, 45-degree ribbon cables, tier rarity and in-ripperdoc tier upgrade](docs/images/cyberpunk-cyberware-rig.jpg) | ![NEON VEIL Arasaka Deck 2D combat with Kiroshi Quickhack Scanner overlay, RAM upload queue, target data dossier and painted combat standees](docs/images/cyberpunk-combat-2d.jpg) |

### 2. Cross-Platform Auto-Battler UI — Riot *TFT* PC vs. Mobile Redesign (`v8.1` · `15/15` Ship Static + `0`-Defect Walk)

Same game, **two platform-native UI topologies** (never just shrunk desktop CSS!): on **PC (`1440×810`)**, permanent bottom Hextech shop console (`Buy XP [F]`, `Refresh [D]`, elevated `54g` arch, `2-STAR READY` pair shimmer), full hexagonal trait ladder, 8-player scouting rail, Prismatic Augment Armory & live AD/AP/True damage meter; on **Mobile Landscape (`844×390`)**, Riot's structural inversion — **collapsible top overlay shop drawer** freeing the bottom 9-slot touch bench, **bottom-left/bottom-right two-thumb econ wings (`>= 44 dp`)**, **top-left slide-out 2D touch item drawer** with live recipe previews, and compact hex/avatar edge rails:

![Cross-platform Auto-Battler UI: PC 1440x810 mouse-and-hotkey architecture vs Mobile 844x390 two-thumb inverted top-shop topology](docs/images/tft-pc-vs-mobile.jpg)

| PC (`1440×810`): Bottom Hextech Shop, Full Trait Ladder & 8-Player Scout Rail | Mobile (`844×390`): Inverted Top Shop Drawer, Two-Thumb Econ Wing & Clear Bench |
|---|---|
| ![Riot TFT PC UI recreation: Hextech brass-and-slate 4-edge HUD, glowing isometric hex board, hexagonal trait ladder and 5 cost-coded champion splash cards](docs/images/tft-pc-shop-hero.jpg) | ![Riot TFT Mobile UI recreation: collapsible top shop drawer, bottom-left Buy XP, bottom-right Refresh and Gold/Shop toggle, clear 9-slot touch bench and compact hex/avatar rails](docs/images/tft-mobile-shop-hero.jpg) |

### 3. Action-Roguelike UI (`v8.0` De-Webified AAA Craft · `15/15` Ship Static + `0`-Defect Runtime Walk)

Full-bleed dimmed sanctum staging, **frame-breaking character portrait** overlapping a **baked 9-slice Greek meander plaque**, painted diamond medallions, contextual keyword glossary, and zero SaaS pills or top navbars:

![Sanctum of Night — Boons of Aphrodite: frame-breaking hero portrait, baked 9-slice Greek column plaque, diamond medallions and keyword glossary](docs/images/sanctum-boons-hero.jpg)

| Altar of Ashes (Art-First Tarot + Pop-Scale Break + Spectral Grasp) | Live Sanctum Combat HUD (`84%+` Open Arena + 9-Slice Gauges) |
|---|---|
| ![Altar of Ashes: full-bleed painted tarot grid, pop-scaled focus card, amethyst wings, spectral hand Grasp dial and 9-slice hammered-bronze CTA](docs/images/sanctum-altar-hero.jpg) | ![Live Sanctum Combat HUD: sculpted 9-slice boss and player gauges, vertical diamond boon rail and engraved diegetic key triggers](docs/images/sanctum-combat-hud.jpg) |

### 4. Breaking the "AI Web-App" Ceiling (`v7.4` → `v8.0` De-Webification)

Even textured UI still looks AI-generated when Stage B merely paints gradients over a web-app skeleton (persistent top navbar, `Epic`/`Rare` pill badges, empty icon boxes labeled `Active`/`Inactive`, caged rectangles). **`v8.0` enforces a mandatory De-Webification pass**—transmuting web chrome into sculpted 9-slice architecture, frame-breaking silhouettes, art-first slots, visual illumination state, and live-world staging:

![Before (v7.4 AI web-app layout) vs After (v8.0 De-Webified AAA game craft: frame-breaking portrait, baked 9-slice Greek plaque, art-first tarot and sculpted combat HUD)](docs/images/v74-vs-v80-dewebification.jpg)

### 5. 4-Screen Medieval Portrait RPG Card Battle (`100/100` Ship Gate)

Built end-to-end with the three-stage pipeline (`Stage 0` architecture & flow graph → `Stage A` monochrome greybox → `Stage B` painted game art, sculpted diegetic chrome, seamless carved stone rail & perceptual QA):

![Ironcrown Oath 4-screen showcase: Home Keep, Hero Armory, Grimoire, and Battle HUD](docs/images/showcase-4screens.jpg)

Comparing **Stage A monochrome greybox** (verified geometry & area budgets) and **before (`v6.0` boxed AI web-app layout)** against **painted game-art-craft** (full-bleed painted worlds, hanging heraldic pennant dropdown, single focal point per screen, intact sculpted rims, curved armory arc, and circular hammered-gold End-Turn coin):

![Pipeline progression from Stage A greybox and v6.0 boxed AI UI to painted game art](docs/images/pipeline-progression.jpg)

### 6. Procedural Seamless Textures & Sculpted 9-Slice Chrome Baker (`scripts/bake_ui_textures.py --chrome`)

Pure Python + Pillow toroidal fBm texture & supersampled RGBA sprite baker—emitting **32 seamlessly-tileable surface textures** across 8 themes (including `hextech-brass` and `cyberpunk-noir`) plus **40 transparent sculpted 9-slice frames, crested buttons, diamond/hex/octagonal medallions, notched gauge housings, and filigree dividers** with exact `sliceInsets` in `manifest.json`:

| Sculpted 9-Slice RGBA Chrome Sprites (Frames, Crests, Medallions, Gauges) | Seamless Toroidal-fBm Surface Textures (2×2 Tiled Seam Proof) |
|---|---|
| ![Sculpted 9-slice architectural chrome sprite sheet across themes: panel frames, crested buttons, medallions, gauge housings and dividers](docs/images/sculpted-chrome-sheet.jpg) | ![Procedural seamless UI texture presets tiled 2x2 across themes: stone, vellum, hammered and brushed metal, wood, tarot foil and sci-fi surfaces](docs/images/seamless-textures-sheet.jpg) |

### 7. Automated Perceptual & Color-Vision QA (`scripts/check_visual_a11y.py`)

Every screen is checked with 8 px blur squint testing, greyscale value-hierarchy spread, focal highlight concentration, and Machado color-vision deficiency simulation (`lumaSpread=133.0`, `squintContrast=76.0`, `cvdRetention=1.06`):

![Automated 5-panel perceptual QA contact sheet: Original, 8px Squint, Greyscale, Deuteranopia, and Tritanopia](docs/images/perceptual-qa-sheet.jpg)

## What is in it

- `SKILL.md` — a crisp, lean (**112 lines**) director's manual for the
  **Three-Stage From-Scratch Pipeline** (**Stage 0:** Core Loop → Screen
  Flow Graph, 4-Plane HUD & 60-30-10 Art Bible; **Stage A:** 100% Space
  Budget → Monochrome Greybox + W3C DTCG 2025.10 Handoff → Responsive &
  PC↔Mobile Topology Inversion → Geometry Gate; **Stage B:**
  De-Webification, Baked 9-Slice Chrome, Real Painted Art, Frame-Breaking
  Depth & Tactile Feel → Non-Regression Diff & Perceptual QA), three
  profiles (`greybox`, `prototype`, `ship`), **12 architectural laws**,
  and the checklist routing table.
- `checklists/` — **49 deduplicated pass/fail checklists (785 items)**
  by case: Stage 0 (`ui/architecture-flow`, `cross-cutting/art-bible-kit`),
  screens (`ui/greybox-gate`, `ui/hud`, `ui/menus`, `ui/shop-purchase`,
  etc.), components, gameplay moments, and cross-cutting concerns
  (including dedicated `cross-cutting/visual-craft` and `anti-slop`).
- `references/` — **35 topic files (675 rules)** with compact tables of
  contents, reasons, checks, wrong-to-right examples and citations
  (including `game-art-craft §1–§15`, `slop-tells §1–§30`,
  `genre-blueprints §1–§10`, `adaptive-responsive §1–§13`,
  `game-ui-architecture`, `hud-planes-cognition`, and `art-bible-assets`).
- `schemas/` — canonical machine-checkable JSON Schemas:
  - `schemas/screen_flow.schema.json` (Stage 0 Navigation Graph, Z-layer
    stack `L0–L6`, modal queue policy & 4-plane HUD allocation)
  - `schemas/geometry_gate.schema.json` (unified multi-engine Geometry
    Gate contract shared across Web, Godot 4, Unity, and Unreal)
  - `schemas/art_handoff.schema.json` (Stage A → Stage B Hero/budget,
    art-slot bounds, and W3C DTCG 2025.10 token manifest)
- `scripts/` — deterministic, security-linted creation & verification tools:
  - `init_game_ui.py` — **one-command from-scratch scaffolder** (`10`
    genres × `8` CVD-verified 60-30-10 style presets × `4` platforms;
    emits `screen_flow.json`, `art-handoff.json`, `ui_architecture.md`, a
    Gate-A-passing multi-screen `greybox.html`, and Godot/Unity tokens)
  - `check_flow_graph.py` — Stage 0 navigation graph validator (`launch ->
    play <= 2` taps, 0 unreachable/dead-end screens, guarded destructive
    edges, `<= 5` Day-1 hub tabs, `maxSimultaneousBlocking == 1`, Mermaid
    wireflow export)
  - `route_checklists.py` — deterministic checklist micro-router & token
    budget calculator (supports `--from-scratch` and `--stage 0|A|B` to
    keep per-stage context ultra-lean)
  - `check_contrast.py` — WCAG 2.1 + APCA Lc hex pair checker
  - `check_static.py` — static slop & De-Webification craft scanner
    (`--profile greybox|prototype|ship`, catching clipped-border buttons,
    cross-SVG gradient refs, native `<select>` / kebab buttons, pill-badge
    spam, and robotic `Active`/`Inactive` status badges)
  - `check_web_runtime.py` / `check_web_runtime.mjs` — Playwright 6-point
    Geometry Gate across all 4 `W/H` bands: all-sibling overlaps, text
    spill/clipping, off-screen controls, font floors, broken hidden-tab
    SVG fills, low-contrast buttons (with 9-slice `border-image` support),
    runtime De-Webification telemetry (`nativeSelects`, `pillBadgeCount`,
    `artMediaCount`), `--walk-screens` multi-tab & `--probe-triggers`
    modal walker, `--stress` (`1.45×` strings + `999,999` digits),
    `--zoom 200`, `--audit-focus`, `--audit-motion`, and `--report` JSON
  - `check_visual_a11y.py` — pure Python + Pillow perceptual QA gate:
    8 px blur squint-test + focal concentration (`focalHighlightPct`),
    greyscale value-hierarchy spread, Machado
    deuteranopia/protanopia/tritanopia CVD simulation, 5-panel contact
    sheets, and CIELAB ΔE palette separability
  - `export_tokens.py` — W3C DTCG 2025.10 handoff validator & exporter
    to `greybox-css`, `css`, `godot-tres`, `unity-uss`, and `unity-cs`
  - `bake_ui_textures.py` — **procedural seamless texture & sculpted
    9-slice chrome baker** (pure Python + Pillow toroidal fBm; `8` themes ×
    `4` tileable materials including `hextech-brass` & `cyberpunk-noir` +
    `--chrome` `40` transparent RGBA 9-slice frames, crested buttons,
    diamond/hex/octagonal medallions, gauge housings & dividers +
    `manifest.json` `sliceInsets` & optional CSS data-URI variables)
  - `check_stage_diff.py` — automated Stage A → Stage B Non-Regression
    Invariant gate (Hero area drift ≤ 3%, zero new defects, CTA ceilings)
  - `validate_gate_report.py` — universal multi-engine gate validator
  - `scripts/adapters/{godot,unity,unreal}/` — drop-in native Geometry
    Gate adapters emitting `geometry_gate.schema.json` (including a
    runnable UE5 Python/UMG adapter with `--self-test` CI verification)
- `examples/` — interactive wrong-vs-right gallery with live Stage A ↔
  Stage B & Squint/Greyscale/CVD simulator; open `examples/index.html`.
- `evals/` — seeded-bug perturbation benchmark (`16/16`), Playwright
  behavioral evals (`survivor`, `greybox-pipeline`), and 10-scenario
  100-point multi-model compliance harness (`evals/multi_model/`, with
  `--flow` Stage 0 and `--walk-screens` multi-tab scoring).
- `sources.md` — deduplicated index of every cited URL.

## Install

Package a clean, lightweight (<1 MB) skill folder or zip (validates
checklists, TOCs, orphans, and AST security lint automatically):

```bash
python3 tools/package_skill.py --zip
```

- **Claude Code:** copy `dist/game-polish/` (or `SKILL.md`, `LICENSE`,
  `checklists/`, `references/`, `scripts/`, `schemas/`, `examples/`,
  `sources.md`) to `~/.claude/skills/game-polish/`.
- **Agents CLI (`npx skills`):** install directly from this repository or
  from `dist/game-polish/`.
- **Cursor / Codex / Antigravity / other agents:** place the packaged
  folder in your workspace or skills directory and instruct the agent to
  read `SKILL.md` before any game UI or gameplay-feedback work.

## Maintain & Verify

```bash
python3 tools/build_checklists.py                         # rebuild checklists/ from docs/checklist-src/
python3 tools/sync_docs.py                                # sync reference TOCs and deduplicated sources.md
python3 tools/lint.py . --check-orphans --check-security  # format, spec, orphan & AST script-security lint
python3 -m unittest discover -s tools -p "test_*.py" -v   # 49 unit tests
python3 evals/perturbation/run_perturbation_eval.py       # 16/16 seeded-bug perturbation eval
python3 evals/behavioral/run_survivor_eval.py             # 26/26 Survivor.io Playwright eval
python3 evals/behavioral/run_greybox_pipeline_eval.py     # 15/15 Greybox-First Playwright eval
```

Research notes live in `docs/research/`, and A/B + multi-model evaluation
harnesses live in `docs/tests/` and `evals/`. (The 200-PNG historical
Match-3 screenshot archive is kept on the `archive/test-shots` branch so
`master` stays lightweight.)

## License

MIT — see [`LICENSE`](LICENSE).
