#!/usr/bin/env python3
"""Automated Two-Stage Greybox-First (v3.0) pipeline evaluation suite.

Proves Stage A (greybox.html) passes Gate A across all 4 W/H aspect-ratio bands
including --stress mode, proves Stage B (index.html) preserves locked Stage A
geometry under the Non-Regression Invariant (greybox-workflow §10), and verifies
all interactive states, error/empty recovery, double-tap guards, and 3-up game
card zone alignment.

Usage:
  python3 evals/behavioral/run_greybox_pipeline_eval.py [--shots DIR]
"""
import argparse, json, os, pathlib, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIR = os.path.join(ROOT, "docs", "tests", "greybox-pipeline")
GREYBOX = os.path.join(DIR, "greybox.html")
SKINNED = os.path.join(DIR, "index.html")
STATIC = os.path.join(ROOT, "scripts", "check_static.py")
CONTRAST = os.path.join(ROOT, "scripts", "check_contrast.py")
RUNTIME = os.path.join(ROOT, "scripts", "check_web_runtime.py")


def launch_browser(p):
    for kw in ({"executable_path": "/usr/bin/google-chrome"}, {"executable_path": "/usr/bin/chromium"}, {}):
        if "executable_path" in kw and not os.path.exists(kw["executable_path"]):
            continue
        try:
            return p.chromium.launch(headless=True, **kw)
        except Exception:
            continue
    raise RuntimeError("Could not launch Chromium/Chrome")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default=None, help="Optional directory for Stage A vs Stage B WebP captures")
    args = ap.parse_args()
    if args.shots:
        os.makedirs(args.shots, exist_ok=True)

    def snap(page, stem):
        if not args.shots:
            return
        png_path = os.path.join(args.shots, f"{stem}.png")
        page.screenshot(path=png_path)
        try:
            from PIL import Image
            with Image.open(png_path) as im:
                im.save(os.path.join(args.shots, f"{stem}.webp"), "WEBP", quality=82, method=6)
            os.remove(png_path)
        except Exception:
            pass

    results = []
    def record(name, ok, detail):
        results.append((name, ok, detail))
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")

    # 1. Static audits (Stage A greybox profile + Stage B ship profile)
    r_sa = subprocess.run([sys.executable, STATIC, GREYBOX, "--profile", "greybox", "--json"], capture_output=True, text=True)
    sa = json.loads(r_sa.stdout)
    record("stageA_static_greybox_profile", not sa["failed"],
           f"{sum(f['status']=='PASS' for f in sa['findings'])}/{len(sa['findings'])} PASS")

    r_sb = subprocess.run([sys.executable, STATIC, SKINNED, "--profile", "ship", "--json"], capture_output=True, text=True)
    sb = json.loads(r_sb.stdout)
    record("stageB_static_ship_profile", not sb["failed"],
           f"{sum(f['status']=='PASS' for f in sb['findings'])}/{len(sb['findings'])} PASS")

    # 2. WCAG + APCA contrast on Stage B palette
    pairs = [
        "#f1f5fa:#141923:standard",
        "#f1f5fa:#263244:standard",
        "#b4c4d6:#263244:standard",
        "#1e1300:#f4b938:standard",
        "#05221e:#3ce0c8:standard",
    ]
    r_con = subprocess.run([sys.executable, CONTRAST, *pairs], capture_output=True, text=True)
    record("stageB_palette_wcag_apca", r_con.returncode == 0,
           "all 5 semantic pairs pass WCAG >=4.5:1 & APCA |Lc|>=60" if r_con.returncode == 0 else r_con.stdout.strip())

    # 3. 6-point Geometry Gate (normal + --stress) on BOTH Stage A & Stage B
    def run_gate(html, stress=False):
        cmd = [sys.executable, RUNTIME, html, "--hero", "#hero-stage", "--json"]
        if stress:
            cmd.append("--stress")
        r = subprocess.run(cmd, capture_output=True, text=True)
        return r.returncode == 0, json.loads(r.stdout)

    ok_a, data_a = run_gate(GREYBOX, False)
    ok_as, data_as = run_gate(GREYBOX, True)
    ok_b, data_b = run_gate(SKINNED, False)
    ok_bs, data_bs = run_gate(SKINNED, True)
    record("stageA_geometry_gate_6vp", ok_a, f"{sum(x['ok'] for x in data_a)}/{len(data_a)} PASS")
    record("stageA_geometry_gate_stress_6vp", ok_as, f"{sum(x['ok'] for x in data_as)}/{len(data_as)} PASS")
    record("stageB_geometry_gate_6vp", ok_b, f"{sum(x['ok'] for x in data_b)}/{len(data_b)} PASS")
    record("stageB_geometry_gate_stress_6vp", ok_bs, f"{sum(x['ok'] for x in data_bs)}/{len(data_bs)} PASS")

    # 4. Stage B Non-Regression Invariant: Stage B geometry matches locked Stage A bounds
    max_hero_delta = max(abs((a["heroPct"] or 0) - (b["heroPct"] or 0)) for a, b in zip(data_a, data_b))
    max_btn_delta = max(abs(a["maxBtnW"] - b["maxBtnW"]) for a, b in zip(data_a, data_b))
    record("stageB_non_regression_vs_greybox",
           max_hero_delta <= 2.5 and max_btn_delta <= 8,
           f"maxHeroDelta={max_hero_delta:.1f}% (<=2.5%), maxBtnDelta={max_btn_delta}px (<=8px)")

    # 5. Playwright side-by-side captures + interactive & 3-up card rail verification
    from playwright.sync_api import sync_playwright
    url_a = pathlib.Path(GREYBOX).resolve().as_uri()
    url_b = pathlib.Path(SKINNED).resolve().as_uri()

    with sync_playwright() as p:
        browser = launch_browser(p)

        # Capture Stage A vs Stage B comparisons (390x844 phone, 1440x900 desktop, 390x844 3-up Relic Draft)
        for tag, u in (("stageA-greybox", url_a), ("stageB-skinned", url_b)):
            for vp_lbl, vw, vh in (("390x844", 390, 844), ("1440x900", 1440, 900)):
                ctx = browser.new_context(viewport={"width": vw, "height": vh})
                page = ctx.new_page()
                page.goto(u, wait_until="domcontentloaded")
                page.wait_for_timeout(160)
                snap(page, f"{tag}-{vp_lbl}")
                if vp_lbl == "390x844":
                    page.evaluate("() => window.__PIPELINE_OPEN_DRAFT()")
                    page.wait_for_timeout(240)
                    snap(page, f"{tag}-draft-390x844")
                ctx.close()

        # Verify Stage B interactive flows on 390x844 phone
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True)
        page = ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(url_b, wait_until="domcontentloaded")
        page.wait_for_timeout(160)

        # 3-up Relic Draft aligned Y-rails on 390x844 phone
        page.evaluate("() => window.__PIPELINE_OPEN_DRAFT()")
        page.wait_for_timeout(260)
        draft = page.evaluate("""() => {
          const cards = [...document.querySelectorAll('.draft-card')];
          const rects = cards.map(c => c.getBoundingClientRect());
          const wells = cards.map(c => c.querySelector('.draft-desc-well').getBoundingClientRect());
          const stars = cards.map(c => c.querySelector('.draft-stars').getBoundingClientRect());
          const horizontal3Up = rects.length === 3 && rects[1].left > rects[0].right && rects[2].left > rects[1].right;
          const hSpread = +(Math.max(...rects.map(r => r.height)) - Math.min(...rects.map(r => r.height))).toFixed(1);
          const wTop = +(Math.max(...wells.map(r => r.top)) - Math.min(...wells.map(r => r.top))).toFixed(1);
          const wBot = +(Math.max(...wells.map(r => r.bottom)) - Math.min(...wells.map(r => r.bottom))).toFixed(1);
          const sTop = +(Math.max(...stars.map(r => r.top)) - Math.min(...stars.map(r => r.top))).toFixed(1);
          return { ok: horizontal3Up && hSpread <= 2 && wTop <= 2 && wBot <= 2 && sTop <= 2, horizontal3Up, hSpread, wTop, wBot, sTop };
        }""")
        record("stageB_3up_relic_cards_390x844", draft["ok"],
               f"3up={draft['horizontal3Up']}, cardH={draft['hSpread']}px, well={draft['wTop']}/{draft['wBot']}px, stars={draft['sTop']}px")
        page.keyboard.press("Escape")
        page.wait_for_timeout(120)

        # Gliding tab pill + Roster Empty State + Recovery
        p0 = page.evaluate("() => getComputedStyle(document.getElementById('dock-pill')).transform")
        page.click('[data-tab="1"]')
        page.wait_for_timeout(160)
        p1 = page.evaluate("() => getComputedStyle(document.getElementById('dock-pill')).transform")
        record("stageB_gliding_tab_pill", p0 != p1, f"{p0} -> {p1}")

        page.click("#btn-toggle-empty")
        page.wait_for_timeout(80)
        has_empty = page.locator("#btn-restore-sq").is_visible()
        page.click("#btn-restore-sq")
        page.wait_for_timeout(80)
        restored = page.locator("#roster-grid .card").count() == 3
        record("stageB_empty_state_and_recovery", has_empty and restored, f"emptyVisible={has_empty}, restored3={restored}")

        # Shop double-tap guard + locked shake
        page.click('[data-tab="2"]')
        page.wait_for_timeout(140)
        g0 = page.evaluate("() => window.__PIPELINE_STATE().gold")
        btn = page.locator('[data-buy="crate"]')
        for _ in range(5):
            btn.click(force=True)
        page.wait_for_timeout(120)
        g1 = page.evaluate("() => window.__PIPELINE_STATE().gold")
        record("stageB_double_tap_buy_guard", g1 == g0 - 200, f"5 clicks: {g0} -> {g1}")

        page.locator('[data-buy="vault"]').click(force=True)
        page.wait_for_timeout(60)
        shook = page.evaluate("() => document.querySelector('[data-buy=\"vault\"]').classList.contains('shake')")
        record("stageB_locked_micro_shake", shook, f"shake={shook}")

        # Settings error state recovery
        page.click('[data-tab="3"]')
        page.wait_for_timeout(120)
        page.click("#btn-sim-err")
        page.wait_for_timeout(120)
        err_focus = page.evaluate("() => document.activeElement && document.activeElement.textContent.trim()")
        page.click("#err-retry")
        page.wait_for_timeout(80)
        modal_closed = page.evaluate("() => document.getElementById('modal-host').hidden")
        record("stageB_error_recovery_and_focus", err_focus == "Retry Sync" and modal_closed,
               f"defaultFocus={err_focus!r}, closed={modal_closed}")
        record("stageB_zero_runtime_errors", len(errs) == 0, f"errors={errs}")
        ctx.close()
        browser.close()

    passed = sum(1 for _, ok, _ in results if ok)
    print(f"\nGreybox-First v3.0 pipeline eval: {passed}/{len(results)} PASS")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
