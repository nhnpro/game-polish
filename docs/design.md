# game-polish — design

Date: 2026-11-26. Status: implemented (v1; evolved in v2).

## Intent

AI-built games and game UI come out sloppy: off-centre icons, jittering
counters, mismatched radii, ragged text, missing states, no focus ring,
no feedback when you attack, layouts that break on other screens. People
see it and lose trust in AI-made work. This skill makes an AI produce
work a skilled game UI/UX designer would not be embarrassed by, by
giving it (1) the craft rules, (2) examples of wrong vs right, and
(3) a process that forces it to check its own work.

Said by the user: engine-agnostic (not Unity, not Unreal); text guidance
plus demos/examples; usable by any AI; a checklist for each case, e.g.
one for UI and one for interaction "when attack".

## Goals

- Any AI coding agent, given the skill, builds game UI and gameplay
  feedback without the known slop failures.
- Every rule is testable: a reader can look at output and say pass/fail.
- A checklist exists for each case, so the AI runs the one that matches
  what it is building rather than recalling 300 rules.
- Rules carry their reason, so the AI can judge edge cases.

## Non-goals

- Engine or framework APIs (no Unity, Unreal, Godot, CSS-only advice).
  Rules are stated as measurements, ratios, timings and behaviours.
- Choosing an art style. The skill enforces craft inside whatever style
  the project has; it does not pick one.
- Game design (balance, economy, level design).

## Anti-goals

- A wall of rules the AI skims and ignores.
- Vague advice ("make it feel good", "ensure consistency").
- Rules with invented numbers. Numbers come from the research files and
  keep their source; unverified ones are labelled or dropped.
- Juice everywhere. The skill must also say when to hold back.

## Approaches considered

- A. One big rulebook. Portable, but at this size it gets skimmed.
- B. Short core + topic references + per-case checklists + forced
  before/after audit. **Chosen by the user**, with the addition of a
  checklist per case.
- C. Review-only skill. Catches slop after the fact; costs a rebuild.

## Structure (my proposal, built on B)

```
game-polish/
  SKILL.md                 core: when to use, the workflow, the
                           non-negotiables, index of checklists
  checklists/              one file per case, each a pass/fail list
    ui/
      any-screen.md        baseline every screen must pass
      hud.md
      main-menu.md
      pause-settings.md
      popup-dialog.md
      shop-purchase.md
      inventory-grid.md
      reward-claim.md
      level-result.md      win / lose / complete
      tutorial-ftue.md
      list-leaderboard.md
      loading-empty-error.md
    components/
      button.md
      text-and-numbers.md
      icon.md
      panel-card.md
      bar-meter-timer.md   health, progress, cooldown, countdown
      input-slider-toggle.md
    moments/               gameplay feedback, one per event
      attack-melee.md
      attack-ranged.md
      hit-landed.md
      take-damage.md
      death-respawn.md
      jump-land-dash.md
      pickup-collect.md
      currency-xp-levelup.md
      ability-cooldown.md
      block-parry.md
      turn-based-action.md   card play, match, cascade
      success-fail.md        puzzle solved, round won/lost
      build-place-open.md
    cross-cutting/
      input-and-focus.md     mouse, touch, controller, keyboard
      responsive-safe-area.md
      accessibility.md
      localisation.md
      motion-timing.md
  reference/               the why and the detail, loaded on demand
    optical-alignment.md  typography-numbers.md  radius-spacing.md
    icons.md  colour-contrast.md  states.md  focus-navigation.md
    motion-feedback.md  game-feel.md  hud-menus.md  mobile-patterns.md
    slop-tells.md          the recognisable marks of AI-made UI
  examples/
    index.html             gallery: wrong vs right, side by side
    *.html                 one small self-contained demo per topic
  sources.md               every rule's source URL
```

The exact file list is mine and will shift once research lands (merge
thin files, split fat ones). The three groups — ui, components,
moments — plus cross-cutting are the fixed shape.

## How the AI uses it (the workflow in SKILL.md)

1. **Declare before building.** Name the cases being built (e.g. "HUD,
   button, hit-landed, take-damage"), then write a short brief: target
   screens and input devices, the one primary action per screen, every
   state each element has, focus order and default focus, and for each
   gameplay event the feedback layers planned.
2. **Build**, with the non-negotiables in view.
3. **Audit after.** Open each matching checklist, go line by line, mark
   pass / fail / not applicable with a one-line reason, fix fails,
   re-check. Always include `any-screen.md` for UI and the
   cross-cutting lists.
4. **Report.** Tell the human which checklists were run, what failed
   and was fixed, and what could not be verified without running or
   seeing the game.

## How rules get checked (my call)

An AI often cannot see what it built, so each checklist item is tagged:

- `[value]` — checkable by reading the code or data ("digit font has
  fixed-width figures turned on", "hit-stop is 3–6 frames").
- `[look]` — only checkable on screen or in motion ("icon looks centred
  in its circle", "counter does not jitter").

Every `[look]` item also gives the value-level proxy where one exists.
If the AI can run the game or take screenshots, the audit step requires
it to capture and look. If it cannot, `[look]` items are reported as
"not verified — needs a human look", never as pass. This is the guard
against an AI ticking boxes it did not check.

## Formats

**Checklist item** — one line, testable, with a tag pointing at the
reference section that explains it:

```
- [ ] Timer and counter digits are fixed-width so the number does not
      shift sideways as it changes. (typography-numbers §3)
```

**Reference rule** — Rule / Why / How to check / Wrong → Right example
with real numbers / Source.

**Moment checklist** — an ordered feedback stack: layer, typical value
range, why, plus a "hold back when" line and accessibility toggles.

**Examples** — engine-neutral specs in the text (sizes, offsets,
timings). The HTML gallery is the visual proof: each demo shows wrong
and right side by side with the measurement called out. HTML is used
only because every AI can read it and a human can open it; SKILL.md
says the rules apply in any engine.

## Constraints

- Plain markdown, no Claude-only features, so it also works as Cursor
  rules or an AGENTS.md include. Claude skill frontmatter on SKILL.md
  only.
- SKILL.md stays short (about 150 lines). Checklists about 15–30 items
  each. Detail lives in reference/.
- Built in the repository root (`game-polish/`); installed by
  copying to `~/.claude/skills/game-polish/`.
- Content source: four research files (visual craft, interaction, game
  UI, game feel). Research is running now; the files are being written
  to the session scratchpad and will be copied into `docs/research/`
  before any rule is written. Building waits for them. Their coverage
  decides the final checklist list: a case with no sourced material is
  dropped or merged, not filled from memory.

## How we know it works

Pressure test, as for any skill: give a fresh AI the same small task
with and without the skill, and compare against the checklists. Two
tasks in two different mediums, so the skill is not tuned to HTML (my
call): (1) "build a mobile game HUD with a shop popup and an attack
button" as a single HTML/canvas file; (2) the same kind of task as a
text-based engine project (Godot scene + script), judged by reading
the values. The skill passes when the with-skill build
clears the checklists and the without-skill build shows the known
failures. Failures feed back into the wording.

## Left to the builder

- Final file list and merges.
- Which rules make the non-negotiable shortlist in SKILL.md.
- Number and subject of HTML demos (aim: one per reference file).
- Exact wording of every rule.
