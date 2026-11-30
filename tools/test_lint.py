import os, subprocess, sys, tempfile, unittest

LINT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lint.py")

RULE = """## §1 Fixed-width digits
**Rule:** Digits that change are fixed-width.
**Why:** Stops jitter.
**Check:** Read the font setting.
**Wrong → Right:** proportional → fixed-width.
**Source:** https://example.com
"""
ITEM = "- [ ] [value] Changing digits are fixed-width. (numbers §1)\n"
SKILL = "---\nname: game-polish\ndescription: Enforces game UI craft rules.\nlicense: MIT\n---\n# game-polish\n"
MOMENT_TAIL = "\n## Hold back when\n- The event fires many times a second.\n\n## Player toggles\n- Reduce shake.\n"


def tree(files):
    d = tempfile.mkdtemp()
    for rel, body in files.items():
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(body)
    return d


def clean():
    return {
        "SKILL.md": SKILL,
        "sources.md": "# Sources\n\n- https://example.com\n",
        "references/numbers.md": "# Numbers\n\n## Contents\n\n- §1 Fixed-width digits\n\n" + RULE,
        "checklists/components/text.md": "# Text\n\n" + ITEM * 8,
        "checklists/moments/hit.md": "# Hit\n\n" + ITEM * 8 + MOMENT_TAIL,
    }


def run(files, extra=()):
    r = subprocess.run([sys.executable, LINT, tree(files), *extra], capture_output=True, text=True)
    return r.returncode, r.stdout


