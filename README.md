# game-polish (v4.1)

An open [Agent Skills](https://agentskills.io)-compatible skill for AI
coding agents. It makes agents build game UI and gameplay feedback with
the care of a senior game UI/UX designer and UI artist: greybox geometry
first, 100% screen-area budgets, 4-band aspect-ratio redistribution,
counters that never jitter, nothing overlapping, every state designed,
focus always reachable, CVD-safe palettes, multi-plane fake-3D card
parallax, and every hit felt.

Core rules are 100% engine-agnostic (measurements, ratios, timings and
behaviours valid in any engine or framework), paired with a unified
multi-engine Geometry Gate schema and drop-in adapters for **Web**,
**Godot 4**, **Unity 6/7**, and **Unreal Engine 5**.

## What is in it

- `SKILL.md` — the **Two-Stage Greybox-First Pipeline** (Stage A: Frame
  & Triage → 100% Space Budget & Blueprint → Monochrome Greybox + W3C
  DTCG 2025.10 Art-Slot Handoff → Responsive Relayout → Geometry Gate;
  Stage B: Art & Tactile Pass → Non-Regression Diff, Perceptual Visual
  QA & Honest Report), three profiles (`greybox`, `prototype`, `ship`),
  17 non-negotiables, and the routing table.
- `checklists/` — **46 deduplicated pass/fail checklists (722 items)**
  by case: screens (`ui/greybox-gate`, `ui/hud`, `ui/menus`, `ui/shop-purchase`,
  etc.), components, gameplay moments, and cross-cutting concerns
  (**100% screen-area budgets, game-card anatomy & wide-screen side-orbit
  HUDs**, **auto-responsive compaction**, **tactile real-feel UI physics
  & multi-plane 3D card parallax**, **perceptual visual & CVD QA**,
  audio feedback, multiplayer/network UI, and handheld/console
  certification).
- `references/` — **30 topic files (615 rules)** with compact tables of
  contents, reasons, checks, wrong-to-right examples and citations.
- `schemas/` — canonical machine-checkable JSON Schemas:
  - `schemas/geometry_gate.schema.json` (unified v4.0 gate contract
    shared across Web, Godot 4, Unity, and Unreal)
  - `schemas/art_handoff.schema.json` (Stage A → Stage B Hero/budget,
    art-slot bounds, and W3C DTCG 2025.10 token manifest)
- `scripts/` — deterministic, security-linted verification & handoff tools:
  - `route_checklists.py` — deterministic checklist micro-router & token
    budget calculator (prevents fast/small models from skipping Stage A
    or over-loading checklists)
  - `check_contrast.py` — WCAG 2.1 + APCA Lc hex pair checker
  - `check_static.py` — static slop & structural craft scanner
    (`--profile greybox|prototype|ship`)
  - `check_web_runtime.py` / `check_web_runtime.mjs` — Playwright 6-point
    Geometry Gate across all 4 `W/H` bands: all-sibling overlaps, text
    spill/clipping, off-screen controls, font floors, `--stress` (`1.45×`
    strings + `999,999` digits), `--zoom 200` (WCAG 200% text scale),
    `--audit-focus` (focus-graph, trap & WCAG 2.2 focus-not-obscured),
    `--audit-motion` (CLS & rAF timing), and `--report` JSON envelope
  - `check_visual_a11y.py` — pure Python + Pillow perceptual QA gate:
    8 px blur squint-test, greyscale value-hierarchy spread, Machado
    deuteranopia/protanopia/tritanopia CVD simulation, 5-panel contact
    sheets, and CIELAB ΔE palette separability
  - `export_tokens.py` — W3C DTCG 2025.10 handoff validator & exporter
    to `greybox-css`, `css`, `godot-tres`, `unity-uss`, and `unity-cs`
  - `check_stage_diff.py` — automated Stage A → Stage B Non-Regression
    Invariant gate (Hero area drift ≤ 3%, zero new defects, CTA ceilings)
  - `validate_gate_report.py` — universal multi-engine gate validator
  - `scripts/adapters/{godot,unity,unreal}/` — drop-in native Geometry
    Gate adapters emitting `geometry_gate.schema.json`
- `examples/` — interactive wrong-vs-right gallery with live Stage A ↔
  Stage B & Squint/Greyscale/CVD simulator; open `examples/index.html`.
- `evals/` — seeded-bug perturbation benchmark, Playwright behavioral
  evals (`survivor`, `greybox-pipeline`), and 6-scenario 100-point
  multi-model compliance harness (`evals/multi_model/`).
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
python3 -m unittest discover -s tools -p "test_*.py" -v   # 35 unit tests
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
