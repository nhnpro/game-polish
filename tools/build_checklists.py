#!/usr/bin/env python3
"""Generate checklists/ from docs/checklist-src/*.txt.

Usage:
  python3 tools/build_checklists.py [--check]

Source format:
  @ <path under checklists/> | <Title> | <use when>
  + <raw markdown line placed before the items>
  v <statement> | <stem> <n>      -> [value] item
  l <statement> | <stem> <n>      -> [look] item
  # <heading>                     -> "## heading" (moment tail sections)
  - <bullet>                      -> plain bullet under a heading
"""
import glob, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build_all(root=ROOT):
    generated = {}
    for src in sorted(glob.glob(os.path.join(root, "docs", "checklist-src", "*.txt"))):
        out, path = None, None

        def flush():
            if path:
                generated[path] = "\n".join(out).rstrip() + "\n"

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
    return generated


def main(check=False, root=ROOT):
    generated = build_all(root)
    cl_root = os.path.join(root, "checklists")

    if check:
        existing = {
            os.path.relpath(p, cl_root).replace(os.sep, "/")
            for p in glob.glob(os.path.join(cl_root, "**", "*.md"), recursive=True)
        }
        drifted = []
        for rel in sorted(existing - set(generated)):
            drifted.append(f"EXTRA checklists/{rel}")
        for rel, body in sorted(generated.items()):
            p = os.path.join(cl_root, rel)
            if not os.path.exists(p):
                drifted.append(f"MISSING checklists/{rel}")
            elif open(p, encoding="utf-8").read() != body:
                drifted.append(f"DRIFT checklists/{rel}")
        if drifted:
            print("\n".join(drifted))
            return 1
        print("OK")
        return 0

    # Write generated files and remove stale ones
    existing = {
        os.path.relpath(p, cl_root).replace(os.sep, "/")
        for p in glob.glob(os.path.join(cl_root, "**", "*.md"), recursive=True)
    }
    for stale in sorted(existing - set(generated)):
        os.remove(os.path.join(cl_root, stale))
    for rel, body in sorted(generated.items()):
        p = os.path.join(cl_root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(body)
    print(f"Built {len(generated)} checklists")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
