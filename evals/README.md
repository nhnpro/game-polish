# Evaluation Suite (`evals/`)

`game-polish` uses three complementary evaluation layers:

1. **Deterministic Perturbation Benchmark (`evals/perturbation/run_perturbation_eval.py`)**
   - Runs automatically in CI on every push and PR.
   - Verifies zero false positives on a clean baseline HTML game, then injects
     10 isolated polish regressions (emoji icons, placeholder copy, default
     indigo slop, pure `#000` background, missing tabular digits, missing focus
     ring, missing pressed state, missing double-press guard, missing reduced
     motion, missing safe-area insets) plus low-contrast token pairs to confirm
     100% recall by `scripts/check_static.py` and `scripts/check_contrast.py`.

   ```bash
   python3 evals/perturbation/run_perturbation_eval.py
   ```

2. **Web Runtime & Behavioral Evals (`scripts/check_web_runtime.py`, `scripts/check_web_runtime.mjs`, `evals/behavioral/`)**
   - Playwright sweep across the 5-point adaptive matrix (`320×568`, `390×844`,
     `844×390`, `768×1024`, `1440×900`) checking console/page errors,
     horizontal overflow, interactive element bounding-box overlap, minimum
     rendered font size, and layout shift (`y` delta) when switching between
     pointer and keyboard (`Tab`) input.
   - `evals/behavioral/run_survivor_eval.py` runs 22 end-to-end assertions
     against the v2.1 Survivor.io pressure test (`docs/tests/survivor/index.html`):
     static + WCAG/APCA contrast, 6-viewport matrix, 320 px Stage-2 icon-only
     compaction, 844×390 landscape thumb-rail morphing, tablet/desktop 2-pane
     master-detail, portrait bottom-sheet presentation, gliding tab pill, rapid
     double-tap buy guard, locked-action micro-shake, stale-toast dismissal on
     modal/combat transitions, live combat loop + Dash cooldown wipe, and safe
     Pause/Retreat default focus.

   ```bash
   python3 scripts/check_web_runtime.py docs/tests/survivor/index.html
   python3 evals/behavioral/run_survivor_eval.py
   ```

3. **Agent A/B & Multi-Model Rubric (Manual / Scheduled Runs)**
   - Historical A/B baseline vs with-skill builds (HTML + Godot) and the five
     hand-played Match-3 runs are documented in [`docs/tests/results.md`](../docs/tests/results.md)
     and [`docs/tests/match3-judging.md`](../docs/tests/match3-judging.md).
   - When benchmarking new models or skill revisions, test **both** a frontier
     model and a fast/economical model on both `prototype` and `ship` profiles,
     recording:
     - **Static & Behavioral Pass Rate** (`scripts/check_static.py`,
       `scripts/check_contrast.py`, `scripts/check_web_runtime.mjs`, `docs/tests/score_engine.py`)
     - **Perturbation Detection Recall** (seeded bugs caught & fixed)
     - **False-Pass Rate on `[look]` Items** (must be **0%** when the agent
       cannot capture/inspect screenshots or play the build)
     - **Audit Token Cost & Wall-Clock Time**
