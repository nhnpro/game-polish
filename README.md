# game-polish (v7.5)

An open [Agent Skills](https://agentskills.io)-compatible skill for AI
coding agents. It takes agents **from a blank page to shippable game
UI/UX and gameplay feedback**: Stage 0 multi-screen information
architecture, navigation flow graphs, 4-plane HUD allocation, 60-30-10
art bibles, unified Style Anchors, reusable component kits and 8 genre
blueprints; Stage A monochrome greyboxing, 100% screen-area budgets and
4-band aspect-ratio geometry gates; Stage B real painted game art,
full-bleed world framing, sculpted diegetic chrome, multi-plane fake-3D
cards, tactile puzzle/brawler/hero-shooter/roguelike controls and
perceptual/CVD QA.

Core rules are 100% engine-agnostic (measurements, ratios, timings and
behaviours valid in any engine or framework), paired with unified
schemas, a **from-scratch project scaffolder**, and drop-in native
Geometry Gate adapters for **Web**, **Godot 4**, **Unity 6/7**, and
**Unreal Engine 5**.

## Showcase

### 4-Screen Medieval Portrait RPG Card Battle (`v7.2` · `100/100` Ship Gate)

Built end-to-end with the three-stage pipeline (`Stage 0` architecture & flow graph → `Stage A` monochrome greybox → `Stage B` painted game art, sculpted diegetic chrome, seamless carved stone rail & perceptual QA):

![Ironcrown Oath 4-screen showcase: Home Keep, Hero Armory, Grimoire, and Battle HUD](docs/images/showcase-4screens.jpg)

### From Greybox & Generic AI Clipart to Handcrafted Game Art

Comparing **Stage A monochrome greybox** (verified geometry & area budgets) and **before (`v6.0` boxed AI web-app layout)** against **`v7.2` game-art-craft** (full-bleed painted worlds, hanging heraldic pennant dropdown, single focal point per screen, intact sculpted rims, curved armory arc, and circular hammered-gold End-Turn coin):

![Pipeline progression from Stage A greybox and v6.0 boxed AI UI to v7.2 painted game art](docs/images/pipeline-progression.jpg)

### Automated Perceptual & Color-Vision QA (`scripts/check_visual_a11y.py`)

Every screen is checked with 8 px blur squint testing, greyscale value-hierarchy spread, and Machado color-vision deficiency simulation (`lumaSpread=133.0`, `squintContrast=76.0`, `cvdRetention=1.06`):

![Automated 5-panel perceptual QA contact sheet: Original, 8px Squint, Greyscale, Deuteranopia, and Tritanopia](docs/images/perceptual-qa-sheet.jpg)

## What is in it

- `SKILL.md` — the **Three-Stage From-Scratch Pipeline** (**Stage 0:**
  Core Loop → Screen Flow Graph, 4-Plane HUD & 60-30-10 Art Bible /
  Style Anchor / Component Kit; **Stage A:** Triage → 100% Space Budget →
  Monochrome Greybox + W3C DTCG 2025.10 Handoff → Responsive Relayout →
  Geometry Gate; **Stage B:** Real Painted Game Art, Full-Bleed World
  Composition, Sculpted Chrome & Tactile Pass → Non-Regression Diff,
  Perceptual Visual QA & Honest Report), three profiles (`greybox`,
  `prototype`, `ship`), 18 non-negotiables, and the routing table.
- `checklists/` — **49 deduplicated pass/fail checklists (776 items)**
  by case: Stage 0 (`ui/architecture-flow`, `cross-cutting/art-bible-kit`),
  screens (`ui/greybox-gate`, `ui/hud`, `ui/menus`, `ui/shop-purchase`,
  etc.), components, gameplay moments, and cross-cutting concerns
  (including dedicated `cross-cutting/visual-craft` and `anti-slop`).
- `references/` — **35 topic files (666 rules)** with compact tables of
  contents, reasons, checks, wrong-to-right examples and citations
  (including `game-art-craft`, `game-ui-architecture`,
  `hud-planes-cognition`, `art-bible-assets`, and `genre-blueprints`).
- `schemas/` — canonical machine-checkable JSON Schemas:
  - `schemas/screen_flow.schema.json` (Stage 0 Navigation Graph, Z-layer
    stack `L0–L6`, modal queue policy & 4-plane HUD allocation)
  - `schemas/geometry_gate.schema.json` (unified multi-engine Geometry
    Gate contract shared across Web, Godot 4, Unity, and Unreal)
  - `schemas/art_handoff.schema.json` (Stage A → Stage B Hero/budget,
    art-slot bounds, and W3C DTCG 2025.10 token manifest)
- `scripts/` — deterministic, security-linted creation & verification tools:
  - `init_game_ui.py` — **one-command from-scratch scaffolder** (8 genres
    × 6 CVD-verified 60-30-10 style presets × 4 platforms; emits
    `screen_flow.json`, `art-handoff.json`, `ui_architecture.md`, a
    Gate-A-passing multi-screen `greybox.html`, and Godot/Unity tokens)
  - `check_flow_graph.py` — Stage 0 navigation graph validator (`launch ->
    play <= 2` taps, 0 unreachable/dead-end screens, guarded destructive
    edges, `<= 5` Day-1 hub tabs, `maxSimultaneousBlocking == 1`, Mermaid
    wireflow export)
  - `route_checklists.py` — deterministic checklist micro-router & token
    budget calculator (supports `--from-scratch` and `--stage 0|A|B` to
    keep per-stage context ultra-lean)
  - `check_contrast.py` — WCAG 2.1 + APCA Lc hex pair checker
  - `check_static.py` — static slop & structural craft scanner
    (`--profile greybox|prototype|ship`, including clipped-border button
    and cross-SVG gradient fill checks)
  - `check_web_runtime.py` / `check_web_runtime.mjs` — Playwright 6-point
    Geometry Gate across all 4 `W/H` bands: all-sibling overlaps, text
    spill/clipping, off-screen controls, font floors, broken hidden-tab
    SVG fills & low-contrast dark-on-dark buttons, `--walk-screens`
    multi-tab & `--probe-triggers` modal walker, `--stress` (`1.45×`
    strings + `999,999` digits), `--zoom 200`, `--audit-focus`,
    `--audit-motion`, and `--report` JSON envelope
  - `check_visual_a11y.py` — pure Python + Pillow perceptual QA gate:
    8 px blur squint-test + focal concentration (`focalHighlightPct`),
    greyscale value-hierarchy spread, Machado
    deuteranopia/protanopia/tritanopia CVD simulation, 5-panel contact
    sheets, and CIELAB ΔE palette separability
  - `export_tokens.py` — W3C DTCG 2025.10 handoff validator & exporter
    to `greybox-css`, `css`, `godot-tres`, `unity-uss`, and `unity-cs`
  - `bake_ui_textures.py` — **procedural seamless UI texture baker**
    (pure Python + Pillow toroidal fBm; 6 themes × 4 coordinated materials
    = 24 tileable stone, vellum, hammered/brushed metal, wood, tarot foil
    & sci-fi surface textures + engine-agnostic `manifest.json` & optional
    CSS data-URI variables)
  - `check_stage_diff.py` — automated Stage A → Stage B Non-Regression
    Invariant gate (Hero area drift ≤ 3%, zero new defects, CTA ceilings)
  - `validate_gate_report.py` — universal multi-engine gate validator
  - `scripts/adapters/{godot,unity,unreal}/` — drop-in native Geometry
    Gate adapters emitting `geometry_gate.schema.json` (including a
    runnable UE5 Python/UMG adapter with `--self-test` CI verification)
- `examples/` — interactive wrong-vs-right gallery with live Stage A ↔
  Stage B & Squint/Greyscale/CVD simulator; open `examples/index.html`.
- `evals/` — seeded-bug perturbation benchmark, Playwright behavioral
  evals (`survivor`, `greybox-pipeline`), and 10-scenario 100-point
  multi-model compliance harness (`evals/multi_model/`, with `--flow`
  Stage 0 and `--walk-screens` multi-tab scoring).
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
python3 -m unittest discover -s tools -p "test_*.py" -v   # 46 unit tests
python3 evals/perturbation/run_perturbation_eval.py       # 13/13 seeded-bug perturbation eval
python3 evals/behavioral/run_survivor_eval.py             # 26/26 Survivor.io Playwright eval
python3 evals/behavioral/run_greybox_pipeline_eval.py     # 15/15 Greybox-First Playwright eval
```

Research notes live in `docs/research/`, and A/B + multi-model evaluation
harnesses live in `docs/tests/` and `evals/`. (The 200-PNG historical
Match-3 screenshot archive is kept on the `archive/test-shots` branch so
`master` stays lightweight.)

## License

MIT — see [`LICENSE`](LICENSE).
