# Pressure test results (Task 9)

Same brief for all four runs: "a mobile action game prototype: HUD with
health, coins and a countdown timer; an attack button that hits an
enemy; a shop popup; a level-complete screen." Fresh agents, no shared
context. With-skill agents were told only to read `SKILL.md` and follow
it.

## Static scan (identical checks per medium)

`score_html.py` and `score_engine.py` look for the presence of 24
techniques in the code. Presence is not proof of quality; absence is a
reliable fail. Every FAIL left by the scanner was then checked by hand.

| Build | Scanner | After manual check |
|---|---:|---:|
| Web, no skill | 12/24 | 12/24 |
| Web, with skill | 23/24 | 24/24 (damage numbers exist as `popN`) |
| Engine project, no skill | 9/24 | 9/24 |
| Engine project, with skill | 24/24 | 24/24 |

The baselines failed: visible or default focus, modal focus trap,
reasons on disabled buttons, reduced motion, shake/flash settings,
hit-stop, particles, health ghost, sound, emoji as icons (web), and
fixed-width digits, double-press guard, knockback, state-before-
animation (engine).

## Behaviour of the with-skill agents

- Both opened only the checklists matching their cases plus the
  always-on ones, and read reference sections by number, not whole
  files. Neither opened `docs/` or `examples/`.
- Both wrote a declare brief, audited every item, and fixed what they
  found: 6 fixes (engine) and 18 (web), including a contrast failure,
  a double-press landing on the wrong button, text overflow at 320 px,
  and hit flash too long.
- Both reported `[look]` items as "not verified — needs a human look"
  and kept unfixed failures visible as fails with reasons, rather than
  marking them pass.
- Neither invented a pass for things it could not run (no Godot; no
  real device, gamepad or sound).

## What the tests showed about the skill

- Pass condition met: with-skill builds fail far fewer applicable
  `[value]` items than the baselines in both mediums.
- Common open fails across both with-skill runs: 200% text scaling,
  control remapping, colour-blind options. These are large features
  for a prototype; agents reported them honestly instead of skipping.
- The web agent drove a shared browser tab without asking. Not a skill
  issue, but the demo brief now tells agents to use their own
  headless browser.
