#!/usr/bin/env python3
"""Python Playwright Geometry Gate & 6-point adaptive runtime auditor for web/HTML game builds.

Sweeps all four width-to-height aspect-ratio bands
(320x568, 390x844, 844x390, 768x1024, 1440x900, 1920x820) and checks:
  - zero console/page errors
  - zero horizontal overflow
  - zero visible sibling overlaps (interactive controls + leaf text/labels/toasts)
  - zero text spill / clipping on non-scrollable elements
  - zero off-screen visible interactive controls
  - minimum rendered font size
  - zero layout shift (<= 1 px) on pointer -> keyboard Tab
  - live screen-budget telemetry (chrome %, optional --hero %, max button width)
  - optional --stress mode (expands visible strings ~1.45x and counters to 999,999)

Usage:
  python3 scripts/check_web_runtime.py <url-or-html-path> [--sizes WxH,...] [--hero SEL] [--stress] [--shots DIR] [--json]
"""
import argparse, json, os, pathlib, sys


def launch_browser(p):
    for kw in ({"executable_path": "/usr/bin/google-chrome"}, {"executable_path": "/usr/bin/chromium"}, {}):
        if "executable_path" in kw and not os.path.exists(kw["executable_path"]):
            continue
        try:
            return p.chromium.launch(headless=True, **kw)
        except Exception:
            continue
    raise RuntimeError("Could not launch Chromium/Chrome via Playwright")


STRESS_JS = """() => {
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const nodes = [];
  let n;
  while ((n = walk.nextNode())) nodes.push(n);
  for (const tn of nodes) {
    const p = tn.parentElement;
    if (!p || p.closest("script,style,svg,[data-no-stress]")) continue;
    const cs = getComputedStyle(p);
    if (cs.display === "none" || cs.visibility === "hidden") continue;
    const raw = tn.nodeValue.trim();
    if (!raw || /^\\d{2}:\\d{2}$/.test(raw) || raw.length > 60) continue;
    if (/^\\d[\\d,]*$/.test(raw)) {
      tn.nodeValue = tn.nodeValue.replace(raw, "999,999");
    } else if (/^[A-Za-z][A-Za-z0-9\\s·+-]{2,28}$/.test(raw)) {
      tn.nodeValue = tn.nodeValue.replace(raw, raw + "++");
    }
  }
}"""

AUDIT_JS = """(heroSel) => {
  const vw = window.innerWidth, vh = window.innerHeight, vpArea = Math.max(1, vw * vh);
  const ratio = +(vw / Math.max(1, vh)).toFixed(2);
  const ratioBand = ratio < 0.75 ? "portrait" : ratio <= 1.25 ? "square" : ratio <= 1.9 ? "landscape" : "ultrawide";
  const overflowX = document.documentElement.scrollWidth > vw + 1;

  const isVis = (el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
  };
  const labelOf = (el) => el.tagName + (el.id ? "#" + el.id : el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\\s+/)[0] : "");

  const interactive = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter(isVis);
  const leafText = [...document.querySelectorAll("h1,h2,h3,h4,p,label,span,strong,small,li,[role=status],[role=alert]")].filter((el) => {
    if (!isVis(el)) return false;
    if (el.closest("svg")) return false;
    return [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
  });
  // Deduplicate: keep interactive elements + non-descendant leaf text nodes for sibling overlap sweep
  const checkEls = [...interactive];
  for (const t of leafText) {
    if (!interactive.some((b) => b === t || b.contains(t))) checkEls.push(t);
  }

  const rects = checkEls.map((el) => ({ el, label: labelOf(el), r: el.getBoundingClientRect() }));
  const overlaps = [];
  for (let i = 0; i < rects.length; i++) {
    for (let j = i + 1; j < rects.length; j++) {
      const a = rects[i].r, b = rects[j].r;
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 2 && oy > 2 && !rects[i].el.contains(rects[j].el) && !rects[j].el.contains(rects[i].el)) {
        overlaps.push(`${rects[i].label} x ${rects[j].label}`);
      }
    }
  }

  // Off-screen visible interactive controls
  const offscreen = [];
  for (const el of interactive) {
    const r = el.getBoundingClientRect();
    if (r.left < -2 || r.top < -2 || r.right > vw + 2 || r.bottom > vh + 2) {
      offscreen.push(labelOf(el));
    }
  }

  // Text spill / clipped content on non-scrollable text containers
  const spills = [];
  let minFont = Infinity;
  for (const el of document.querySelectorAll("*")) {
    const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (!hasText || !isVis(el)) continue;
    const cs = getComputedStyle(el);
    const fsPx = parseFloat(cs.fontSize);
    if (fsPx > 0 && fsPx < minFont) minFont = fsPx;
    const oxAuto = cs.overflowX === "auto" || cs.overflowX === "scroll";
    const oyAuto = cs.overflowY === "auto" || cs.overflowY === "scroll";
    const ellip = cs.textOverflow === "ellipsis";
    if (!oxAuto && !ellip && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2) {
      spills.push(`${labelOf(el)}(x:${el.scrollWidth}>${el.clientWidth})`);
    } else if (!oyAuto && el.clientHeight > 0 && el.scrollHeight > el.clientHeight + 2 && (cs.overflowY === "hidden" || cs.overflowY === "clip")) {
      spills.push(`${labelOf(el)}(y:${el.scrollHeight}>${el.clientHeight})`);
    }
  }

  // Screen-budget telemetry: chrome area %, optional hero area %, and max button width
  const chromeEls = [...document.querySelectorAll("header,nav,footer,[role=tablist]")].filter(isVis);
  const topLevelChrome = chromeEls.filter((el) => !chromeEls.some((other) => other !== el && other.contains(el)));
  const chromeArea = topLevelChrome.reduce((sum, el) => {
    const r = el.getBoundingClientRect();
    return sum + Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
  }, 0);
  const chromePct = +(100 * chromeArea / vpArea).toFixed(1);
  let heroPct = null;
  if (heroSel) {
    const hEl = document.querySelector(heroSel);
    if (hEl && isVis(hEl)) {
      const r = hEl.getBoundingClientRect();
      const area = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      heroPct = +(100 * area / vpArea).toFixed(1);
    }
  }
  const btnWidths = [...document.querySelectorAll("button,[role=button]")].filter(isVis).map((el) => Math.round(el.getBoundingClientRect().width));
  const maxBtnW = btnWidths.length ? Math.max(...btnWidths) : 0;
  return {
    ratio, ratioBand, overflowX,
    overlaps: overlaps.slice(0, 6),
    spills: spills.slice(0, 6),
    offscreen: offscreen.slice(0, 6),
    minFontPx: isFinite(minFont) ? +minFont.toFixed(1) : null,
    chromePct, heroPct, maxBtnW,
    beforeTops: interactive.map((el) => el.getBoundingClientRect().top),
  };
}"""

