# game-polish Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** An engine-agnostic skill that makes any AI build game UI and gameplay feedback without the known slop failures, via sourced rules, wrong/right examples, per-case checklists and a forced before/after audit.

**Architecture:** A short `SKILL.md` holds the workflow and non-negotiables and indexes the checklists. Checklists (ui / components / moments / cross-cutting) are one-line pass/fail items that point into `reference/` files, which carry the why, the numbers and the sources. A lint script enforces the format; pressure tests with fresh agents prove behaviour.

**Tech Stack:** Markdown; Python 3 standard library for `scripts/lint.py`; self-contained HTML/CSS/JS for examples (no build step, no CDN).

**Spec:** `docs/design.md`

## Global Constraints

- Root: `/Users/namnh/Desktop/Projects/game-polish/`. All paths below are relative to it.
- No engine or framework API names in `SKILL.md`, `checklists/`, `reference/` (banned words: Unity, Unreal, Godot, uGUI, TextMeshPro, UMG, CSS property names). Rules are measurements, ratios, timings, behaviours. `examples/` and `docs/` are exempt.
- No number without a source in `docs/research/`. A number the research marks "unverified" is either dropped or written with the word "unverified" beside it.
- A case with no sourced material is merged or dropped, never filled from memory.
- Plain markdown; only `SKILL.md` has YAML frontmatter (`name: game-polish`, `description:`).
- `SKILL.md` ≤ 170 lines. Each checklist 12–30 items.
- Checklist item format, exactly: `- [ ] [value|look] <testable statement>. (<reference-file-stem> §<n>)`
- Reference rule format: a `## §<n> <title>` heading followed by the labelled lines `**Rule:**`, `**Why:**`, `**Check:**`, `**Wrong → Right:**`, `**Source:**`.
- Moment checklists additionally end with `## Hold back when` and `## Player toggles` sections.
- Each task ends with `python3 scripts/lint.py` passing and a git commit.

## Review Focus

1. An AI that cannot see its output ticks `[look]` items as pass → SKILL.md audit step must say they are reported "not verified — needs a human look"; pressure test (Task 9) checks the report for it.
2. An AI building one small thing loads everything → SKILL.md must route: name the cases, open only those checklists plus `any-screen` and cross-cutting; Task 9 records which files the agent opened.
3. Juice applied everywhere → every moment checklist has a non-empty `## Hold back when`; lint enforces (Task 1).
4. A checklist pointer to a reference section that does not exist → lint resolves every `(stem §n)` (Task 1).
5. Rules that only make sense in HTML → Task 9's second test is a non-HTML project; a rule the agent could not apply there gets reworded.

---

### Task 1: Scaffold, research import, lint

**Files:**
- Create: `scripts/lint.py`, `scripts/test_lint.py`, `docs/research/{visual-craft,interaction,game-ui,game-feel}.md`, `.gitignore`

**Interfaces:**
- Produces: `python3 scripts/lint.py [root]` → exit 0 and prints `OK`, or exit 1 and one line per violation as `<path>:<line>: <code> <message>`. Codes: `ITEM-FORMAT`, `DEAD-REF`, `RULE-FIELDS`, `BANNED-WORD`, `SIZE`, `MOMENT-SECTIONS`, `FRONTMATTER`.

- [ ] **Step 1:** `git init`; copy the four research files from the session scratchpad (`research-visual-craft.md`, `research-interaction.md`, `research-game-ui.md`, `research-game-feel.md`) into `docs/research/` under the names above. If any is missing, stop: Task 2 onward depends on them.
- [ ] **Step 2:** Write `scripts/test_lint.py` (unittest, builds fixture trees in a temp dir) with one failing fixture per code above plus one clean fixture: item without tag → `ITEM-FORMAT`; `(nope §9)` → `DEAD-REF`; reference rule missing `**Source:**` → `RULE-FIELDS`; "Unity" in a checklist → `BANNED-WORD`; 31-item checklist and 171-line SKILL.md → `SIZE`; moment file with empty `## Hold back when` → `MOMENT-SECTIONS`; SKILL.md without `name:` → `FRONTMATTER`; clean tree → exit 0.
- [ ] **Step 3:** Run `python3 -m unittest scripts/test_lint.py` — expect failures (no lint.py).
- [ ] **Step 4:** Implement `scripts/lint.py` per the Interfaces block and Global Constraints.
- [ ] **Step 5:** Run the tests — expect all pass. Commit.

