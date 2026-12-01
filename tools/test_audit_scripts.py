import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRAST = os.path.join(ROOT, "scripts", "check_contrast.py")
STATIC = os.path.join(ROOT, "scripts", "check_static.py")


class AuditScriptsTest(unittest.TestCase):
    def test_contrast_pass_and_fail(self):
        r_ok = subprocess.run([sys.executable, CONTRAST, "#f3f6f9:#243447"], capture_output=True, text=True)
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)
        self.assertIn("[PASS]", r_ok.stdout)

        r_bad = subprocess.run([sys.executable, CONTRAST, "#ffffff:#72e088"], capture_output=True, text=True)
        self.assertEqual(r_bad.returncode, 1, r_bad.stdout)
        self.assertIn("[FAIL]", r_bad.stdout)

    def test_contrast_json_output(self):
        r = subprocess.run([sys.executable, CONTRAST, "--format-json", "#14202b:#f8fafb:high"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        data = json.loads(r.stdout)
        self.assertTrue(data[0]["pass"])
        self.assertGreater(data[0]["wcag"], 14.0)

    def test_static_detects_emoji_and_clean_passes(self):
        d = tempfile.mkdtemp()
        bad = os.path.join(d, "bad.html")
        with open(bad, "w", encoding="utf-8") as fh:
            fh.write("<button>⚔️ Attack</button><p>Lorem ipsum</p>")
        r_bad = subprocess.run([sys.executable, STATIC, bad, "--json"], capture_output=True, text=True)
        self.assertEqual(r_bad.returncode, 1)
        rep = json.loads(r_bad.stdout)
        statuses = {f["id"]: f["status"] for f in rep["findings"]}
        self.assertEqual(statuses["no_emoji_icons"], "FAIL")
        self.assertEqual(statuses["no_placeholder_copy"], "FAIL")

        good = os.path.join(d, "good.html")
        with open(good, "w", encoding="utf-8") as fh:
            fh.write(
                "<style>.n{font-variant-numeric:tabular-nums} button:focus-visible{outline:3px solid #fa0} "
                "button:active{transform:scale(.97)} @media(prefers-reduced-motion:reduce){} "
                "body{padding:env(safe-area-inset-top)}</style><script>let busy=false;</script>"
            )
        r_good = subprocess.run([sys.executable, STATIC, good, "--json"], capture_output=True, text=True)
        self.assertEqual(r_good.returncode, 0, r_good.stdout)

    def test_static_greybox_profile(self):
        d = tempfile.mkdtemp()
        gb = os.path.join(d, "greybox.html")
        with open(gb, "w", encoding="utf-8") as fh:
            fh.write(
                "<style>body{background:#000}.n{font-variant-numeric:tabular-nums}"
                "button:focus-visible{outline:3px solid #fff}button:active{opacity:.8}</style>"
                "<script>let busy=false;</script>"
            )
        r = subprocess.run([sys.executable, STATIC, gb, "--profile", "greybox", "--json"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout)
        ids = {f["id"] for f in json.loads(r.stdout)["findings"]}
        self.assertNotIn("no_pure_black_white_bg", ids)
        self.assertIn("focus_indicator", ids)


if __name__ == "__main__":
    unittest.main()