SHIFT_JS = """(before) => {
  const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
  });
  let maxD = 0;
  for (let i = 0; i < Math.min(before.length, vis.length); i++) {
    const d = Math.abs(vis[i].getBoundingClientRect().top - before[i]);
    if (d > maxD) maxD = d;
  }
  return +maxD.toFixed(1);
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--sizes", default="320x568,390x844,844x390,768x1024,1440x900,1920x820")
    ap.add_argument("--hero", default=None, help="Optional selector for the scene Hero to measure heroPct")
    ap.add_argument("--stress", action="store_true", help="Inflate visible strings (~1.45x) and counters (999,999) before checking geometry")
    ap.add_argument("--shots", default=None)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        sys.stderr.write("Python playwright not installed. Install with: pip install playwright\n")
        return 2

    url = args.target if args.target.startswith(("http://", "https://")) else pathlib.Path(args.target).resolve().as_uri()
    sizes = [tuple(map(int, s.split("x"))) for s in args.sizes.split(",")]
    if args.shots:
        os.makedirs(args.shots, exist_ok=True)

    summary = []
    any_fail = False
    with sync_playwright() as p:
        browser = launch_browser(p)
        for w, h in sizes:
            ctx = browser.new_context(viewport={"width": w, "height": h})
            page = ctx.new_page()
            errors = []
            page.on("pageerror", lambda e: errors.append(str(e)))
            page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
            page.goto(url, wait_until="domcontentloaded")
            page.wait_for_timeout(150)

            if args.stress:
                page.evaluate(STRESS_JS)
                page.wait_for_timeout(60)

            metrics = page.evaluate(AUDIT_JS, args.hero)
            page.keyboard.press("Tab")
            page.wait_for_timeout(80)
            shift = page.evaluate(SHIFT_JS, metrics["beforeTops"])

            if args.shots:
                page.screenshot(path=os.path.join(args.shots, f"{w}x{h}.png"))

            ok = (
                (not errors)
                and (not metrics["overflowX"])
                and (not metrics["overlaps"])
                and (not metrics["spills"])
                and (not metrics["offscreen"])
                and (shift <= 1.0)
            )
            if not ok:
                any_fail = True
            summary.append({
                "viewport": f"{w}x{h}", "ratio": metrics["ratio"], "ratioBand": metrics["ratioBand"],
                "stress": args.stress, "ok": ok, "errors": errors,
                "overflowX": metrics["overflowX"], "overlaps": metrics["overlaps"],
                "spills": metrics["spills"], "offscreen": metrics["offscreen"],
                "minFontPx": metrics["minFontPx"], "tabLayoutShiftPx": shift,
                "chromePct": metrics["chromePct"], "heroPct": metrics["heroPct"], "maxBtnW": metrics["maxBtnW"],
            })
            ctx.close()
        browser.close()

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        mode = " [STRESS]" if args.stress else ""
        for row in summary:
            st = "PASS" if row["ok"] else "FAIL"
            hero_s = f" | hero={row['heroPct']}%" if row["heroPct"] is not None else ""
            print(f"  [{st}]{mode} {row['viewport']:9s} ({row['ratioBand']:9s} {row['ratio']:.2f}) | overflowX={row['overflowX']} | overlaps={len(row['overlaps'])} | spills={len(row['spills'])} | offscreen={len(row['offscreen'])} | minFont={row['minFontPx']}px | tabShift={row['tabLayoutShiftPx']}px | chrome={row['chromePct']}%{hero_s} | maxBtn={row['maxBtnW']}px | errors={len(row['errors'])}")
            if not row["ok"]:
                for k in ("overlaps", "spills", "offscreen", "errors"):
                    if row[k]:
                        print(f"      {k}: {row[k]}")
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
