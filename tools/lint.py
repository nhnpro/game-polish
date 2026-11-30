#!/usr/bin/env python3
"""Format and integrity lint for the game-polish skill.

Usage:
  python3 tools/lint.py [root] [--check-orphans]
"""
import glob, os, re, sys

ITEM = re.compile(r"^- \[ \] \[(value|look)\] .+\. \(([a-z0-9-]+) §(\d+)\)$")
SECTION = re.compile(r"^## §(\d+) \S")
BANNED = re.compile(r"\b(Unity|Unreal|Godot|uGUI|TextMeshPro|UMG|CSS)\b")
FIELDS = ["**Rule:**", "**Why:**", "**Check:**", "**Wrong → Right:**", "**Source:**"]
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
URL_RE = re.compile(r"https?://[^\s)>`\"']+")
FRAGILE_URL_RE = re.compile(r"unpkg\.com/|-$")
MAX_SKILL_LINES, MIN_ITEMS, MAX_ITEMS = 220, 8, 30
TOC_THRESHOLD_LINES = 100


def parse_frontmatter(lines):
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return None
    end = lines.index("---", 1)
    fm = {}
    cur_key = None
    for l in lines[1:end]:
        if not l.strip() or l.strip().startswith("#"):
            continue
        if l.startswith((" ", "\t")) and cur_key:
            fm[cur_key] = (fm[cur_key] + "\n" + l.strip()).strip()
        elif ":" in l:
            k, v = l.split(":", 1)
            cur_key = k.strip()
            fm[cur_key] = v.strip()
    return fm