### Task 2: Coverage map and final file list

**Files:**
- Create: `docs/coverage.md`

**Interfaces:**
- Consumes: `docs/research/*.md`
- Produces: `docs/coverage.md` — the authoritative file list for Tasks 3–7. One table per group (reference, components, cross-cutting, ui, moments); columns: file, research sections feeding it, count of sourced rules, decision (keep / merge into X / drop). Plus a "non-negotiables shortlist" of 10–14 rules for SKILL.md, chosen by how often the research names them as an AI failure.

- [ ] **Step 1:** Read all four research files in full. Start from the file list in `docs/design.md` § Structure.
- [ ] **Step 2:** Fill the tables. Merge any checklist that would have fewer than 12 sourced items; split any reference file that would exceed ~40 rules.
- [ ] **Step 3:** Check: every design-doc file appears with a decision; every "keep" has ≥ 12 sourced items (checklists) or ≥ 8 (reference). Commit.

### Task 3: Reference files

**Files:**
- Create: `reference/*.md` as listed "keep" in `docs/coverage.md`; `sources.md`

**Interfaces:**
- Consumes: `docs/coverage.md`, `docs/research/*.md`
- Produces: stable section anchors `<stem> §<n>` that checklists cite. Once committed, section numbers do not change; new rules append.

- [ ] **Step 1:** Write each reference file in the Global Constraints rule format. `**Wrong → Right:**` gives real numbers (e.g. "play triangle centred by bounding box → shifted right by ~1/12 of its width"). `**Check:**` gives the value-level check and, where it differs, the on-screen check.
- [ ] **Step 2:** Write `reference/slop-tells.md`: the recognisable marks of AI-made game UI, each with what to do instead.
- [ ] **Step 3:** Write `sources.md`: every URL cited, grouped by reference file.
- [ ] **Step 4:** `python3 scripts/lint.py` → OK. Spot-check 10 random numbers against `docs/research/`. Commit.

### Task 4: Component and cross-cutting checklists

**Files:**
- Create: `checklists/components/*.md`, `checklists/cross-cutting/*.md` per `docs/coverage.md`

**Interfaces:**
- Consumes: `reference/` anchors from Task 3.

- [ ] **Step 1:** Write each checklist: a one-line "use when", then items in the exact item format, ordered by how often the failure occurs. Tag `[look]` only when no value-level check exists; otherwise `[value]`.
- [ ] **Step 2:** `python3 scripts/lint.py` → OK. Commit.

### Task 5: UI screen checklists

**Files:**
- Create: `checklists/ui/*.md` per `docs/coverage.md`; `checklists/ui/any-screen.md` is mandatory.

- [ ] **Step 1:** Write `any-screen.md` first: the baseline (one primary action, all states, default focus, safe area, text fits at +40% length, contrast, touch target size). Other screen checklists hold only what is specific to that screen and open with "Also run: any-screen, and the component checklists for what this screen contains."
- [ ] **Step 2:** Write the remaining screen checklists.
- [ ] **Step 3:** `python3 scripts/lint.py` → OK. Commit.

### Task 6: Gameplay moment checklists

**Files:**
- Create: `checklists/moments/*.md` per `docs/coverage.md`

