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

2. **Web Runtime Geometry Gate & Behavioral Evals (`scripts/check_web_runtime.py`, `scripts/check_web_runtime.mjs`, `evals/behavioral/`)**
   - Playwright Geometry Gate sweeping all four width-to-height aspect-ratio
     bands (`320×568`, `390×844`, `844×390`, `768×1024`, `1440×900`, `1920×820`
     ultrawide) checking console/page errors, horizontal overflow, **all-sibling
     overlaps** (interactive controls + leaf text/labels/toasts), **text spill /
     clipping**, **off-screen interactive controls**, minimum rendered font size,
     layout shift (`y` delta) on pointer → keyboard `Tab`, live screen-budget
     metrics (`chromePct`, `--hero` `heroPct`, `maxBtnW`), and optional
     `--stress` mode (`1.45×` strings + `999,999` digits).
   - `evals/behavioral/run_survivor_eval.py` runs 26 end-to-end assertions
     against the Survivor.io pressure test (`docs/tests/survivor/index.html`):
     static + WCAG/APCA contrast, 6-viewport matrix, 320 px Stage-2 icon-only
     compaction, 844×390 landscape thumb-rail morphing, tablet/desktop 2-pane
     master-detail, 1440×900 & 1920×820 62/38 horizontal redistribution + CTA
     width cap (`<= 440 px`), portrait bottom-sheet presentation, gliding tab
     pill, rapid double-tap buy guard, locked-action micro-shake, stale-toast
     dismissal, live combat + Dash cooldown wipe, safe Pause/Retreat focus, and
     3-up Level-Up Skill Choice game-card zone alignment (`<= 2 px` rail drift,
     multi-colour icons, zero SaaS rarity-pill soup).

   - `evals/behavioral/run_greybox_pipeline_eval.py` runs 15 end-to-end
     assertions proving the v3.0 Two-Stage Greybox-First workflow on *Aether
     Bastion* (`docs/tests/greybox-pipeline/greybox.html` → `index.html`):
     Stage A `--profile greybox` static check, Stage B `--profile ship` +
     WCAG/APCA contrast, 6-viewport Geometry Gate (normal + `--stress`) on both
     stages, the **Stage B Non-Regression Invariant** (`heroPct` and `maxBtnW`
     matching locked Stage A bounds), 3-up Relic Draft card rail alignment,
     empty-state & error-state recovery, double-tap buy guard, and locked
     micro-shake.

   ```bash
   python3 scripts/check_web_runtime.py docs/tests/survivor/index.html --hero "#hero-stage" --stress
   python3 evals/behavioral/run_survivor_eval.py
   python3 evals/behavioral/run_greybox_pipeline_eval.py
   ```

3. **Multi-Model Compliance & 100-Point Automated Scorer (`evals/multi_model/`)**
   - Six standardized blind scenarios (`evals/multi_model/scenarios.json`) test
     both frontier and fast/economical models across `prototype` and `ship`
     profiles.
   - `evals/multi_model/score_submission.py` scores any submission on a
     deterministic 100-point rubric: Static Audit (20), 6-Viewport `--stress`
     Geometry Gate (30), Focus-Graph & Motion CLS Telemetry (15), Perceptual
     Squint/Greyscale/CVD QA (15), Stage A → Stage B Non-Regression Diff (10),
     and W3C DTCG 2025.10 Art-Handoff Validation (10).
   - Historical A/B baseline vs with-skill builds (HTML + Godot) and the five
     hand-played Match-3 runs are documented in [`docs/tests/results.md`](../docs/tests/results.md)
     and [`docs/tests/match3-judging.md`](../docs/tests/match3-judging.md).

   ```bash
   python3 evals/multi_model/score_submission.py docs/tests/greybox-pipeline/index.html \
     --hero "#hero-stage" --greybox docs/tests/greybox-pipeline/greybox.html \
     --handoff docs/tests/greybox-pipeline/art-handoff.json --profile prototype
   ```