class LintTest(unittest.TestCase):
    def assertCode(self, files, code, extra=()):
        rc, out = run(files, extra)
        self.assertEqual(rc, 1, out)
        self.assertIn(code, out)

    def test_clean_tree_passes(self):
        rc, out = run(clean(), ("--check-orphans",))
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.strip(), "OK")

    def test_missing_skill_md_is_not_an_error(self):
        f = clean(); del f["SKILL.md"]
        self.assertEqual(run(f)[0], 0)

    def test_item_without_tag(self):
        f = clean(); f["checklists/components/text.md"] += "- [ ] Digits are fixed-width. (numbers §1)\n"
        self.assertCode(f, "ITEM-FORMAT")

    def test_item_without_reference(self):
        f = clean(); f["checklists/components/text.md"] += "- [ ] [look] Digits are fixed-width.\n"
        self.assertCode(f, "ITEM-FORMAT")

    def test_dead_reference_file(self):
        f = clean(); f["checklists/components/text.md"] += "- [ ] [value] X is y. (nope §9)\n"
        self.assertCode(f, "DEAD-REF")

    def test_dead_reference_section(self):
        f = clean(); f["checklists/components/text.md"] += "- [ ] [value] X is y. (numbers §9)\n"
        self.assertCode(f, "DEAD-REF")

    def test_rule_missing_source(self):
        f = clean(); f["references/numbers.md"] = "# N\n\n" + RULE.replace("**Source:** https://example.com\n", "")
        self.assertCode(f, "RULE-FIELDS")

    def test_banned_word_in_checklist(self):
        f = clean(); f["checklists/components/text.md"] += "- [ ] [value] Works in Unity. (numbers §1)\n"
        self.assertCode(f, "BANNED-WORD")

    def test_banned_word_allowed_on_source_line(self):
        f = clean(); f["references/numbers.md"] = "# N\n\n" + RULE.replace("https://example.com", "Unity docs https://example.com")
        self.assertEqual(run(f)[0], 0)

    def test_checklist_too_long(self):
        f = clean(); f["checklists/components/text.md"] = "# T\n\n" + ITEM * 31
        self.assertCode(f, "SIZE")

    def test_checklist_too_short(self):
        f = clean(); f["checklists/components/text.md"] = "# T\n\n" + ITEM * 7
        self.assertCode(f, "SIZE")

    def test_skill_md_too_long(self):
        f = clean(); f["SKILL.md"] = SKILL + "x\n" * 220
        self.assertCode(f, "SIZE")

    def test_moment_with_empty_hold_back(self):
        f = clean(); f["checklists/moments/hit.md"] = "# Hit\n\n" + ITEM * 8 + "\n## Hold back when\n\n## Player toggles\n- Reduce shake.\n"
        self.assertCode(f, "MOMENT-SECTIONS")

    def test_moment_missing_toggles(self):
        f = clean(); f["checklists/moments/hit.md"] = "# Hit\n\n" + ITEM * 8 + "\n## Hold back when\n- Often.\n"
        self.assertCode(f, "MOMENT-SECTIONS")

    def test_skill_md_without_name(self):
        f = clean(); f["SKILL.md"] = "---\ndescription: x\n---\n"
        self.assertCode(f, "FRONTMATTER")

    def test_skill_md_invalid_name(self):
        f = clean(); f["SKILL.md"] = "---\nname: Game_Polish\ndescription: x\n---\n"
        self.assertCode(f, "FRONTMATTER")

    def test_skill_md_dead_inline_ref(self):
        f = clean(); f["SKILL.md"] = SKILL + "Check (numbers §99).\n"
        self.assertCode(f, "SKILL-REF")

    def test_source_url_missing_from_sources_md(self):
        f = clean(); f["sources.md"] = "# Sources\n\n- https://other.example.com\n"
        self.assertCode(f, "SOURCE-SYNC")

    def test_fragile_url_rejected(self):
        f = clean()
        f["references/numbers.md"] = f["references/numbers.md"].replace("https://example.com", "https://unpkg.com/foo@1/bar.md")
        f["sources.md"] = "# Sources\n\n- https://unpkg.com/foo@1/bar.md\n"
        self.assertCode(f, "FRAGILE-URL")

    def test_missing_toc_on_long_reference(self):
        f = clean(); f["references/numbers.md"] = "# N\n\n" + RULE + ("\n" * 105)
        self.assertCode(f, "TOC-MISSING")

    def test_orphan_ref_detected_and_reference_only_allowed(self):
        f = clean()
        f["references/numbers.md"] += "\n## §2 Extra\n**Rule:** x.\n**Why:** x.\n**Check:** x.\n**Wrong → Right:** x.\n**Source:** https://example.com\n"
        self.assertCode(f, "ORPHAN-REF", ("--check-orphans",))
        f["references/numbers.md"] += "**Scope:** reference-only\n"
        self.assertEqual(run(f, ("--check-orphans",))[0], 0)

    def test_same_rule_tagged_differently_across_files(self):
        f = clean(); f["checklists/moments/hit.md"] = f["checklists/moments/hit.md"].replace("## Hold back when", "- [ ] [look] Digits hold still. (numbers §1)\n\n## Hold back when")
        self.assertCode(f, "TAG-MISMATCH")

    def test_two_aspects_of_one_rule_in_one_file_pass(self):
        f = clean(); f["checklists/components/text.md"] += "- [ ] [look] Digits hold still on screen. (numbers §1)\n"
        self.assertEqual(run(f)[0], 0, run(f)[1])

    def test_tuning_number_loses_label(self):
        f = clean()
        f["references/numbers.md"] += "\n## §2 Freeze\n**Rule:** Freeze 2–4 f (tuning start, unverified).\n**Why:** x.\n**Check:** x.\n**Wrong → Right:** x.\n**Source:** https://example.com\n"
        f["checklists/moments/hit.md"] = f["checklists/moments/hit.md"].replace("## Hold back when", "- [ ] [value] Freeze for 2–4 frames. (numbers §2)\n\n## Hold back when")
        self.assertCode(f, "TUNING-LABEL")

    def test_tuning_number_with_label_passes(self):
        f = clean()
        f["references/numbers.md"] += "\n## §2 Freeze\n**Rule:** Freeze 2–4 f (tuning start, unverified).\n**Why:** x.\n**Check:** x.\n**Wrong → Right:** x.\n**Source:** https://example.com\n"
        f["checklists/moments/hit.md"] = f["checklists/moments/hit.md"].replace("## Hold back when", "- [ ] [value] Freeze for 2–4 frames (tuning start). (numbers §2)\n\n## Hold back when")
        self.assertEqual(run(f)[0], 0, run(f)[1])


if __name__ == "__main__":
    unittest.main()