- [ ] **Step 1:** Write each as an ordered feedback stack: items in time order from input to aftermath, each naming the layer (pose, motion, flash, particles, camera, sound, haptic, UI) and its value range. End with `## Hold back when` (genre, frequency of the event, readability) and `## Player toggles` (reduce shake, reduce flash, haptics off).
- [ ] **Step 2:** `python3 scripts/lint.py` → OK. Commit.

### Task 7: SKILL.md

**Files:**
- Create: `SKILL.md`, `README.md`

**Interfaces:**
- Consumes: all checklists and references; the non-negotiables shortlist in `docs/coverage.md`.

- [ ] **Step 1:** Write `SKILL.md`: frontmatter; when to use; the four-step workflow from `docs/design.md` § "How the AI uses it" (Declare → Build → Audit → Report) with the brief template and the report template written out; the `[value]`/`[look]` rule including the exact phrase "not verified — needs a human look"; the non-negotiables, one line each; an index table mapping "I am building…" to checklist files; one line stating the rules apply in any engine and examples are HTML only for readability.
- [ ] **Step 2:** Write `README.md`: what it is, install for Claude (copy to `~/.claude/skills/game-polish/`), use with other agents (point the agent at `SKILL.md`).
- [ ] **Step 3:** `python3 scripts/lint.py` → OK; `wc -l SKILL.md` ≤ 170. Commit.

### Task 8: HTML example gallery

**Files:**
- Create: `examples/index.html` and one `examples/<topic>.html` per reference file that has a visual wrong/right pair.

- [ ] **Step 1:** Each demo is one self-contained file: wrong and right side by side, the measurement labelled on the picture, the rule cited as `<stem> §<n>`. Motion demos have a replay button and respect reduced motion. No external requests.
- [ ] **Step 2:** `index.html` links every demo. Add an `examples/` link beside the matching rule's `**Wrong → Right:**` line in `reference/`.
- [ ] **Step 3:** Open each file in a browser at 390 px and 1280 px wide; confirm no console errors and no horizontal overflow. `python3 scripts/lint.py` → OK. Commit.

### Task 9: Pressure tests and revision

**Files:**
- Create: `docs/tests/{html-baseline,html-with-skill,engine-baseline,engine-with-skill}/` and `docs/tests/results.md`

- [ ] **Step 1:** Task A (HTML/canvas, single file): "Build a mobile action game prototype: HUD with health, coins and a countdown timer; an attack button that hits an enemy; a shop popup; a level-complete screen." Task B (text-based engine project, scene + script files): the same brief.
- [ ] **Step 2:** Run each task with a fresh agent without the skill (baseline), then with a fresh agent told only "use the skill at <path>". Four runs.
- [ ] **Step 3:** Score all four against `any-screen`, `hud`, `button`, `text-and-numbers`, `hit-landed`, `popup-dialog` (or their merged equivalents). Record per item pass/fail in `results.md`, plus: which skill files the agent opened, and whether its report used "not verified — needs a human look" for unseen `[look]` items.
- [ ] **Step 4:** Pass condition: with-skill runs fail ≤ 10% of applicable `[value]` items and the baseline fails clearly more. For each with-skill failure, fix the wording or placement of the rule that should have caught it, and re-run that task once.
- [ ] **Step 5:** `python3 scripts/lint.py` → OK. Commit.

### Task 10: Install and showcase artifact

**Files:**
- Create: `docs/showcase.html`; copy skill to `~/.claude/skills/game-polish/` (SKILL.md, checklists/, reference/, examples/, sources.md only).

- [ ] **Step 1:** Copy the skill files to `~/.claude/skills/game-polish/`.
- [ ] **Step 2:** Build `docs/showcase.html`, a single self-contained page showing the most important things: interactive wrong/right toggles for the non-negotiables (optical centring, fixed-width digits, concentric radius, balanced text, icon stroke, states and focus, empty state), a playable "attack" comparing no feedback against the full hit-landed stack with each layer switchable, and the before/after from Task 9. Follow the artifact-design skill.
- [ ] **Step 3:** Publish it with the Artifact tool and give the link.
