# game-polish

An open [Agent Skills](https://agentskills.io)-compatible skill for AI
coding agents. It makes agents build game UI and gameplay feedback with
the care of a skilled game UI/UX designer: centred by eye, counters that
do not jitter, nothing overlapping, every state designed, focus always
visible, every hit felt.

It is engine-agnostic: rules are measurements, ratios, timings and
behaviours valid in any engine or framework.

## What is in it

- `SKILL.md` — the 4-step workflow (`Declare → Build → Audit → Report`),
  `prototype` vs `ship` audit profiles, 16 non-negotiables, and the
  routing table.
- `checklists/` — 43 deduplicated pass/fail checklists (684 items) by
  case: screens, components, gameplay moments, and cross-cutting concerns
  (including **auto-responsive mobile/multi-screen compaction**, **tactile
  real-feel UI physics & micro-interactions**, audio feedback,
  multiplayer/network UI, and handheld/console certification).
- `references/` — 27 topic files (578 rules) with compact tables of
  contents, reasons, checks, wrong-to-right examples and citations.
- `scripts/` — deterministic pre-audit validators agents run directly:
  - `check_contrast.py` (WCAG 2.1 + APCA Lc hex pair checker)
  - `check_static.py` (engine-agnostic static slop & craft scanner)
  - `check_web_runtime.py` / `check_web_runtime.mjs` (optional Playwright
    5-point adaptive matrix auditor: overflow, overlap, font size and
    input-switch layout shift)
- `examples/` — interactive wrong-vs-right gallery; open `index.html`.
- `sources.md` — deduplicated index of every cited URL.

## Install

Package a clean, lightweight (<1 MB) skill folder or zip:

```bash
python3 tools/package_skill.py --zip
```

- **Claude Code:** copy `dist/game-polish/` (or `SKILL.md`, `LICENSE`,
  `checklists/`, `references/`, `scripts/`, `examples/`, `sources.md`) to
  `~/.claude/skills/game-polish/`.
- **Agents CLI (`npx skills`):** install directly from this repository or
  from the packaged `dist/game-polish/` directory.
- **Cursor / Codex / Antigravity / other agents:** place the packaged
  folder in your workspace or skills directory and instruct the agent to
  read `SKILL.md` before any game UI or gameplay-feedback work.

## Maintain

Checklists, reference TOCs and `sources.md` are generated/verified by
tools under `tools/`:

```bash
python3 tools/build_checklists.py       # rebuild checklists/ from docs/checklist-src/
python3 tools/sync_docs.py              # sync reference TOCs and deduplicated sources.md
python3 tools/lint.py . --check-orphans # format, spec, source-sync and orphan lint
python3 -m unittest discover -s tools -p "test_*.py" -v
```

Research notes behind the rules live in `docs/research/`, and A/B +
perturbation evaluation harnesses live in `docs/tests/` and `evals/`.
(The full 200-PNG historical Match-3 screenshot archive is kept on the
`archive/test-shots` branch so `master` stays lightweight.)

## License

MIT — see [`LICENSE`](LICENSE).
