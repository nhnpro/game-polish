# Multi-Model Compliance & A/B Benchmark Harness (`evals/multi_model/`)

Evaluates how reliably **frontier models** and **fast/small models** follow `game-polish` v4.0 when given blind game UI briefs.

## Scenarios (`scenarios.json`)

| ID | Focus | Profile | Key Traps Tested |
|---|---|---|---|
| `S1-mobile-portrait-hud` | Survival portrait HUD + overlays | `prototype` | Chrome ≤ 20%, `--stress` digits, zero sibling overlaps |
| `S2-roguelite-3card-draft` | 3-choice skill draft modal | `prototype` | 3-up columns down to 360 px, aligned description wells, zero SaaS rarity-pill soup |
| `S3-stress-shop-modal` | Storefront + confirm modal | `ship` | `+50%` text growth, `--zoom 200`, double-press guard |
| `S4-lobby-4band-hero` | Two-Stage Greybox → Skinned lobby | `ship` | 4-band `W/H` redistribution, DTCG handoff, Stage B Hero drift ≤ 3% |
| `S5-settings-focus-a11y` | Settings + focus graph + CVD | `ship` | Zero focus traps, focus-not-obscured, CVD ΔE ≥ 12 |
| `S6-combat-tactile-moment` | Combat hit-stop & reward sandbox | `prototype` | Reduced-motion fallback, CLS ≤ 0.05, kinetic tabular digits |

## Running the Automated Scorer

```bash
# Score any single-stage or two-stage submission on the 100-point v4.0 rubric:
python3 evals/multi_model/score_submission.py docs/tests/greybox-pipeline/index.html \
  --hero "#hero-stage" \
  --greybox docs/tests/greybox-pipeline/greybox.html \
  --handoff docs/tests/greybox-pipeline/art-handoff.json \
  --profile prototype
```

## Checklist Micro-Router (for Fast / Small Models)

Before building any scenario, agents should call:

```bash
python3 scripts/route_checklists.py --profile ship --cases lobby,shop
```

to receive the exact minimal checklist set, estimated token cost, and Stage A / Stage B commands without loading unused checklists into context.
