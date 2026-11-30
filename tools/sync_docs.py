#!/usr/bin/env python3
"""Sync compact Tables of Contents in references/*.md and rebuild deduplicated sources.md.

Usage:
  python3 tools/sync_docs.py [--check]
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECTION_RE = re.compile(r"^## §(\d+) (.+)$", re.M)
URL_RE = re.compile(r"https?://[^\s)>`\"']+")


def build_toc(text):
    secs = SECTION_RE.findall(text)
    if not secs:
        return ""
    lines = ["## Contents", ""]
    for num, title in secs:
        lines.append(f"- §{num} {title.strip()}")
    return "\n".join(lines) + "\n"


def update_reference_toc(text):
    # Remove any existing ## Contents block before the first ## §1
    first_sec = re.search(r"^## §\d+ ", text, re.M)
    if not first_sec:
        return text
    head = text[:first_sec.start()]
    body = text[first_sec.start():]
    head = re.sub(r"\n?## Contents\n.*?(?=\Z)", "", head, flags=re.S).rstrip()
    toc = build_toc(body)
    return f"{head}\n\n{toc}\n{body}"


def generate_sources(ref_dir):
    all_unique = set()
    sections = []
    for p in sorted(glob.glob(os.path.join(ref_dir, "*.md"))):
        stem = os.path.splitext(os.path.basename(p))[0]
        text = open(p, encoding="utf-8").read()
        title_m = re.match(r"^# (.+)$", text, re.M)
        title = title_m.group(1).strip() if title_m else stem
        seen_here = []
        seen_set = set()
        for line in text.splitlines():
            if not line.startswith("**Source:**"):
                continue
            for u in URL_RE.findall(line):
                u = u.rstrip(".,;:")
                if u not in seen_set:
                    seen_set.add(u)
                    seen_here.append(u)
                all_unique.add(u)
        if seen_here:
            sections.append((title, stem, seen_here))

    out = [
        "# Sources",
        "",
        f"Generated from `references/*.md` by `tools/sync_docs.py`. "
        f"{len(all_unique)} unique URLs across {len(sections)} reference files.",
        "",
    ]
    for title, stem, urls in sections:
        out.append(f"## {title} (`references/{stem}.md`)")
        out.append("")
        for u in urls:
            out.append(f"- {u}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main(check=False):
    ref_dir = os.path.join(ROOT, "references")
    drifted = []

    for p in sorted(glob.glob(os.path.join(ref_dir, "*.md"))):
        orig = open(p, encoding="utf-8").read()
        updated = update_reference_toc(orig)
        if updated != orig:
            if check:
                drifted.append(os.path.relpath(p, ROOT))
            else:
                open(p, "w", encoding="utf-8").write(updated)

    sources_path = os.path.join(ROOT, "sources.md")
    expected_sources = generate_sources(ref_dir)
    orig_sources = open(sources_path, encoding="utf-8").read() if os.path.exists(sources_path) else ""
    if expected_sources != orig_sources:
        if check:
            drifted.append("sources.md")
        else:
            open(sources_path, "w", encoding="utf-8").write(expected_sources)

    if check and drifted:
        print("DRIFT:", ", ".join(drifted))
        return 1
    print("OK" if check else "Synced TOCs and sources.md")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
