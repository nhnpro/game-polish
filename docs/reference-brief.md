# Brief for writing reference files

You are turning research notes into the `reference/` files of an
engine-agnostic skill called game-polish. The skill makes AI coding
agents build game UI and gameplay feedback without sloppy mistakes.
Readers are AI agents working in ANY engine or framework. Read
`docs/design.md` once for context.

## Format (enforced by `python3 scripts/lint.py`, which must print OK)

Each file: a `# Title` line, a 1–3 line intro saying what the file
covers, then rules. Each rule is exactly:

```
## §<n> <short title>
**Rule:** <one imperative, testable sentence.>
**Why:** <the reason, one or two sentences — what the player sees or feels when it is wrong.>
**Check:** <how to verify by reading values/code; then, if different, what to look for on screen.>
**Wrong → Right:** <a concrete pair with real numbers.>
**Source:** <URL(s) from the research; add "(unverified)" if the research tagged it so.>
```

Number sections §1, §2, … in order within each file. Never renumber
after writing. Each label on its own line, starting the line.

## Content rules

- Engine-neutral. Never write these words outside a `**Source:**`
  line: Unity, Unreal, Godot, uGUI, TextMeshPro, UMG, CSS. Do not name
  web properties either. Translate to behaviour and measurement, e.g.
  not "use text-wrap: balance" but "break a 2–3 line heading so the
  lines are near-equal length".
- Every number must come from the research file. If the research marks
  a number unverified/[U]/derived, keep it only if useful and write
  "(convention, unverified)" or "(derived)" right after the number.
  Never invent a number. Never present a contested point as settled:
  state the safer option and note the disagreement in **Why:**.
- Keep rules that matter for games. Drop web-form-only material
  (autocomplete, URL state, etc.).
- Units: write sizes so they transfer — px at a stated reference
  resolution (e.g. "26 px at 1080p"), physical mm, or a ratio.
- Target 12–35 rules per file. Order by how often AI gets it wrong
  (the research's "Common AI failure" lines tell you).
- Plain, direct sentences. No filler. Write for a reader who will act
  on each line.
- Stay inside your topic ownership (given in your task). If a rule
  belongs to another file, leave it out; a short "see <stem>" in the
  intro is fine.
- Only create the files you are assigned. Do not edit anything else.
  Do not run git commands.

## Finish

Run `python3 scripts/lint.py` from the repo root and fix every line it
reports for your files. Reply with: the files written, rule count per
file, and any research rules you deliberately dropped and why (brief).
