import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTRAST = os.path.join(ROOT, "scripts", "check_contrast.py")
STATIC = os.path.join(ROOT, "scripts", "check_static.py")
VISUAL = os.path.join(ROOT, "scripts", "check_visual_a11y.py")
EXPORT_TOK = os.path.join(ROOT, "scripts", "export_tokens.py")
VALIDATE_GATE = os.path.join(ROOT, "scripts", "validate_gate_report.py")
STAGE_DIFF = os.path.join(ROOT, "scripts", "check_stage_diff.py")
ROUTER = os.path.join(ROOT, "scripts", "route_checklists.py")
LINT = os.path.join(ROOT, "tools", "lint.py")
HANDOFF_SAMPLE = os.path.join(ROOT, "docs", "tests", "greybox-pipeline", "art-handoff.json")


def sample_gate(engine="godot", stage="greybox", hero_pct=52.0, overlaps=None, max_btn_w=320, max_btn_h=52, ok=True):
    overlaps = overlaps or []
    return {
        "schemaVersion": "4.0",
        "engine": engine,
        "stage": stage,
        "target": f"{engine}://Lobby",
        "pass": ok and not overlaps,
        "viewports": [
            {"viewport": "390x844", "width": 390, "height": 844, "ratio": 0.46, "ratioBand": "portrait", "stress": True, "zoomPct": 100, "ok": ok and not overlaps, "errors": [], "overflowX": False, "overlaps": overlaps, "spills": [], "offscreen": [], "minFontPx": 12, "tabLayoutShiftPx": 0.0, "chromePct": 15.0, "heroPct": hero_pct, "maxBtnW": max_btn_w, "maxBtnH": max_btn_h},
            {"viewport": "768x1024", "width": 768, "height": 1024, "ratio": 0.75, "ratioBand": "square", "stress": True, "zoomPct": 100, "ok": True, "errors": [], "overflowX": False, "overlaps": [], "spills": [], "offscreen": [], "minFontPx": 13, "tabLayoutShiftPx": 0.0, "chromePct": 13.0, "heroPct": 65.0, "maxBtnW": 400, "maxBtnH": 52},
            {"viewport": "1440x900", "width": 1440, "height": 900, "ratio": 1.60, "ratioBand": "landscape", "stress": True, "zoomPct": 100, "ok": True, "errors": [], "overflowX": False, "overlaps": [], "spills": [], "offscreen": [], "minFontPx": 14, "tabLayoutShiftPx": 0.0, "chromePct": 14.0, "heroPct": 48.0, "maxBtnW": 320, "maxBtnH": 52},
            {"viewport": "1920x820", "width": 1920, "height": 820, "ratio": 2.34, "ratioBand": "ultrawide", "stress": True, "zoomPct": 100, "ok": True, "errors": [], "overflowX": False, "overlaps": [], "spills": [], "offscreen": [], "minFontPx": 14, "tabLayoutShiftPx": 0.0, "chromePct": 15.0, "heroPct": 38.0, "maxBtnW": 320, "maxBtnH": 52},
        ],
    }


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

    def test_visual_a11y_palette_and_images(self):
        # Distinct semantic roles pass CVD Delta-E
        r_ok = subprocess.run(
            [sys.executable, VISUAL, "--palette", "gold:#f59e0b,sky:#38bdf8,danger:#ef4444,ink:#f1f5f9", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)
        # Near-identical red/olive fails under deuteranopia
        r_bad = subprocess.run(
            [sys.executable, VISUAL, "--palette", "heal:#689f38,hazard:#b87028", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r_bad.returncode, 1, r_bad.stdout)
        # Synthetic high-contrast vs flat image
        from PIL import Image, ImageDraw
        d = tempfile.mkdtemp()
        good_img = os.path.join(d, "good.png")
        im = Image.new("RGB", (320, 480), (16, 22, 34))
        ImageDraw.Draw(im).rectangle([40, 80, 280, 320], fill=(240, 200, 90))
        im.save(good_img)
        out_dir = os.path.join(d, "sheets")
        r_im = subprocess.run([sys.executable, VISUAL, good_img, "--out-dir", out_dir, "--json"], capture_output=True, text=True)
        self.assertEqual(r_im.returncode, 0, r_im.stdout)
        self.assertTrue(os.path.exists(os.path.join(out_dir, "good_qa_sheet.png")))

        flat_img = os.path.join(d, "flat.png")
        Image.new("RGB", (200, 200), (110, 110, 110)).save(flat_img)
        r_flat = subprocess.run([sys.executable, VISUAL, flat_img, "--json"], capture_output=True, text=True)
        self.assertEqual(r_flat.returncode, 1, r_flat.stdout)

    def test_export_tokens_dtcg_and_handoff(self):
        for target, expect in (
            ("greybox-css", "#121212"),
            ("css", "--gp-alias-cta-bg: #f59e0b"),
            ("godot-tres", "[gd_resource type=\"Theme\" format=3]"),
            ("unity-uss", "--gp-size-cta-height: 52px"),
            ("unity-cs", "public static class GamePolishTokens"),
        ):
            r = subprocess.run(
                [sys.executable, EXPORT_TOK, HANDOFF_SAMPLE, "--validate-handoff", "--target", target],
                capture_output=True, text=True,
            )
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn(expect, r.stdout)

        # Invalid budget (sums to 80%) and dangling alias must fail
        d = tempfile.mkdtemp()
        bad_h = os.path.join(d, "bad.json")
        with open(HANDOFF_SAMPLE, encoding="utf-8") as fh:
            bad_data = json.load(fh)
        bad_data["budget"]["heroPct"] = 30
        with open(bad_h, "w", encoding="utf-8") as fh:
            json.dump(bad_data, fh)
        r_b = subprocess.run([sys.executable, EXPORT_TOK, bad_h, "--validate-handoff"], capture_output=True, text=True)
        self.assertEqual(r_b.returncode, 1)

        bad_alias = os.path.join(d, "alias.json")
        with open(bad_alias, "w", encoding="utf-8") as fh:
            json.dump({"a": {"$value": "{missing.tok}", "$type": "color"}}, fh)
        r_a = subprocess.run([sys.executable, EXPORT_TOK, bad_alias], capture_output=True, text=True)
        self.assertEqual(r_a.returncode, 1)

    def test_validate_gate_report_multi_engine(self):
        d = tempfile.mkdtemp()
        for eng in ("web", "godot", "unity", "unreal"):
            p = os.path.join(d, f"{eng}.json")
            with open(p, "w", encoding="utf-8") as fh:
                json.dump(sample_gate(engine=eng), fh)
            r = subprocess.run([sys.executable, VALIDATE_GATE, p, "--require-all-bands"], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout)

        bad_p = os.path.join(d, "bad.json")
        with open(bad_p, "w", encoding="utf-8") as fh:
            json.dump(sample_gate(engine="unity", overlaps=["BtnA x BtnB"], ok=False), fh)
        r_bad = subprocess.run([sys.executable, VALIDATE_GATE, bad_p, "--require-all-bands"], capture_output=True, text=True)
        self.assertEqual(r_bad.returncode, 1)

    def test_stage_diff_pass_and_regressions(self):
        d = tempfile.mkdtemp()
        pa, pb, pb_drift, pb_ov = [os.path.join(d, f) for f in ("a.json", "b.json", "b_drift.json", "b_ov.json")]
        for path, payload in (
            (pa, sample_gate(stage="greybox", hero_pct=52.0)),
            (pb, sample_gate(stage="skinned", hero_pct=51.2)),
            (pb_drift, sample_gate(stage="skinned", hero_pct=44.0)),
            (pb_ov, sample_gate(stage="skinned", hero_pct=52.0, overlaps=["A x B"], ok=False)),
        ):
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(payload, fh)

        self.assertEqual(subprocess.run([sys.executable, STAGE_DIFF, pa, pb], capture_output=True).returncode, 0)
        self.assertEqual(subprocess.run([sys.executable, STAGE_DIFF, pa, pb_drift], capture_output=True).returncode, 1)
        self.assertEqual(subprocess.run([sys.executable, STAGE_DIFF, pa, pb_ov], capture_output=True).returncode, 1)

    def test_route_checklists_profiles_and_errors(self):
        r_gb = subprocess.run([sys.executable, ROUTER, "--profile", "greybox", "--cases", "hud,level-up", "--json"], capture_output=True, text=True)
        self.assertEqual(r_gb.returncode, 0, r_gb.stderr)
        gb = json.loads(r_gb.stdout)
        paths = [c["path"] for c in gb["checklists"]]
        self.assertIn("checklists/ui/greybox-gate.md", paths)
        self.assertFalse(any("moments/" in p for p in paths))

        r_sh = subprocess.run([sys.executable, ROUTER, "--profile", "ship", "--cases", "lobby,shop", "--audio", "--console", "--json"], capture_output=True, text=True)
        self.assertEqual(r_sh.returncode, 0, r_sh.stderr)
        sh_paths = [c["path"] for c in json.loads(r_sh.stdout)["checklists"]]
        self.assertIn("checklists/cross-cutting/visual-qa.md", sh_paths)
        self.assertIn("checklists/cross-cutting/audio.md", sh_paths)
        self.assertIn("checklists/cross-cutting/platform-cert.md", sh_paths)

        r_bad = subprocess.run([sys.executable, ROUTER, "--cases", "nonexistent_case"], capture_output=True, text=True)
        self.assertEqual(r_bad.returncode, 2)

    def test_security_lint_catches_unsafe_scripts(self):
        d = tempfile.mkdtemp()
        os.makedirs(os.path.join(d, "scripts"))
        os.makedirs(os.path.join(d, "references"))
        os.makedirs(os.path.join(d, "checklists"))
        with open(os.path.join(d, "scripts", "unsafe.py"), "w", encoding="utf-8") as fh:
            fh.write("import requests, subprocess\neval('1+1')\nsubprocess.run('ls', shell=True)\n")
        r = subprocess.run([sys.executable, LINT, d, "--check-security"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("SEC-NET", r.stdout)
        self.assertIn("SEC-EXEC", r.stdout)
        self.assertIn("SEC-SHELL", r.stdout)

    def test_flow_graph_validator_and_defects(self):
        flow_cli = os.path.join(ROOT, "scripts", "check_flow_graph.py")
        init_cli = os.path.join(ROOT, "scripts", "init_game_ui.py")
        d = tempfile.mkdtemp()
        r_init = subprocess.run(
            [sys.executable, init_cli, "--name", "Test Quest", "--genre", "card-battler", "--style", "sci-fi-glass", "--out", d],
            capture_output=True, text=True,
        )
        self.assertEqual(r_init.returncode, 0, r_init.stderr)
        flow_path = os.path.join(d, "screen_flow.json")
        r_ok = subprocess.run([sys.executable, flow_cli, flow_path, "--json"], capture_output=True, text=True)
        self.assertEqual(r_ok.returncode, 0, r_ok.stdout)
        rep = json.loads(r_ok.stdout)
        self.assertEqual(rep["launchToPlayDepth"], 1)

        # Inject 3 defects: orphan screen, unguarded destructive transition, and >5 Day-1 hub tabs
        with open(flow_path, encoding="utf-8") as fh:
            bad = json.load(fh)
        bad["screens"].append({"id": "orphan_scr", "name": "Orphan", "layer": "L2", "role": "menu", "unlockStage": 0, "transitions": []})
        bad["screens"][0]["transitions"].append({"to": "result", "label": "Nuke Save", "destructive": True})
        for k in range(3):
            bad["screens"].append({"id": f"extra_{k}", "name": f"Extra {k}", "layer": "L2", "role": "menu", "unlockStage": 0, "isHubTab": True, "backTarget": "hub", "transitions": []})
            bad["screens"][0]["transitions"].append({"to": f"extra_{k}", "label": f"Extra {k}"})
        bad_path = os.path.join(d, "bad_flow.json")
        with open(bad_path, "w", encoding="utf-8") as fh:
            json.dump(bad, fh)
        r_bad = subprocess.run([sys.executable, flow_cli, bad_path, "--json"], capture_output=True, text=True)
        self.assertEqual(r_bad.returncode, 1)
        errs = "\n".join(json.loads(r_bad.stdout)["errors"])
        self.assertIn("orphan_scr", errs)
        self.assertIn("destructive", errs)
        self.assertIn("Too many Day-1/Hour-1 hub tabs", errs)

    def test_init_game_ui_all_genres_and_styles(self):
        init_cli = os.path.join(ROOT, "scripts", "init_game_ui.py")
        flow_cli = os.path.join(ROOT, "scripts", "check_flow_graph.py")
        combos = (
            ("card-battler", "sci-fi-glass"),
            ("survivor", "arcade-chunky"),
            ("action-rpg", "fantasy-parchment"),
            ("puzzle", "gothic-heist"),
            ("shooter", "tactical-clean"),
            ("brawler", "arcade-chunky"),
            ("hero-shooter", "comic-shard"),
        )
        for genre, style in combos:
            d = tempfile.mkdtemp()
            for cmd in (
                [sys.executable, init_cli, "--name", "Demo", "--genre", genre, "--style", style, "--out", d, "--export-engine", "all"],
                [sys.executable, flow_cli, os.path.join(d, "screen_flow.json")],
                [sys.executable, EXPORT_TOK, os.path.join(d, "art-handoff.json"), "--validate-handoff", "--target", "css"],
                [sys.executable, VISUAL, "--tokens", os.path.join(d, "art-handoff.json")],
                [sys.executable, STATIC, os.path.join(d, "greybox.html"), "--profile", "greybox"],
            ):
                r = subprocess.run(cmd, capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, f"{genre}/{style} failed on {cmd}:\n{r.stdout}\n{r.stderr}")
            self.assertTrue(os.path.exists(os.path.join(d, "godot_theme.tres")))
            self.assertTrue(os.path.exists(os.path.join(d, "GamePolishTokens.cs")))

    def test_route_checklists_from_scratch(self):
        r = subprocess.run([sys.executable, ROUTER, "--profile", "prototype", "--from-scratch", "--cases", "hud,shop", "--json"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        paths = [c["path"] for c in data["checklists"]]
        self.assertIn("checklists/ui/architecture-flow.md", paths)
        self.assertIn("checklists/cross-cutting/art-bible-kit.md", paths)
        self.assertIn("checklists/cross-cutting/visual-craft.md", paths)
        self.assertTrue(len(data["stage0Commands"]) >= 3)

    def test_v51_cli_aliases_and_wide_summary(self):
        init_cli = os.path.join(ROOT, "scripts", "init_game_ui.py")
        d = tempfile.mkdtemp()
        r_init = subprocess.run(
            [sys.executable, init_cli, "--title", "Alias Quest", "--genre", "card-battler", "--style", "sci-fi-glass", "--out", d],
            capture_output=True, text=True,
        )
        self.assertEqual(r_init.returncode, 0, r_init.stderr)
        with open(os.path.join(d, "greybox.html"), encoding="utf-8") as fh:
            gb = fh.read()
        self.assertIn("Alias Quest", gb)
        self.assertIn("wide-summary", gb)

        r_alias = subprocess.run(
            [sys.executable, ROUTER, "--profile", "ship", "--from-scratch", "--cases", "hub,cards,modal,deck,onboarding", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r_alias.returncode, 0, r_alias.stderr)
        data = json.loads(r_alias.stdout)
        self.assertEqual(data["unknownCases"], [])
        paths = [c["path"] for c in data["checklists"]]
        self.assertIn("checklists/components/panel-card.md", paths)
        self.assertIn("checklists/ui/popup-dialog.md", paths)
        self.assertIn("checklists/ui/tutorial-ftue.md", paths)

    def test_v60_stage_scoped_routing_token_savings(self):
        base = [sys.executable, ROUTER, "--profile", "ship", "--from-scratch", "--cases", "lobby,card,shop,hud", "--json"]
        d0 = json.loads(subprocess.run(base + ["--stage", "0"], capture_output=True, text=True, check=True).stdout)
        dA = json.loads(subprocess.run(base + ["--stage", "A"], capture_output=True, text=True, check=True).stdout)
        dB = json.loads(subprocess.run(base + ["--stage", "B"], capture_output=True, text=True, check=True).stdout)
        dAll = json.loads(subprocess.run(base + ["--stage", "all"], capture_output=True, text=True, check=True).stdout)

        self.assertEqual(d0["stage"], "0")
        self.assertEqual([c["path"] for c in d0["checklists"]], [
            "checklists/ui/architecture-flow.md",
            "checklists/cross-cutting/art-bible-kit.md",
        ])
        self.assertTrue(d0["stage0Commands"] and not d0["stageACommands"] and not d0["stageBCommands"])
        self.assertLess(d0["estimatedTokens"], 1000)

        self.assertEqual(dA["stage"], "A")
        self.assertEqual(len(dA["checklists"]), 3)
        self.assertTrue(dA["stageACommands"] and not dA["stage0Commands"] and not dA["stageBCommands"])
        self.assertLess(dA["estimatedTokens"], 1200)

        self.assertEqual(dB["stage"], "B")
        self.assertIn("checklists/cross-cutting/visual-craft.md", [c["path"] for c in dB["checklists"]])
        self.assertNotIn("checklists/ui/architecture-flow.md", [c["path"] for c in dB["checklists"]])
        self.assertTrue(dB["stageBCommands"] and not dB["stage0Commands"] and not dB["stageACommands"])
        self.assertLess(d0["estimatedTokens"] + dA["estimatedTokens"], dAll["estimatedTokens"] * 0.25)

    def test_v60_unreal_python_gate_adapter_and_defects(self):
        ue_cli = os.path.join(ROOT, "scripts", "adapters", "unreal", "unreal_geometry_gate.py")
        val_cli = os.path.join(ROOT, "scripts", "validate_gate_report.py")
        d = tempfile.mkdtemp()
        out_json = os.path.join(d, "ue_gate.json")
        r_ue = subprocess.run([sys.executable, ue_cli, "--self-test", "--out", out_json], capture_output=True, text=True)
        self.assertEqual(r_ue.returncode, 0, r_ue.stdout + r_ue.stderr)
        r_val = subprocess.run(
            [sys.executable, val_cli, out_json, "--require-all-bands", "--require-focus", "--require-motion", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r_val.returncode, 0, r_val.stdout + r_val.stderr)
        res = json.loads(r_val.stdout)
        self.assertEqual(res["engine"], "unreal")
        self.assertEqual(res["viewportCount"], 6)

        # Verify evaluator detects sibling overlap + offscreen defect
        sys.path.insert(0, os.path.dirname(ue_cli))
        import unreal_geometry_gate as ue_gate  # noqa: E402
        bad_widgets = [
            {"name": "Btn_A", "role": "interactive", "x": 10, "y": 10, "w": 120, "h": 48},
            {"name": "Btn_B", "role": "interactive", "x": 60, "y": 20, "w": 120, "h": 48},
            {"name": "Btn_Off", "role": "interactive", "x": 350, "y": 10, "w": 100, "h": 48},
        ]
        bad_row = ue_gate.evaluate_viewport_widgets(bad_widgets, 390, 844)
        self.assertFalse(bad_row["ok"])
        self.assertTrue(bad_row["overlaps"])
        self.assertIn("Btn_Off", bad_row["offscreen"])

    def test_v60_scenarios_and_scorer_flow_flag(self):
        scen_path = os.path.join(ROOT, "evals", "multi_model", "scenarios.json")
        with open(scen_path, encoding="utf-8") as fh:
            data = json.load(fh)
        self.assertEqual(data["schemaVersion"], "6.0")
        ids = [s["id"] for s in data["scenarios"]]
        self.assertEqual(len(ids), 10)
        self.assertIn("S7-match3-puzzle-board", ids)
        self.assertIn("S8-landscape-brawler-hud", ids)
        self.assertIn("S9-hero-shooter-select-hud", ids)
        self.assertIn("S10-action-roguelike-boon-arcana", ids)

        scorer = os.path.join(ROOT, "evals", "multi_model", "score_submission.py")
        r_help = subprocess.run([sys.executable, scorer, "--help"], capture_output=True, text=True)
        self.assertEqual(r_help.returncode, 0)
        self.assertIn("--flow", r_help.stdout)
        self.assertIn("--walk-screens", r_help.stdout)

    def test_v73_static_clipped_border_and_cross_svg_refs(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import check_static  # noqa: E402
        d = tempfile.mkdtemp()
        bad = os.path.join(d, "bad.html")
        with open(bad, "w", encoding="utf-8") as fh:
            fh.write("""<!doctype html><style>
            .cta { border: 2px solid #fef3c7; clip-path: polygon(10px 0, 100% 0, 100% 100%, 0 100%); font-variant-numeric: tabular-nums; padding: env(safe-area-inset-top); }
            button:focus-visible { outline: 2px solid #fbbf24; } button:active { transform: scale(.97); }
            @media (prefers-reduced-motion: reduce) { * { animation: none; } }
            </style><script>let busy=false;</script>
            <svg viewBox="0 0 100 40"><defs><linearGradient id="g1"><stop offset="0%" stop-color="#fde68a"/></linearGradient></defs><path d="M0 0h100v40H0z" fill="url(#g1)"/></svg>
            <svg viewBox="0 0 100 40"><path d="M0 0h100v40H0z" fill="url(#g1)"/></svg>""")
        r_bad = check_static.scan(bad, profile="ship")
        by_id = {f["id"]: f["status"] for f in r_bad["findings"]}
        self.assertTrue(r_bad["failed"])
        self.assertEqual(by_id["no_clipped_border_buttons"], "FAIL")
        self.assertEqual(by_id["self_contained_svg_fills"], "FAIL")

        good = os.path.join(d, "good.html")
        with open(good, "w", encoding="utf-8") as fh:
            fh.write("""<!doctype html><style>
            .cta { border: none; font-variant-numeric: tabular-nums; padding: env(safe-area-inset-top); }
            button:focus-visible { outline: 2px solid #fbbf24; } button:active { transform: scale(.97); }
            @media (prefers-reduced-motion: reduce) { * { animation: none; } }
            </style><script>let busy=false;</script>
            <svg viewBox="0 0 100 40"><defs><linearGradient id="gA"><stop offset="0%" stop-color="#fde68a"/></linearGradient></defs><path d="M0 0h100v40H0z" fill="url(#gA)"/></svg>
            <svg viewBox="0 0 100 40"><defs><linearGradient id="gB"><stop offset="0%" stop-color="#fde68a"/></linearGradient></defs><path d="M0 0h100v40H0z" fill="url(#gB)"/></svg>""")
        r_good = check_static.scan(good, profile="ship")
        by_id_g = {f["id"]: f["status"] for f in r_good["findings"]}
        self.assertFalse(r_good["failed"])
        self.assertEqual(by_id_g["no_clipped_border_buttons"], "PASS")
        self.assertEqual(by_id_g["self_contained_svg_fills"], "PASS")

    def test_v73_runtime_walk_screens_catches_hidden_svg_and_contrast(self):
        rt_cli = os.path.join(ROOT, "scripts", "check_web_runtime.py")
        d = tempfile.mkdtemp()
        broken = os.path.join(d, "broken_tabs.html")
        with open(broken, "w", encoding="utf-8") as fh:
            fh.write("""<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1">
            <style>
              body{margin:0;background:#14100d;color:#f5efe6;font-family:sans-serif}
              .view{display:none;padding:16px}.view.active{display:block}
              .cta{position:relative;width:220px;height:48px;background:transparent;border:none;color:#14100d;font-weight:700}
              .cta svg{position:absolute;inset:0;width:100%;height:100%;z-index:0}
              .cta span{position:relative;z-index:1}
              nav{display:flex;gap:8px;padding:12px}
              nav button{min-height:44px;padding:0 16px;background:#261f1a;color:#f5efe6;border:1px solid #b08748}
            </style>
            <section id="v-home" class="view active">
              <button class="cta"><svg viewBox="0 0 220 48"><defs><linearGradient id="homeGrad"><stop offset="0%" stop-color="#fde68a"/></linearGradient></defs><rect width="220" height="48" fill="url(#homeGrad)"/></svg><span>PLAY</span></button>
            </section>
            <section id="v-hero" class="view">
              <button id="btn-forge" class="cta"><svg viewBox="0 0 220 48"><rect width="220" height="48" fill="url(#homeGrad)"/></svg><span>FORGE</span></button>
            </section>
            <nav>
              <button data-tab="home" class="active" onclick="go('home')">Home</button>
              <button data-tab="hero" onclick="go('hero')">Hero</button>
            </nav>
            <script>function go(t){document.querySelectorAll('.view').forEach(v=>v.classList.toggle('active',v.id==='v-'+t));}</script>""")
        r = subprocess.run(
            [sys.executable, rt_cli, broken, "--sizes", "390x844", "--walk-screens", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 1, "Expected broken hidden-tab SVG gradient to fail --walk-screens")
        rows = json.loads(r.stdout)
        self.assertFalse(rows[0]["ok"])
        walk = rows[0]["screenWalk"]
        self.assertEqual(len(walk), 1)
        self.assertFalse(walk[0]["ok"])
        self.assertTrue(walk[0]["brokenSvgRefs"])
        self.assertTrue(walk[0]["lowContrastBtns"])

    def test_v73_visual_focal_concentration_metric(self):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import check_visual_a11y  # noqa: E402
        from PIL import Image, ImageDraw
        d = tempfile.mkdtemp()
        p = os.path.join(d, "focal.png")
        im = Image.new("RGB", (200, 300), (16, 14, 12))
        dr = ImageDraw.Draw(im)
        dr.rectangle([40, 210, 160, 260], fill=(245, 190, 60))
        im.save(p)
        res = check_visual_a11y.audit_image(p)
        self.assertTrue(res["ok"])
        self.assertIn("focalHighlightPct", res)
        self.assertLess(res["focalHighlightPct"], 35.0)
        self.assertEqual(res["warnings"], [])

    def test_v75_bake_ui_textures_all_presets(self):
        baker = os.path.join(ROOT, "scripts", "bake_ui_textures.py")
        out_dir = tempfile.mkdtemp()
        r = subprocess.run(
            [sys.executable, baker, "--preset", "all", "--out", out_dir, "--size", "64", "--css-vars", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["count"], 32)
        self.assertTrue(os.path.exists(data["manifest"]))
        self.assertTrue(os.path.exists(data["css"]))
        with open(data["manifest"], encoding="utf-8") as fh:
            manifest = json.load(fh)
        self.assertEqual(manifest["tileSize"], 64)
        self.assertEqual(len(manifest["textures"]), 32)
        from PIL import Image
        for entry in manifest["textures"]:
            fpath = os.path.join(out_dir, entry["file"])
            self.assertTrue(os.path.exists(fpath))
            with Image.open(fpath) as im:
                self.assertEqual(im.size, (64, 64))
        with open(data["css"], encoding="utf-8") as fh:
            css = fh.read()
        self.assertIn("--tex-dark-fantasy-obsidian-stone:", css)
        self.assertIn("--tex-hextech-brass-hextech-brass:", css)

    def test_v80_bake_ui_textures_chrome_sprites(self):
        baker = os.path.join(ROOT, "scripts", "bake_ui_textures.py")
        out_dir = tempfile.mkdtemp()
        r = subprocess.run(
            [sys.executable, baker, "--preset", "hextech-brass", "--out", out_dir, "--size", "64", "--chrome", "--css-vars", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 0, r.stderr)
        data = json.loads(r.stdout)
        self.assertEqual(data["count"], 4)
        self.assertEqual(data["chromeCount"], 5)
        with open(data["manifest"], encoding="utf-8") as fh:
            manifest = json.load(fh)
        self.assertEqual(len(manifest["chrome"]), 5)
        by_name = {c["name"]: c for c in manifest["chrome"]}
        self.assertEqual(by_name["panel_frame_9slice"]["sliceInsets"], [48, 48, 48, 48])
        self.assertEqual(by_name["button_crest_9slice"]["sliceInsets"], [44, 24, 44, 24])
        from PIL import Image
        with Image.open(os.path.join(out_dir, by_name["medallion_frame"]["file"])) as med:
            self.assertEqual(med.mode, "RGBA")
            # Center socket must be transparent alpha so icon art layers cleanly behind bezel
            self.assertEqual(med.getpixel((med.width // 2, med.height // 2))[3], 0)
        with open(data["css"], encoding="utf-8") as fh:
            css = fh.read()
        self.assertIn("--chrome-panel-frame-9slice:", css)
        self.assertIn("--chrome-medallion-frame:", css)

    def test_v80_static_dewebification_gates(self):
        d = tempfile.mkdtemp()
        slop = os.path.join(d, "saas.html")
        with open(slop, "w", encoding="utf-8") as fh:
            fh.write("""<!doctype html><style>
            body{background:#12171f;padding-top:env(safe-area-inset-top);font-variant-numeric:tabular-nums}
            button:focus-visible{outline:2px solid #fff}button:active{transform:scale(.98)}
            @media(prefers-reduced-motion:reduce){*{transition:none}}
            .p1{border-radius:999px}.p2{border-radius:999px}.p3{border-radius:999px}.p4{border-radius:999px}.p5{border-radius:999px}
            </style><select><option>All</option></select><button>...</button>
            <span>Active</span><span>Active</span><span>Inactive</span><script>let busy=false;</script>""")
        r = subprocess.run([sys.executable, STATIC, slop, "--profile", "ship", "--json"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        by_id = {f["id"]: f["status"] for f in json.loads(r.stdout)["findings"]}
        self.assertEqual(by_id["no_native_web_controls"], "FAIL")
        self.assertEqual(by_id["no_pill_badge_spam"], "FAIL")
        self.assertEqual(by_id["no_robotic_status_badges"], "FAIL")

    def test_v82_cyberpunk_rpg_scaffold_and_chrome(self):
        d = tempfile.mkdtemp()
        scaffolder = os.path.join(ROOT, "scripts", "init_game_ui.py")
        flow_checker = os.path.join(ROOT, "scripts", "check_flow_graph.py")
        baker = os.path.join(ROOT, "scripts", "bake_ui_textures.py")

        # 1. Scaffold cyberpunk-rpg with cyberpunk-noir style & validate flow graph
        ui_dir = os.path.join(d, "cp_ui")
        r = subprocess.run(
            [sys.executable, scaffolder, "--name", "Neon Veil", "--genre", "cyberpunk-rpg", "--style", "cyberpunk-noir", "--platform", "pc-console", "--out", ui_dir],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        rf = subprocess.run([sys.executable, flow_checker, os.path.join(ui_dir, "screen_flow.json")], capture_output=True, text=True)
        self.assertEqual(rf.returncode, 0, rf.stderr + rf.stdout)

        # 2. Bake cyberpunk-noir textures + 9-slice chrome sprites
        tex_dir = os.path.join(d, "cp_tex")
        rb = subprocess.run(
            [sys.executable, baker, "--preset", "cyberpunk-noir", "--out", tex_dir, "--size", "64", "--chrome", "--json"],
            capture_output=True, text=True,
        )
        self.assertEqual(rb.returncode, 0, rb.stderr)
        data = json.loads(rb.stdout)
        self.assertEqual(data["count"], 4)
        self.assertEqual(data["chromeCount"], 5)


if __name__ == "__main__":
    unittest.main()
