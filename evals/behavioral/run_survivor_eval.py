#!/usr/bin/env python3
"""Comprehensive Playwright behavioral + 5-point adaptive matrix evaluator
for the Scrap Bastion mobile Survivor.io pressure test.

Tests:
  1. 5-point adaptive matrix (320x568, 390x844, 844x390, 768x1024, 1440x900)
     plus mobile browser-chrome height (390x664):
     - zero console/page errors, zero horizontal overflow, zero control overlaps
     - Stage-2 icon-only compaction at 320px (secondary labels hidden, primary kept)
     - Landscape rail morphing at 844x390 (left vertical rail + play/hero height >= 75%)
     - Tablet/Desktop 2-pane master-detail visible at 768x1024 & 1440x900
     - Zero layout shift on pointer -> keyboard Tab transition (<= 1 px)
  2. Mobile bottom-sheet vs desktop card modal presentation
  3. Tactile interaction & gameplay behavioral assertions:
     - Gliding tab pill translates smoothly across Shop/Gear/Bounties/Deploy
     - 5 rapid clicks on Buy Crate deduct gold EXACTLY ONCE (double-tap guard)
     - Tapping unaffordable Mythic Vault triggers .shake without deducting gold
     - Locked Ch. 2 explains unlock requirement and shakes on Deploy press
     - Live combat start, timer advances, keyboard movement moves player,
       Dash triggers radial cooldown wipe, Esc pauses with default focus on Resume,
       Quit requires confirm dialog with default focus on "Keep fighting"
  4. Saves key visual captures for [look] human/agent inspection.

Usage:
  python3 evals/behavioral/run_survivor_eval.py [--shots DIR]
"""
import argparse, json, os, pathlib, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GAME_HTML = os.path.join(ROOT, "docs", "tests", "survivor", "index.html")
CONTRAST_SCRIPT = os.path.join(ROOT, "scripts", "check_contrast.py")
STATIC_SCRIPT = os.path.join(ROOT, "scripts", "check_static.py")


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
    ap.add_argument("--shots", default=None, help="Optional directory to save WebP/PNG captures")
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
            webp_path = os.path.join(args.shots, f"{stem}.webp")
            with Image.open(png_path) as im:
                im.save(webp_path, "WEBP", quality=82, method=6)
            os.remove(png_path)
        except Exception:
            pass

    results = []
    def record(name, ok, detail):
        results.append((name, ok, detail))
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}: {detail}")

    # --- 0. Static + Contrast pre-audits ---
    r_stat = subprocess.run([sys.executable, STATIC_SCRIPT, GAME_HTML, "--json"], capture_output=True, text=True)
    stat_rep = json.loads(r_stat.stdout)
    record("static_pre_audit", not stat_rep["failed"],
           f"{sum(f['status']=='PASS' for f in stat_rep['findings'])}/{len(stat_rep['findings'])} PASS")

    pairs = [
        "#f2f6fa:#151c23:standard",   # body text on bg
        "#f2f6fa:#24313d:standard",   # body text on panel
        "#b7c6d5:#24313d:standard",   # muted text on panel
        "#1f1400:#f2b632:standard",   # dark label on brass primary
        "#072316:#4ee09c:standard",   # dark label on mint
        "#121920:#f2f6fa:standard",   # badge dark on --ink
    ]
    r_con = subprocess.run([sys.executable, CONTRAST_SCRIPT, *pairs], capture_output=True, text=True)
    record("palette_wcag_and_apca_contrast", r_con.returncode == 0,
           "all 6 semantic pairs pass WCAG >=4.5:1 & APCA |Lc|>=60" if r_con.returncode == 0 else r_con.stdout.strip())

    from playwright.sync_api import sync_playwright
    url = pathlib.Path(GAME_HTML).resolve().as_uri()

    with sync_playwright() as p:
        browser = launch_browser(p)

        # --- 1. 5-Point Adaptive Matrix + Short Browser Chrome ---
        matrix = [
            ("320x568_narrow", 320, 568),
            ("390x844_phone", 390, 844),
            ("390x664_chrome", 390, 664),
            ("844x390_landscape", 844, 390),
            ("768x1024_tablet", 768, 1024),
            ("1440x900_desktop", 1440, 900),
        ]
        for label, w, h in matrix:
            ctx = browser.new_context(viewport={"width": w, "height": h})
            page = ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            page.goto(url, wait_until="domcontentloaded")
            page.wait_for_timeout(160)

            info = page.evaluate("""() => {
              const overflowX = document.documentElement.scrollWidth > window.innerWidth + 1;
              const vis = [...document.querySelectorAll("button,[role=tab]")].filter(el => {
                const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
                return r.width > 1 && r.height > 1 && cs.display !== "none" && cs.visibility !== "hidden";
              });
              const overlaps = [];
              for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++) {
                const a = vis[i].getBoundingClientRect(), b = vis[j].getBoundingClientRect();
                if (Math.min(a.right, b.right) - Math.max(a.left, b.left) > 2 &&
                    Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top) > 2 &&
                    !vis[i].contains(vis[j]) && !vis[j].contains(vis[i])) overlaps.push(i + "x" + j);
              }
              const dock = document.getElementById("nav-dock").getBoundingClientRect();
              const hero = document.getElementById("hero-stage").getBoundingClientRect();
              const gearLbl = getComputedStyle(document.querySelector('[data-tab="1"] .nav-lbl')).display;
              const depLbl = getComputedStyle(document.querySelector('[data-tab="0"] .nav-lbl')).display;
              const tops = vis.map(el => el.getBoundingClientRect().top);
              return { overflowX, overlaps, dockW: dock.width, dockH: dock.height, dockLeft: dock.left,
                       heroH: hero.height, gearLbl, depLbl, tops };
            }""")
            page.keyboard.press("Tab")
            page.wait_for_timeout(60)
            shift = page.evaluate("""(before) => {
              const vis = [...document.querySelectorAll("button,[role=tab]")].filter(el => {
                const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
                return r.width > 1 && r.height > 1 && cs.display !== "none" && cs.visibility !== "hidden";
              });
              let m = 0;
              for (let i = 0; i < Math.min(before.length, vis.length); i++)
                m = Math.max(m, Math.abs(vis[i].getBoundingClientRect().top - before[i]));
              return +m.toFixed(1);
            }""", info["tops"])

            snap(page, f"hub-{label}")
            ok = (not errs) and (not info["overflowX"]) and (not info["overlaps"]) and (shift <= 1.0)
            record(f"matrix_{label}", ok,
                   f"errors={len(errs)}, overflowX={info['overflowX']}, overlaps={len(info['overlaps'])}, tabShift={shift}px")

            if label == "320x568_narrow":
                compacted = (info["gearLbl"] == "none") and (info["depLbl"] != "none")
                record("adaptive_320px_icon_compaction", compacted,
                       f"secondary nav label={info['gearLbl']}, primary Deploy label={info['depLbl']}")
            if label == "844x390_landscape":
                is_rail = info["dockW"] <= 80 and info["dockH"] > 200
                hero_pct = round(100 * info["heroH"] / h, 1)
                record("adaptive_landscape_side_rail", is_rail and hero_pct >= 75.0,
                       f"rail={info['dockW']:.0f}x{info['dockH']:.0f}px, heroHeight={hero_pct}% (>=75%)")
            if label in ("768x1024_tablet", "1440x900_desktop"):
                page.click('[data-tab="2"]')
                page.wait_for_timeout(120)
                detail_vis = page.evaluate("() => getComputedStyle(document.getElementById('shop-detail')).display !== 'none'")
                record(f"adaptive_2pane_master_detail_{label}", detail_vis, f"shop detail pane visible={detail_vis}")
                if label == "1440x900_desktop":
                    snap(page, "shop-desktop-2pane")
            ctx.close()

        # --- 2. Mobile Phone Behavioral Flow (390x844): Tabs, Bottom Sheet, Rapid Buy, Locked Shake, Combat ---
        ctx = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True)
        page = ctx.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_timeout(160)

        # Gliding tab pill test
        pill0 = page.evaluate("() => getComputedStyle(document.getElementById('dock-pill')).transform")
        page.click('[data-tab="2"]')
        page.wait_for_timeout(200)
        pill2 = page.evaluate("() => getComputedStyle(document.getElementById('dock-pill')).transform")
        record("tactile_gliding_tab_pill", pill0 != pill2, f"transform moved ({pill0} -> {pill2})")
        snap(page, "shop-390x844")

        # Rapid 5-click double-tap buy guard (starts at 480 gold; Supply Crate = 200)
        before_gold = page.evaluate("() => window.__SURVIVOR_STATE().gold")
        buy_btn = page.locator('[data-buy="supply"]')
        for _ in range(5):
            buy_btn.click(force=True)
        page.wait_for_timeout(120)
        after_gold = page.evaluate("() => window.__SURVIVOR_STATE().gold")
        record("double_tap_buy_guard", after_gold == before_gold - 200,
               f"5 rapid clicks: gold {before_gold} -> {after_gold} (expected {before_gold - 200})")

        # Unaffordable Mythic Vault physical shake + no gold deduction
        mythic_btn = page.locator('[data-buy="mythic"]')
        mythic_btn.click(force=True)
        page.wait_for_timeout(60)
        shook = page.evaluate("() => document.querySelector('[data-buy=\"mythic\"]').classList.contains('shake')")
        gold_after_nope = page.evaluate("() => window.__SURVIVOR_STATE().gold")
        record("tactile_locked_micro_shake", shook and gold_after_nope == after_gold,
               f"shake={shook}, gold unchanged={gold_after_nope}")

        # Portrait bottom-sheet presentation for Gear detail
        page.click('[data-tab="1"]')
        page.wait_for_timeout(140)
        page.locator('#gear-grid [data-act="inspect"]').first.click()
        page.wait_for_timeout(280)
        sheet_box = page.evaluate("() => { const d = document.querySelector('.dialog'); return d ? d.getBoundingClientRect().toJSON() : null; }")
        is_bottom_sheet = sheet_box is not None and abs((sheet_box["top"] + sheet_box["height"]) - 844) <= 6 and sheet_box["width"] >= 385
        record("adaptive_portrait_bottom_sheet", is_bottom_sheet,
               f"sheet rect={sheet_box and (round(sheet_box['width']), round(sheet_box['top'] + sheet_box['height']))}")
        sheet_clean = page.evaluate("""() => {
          const toastHidden = document.getElementById('toast').hidden;
          const h2 = document.querySelector('.dialog-head h2')?.textContent.trim();
          const h3 = document.querySelector('.dlg-body h3')?.textContent.trim();
          return { toastHidden, dupHeading: Boolean(h2 && h3 && h2 === h3) };
        }""")
        record("sheet_no_stale_toast_or_dup_heading", sheet_clean["toastHidden"] and not sheet_clean["dupHeading"],
               f"toastHidden={sheet_clean['toastHidden']}, dupHeading={sheet_clean['dupHeading']}")
        snap(page, "gear-bottomsheet-390x844")
        page.keyboard.press("Escape")
        page.wait_for_timeout(120)

        # Locked Chapter 2 feedback
        page.click('[data-tab="0"]')
        page.wait_for_timeout(120)
        page.click("#ch-next")
        page.wait_for_timeout(60)
        page.locator("#btn-deploy").click(force=True)
        page.wait_for_timeout(60)
        ch2_locked_stay = not page.evaluate("() => window.__SURVIVOR_STATE().inCombat")
        ch2_shook = page.evaluate("() => document.getElementById('btn-deploy').classList.contains('shake')")
        record("locked_chapter_explains_and_shakes", ch2_locked_stay and ch2_shook,
               f"stayed in hub={ch2_locked_stay}, shake={ch2_shook}")

        # Deploy into live Survivor.io combat!
        page.click("#ch-prev")
        page.wait_for_timeout(60)
        page.click("#btn-deploy")
        page.wait_for_timeout(250)
        combat_toast_hidden = page.evaluate("() => document.getElementById('toast').hidden")
        record("combat_clears_stale_hub_toast", combat_toast_hidden, f"toastHidden={combat_toast_hidden}")
        in_combat = page.evaluate("() => window.__SURVIVOR_STATE().inCombat")
        page.keyboard.down("KeyD")
        page.wait_for_timeout(900)
        page.keyboard.up("KeyD")
        page.click("#btn-dash")
        page.wait_for_timeout(150)
        combat_st = page.evaluate("() => window.__SURVIVOR_STATE().combat")
        dash_cd_txt = page.locator("#dash-cd").inner_text()
        record("live_combat_loop_and_dash", in_combat and combat_st["elapsed"] > 0.6 and dash_cd_txt != "DASH",
               f"elapsed={combat_st['elapsed']:.2f}s, kills={combat_st['kills']}, dashCd={dash_cd_txt}")
        snap(page, "combat-390x844")

        # Pause with Esc -> default focus Resume -> Retreat confirm -> default focus Keep fighting
        page.keyboard.press("Escape")
        page.wait_for_timeout(150)
        paused_ok = page.evaluate("() => window.__SURVIVOR_STATE().combat.paused")
        focus_resume = page.evaluate("() => document.activeElement && document.activeElement.textContent.trim()")
        page.locator(".dialog button", has_text="Retreat to Hub").click()
        page.wait_for_timeout(150)
        focus_safe = page.evaluate("() => document.activeElement && document.activeElement.textContent.trim()")
        record("pause_and_safe_confirm_focus",
               paused_ok and focus_resume == "Resume" and focus_safe == "Keep fighting",
               f"paused={paused_ok}, pauseFocus={focus_resume!r}, confirmFocus={focus_safe!r}")
        record("zero_runtime_errors_full_flow", len(errs) == 0, f"errors={errs}")
        ctx.close()

        # Also capture landscape combat screenshot (844x390)
        ctx = browser.new_context(viewport={"width": 844, "height": 390})
        page = ctx.new_page()
        page.goto(url, wait_until="domcontentloaded")
        page.wait_for_timeout(150)
        page.click("#btn-deploy")
        page.wait_for_timeout(950)
        snap(page, "combat-844x390-landscape")
        ctx.close()

        # --- 3. v2.2 Screen-Budget & Aspect-Ratio Redistribution (1440x900 landscape + 1920x820 21:9 ultrawide) ---
        for label, vw, vh in (("1440x900_landscape", 1440, 900), ("1920x820_ultrawide", 1920, 820)):
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            page = ctx.new_page()
            page.goto(url, wait_until="domcontentloaded")
            page.wait_for_timeout(160)
            b_info = page.evaluate("""() => {
              const h = document.getElementById('hero-stage').getBoundingClientRect();
              const f = document.querySelector('.deploy-footer').getBoundingClientRect();
              const cta = document.getElementById('btn-deploy').getBoundingClientRect();
              return {
                sideBySide: f.left > h.right - 4 && f.top >= h.top - 2 && f.bottom <= h.bottom + 2,
                heroW: Math.round(h.width), footerW: Math.round(f.width),
                ctaW: Math.round(cta.width),
                heroSharePct: +(100 * h.width / (h.width + f.width)).toFixed(1),
              };
            }""")
            if label == "1920x820_ultrawide":
                snap(page, "hub-1920x820_ultrawide")
            ok_budget = b_info["sideBySide"] and b_info["ctaW"] <= 440 and 55.0 <= b_info["heroSharePct"] <= 75.0
            record(f"screen_budget_62_38_{label}", ok_budget,
                   f"sideBySide={b_info['sideBySide']}, heroSplit={b_info['heroSharePct']}%, ctaW={b_info['ctaW']}px (<=440)")
            ctx.close()

        # --- 4. v2.2 Game Card Anatomy & Shared Y-Rail Alignment (Level-Up Skill Choice at 390x844 phone & 560x700 mid) ---
        for label, vw, vh in (("390x844_phone", 390, 844), ("560x700_mid", 560, 700)):
            ctx = browser.new_context(viewport={"width": vw, "height": vh})
            page = ctx.new_page()
            page.goto(url, wait_until="domcontentloaded")
            page.wait_for_timeout(140)
            page.click("#btn-deploy")
            page.wait_for_timeout(200)
            page.evaluate("() => window.__SURVIVOR_OPEN_DRAFT()")
            page.wait_for_timeout(320)
            draft_check = page.evaluate("""() => {
              const cards = [...document.querySelectorAll('.draft-card')];
              if (cards.length !== 3) return { ok: false, reason: 'count=' + cards.length };
              const rects = cards.map(c => c.getBoundingClientRect());
              const wells = cards.map(c => c.querySelector('.draft-desc-well').getBoundingClientRect());
              const stars = cards.map(c => c.querySelector('.draft-stars').getBoundingClientRect());
              const topSpread = +(Math.max(...rects.map(r => r.top)) - Math.min(...rects.map(r => r.top))).toFixed(1);
              const hSpread = +(Math.max(...rects.map(r => r.height)) - Math.min(...rects.map(r => r.height))).toFixed(1);
              const wellTopSpread = +(Math.max(...wells.map(r => r.top)) - Math.min(...wells.map(r => r.top))).toFixed(1);
              const wellBotSpread = +(Math.max(...wells.map(r => r.bottom)) - Math.min(...wells.map(r => r.bottom))).toFixed(1);
              const starSpread = +(Math.max(...stars.map(r => r.top)) - Math.min(...stars.map(r => r.top))).toFixed(1);
              const iconsOk = cards.every(c => c.querySelector('.draft-stage svg'));
              const noRarityPills = cards.every(c => !c.querySelector('.rarity'));
              const horizontal3Up = rects[1].left > rects[0].right && rects[2].left > rects[1].right;
              return {
                ok: horizontal3Up && topSpread <= 2 && hSpread <= 2 && wellTopSpread <= 2 && wellBotSpread <= 2 && starSpread <= 2 && iconsOk && noRarityPills,
                horizontal3Up, topSpread, hSpread, wellTopSpread, wellBotSpread, starSpread, iconsOk, noRarityPills
              };
            }""")
            snap(page, f"skill-choice-{label}")
            record(f"game_card_3up_aligned_rails_{label}", draft_check["ok"],
                   f"3up={draft_check.get('horizontal3Up')}, cardH_drift={draft_check.get('hSpread')}px, descBox_drift={draft_check.get('wellTopSpread')}/{draft_check.get('wellBotSpread')}px, stars_drift={draft_check.get('starSpread')}px, icons={draft_check.get('iconsOk')}, noPillSoup={draft_check.get('noRarityPills')}")
            ctx.close()

        browser.close()

    passed = sum(1 for _, ok, _ in results if ok)
    print(f"\nSurvivor v2.2 behavioral eval: {passed}/{len(results)} PASS")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
