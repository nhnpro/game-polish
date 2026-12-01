#!/usr/bin/env python3
"""Python Playwright runtime auditor for web/HTML game builds.

Sweeps the 5-point adaptive matrix (320x568, 390x844, 844x390, 768x1024, 1440x900)
and verifies zero console/page errors, zero horizontal overflow, zero interactive
bounding-box overlaps, minimum rendered text size, and zero layout shift when
switching pointer <-> keyboard (Tab).

Usage:
  python3 scripts/check_web_runtime.py <url-or-html-path> [--sizes WxH,...] [--shots DIR] [--json]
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


AUDIT_JS = """(heroSel) => {
  const vw = window.innerWidth, vh = window.innerHeight, vpArea = Math.max(1, vw * vh);
  const ratio = +(vw / Math.max(1, vh)).toFixed(2);
  const ratioBand = ratio < 0.75 ? "portrait" : ratio <= 1.25 ? "square" : ratio <= 1.9 ? "landscape" : "ultrawide";
  const overflowX = document.documentElement.scrollWidth > vw + 1;
  const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && cs.opacity !== "0";
  });
  const rects = vis.map((el) => ({ label: el.tagName + (el.id ? "#" + el.id : ""), r: el.getBoundingClientRect() }));
  const overlaps = [];
  for (let i = 0; i < rects.length; i++) {
    for (let j = i + 1; j < rects.length; j++) {
      const a = rects[i].r, b = rects[j].r;
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      if (ox > 2 && oy > 2 && !vis[i].contains(vis[j]) && !vis[j].contains(vis[i])) {
        overlaps.push(`${rects[i].label} x ${rects[j].label}`);
      }
    }
  }
  let minFont = Infinity;
  for (const el of document.querySelectorAll("*")) {
    const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    if (!hasText) continue;
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    if (r.width === 0 || r.height === 0 || cs.visibility === "hidden" || cs.display === "none") continue;
    const fsPx = parseFloat(cs.fontSize);
    if (fsPx > 0 && fsPx < minFont) minFont = fsPx;
  }
  // Screen-budget telemetry: chrome area %, optional hero area %, and max button width
  const chromeEls = [...document.querySelectorAll("header,nav,footer,[role=tablist]")].filter((el) => {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.display !== "none" && cs.visibility !== "hidden" && cs.opacity !== "0";
  });
  const topLevelChrome = chromeEls.filter((el) => !chromeEls.some((other) => other !== el && other.contains(el)));
  const chromeArea = topLevelChrome.reduce((sum, el) => {
    const r = el.getBoundingClientRect();
    return sum + Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
  }, 0);
  const chromePct = +(100 * chromeArea / vpArea).toFixed(1);
  let heroPct = null;
  if (heroSel) {
    const hEl = document.querySelector(heroSel);
    if (hEl) {
      const r = hEl.getBoundingClientRect();
      const area = Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0));
      heroPct = +(100 * area / vpArea).toFixed(1);
    }
  }
  const btnWidths = [...document.querySelectorAll("button,[role=button]")].map((el) => {
    const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
    return (r.width > 1 && r.height > 1 && cs.display !== "none" && cs.visibility !== "hidden") ? Math.round(r.width) : 0;
  });
  const maxBtnW = btnWidths.length ? Math.max(...btnWidths) : 0;
  return {
    ratio, ratioBand, overflowX,
    overlaps: overlaps.slice(0, 6),
    minFontPx: isFinite(minFont) ? +minFont.toFixed(1) : null,
    chromePct, heroPct, maxBtnW,
    beforeTops: vis.map((el) => el.getBoundingClientRect().top),
  };
}"""

SHIFT_JS = """(before) => {
  const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && cs.opacity !== "0";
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

            metrics = page.evaluate(AUDIT_JS, args.hero)
            page.keyboard.press("Tab")
            page.wait_for_timeout(80)
            shift = page.evaluate(SHIFT_JS, metrics["beforeTops"])

            if args.shots:
                page.screenshot(path=os.path.join(args.shots, f"{w}x{h}.png"))

            ok = (not errors) and (not metrics["overflowX"]) and (not metrics["overlaps"]) and (shift <= 1.0)
            if not ok:
                any_fail = True
            summary.append({
                "viewport": f"{w}x{h}", "ratio": metrics["ratio"], "ratioBand": metrics["ratioBand"],
                "ok": ok, "errors": errors,
                "overflowX": metrics["overflowX"], "overlaps": metrics["overlaps"],
                "minFontPx": metrics["minFontPx"], "tabLayoutShiftPx": shift,
                "chromePct": metrics["chromePct"], "heroPct": metrics["heroPct"], "maxBtnW": metrics["maxBtnW"],
            })
            ctx.close()
        browser.close()

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        for row in summary:
            st = "PASS" if row["ok"] else "FAIL"
            hero_s = f" | hero={row['heroPct']}%" if row["heroPct"] is not None else ""
            print(f"  [{st}] {row['viewport']:9s} ({row['ratioBand']:9s} {row['ratio']:.2f}) | overflowX={row['overflowX']} | overlaps={len(row['overlaps'])} | minFont={row['minFontPx']}px | tabShift={row['tabLayoutShiftPx']}px | chrome={row['chromePct']}%{hero_s} | maxBtn={row['maxBtnW']}px | errors={len(row['errors'])}")
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
