#!/usr/bin/env python3
"""Format lint for the game-polish skill. Usage: lint.py [root]"""
import glob, os, re, sys

ITEM = re.compile(r"^- \[ \] \[(value|look)\] .+\. \(([a-z0-9-]+) §(\d+)\)$")
SECTION = re.compile(r"^## §(\d+) \S")
BANNED = re.compile(r"\b(Unity|Unreal|Godot|uGUI|TextMeshPro|UMG|CSS)\b")
FIELDS = ["**Rule:**", "**Why:**", "**Check:**", "**Wrong → Right:**", "**Source:**"]
MAX_SKILL_LINES, MIN_ITEMS, MAX_ITEMS = 170, 12, 30


def main(root):
    out = []
    err = lambda path, line, code, msg: out.append(f"{os.path.relpath(path, root)}:{line}: {code} {msg}")
    read = lambda p: open(p, encoding="utf-8").read().split("\n")

    refs = {}  # stem -> set of section numbers
    for p in sorted(glob.glob(os.path.join(root, "reference", "*.md"))):
        lines = read(p)
        stem = os.path.splitext(os.path.basename(p))[0]
        refs[stem] = set()
        starts = [i for i, l in enumerate(lines) if SECTION.match(l)]
        for k, i in enumerate(starts):
            refs[stem].add(SECTION.match(lines[i]).group(1))
            body = "\n".join(lines[i:starts[k + 1] if k + 1 < len(starts) else len(lines)])
            for f in FIELDS:
                if f not in body:
                    err(p, i + 1, "RULE-FIELDS", f"section is missing {f}")
        banned(p, lines, err)

    for p in sorted(glob.glob(os.path.join(root, "checklists", "**", "*.md"), recursive=True)):
        lines = read(p)
        count = 0
        for i, l in enumerate(lines):
            if not l.startswith("- [ ]"):
                continue
            count += 1
            m = ITEM.match(l)
            if not m:
                err(p, i + 1, "ITEM-FORMAT", "want '- [ ] [value|look] <statement>. (<stem> §<n>)'")
            elif m.group(3) not in refs.get(m.group(2), ()):
                err(p, i + 1, "DEAD-REF", f"no reference/{m.group(2)}.md §{m.group(3)}")
        if not MIN_ITEMS <= count <= MAX_ITEMS:
            err(p, 1, "SIZE", f"{count} items, want {MIN_ITEMS}-{MAX_ITEMS}")
        if os.sep + "moments" + os.sep in p:
            for title in ("## Hold back when", "## Player toggles"):
                if not section_has_bullet(lines, title):
                    err(p, 1, "MOMENT-SECTIONS", f"'{title}' missing or empty")
        banned(p, lines, err)

    skill = os.path.join(root, "SKILL.md")
    if os.path.exists(skill):
        lines = read(skill)
        n = len(lines) - (1 if lines and lines[-1] == "" else 0)
        if n > MAX_SKILL_LINES:
            err(skill, n, "SIZE", f"{n} lines, want <= {MAX_SKILL_LINES}")
        head = lines[1:lines.index("---", 1)] if lines[0] == "---" and "---" in lines[1:] else []
        if "name: game-polish" not in head or not any(l.startswith("description:") for l in head):
            err(skill, 1, "FRONTMATTER", "need name: game-polish and description:")
        banned(skill, lines, err)

    print("\n".join(out) if out else "OK")
    return 1 if out else 0


def banned(path, lines, err):
    for i, l in enumerate(lines):
        if l.startswith("**Source:**"):
            continue
        m = BANNED.search(l)
        if m:
            err(path, i + 1, "BANNED-WORD", m.group(1))


def section_has_bullet(lines, title):
    if title not in lines:
        return False
    for l in lines[lines.index(title) + 1:]:
        if l.startswith("## "):
            return False
        if l.startswith("- "):
            return True
    return False


if __name__ == "__main__":
    sys.exit(main(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")))
