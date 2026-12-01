#!/usr/bin/env python3
"""Package a clean, lightweight installable game-polish skill bundle.

Copies only the runtime skill files (SKILL.md, LICENSE, checklists/, references/,
scripts/, examples/, sources.md) into dist/game-polish/ and dist/game-polish.zip,
validating Agent Skills spec compliance first.

Usage:
  python3 tools/package_skill.py [--out DIR] [--zip]
"""
import argparse, os, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INCLUDE_FILES = ["SKILL.md", "LICENSE", "sources.md"]
INCLUDE_DIRS = ["checklists", "references", "scripts", "schemas", "examples"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "dist", "game-polish"))
    ap.add_argument("--zip", action="store_true", help="Also write <out>.zip")
    args = ap.parse_args()

    # Validate before packaging
    for cmd in (
        [sys.executable, os.path.join(ROOT, "tools", "build_checklists.py"), "--check"],
        [sys.executable, os.path.join(ROOT, "tools", "sync_docs.py"), "--check"],
        [sys.executable, os.path.join(ROOT, "tools", "lint.py"), ROOT, "--check-orphans", "--check-security"],
    ):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            sys.stderr.write(f"Pre-package check failed ({' '.join(cmd)}):\n{r.stdout}{r.stderr}\n")
            return 1

    if os.path.exists(args.out):
        shutil.rmtree(args.out)
    os.makedirs(args.out, exist_ok=True)

    for rel in INCLUDE_FILES:
        src = os.path.join(ROOT, rel)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(args.out, rel))

    for rel in INCLUDE_DIRS:
        src = os.path.join(ROOT, rel)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(args.out, rel),
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))

    total = sum(
        os.path.getsize(os.path.join(dp, f))
        for dp, _, fs in os.walk(args.out)
        for f in fs
    )
    print(f"Packaged skill to {args.out} ({total / 1024:.1f} KB)")

    if args.zip:
        zpath = args.out.rstrip(os.sep) + ".zip"
        base = os.path.dirname(args.out.rstrip(os.sep))
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
            for dp, _, fs in os.walk(args.out):
                for f in sorted(fs):
                    full = os.path.join(dp, f)
                    zf.write(full, os.path.relpath(full, base))
        print(f"Wrote {zpath} ({os.path.getsize(zpath) / 1024:.1f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
