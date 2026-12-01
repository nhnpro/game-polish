# Aether Bastion — `game-polish` v3.0 Greybox-First Pipeline Pressure Test

End-to-end validation of the **v3.0 Two-Stage Greybox-First Workflow** ([`SKILL.md`](../../../SKILL.md), [`references/greybox-workflow.md`](../../../references/greybox-workflow.md), [`references/screen-budget-proportion.md`](../../../references/screen-budget-proportion.md)) on a fresh mobile tactical squad RPG (**Aether Bastion**), delivering both:
- **Stage A Monochrome Greybox:** [`greybox.html`](greybox.html) (5-value neutral wireframe skeleton, decoupled art slots, zero gradients/shadows/particles, verified through Gate A including `--stress`)
- **Stage B Skinned Build:** [`index.html`](index.html) (obsidian-and-amber world direction, colour-coded 3-up Relic Choice game cards, spring tactile feel, verified under the Stage B Non-Regression Invariant)

---

## Stage A — Frame, Triage, 100% Budget & Greybox Gate

- **Profile & Platform:** `ship` · Mobile-First default (`390 × 844` portrait), expanding cleanly across all 4 `W/H` bands (`320×568`, `390×844`, `844×390`, `768×1024`, `1440×900`, `1920×820`).
- **Empty-Screen Triage:**
  - *Tier 1 (Always Visible):* Rank, Gold, Campaign Hero Stage, single primary `DEPLOY SQUAD` CTA, 4-tab navigation.
  - *Tier 2 (Compactable):* Action Points (`AP 18/20` hides at `<= 420 px`), secondary nav labels & redundant `RK`/`GOLD` text beside icons (collapse at `<= 360 px`).
  - *Tier 3 (Deferred / Cut):* Promotional news banners, duplicate subtitles, inline unit lore (deferred to 2-pane inspector / portrait bottom sheet).
- **100% Space Budget & 4-Band `W/H` Redistribution:**
  - Tall Portrait (`< 0.75`): Top status `~10%` · Hero Stage `50–65%` · CTA/Nav `~22%` · Breathing `~10%`.
  - Tablet (`0.75–1.25`): Hero Stage `~72%` · Capped CTA (`420 px`) · 2-pane Roster/Shop.
  - Desktop Landscape (`1.25–1.9`): `62/38` asymmetric horizontal split (Hero left, tight centered Command panel right, `322 px` capped CTA).
  - Short Landscape (`> 1.9`, `H <= 480`): Slim `66 px` left thumb rail + side-by-side Hero & CTA.
  - Ultrawide (`21:9`, `1920 × 820`): Centered ergonomic `1280 px` frame over full-bleed backdrop.
- **Defects Caught & Fixed at Gate A (Before Writing Any Art):**
  1. `check_static.py --profile greybox` caught Unicode `★`/`☆` in greybox draft rank strips → replaced with drawn monochrome SVG star pips (`6/6 PASS`).
  2. `check_web_runtime.py --stress` caught a `390 × 844` text spill (`SPAN#p-gold x:138>126`, `SPAN#val-gold x:59>38`) when `999,999` stress digits collided with the `AP` pill → hid Tier-2 `AP` pill below `420 px`, bringing Stage A to **6/6 normal + 6/6 `--stress` PASS**.
  3. Visual `[look]` inspection of [`shots/stageA-greybox-draft-390x844.webp`](shots/stageA-greybox-draft-390x844.webp) caught `[ICON:aegis]` overflowing the `48 × 48` dashed slot → resized to `54 × 54` with two-line `ICON / id` text.

---

## Stage B — Art Skinning, Non-Regression Gate & Report

- **World Direction & Tactile Feel:** Obsidian Spire & Burnished Amber-Gold (`#141923` / `#263244` / `#f4b938` / `#3ce0c8`), single top-left light source, live ambient squad canvas, gliding spring tab pill, magnetic 3D card tilt, rolling gold counter + spark bursts, locked micro-shake, and open-overlay golden `RELIC CHOICE` 3-up game cards (emerald Passive vs gold Weapon header bands, chunky multi-colour SVGs, identical recessed grey description wells, 5-star rank strips).
- **Defect Caught & Fixed by Stage B `--stress` Non-Regression Gate (`greybox-workflow §10`):**
  - Adding `15 px` star & coin icons beside `RK` and `GOLD` in Stage B re-introduced a `320 × 568` stress-mode spill (`SPAN#p-gold x:146>135`) when `999,999` was injected → hid redundant `RK`/`GOLD` text words beside the unmistakable star/coin icons at `<= 360 px` (`adaptive-responsive §11`), restoring **6/6 normal + 6/6 `--stress` PASS**.

### Automated & Visual Verification Summary

| Check | Result |
|---|---|
| `scripts/check_static.py greybox.html --profile greybox` | **6/6 PASS** |
| `scripts/check_static.py index.html --profile ship` | **10/10 PASS** |
| `scripts/check_contrast.py` (5 Stage B semantic pairs) | **5/5 PASS** (`WCAG >= 4.5:1`, `APCA |Lc| >= 60`) |
| Stage A & Stage B 6-viewport Geometry Gate (normal + `--stress`) | **24/24 viewport sweeps PASS** (`overlaps=0`, `spills=0`, `offscreen=0`, `tabShift=0px`) |
| Stage B Non-Regression Invariant (`greybox.html` vs `index.html`) | **PASS** (`maxHeroDelta <= 0.9%`, `maxBtnDelta = 0 px`) |
| `evals/behavioral/run_greybox_pipeline_eval.py` | **15/15 PASS** (including 3-up Relic Draft `0 px` rail drift on `390 × 844`, empty-state & error-state recovery, double-tap buy guard, locked micro-shake) |

- **Visually inspected (`[look]`):** [`stageA-greybox-390x844.webp`](shots/stageA-greybox-390x844.webp), [`stageB-skinned-390x844.webp`](shots/stageB-skinned-390x844.webp), [`stageA-greybox-1440x900.webp`](shots/stageA-greybox-1440x900.webp), [`stageB-skinned-1440x900.webp`](shots/stageB-skinned-1440x900.webp), [`stageA-greybox-draft-390x844.webp`](shots/stageA-greybox-draft-390x844.webp), [`stageB-skinned-draft-390x844.webp`](shots/stageB-skinned-draft-390x844.webp).
- **Not verified — needs a human look:** Physical thumb reach comfort on a real phone touchscreen and subjective feel of spring curve pacing on 60/120 Hz mobile displays.
