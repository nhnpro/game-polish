# game-polish

A skill for AI coding agents. It makes them build game UI and gameplay
feedback with the care a skilled game UI/UX designer would: centred by
eye, counters that do not jitter, nothing overlapping, every state
designed, focus always visible, every hit felt.

It is engine-agnostic: rules are measurements, ratios, timings and
behaviours.

## What is in it

- `SKILL.md` — the workflow (declare, build, audit, report), the
  non-negotiables, and the index of checklists. Start here.
- `checklists/` — 37 pass/fail checklists by case: screens,
  components, gameplay moments, and always-on concerns.
- `reference/` — 21 files of rules with reasons, checks, examples and
  sources.
- `examples/` — wrong and right side by side; open `index.html`.
- `sources.md` — every source cited.

## Install

Claude Code: copy `SKILL.md`, `checklists/`, `reference/`, `examples/`
and `sources.md` to `~/.claude/skills/game-polish/`.

Any other agent: put the same files in the project and tell the agent
to read `SKILL.md` before any UI or gameplay-feedback work, for
example from `AGENTS.md` or a rules file.

## Maintain

Checklists are generated. Edit `docs/checklist-src/*.txt`, then:

```
python3 scripts/build_checklists.py
python3 scripts/lint.py
```

`lint.py` checks the item format, that every pointer resolves to a
reference section, that every rule has its five fields, and that no
engine-specific wording has crept in.

Research notes behind the rules are in `docs/research/`.