def main(root, check_orphans=False):
    out = []
    err = lambda path, line, code, msg: out.append(f"{os.path.relpath(path, root)}:{line}: {code} {msg}")
    read = lambda p: open(p, encoding="utf-8").read().split("\n")

    refs = {}          # stem -> set of section numbers
    ref_only = set()   # (stem, n) explicitly marked reference-only
    tuning = set()     # (stem, n) whose rule text carries "tuning start"
    tags = {}          # (stem, n) -> {tag: first location}
    referenced = set() # (stem, n) cited in any checklist

    sources_path = os.path.join(root, "sources.md")
    sources_urls = set()
    if os.path.exists(sources_path):
        for u in URL_RE.findall(open(sources_path, encoding="utf-8").read()):
            sources_urls.add(u.rstrip(".,;:"))

    ref_dir = os.path.join(root, "references")
    if not os.path.isdir(ref_dir) and os.path.isdir(os.path.join(root, "reference")):
        ref_dir = os.path.join(root, "reference")

    for p in sorted(glob.glob(os.path.join(ref_dir, "*.md"))):
        lines = read(p)
        stem = os.path.splitext(os.path.basename(p))[0]
        refs[stem] = set()
        starts = [i for i, l in enumerate(lines) if SECTION.match(l)]
        if len(lines) > TOC_THRESHOLD_LINES and "## Contents" not in lines[:40]:
            err(p, 1, "TOC-MISSING", f"{len(lines)} lines without '## Contents' table of contents")
        for k, i in enumerate(starts):
            sec_num = SECTION.match(lines[i]).group(1)
            refs[stem].add(sec_num)
            sec_lines = lines[i:starts[k + 1] if k + 1 < len(starts) else len(lines)]
            body = "\n".join(sec_lines)
            if "<!-- reference-only -->" in body or "**Scope:** reference-only" in body:
                ref_only.add((stem, sec_num))
            rule = next((l for l in sec_lines if l.startswith("**Rule:**")), "")
            if "tuning start" in rule:
                tuning.add((stem, sec_num))
            for f in FIELDS:
                if f not in body:
                    err(p, i + 1, "RULE-FIELDS", f"section is missing {f}")
            for offset, l in enumerate(sec_lines):
                if l.startswith("**Source:**"):
                    for u in URL_RE.findall(l):
                        u_clean = u.rstrip(".,;:")
                        if FRAGILE_URL_RE.search(u_clean):
                            err(p, i + offset + 1, "FRAGILE-URL", f"avoid fragile/truncated URL: {u_clean}")
                        if sources_urls and u_clean not in sources_urls:
                            err(p, i + offset + 1, "SOURCE-SYNC", f"URL missing from sources.md: {u_clean}")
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
                err(p, i + 1, "DEAD-REF", f"no references/{m.group(2)}.md §{m.group(3)}")
            else:
                key = (m.group(2), m.group(3))
                referenced.add(key)
                seen = tags.setdefault(key, {})
                seen.setdefault(m.group(1), f"{os.path.relpath(p, root)}:{i + 1}")
                if len(seen) > 1 and len({v.split(":")[0] for v in seen.values()}) > 1:
                    err(p, i + 1, "TAG-MISMATCH", f"{key[0]} §{key[1]} is tagged {sorted(seen)} ({', '.join(seen.values())})")
                if key in tuning and re.search(r"\d", l.split("(" + key[0])[0]) and "tuning start" not in l:
                    err(p, i + 1, "TUNING-LABEL", f"number from a tuning-start rule ({key[0]} §{key[1]}) needs '(tuning start)'")
        if not MIN_ITEMS <= count <= MAX_ITEMS:
            err(p, 1, "SIZE", f"{count} items, want {MIN_ITEMS}-{MAX_ITEMS}")
        if os.sep + "moments" + os.sep in p:
            for title in ("## Hold back when", "## Player toggles"):
                if not section_has_bullet(lines, title):
                    err(p, 1, "MOMENT-SECTIONS", f"'{title}' missing or empty")
        banned(p, lines, err)

    if check_orphans:
        for stem, nums in sorted(refs.items()):
            for n in sorted(nums, key=int):
                if (stem, n) not in referenced and (stem, n) not in ref_only:
                    err(os.path.join(ref_dir, f"{stem}.md"), 1, "ORPHAN-REF",
                        f"{stem} §{n} has no checklist item (add one or mark reference-only)")

    skill = os.path.join(root, "SKILL.md")
    if os.path.exists(skill):
        lines = read(skill)
        n = len(lines) - (1 if lines and lines[-1] == "" else 0)
        if n > MAX_SKILL_LINES:
            err(skill, n, "SIZE", f"{n} lines, want <= {MAX_SKILL_LINES}")
        fm = parse_frontmatter(lines)
        if not fm or "name" not in fm or "description" not in fm:
            err(skill, 1, "FRONTMATTER", "need name and description in YAML frontmatter")
        else:
            name = fm["name"].strip("\"'")
            desc = fm["description"].strip("\"'")
            if not SKILL_NAME_RE.match(name) or len(name) > 64:
                err(skill, 1, "FRONTMATTER", f"invalid skill name {name!r} (lowercase letters, digits, single hyphens, <=64 chars)")
            if not desc or len(desc) > 1024 or "<" in desc or ">" in desc:
                err(skill, 1, "FRONTMATTER", "description must be 1..1024 chars without XML tags")
        # Validate inline (stem §N) pointers inside SKILL.md
        flat = re.sub(r"\s+", " ", "\n".join(lines))
        for m in re.finditer(r"([a-z0-9-]+) (§[0-9–, §]+)", flat):
            stem, spec = m.group(1), m.group(2)
            if stem not in refs:
                continue
            for sec in re.findall(r"§(\d+)", spec):
                if sec not in refs[stem]:
                    err(skill, 1, "SKILL-REF", f"dead pointer in SKILL.md: {stem} §{sec}")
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
    args = sys.argv[1:]
    check_orphans = "--check-orphans" in args
    pos = [a for a in args if not a.startswith("-")]
    sys.exit(main(os.path.abspath(pos[0] if pos else "."), check_orphans=check_orphans))
