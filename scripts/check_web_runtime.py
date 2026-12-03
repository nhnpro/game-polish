#!/usr/bin/env python3
"""Python Playwright Geometry Gate & 6-point adaptive runtime auditor for web/HTML game builds (v4.0).

Sweeps all four width-to-height aspect-ratio bands
(320x568, 390x844, 844x390, 768x1024, 1440x900, 1920x820) and checks:
  - zero console/page errors
  - zero horizontal overflow
  - zero visible sibling overlaps (interactive controls + leaf text/labels/toasts)
  - zero text spill / clipping on non-scrollable elements
  - zero off-screen visible interactive controls
  - minimum rendered font size
  - zero layout shift (<= 1 px) on pointer -> keyboard Tab
  - live screen-budget telemetry (chrome %, optional --hero %, max button width/height)
  - optional --stress mode (expands visible strings ~1.45x and counters to 999,999)
  - optional --zoom <pct> (e.g. --zoom 200 for WCAG 200% text-scale verification)
  - optional --audit-focus (keyboard focus-graph, trap detection & WCAG 2.2 focus-not-obscured)
  - optional --audit-motion (CLS layout-shift & requestAnimationFrame frame-time telemetry)
  - optional --report <path> (writes unified v4.0 geometry_gate.schema.json envelope)

Usage:
  python3 scripts/check_web_runtime.py <url-or-html-path> [--sizes WxH,...] [--hero SEL]
      [--stress] [--zoom 200] [--audit-focus] [--audit-motion]
      [--stage greybox|skinned] [--shots DIR] [--report FILE] [--json]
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

ZOOM_JS = """(zoomPct) => {
  document.documentElement.style.fontSize = zoomPct + "%";
}"""

MOTION_INIT_JS = """() => {
  window.__gpMotion = { cls: 0, longTasks: 0, frameDeltas: [], lastTs: 0 };
  try {
    new PerformanceObserver((list) => {
      for (const e of list.getEntries()) {
        if (!e.hadRecentInput) window.__gpMotion.cls += e.value || 0;
      }
    }).observe({ type: "layout-shift", buffered: true });
  } catch (_) {}
  try {
    new PerformanceObserver((list) => {
      window.__gpMotion.longTasks += list.getEntries().length;
    }).observe({ type: "longtask", buffered: true });
  } catch (_) {}
  const sample = (ts) => {
    if (window.__gpMotion.lastTs > 0) {
      window.__gpMotion.frameDeltas.push(ts - window.__gpMotion.lastTs);
    }
    window.__gpMotion.lastTs = ts;
    if (window.__gpMotion.frameDeltas.length < 24) requestAnimationFrame(sample);
  };
  requestAnimationFrame(sample);
}"""

MOTION_READ_JS = """() => {
  const m = window.__gpMotion || { cls: 0, longTasks: 0, frameDeltas: [] };
  const deltas = m.frameDeltas.slice(1); // skip first settle frame
  const maxFrameMs = deltas.length ? +Math.max(...deltas).toFixed(1) : 16.7;
  const cls = +m.cls.toFixed(4);
  return { cls, maxFrameMs, longTasks: m.longTasks, ok: cls <= 0.05 };
}"""

AUDIT_JS = """(heroSel) => {
  const vw = window.innerWidth, vh = window.innerHeight, vpArea = Math.max(1, vw * vh);
  const ratio = +(vw / Math.max(1, vh)).toFixed(2);
  const ratioBand = ratio < 0.75 ? "portrait" : ratio <= 1.25 ? "square" : ratio <= 1.9 ? "landscape" : "ultrawide";
  const overflowX = document.documentElement.scrollWidth > vw + 1;

  const visibleRect = (el) => {
    const cs = getComputedStyle(el);
    if (cs.visibility === "hidden" || cs.display === "none" || parseFloat(cs.opacity || "1") <= 0.05) return null;
    const raw = el.getBoundingClientRect();
    if (raw.width <= 1 || raw.height <= 1) return null;
    let left = raw.left, top = raw.top, right = raw.right, bottom = raw.bottom;
    let p = el.parentElement;
    while (p && p !== document.body && p !== document.documentElement) {
      const pcs = getComputedStyle(p);
      const clipX = pcs.overflowX === "auto" || pcs.overflowX === "scroll" || pcs.overflowX === "hidden" || pcs.overflowX === "clip";
      const clipY = pcs.overflowY === "auto" || pcs.overflowY === "scroll" || pcs.overflowY === "hidden" || pcs.overflowY === "clip";
      if (clipX || clipY) {
        const pr = p.getBoundingClientRect();
        if (clipX) { left = Math.max(left, pr.left); right = Math.min(right, pr.right); }
        if (clipY) { top = Math.max(top, pr.top); bottom = Math.min(bottom, pr.bottom); }
        if (right - left <= 1 || bottom - top <= 1) return null;
      }
      p = p.parentElement;
    }
    return { left, top, right, bottom, width: right - left, height: bottom - top };
  };
  const isVis = (el) => !!visibleRect(el);
  const labelOf = (el) => el.tagName + (el.id ? "#" + el.id : el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\\s+/)[0] : "");

  // If a blocking modal dialog is currently visible, audit elements inside that dialog rather than colliding with dimmed background chrome.
  const openModal = [...document.querySelectorAll('[role="dialog"][aria-modal="true"]')].find((d) => isVis(d)) || null;
  const root = openModal || document;

  const interactive = [...root.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => isVis(el) && !el.disabled);
  const leafText = [...root.querySelectorAll("h1,h2,h3,h4,p,label,span,strong,small,li,[role=status],[role=alert]")].filter((el) => {
    if (!isVis(el)) return false;
    if (el.closest("svg")) return false;
    return [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
  });
  const checkEls = [...interactive];
  for (const t of leafText) {
    if (!interactive.some((b) => b === t || b.contains(t))) checkEls.push(t);
  }

  const rects = checkEls.map((el) => ({ el, label: labelOf(el), r: visibleRect(el) })).filter((x) => x.r);
  const overlaps = [];
  for (let i = 0; i < rects.length; i++) {
    for (let j = i + 1; j < rects.length; j++) {
      const a = rects[i].r, b = rects[j].r;
      const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      const sameOverlapGroup = rects[i].el.parentElement && rects[i].el.parentElement === rects[j].el.parentElement && rects[i].el.parentElement.matches("[data-allow-overlap], .card-fan, .tarot-grid");
      if (ox > 2 && oy > 2 && !sameOverlapGroup && !rects[i].el.contains(rects[j].el) && !rects[j].el.contains(rects[i].el)) {
        overlaps.push(`${rects[i].label} x ${rects[j].label}`);
      }
    }
  }

  const offscreen = [];
  for (const el of interactive) {
    const r = visibleRect(el);
    if (!r) continue;
    if (r.left < -2 || r.top < -2 || r.right > vw + 2 || r.bottom > vh + 2) {
      offscreen.push(labelOf(el));
    }
  }

  const spills = [];
  let minFont = Infinity;
  for (const el of root.querySelectorAll("*")) {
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
  const visBtns = [...document.querySelectorAll("button,[role=button]")].filter(isVis);
  const maxBtnW = visBtns.length ? Math.max(...visBtns.map((el) => Math.round(el.getBoundingClientRect().width))) : 0;
  const maxBtnH = visBtns.length ? Math.max(...visBtns.map((el) => Math.round(el.getBoundingClientRect().height))) : 0;
  return {
    width: vw, height: vh, ratio, ratioBand, overflowX,
    overlaps: overlaps.slice(0, 6),
    spills: spills.slice(0, 6),
    offscreen: offscreen.slice(0, 6),
    minFontPx: isFinite(minFont) ? +minFont.toFixed(1) : null,
    chromePct, heroPct, maxBtnW, maxBtnH,
    interactiveCount: interactive.length,
    beforeTops: interactive.map((el) => el.getBoundingClientRect().top),
  };
}"""

SHIFT_JS = """(before) => {
  const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return !el.disabled && r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
  });
  let maxD = 0;
  for (let i = 0; i < Math.min(before.length, vis.length); i++) {
    const d = Math.abs(vis[i].getBoundingClientRect().top - before[i]);
    if (d > maxD) maxD = d;
  }
  return +maxD.toFixed(1);
}"""

ACTIVE_FOCUS_JS = """() => {
  const el = document.activeElement;
  if (!el || el === document.body || el === document.documentElement) return null;
  if (!window.__gpFocusIds) { window.__gpFocusIds = new WeakMap(); window.__gpFocusSeq = 1; }
  if (!window.__gpFocusIds.has(el)) window.__gpFocusIds.set(el, window.__gpFocusSeq++);
  const uid = window.__gpFocusIds.get(el);
  const sameAsPrev = window.__gpLastFocusEl === el;
  window.__gpLastFocusEl = el;
  const label = el.tagName + (el.id ? "#" + el.id : el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\\s+/)[0] : "") + "@" + uid;
  const r = el.getBoundingClientRect();
  const vw = window.innerWidth, vh = window.innerHeight;
  const cx = Math.min(vw - 1, Math.max(1, r.left + r.width / 2));
  const cy = Math.min(vh - 1, Math.max(1, r.top + r.height / 2));
  const hit = document.elementFromPoint(cx, cy);
  const obscured = (r.right <= 0 || r.bottom <= 0 || r.left >= vw || r.top >= vh) || (hit && hit !== el && !el.contains(hit) && !hit.contains(el));
  const cs = getComputedStyle(el);
  const hasOutline = cs.outlineStyle !== "none" && parseFloat(cs.outlineWidth || "0") > 0;
  const hasShadow = cs.boxShadow && cs.boxShadow !== "none";
  return { uid, label, sameAsPrev, obscured: !!obscured, hasRing: !!(hasOutline || hasShadow) };
}"""


SURFACE_AUDIT_JS = """() => {
  const isVis = (el) => {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
  };
  const labelOf = (el) => el.tagName + (el.id ? "#" + el.id : el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\\s+/)[0] : "");
  const isNodeHidden = (node) => {
    let cur = node;
    while (cur && cur.nodeType === 1) {
      if (getComputedStyle(cur).display === "none") return true;
      cur = cur.parentElement;
    }
    return false;
  };
  const parseRgba = (s) => {
    const m = /rgba?\\(\\s*([\\d.]+)\\s*,\\s*([\\d.]+)\\s*,\\s*([\\d.]+)(?:\\s*,\\s*([\\d.]+))?/.exec(s || "");
    if (!m) return null;
    return { r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4] };
  };
  const relLuma = (c) => {
    const lin = (v) => { const x = v / 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); };
    return 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
  };

  const brokenSvgRefs = [];
  for (const svg of document.querySelectorAll("svg")) {
    if (!isVis(svg)) continue;
    const shapes = svg.querySelectorAll("[fill],[stroke]");
    for (const sh of shapes) {
      for (const attr of ["fill", "stroke"]) {
        const val = sh.getAttribute(attr) || "";
        const m = /url\\(\\s*#([^)\\s]+)\\s*\\)/.exec(val);
        if (!m) continue;
        const refId = m[1];
        const target = document.getElementById(refId);
        const ownerSvg = target ? target.closest("svg") : null;
        if (!target || (ownerSvg && isNodeHidden(ownerSvg))) {
          brokenSvgRefs.push(`${labelOf(svg)}->#${refId}`);
        }
      }
    }
  }

  const lowContrastBtns = [];
  for (const btn of document.querySelectorAll("button,[role=button]")) {
    if (!isVis(btn) || btn.disabled) continue;
    const txt = (btn.innerText || "").trim();
    if (!txt) continue;
    const cs = getComputedStyle(btn);
    const fg = parseRgba(cs.color);
    if (!fg || relLuma(fg) >= 0.20) continue;
    const bg = parseRgba(cs.backgroundColor);
    const hasCssBg =
      (cs.backgroundImage && cs.backgroundImage !== "none") ||
      (cs.borderImageSource && cs.borderImageSource !== "none") ||
      (bg && bg.a > 0.2 && relLuma(bg) > 0.22);
    if (hasCssBg) continue;
    const childSvgs = [...btn.querySelectorAll("svg")].filter(isVis);
    let hasValidSvgFill = false;
    for (const s of childSvgs) {
      const fills = [...s.querySelectorAll("path,rect,circle,polygon,ellipse")].map((el) => el.getAttribute("fill") || "");
      for (const f of fills) {
        if (!f || f === "none" || f === "transparent") continue;
        const um = /url\\(\\s*#([^)\\s]+)\\s*\\)/.exec(f);
        if (um) {
          const tgt = document.getElementById(um[1]);
          const osvg = tgt ? tgt.closest("svg") : null;
          if (tgt && (!osvg || !isNodeHidden(osvg))) hasValidSvgFill = true;
        } else {
          hasValidSvgFill = true;
        }
      }
    }
    if (!hasValidSvgFill) {
      lowContrastBtns.push(`${labelOf(btn)}("${txt.slice(0, 20)}")`);
    }
  }

  const nativeSelects = [...document.querySelectorAll("select")].filter(isVis).map(labelOf);
  let pillBadgeCount = 0;
  let artMediaCount = 0;
  for (const el of document.querySelectorAll("img,canvas,svg,[style],div,section,button,span,aside")) {
    if (!isVis(el)) continue;
    const tag = el.tagName;
    const cs = getComputedStyle(el);
    if (tag === "IMG" || tag === "CANVAS" || (cs.borderImageSource && cs.borderImageSource !== "none") || (cs.backgroundImage && cs.backgroundImage.includes("url("))) {
      artMediaCount += 1;
    }
    const r = el.getBoundingClientRect();
    const rad = parseFloat(cs.borderTopLeftRadius || "0");
    if (r.height > 10 && r.height <= 42 && r.width > r.height * 1.35 && rad >= r.height * 0.48 && (el.innerText || "").trim().length > 0 && (el.innerText || "").trim().length <= 24) {
      pillBadgeCount += 1;
    }
  }

  return {
    brokenSvgRefs: [...new Set(brokenSvgRefs)].slice(0, 8),
    lowContrastBtns: [...new Set(lowContrastBtns)].slice(0, 8),
    nativeSelects: [...new Set(nativeSelects)].slice(0, 6),
    pillBadgeCount,
    artMediaCount,
  };
}"""


def run_focus_audit(page, total_interactive):
    page.evaluate("() => { window.__gpFocusIds = new WeakMap(); window.__gpFocusSeq = 1; window.__gpLastFocusEl = null; }")
    steps = min(max(total_interactive + 2, 4), 32)
    visited = set()
    traps = []
    obscured = []
    missing_ring = []
    same_streak = 0
    for _ in range(steps):
        page.keyboard.press("Tab")
        page.wait_for_timeout(20)
        info = page.evaluate(ACTIVE_FOCUS_JS)
        if not info:
            continue
        lbl = info["label"]
        visited.add(info["uid"])
        if info["obscured"] and lbl not in obscured:
            obscured.append(lbl)
        if not info["hasRing"] and lbl not in missing_ring:
            missing_ring.append(lbl)
        if total_interactive > 1 and info["sameAsPrev"]:
            same_streak += 1
            if same_streak >= 2 and lbl not in traps:
                traps.append(lbl)
        else:
            same_streak = 0
    ok = (not traps) and (not obscured) and (total_interactive == 0 or len(visited) > 0)
    return {
        "totalInteractive": total_interactive,
        "visitedCount": len(visited),
        "traps": traps[:6],
        "obscured": obscured[:6],
        "missingRing": missing_ring[:6],
        "ok": ok,
    }


def walk_screens(page, w, h, shots_dir=None, probe_triggers=None):
    tabs = page.evaluate("""() => {
      const pick = (sel) => [...document.querySelectorAll(sel)].filter((el) => {
        const r = el.getBoundingClientRect();
        const cs = getComputedStyle(el);
        return !el.disabled && r.width > 1 && r.height > 1 && cs.display !== "none" && cs.visibility !== "hidden";
      });
      let els = pick("nav button[data-tab], nav [role=tab]");
      if (els.length < 2) els = pick("[role=tablist] [role=tab]");
      return els.map((el, idx) => ({
        idx,
        id: el.dataset.tab || el.getAttribute("aria-label") || el.innerText.trim() || ("tab" + idx),
        active: el.classList.contains("active") || el.getAttribute("aria-current") === "page" || el.getAttribute("aria-selected") === "true",
        selector: el.dataset.tab ? `nav button[data-tab="${el.dataset.tab}"]` : null,
      }));
    }""")
    if len(tabs) < 2:
        return []
    initial = next((t for t in tabs if t["active"]), tabs[0])
    results = []
    for t in tabs:
        if t["idx"] == initial["idx"]:
            continue
        if t["selector"]:
            page.locator(t["selector"]).first.click()
        else:
            page.locator("[role=tablist] [role=tab]").nth(t["idx"]).click()
        page.wait_for_timeout(160)
        m = page.evaluate(AUDIT_JS, None)
        surf = page.evaluate(SURFACE_AUDIT_JS)
        if shots_dir:
            safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in str(t["id"]).lower())
            page.screenshot(path=os.path.join(shots_dir, f"{w}x{h}_{safe}.png"))
        tab_ok = (
            (not m["overflowX"])
            and (not m["overlaps"])
            and (not m["spills"])
            and (not m["offscreen"])
            and (not surf["brokenSvgRefs"])
            and (not surf["lowContrastBtns"])
        )
        results.append({
            "screen": t["id"],
            "ok": tab_ok,
            "overflowX": m["overflowX"],
            "overlaps": m["overlaps"],
            "spills": m["spills"],
            "offscreen": m["offscreen"],
            "brokenSvgRefs": surf["brokenSvgRefs"],
            "lowContrastBtns": surf["lowContrastBtns"],
        })
        if probe_triggers:
            for sel in probe_triggers:
                loc = page.locator(sel)
                if loc.count() > 0 and loc.first.is_visible():
                    loc.first.click()
                    page.wait_for_timeout(140)
                    msurf = page.evaluate(SURFACE_AUDIT_JS)
                    mm = page.evaluate(AUDIT_JS, None)
                    mok = (not mm["overflowX"]) and (not mm["offscreen"]) and (not msurf["brokenSvgRefs"]) and (not msurf["lowContrastBtns"])
                    results.append({
                        "screen": f"{t['id']}:{sel}",
                        "ok": mok,
                        "overflowX": mm["overflowX"],
                        "overlaps": mm["overlaps"],
                        "spills": mm["spills"],
                        "offscreen": mm["offscreen"],
                        "brokenSvgRefs": msurf["brokenSvgRefs"],
                        "lowContrastBtns": msurf["lowContrastBtns"],
                    })
                    page.keyboard.press("Escape")
                    page.wait_for_timeout(80)
    # Restore initial tab cleanly
    if initial["selector"]:
        page.locator(initial["selector"]).first.click()
    else:
        page.locator("[role=tablist] [role=tab]").nth(initial["idx"]).click()
    page.wait_for_timeout(120)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("target")
    ap.add_argument("--sizes", default="320x568,390x844,844x390,768x1024,1440x900,1920x820")
    ap.add_argument("--hero", default=None, help="Optional selector for the scene Hero to measure heroPct")
    ap.add_argument("--stress", action="store_true", help="Inflate visible strings (~1.45x) and counters (999,999)")
    ap.add_argument("--zoom", type=int, default=100, help="Root text zoom percentage (e.g. 200 for WCAG 200%% text scale)")
    ap.add_argument("--audit-focus", action="store_true", help="Audit keyboard Tab focus-graph, traps & focus-not-obscured")
    ap.add_argument("--audit-motion", action="store_true", help="Audit CLS layout-shift and rAF frame timing")
    ap.add_argument("--walk-screens", action="store_true", help="Click through every primary nav tab and audit geometry, SVG fills & button contrast")
    ap.add_argument("--probe-triggers", default=None, help="Comma-separated selectors to click during --walk-screens (e.g. '#btn-hero-primary') to audit open modals")
    ap.add_argument("--stage", choices=("greybox", "skinned"), default="skinned")
    ap.add_argument("--shots", "--capture-dir", dest="shots", default=None)
    ap.add_argument("--report", default=None, help="Write unified v4.0 geometry_gate.schema.json report to FILE")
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

            if args.audit_motion:
                page.evaluate(MOTION_INIT_JS)

            if args.zoom != 100:
                page.evaluate(ZOOM_JS, args.zoom)
                page.wait_for_timeout(60)

            if args.stress:
                page.evaluate(STRESS_JS)
                page.wait_for_timeout(60)

            metrics = page.evaluate(AUDIT_JS, args.hero)
            surface = page.evaluate(SURFACE_AUDIT_JS)
            page.keyboard.press("Tab")
            page.wait_for_timeout(80)
            shift = page.evaluate(SHIFT_JS, metrics["beforeTops"])

            focus_audit = run_focus_audit(page, metrics["interactiveCount"]) if args.audit_focus else None
            motion_audit = None
            if args.audit_motion:
                page.wait_for_timeout(240)
                motion_audit = page.evaluate(MOTION_READ_JS)

            if args.shots:
                page.screenshot(path=os.path.join(args.shots, f"{w}x{h}.png"))

            screen_walk = None
            if args.walk_screens:
                probes = [s.strip() for s in args.probe_triggers.split(",") if s.strip()] if args.probe_triggers else None
                screen_walk = walk_screens(page, w, h, shots_dir=args.shots, probe_triggers=probes)

            walk_ok = all(s["ok"] for s in screen_walk) if screen_walk else True
            ok = (
                (not errors)
                and (not metrics["overflowX"])
                and (not metrics["overlaps"])
                and (not metrics["spills"])
                and (not metrics["offscreen"])
                and (not surface["brokenSvgRefs"])
                and (not surface["lowContrastBtns"])
                and (shift <= 1.0)
                and (focus_audit["ok"] if focus_audit else True)
                and (motion_audit["ok"] if motion_audit else True)
                and walk_ok
            )
            if not ok:
                any_fail = True
            row = {
                "viewport": f"{w}x{h}", "width": w, "height": h,
                "ratio": metrics["ratio"], "ratioBand": metrics["ratioBand"],
                "stress": args.stress, "zoomPct": args.zoom, "ok": ok, "errors": errors,
                "overflowX": metrics["overflowX"], "overlaps": metrics["overlaps"],
                "spills": metrics["spills"], "offscreen": metrics["offscreen"],
                "brokenSvgRefs": surface["brokenSvgRefs"], "lowContrastBtns": surface["lowContrastBtns"],
                "nativeSelects": surface["nativeSelects"], "pillBadgeCount": surface["pillBadgeCount"],
                "artMediaCount": surface["artMediaCount"],
                "minFontPx": metrics["minFontPx"], "tabLayoutShiftPx": shift,
                "chromePct": metrics["chromePct"], "heroPct": metrics["heroPct"],
                "maxBtnW": metrics["maxBtnW"], "maxBtnH": metrics["maxBtnH"],
                "focusAudit": focus_audit, "motionAudit": motion_audit,
                "screenWalk": screen_walk,
            }
            summary.append(row)
            ctx.close()
        browser.close()

    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        envelope = {
            "schemaVersion": "4.0",
            "engine": "web",
            "stage": args.stage,
            "target": args.target,
            "pass": not any_fail,
            "viewports": summary,
        }
        with open(args.report, "w", encoding="utf-8") as fh:
            json.dump(envelope, fh, indent=2)

    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        tags = []
        if args.stress:
            tags.append("STRESS")
        if args.zoom != 100:
            tags.append(f"ZOOM {args.zoom}%")
        if args.walk_screens:
            tags.append("WALK")
        mode = f" [{' '.join(tags)}]" if tags else ""
        for row in summary:
            st = "PASS" if row["ok"] else "FAIL"
            hero_s = f" | hero={row['heroPct']}%" if row["heroPct"] is not None else ""
            foc_s = f" | focus={row['focusAudit']['visitedCount']}/{row['focusAudit']['totalInteractive']}" if row["focusAudit"] else ""
            mot_s = f" | cls={row['motionAudit']['cls']} maxMs={row['motionAudit']['maxFrameMs']}" if row["motionAudit"] else ""
            walk_s = f" | screens={sum(1 for s in row['screenWalk'] if s['ok'])}/{len(row['screenWalk'])}" if row["screenWalk"] else ""
            print(
                f"  [{st}]{mode} {row['viewport']:9s} ({row['ratioBand']:9s} {row['ratio']:.2f}) "
                f"| overflowX={row['overflowX']} | overlaps={len(row['overlaps'])} | spills={len(row['spills'])} "
                f"| offscreen={len(row['offscreen'])} | svgFills={len(row['brokenSvgRefs'])} | btnContrast={len(row['lowContrastBtns'])} "
                f"| minFont={row['minFontPx']}px | tabShift={row['tabLayoutShiftPx']}px "
                f"| chrome={row['chromePct']}%{hero_s} | maxBtn={row['maxBtnW']}x{row['maxBtnH']}px{foc_s}{mot_s}{walk_s} | errors={len(row['errors'])}"
            )
            if not row["ok"]:
                for k in ("overlaps", "spills", "offscreen", "brokenSvgRefs", "lowContrastBtns", "errors"):
                    if row[k]:
                        print(f"      {k}: {row[k]}")
                if row["focusAudit"] and not row["focusAudit"]["ok"]:
                    print(f"      focusAudit: {row['focusAudit']}")
                if row["motionAudit"] and not row["motionAudit"]["ok"]:
                    print(f"      motionAudit: {row['motionAudit']}")
                if row["screenWalk"]:
                    for sc in row["screenWalk"]:
                        if not sc["ok"]:
                            print(f"      screen[{sc['screen']}]: {sc}")
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
