#!/usr/bin/env python3
"""Generate checklists/ from docs/checklist-src/*.txt.

Source format:
  @ <path under checklists/> | <Title> | <use when>
  + <raw markdown line placed before the items>
  v <statement> | <stem> <n>      -> [value] item
  l <statement> | <stem> <n>      -> [look] item
  # <heading>                     -> "## heading" (moment tail sections)
  - <bullet>                      -> plain bullet under a heading
"""
import glob, os, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for src in sorted(glob.glob(os.path.join(root, "docs", "checklist-src", "*.txt"))):
    out, path = None, None
    def flush():
        if path:
            p = os.path.join(root, "checklists", path)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w", encoding="utf-8").write("\n".join(out).rstrip() + "\n")
    for n, line in enumerate(open(src, encoding="utf-8").read().split("\n"), 1):
        if not line.strip():
            continue
        kind, rest = line[0], line[2:].strip()
        if kind == "@":
            flush()
            path, title, when = [x.strip() for x in rest.split("|")]
            out = [f"# {title}", "", f"Use when: {when}", ""]
        elif kind == "+":
            out += [rest, ""]
        elif kind in "vl":
            text, ref = [x.strip() for x in rest.rsplit("|", 1)]
            stem, num = ref.split()
            if not text.endswith("."):
                text += "."
            out.append(f"- [ ] [{'value' if kind == 'v' else 'look'}] {text} ({stem} §{num})")
        elif kind == "#":
            out += ["", f"## {rest}"]
        elif kind == "-":
            out.append(f"- {rest}")
        else:
            sys.exit(f"{src}:{n}: unknown line kind {kind!r}")
    flush()
