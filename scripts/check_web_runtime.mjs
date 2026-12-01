#!/usr/bin/env node
/**
 * Optional Playwright Geometry Gate & 6-point adaptive runtime auditor for web/HTML game builds (v4.0).
 * Checks console/page errors, horizontal overflow, all-sibling overlaps (controls + leaf text),
 * text spill/clipping, off-screen controls, minimum font size, pointer <-> keyboard Tab layout
 * shift, live screen-budget telemetry, --stress, --zoom, --audit-focus, --audit-motion, and --report.
 *
 * Usage:
 *   node scripts/check_web_runtime.mjs <url-or-file-path> [--sizes WxH,...] [--hero SEL]
 *        [--stress] [--zoom 200] [--audit-focus] [--audit-motion]
 *        [--stage greybox|skinned] [--shots DIR] [--report FILE]
 *
 * Requires: playwright installed in Node (npm i -D playwright).
 */
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
if (!args.length || args[0] === "-h" || args[0] === "--help") {
  console.log("Usage: node scripts/check_web_runtime.mjs <url-or-html-path> [--sizes WxH,...] [--hero SEL] [--stress] [--zoom 200] [--audit-focus] [--audit-motion] [--stage greybox|skinned] [--shots DIR] [--report FILE]");
  process.exit(0);
}

const getOpt = (flag, def = null) => {
  const i = args.indexOf(flag);
  return i >= 0 && args[i + 1] ? args[i + 1] : def;
};

const rawTarget = args[0];
const target = /^https?:\/\//i.test(rawTarget) ? rawTarget : pathToFileURL(path.resolve(rawTarget)).href;
const sizes = getOpt("--sizes", "320x568,390x844,844x390,768x1024,1440x900,1920x820")
  .split(",")
  .map((s) => s.split("x").map(Number));
const heroSel = getOpt("--hero");
const stress = args.includes("--stress");
const zoomPct = Number(getOpt("--zoom", "100"));
const auditFocus = args.includes("--audit-focus");
const auditMotion = args.includes("--audit-motion");
const stage = getOpt("--stage", "skinned");
const shotsDir = getOpt("--shots") || getOpt("--capture-dir");
const reportPath = getOpt("--report");
if (shotsDir) fs.mkdirSync(shotsDir, { recursive: true });

let chromium;
try {
  ({ chromium } = await import("playwright"));
} catch {
  console.error("Playwright not installed in Node. Install with: npm i -D playwright");
  process.exit(2);
}

const browser = await chromium.launch();
const summary = [];
let anyFail = false;

for (const [w, h] of sizes) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h } });
  const page = await ctx.newPage();
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });

  await page.goto(target, { waitUntil: "domcontentloaded" });
  await page.waitForTimeout(150);

  if (auditMotion) {
    await page.evaluate(() => {
      window.__gpMotion = { cls: 0, longTasks: 0, frameDeltas: [], lastTs: 0 };
      try {
        new PerformanceObserver((list) => {
          for (const e of list.getEntries()) if (!e.hadRecentInput) window.__gpMotion.cls += e.value || 0;
        }).observe({ type: "layout-shift", buffered: true });
      } catch {}
      try {
        new PerformanceObserver((list) => {
          window.__gpMotion.longTasks += list.getEntries().length;
        }).observe({ type: "longtask", buffered: true });
      } catch {}
      const sample = (ts) => {
        if (window.__gpMotion.lastTs > 0) window.__gpMotion.frameDeltas.push(ts - window.__gpMotion.lastTs);
        window.__gpMotion.lastTs = ts;
        if (window.__gpMotion.frameDeltas.length < 24) requestAnimationFrame(sample);
      };
      requestAnimationFrame(sample);
    });
  }

  if (zoomPct !== 100) {
    await page.evaluate((z) => { document.documentElement.style.fontSize = `${z}%`; }, zoomPct);
    await page.waitForTimeout(60);
  }

  if (stress) {
    await page.evaluate(() => {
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
        if (!raw || /^\d{2}:\d{2}$/.test(raw) || raw.length > 60) continue;
        if (/^\d[\d,]*$/.test(raw)) tn.nodeValue = tn.nodeValue.replace(raw, "999,999");
        else if (/^[A-Za-z][A-Za-z0-9\s·+-]{2,28}$/.test(raw)) tn.nodeValue = tn.nodeValue.replace(raw, raw + "++");
      }
    });
    await page.waitForTimeout(60);
  }

  const metrics = await page.evaluate((hSel) => {
    const vw = window.innerWidth, vh = window.innerHeight, vpArea = Math.max(1, vw * vh);
    const ratio = +(vw / Math.max(1, vh)).toFixed(2);
    const ratioBand = ratio < 0.75 ? "portrait" : ratio <= 1.25 ? "square" : ratio <= 1.9 ? "landscape" : "ultrawide";
    const overflowX = document.documentElement.scrollWidth > vw + 1;
    const isVis = (el) => {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
    };
    const labelOf = (el) => el.tagName + (el.id ? "#" + el.id : el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/)[0] : "");
    const interactive = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => isVis(el) && !el.disabled);
    const leafText = [...document.querySelectorAll("h1,h2,h3,h4,p,label,span,strong,small,li,[role=status],[role=alert]")].filter((el) => {
      if (!isVis(el) || el.closest("svg")) return false;
      return [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
    });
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
    const offscreen = interactive.filter((el) => {
      const r = el.getBoundingClientRect();
      return r.left < -2 || r.top < -2 || r.right > vw + 2 || r.bottom > vh + 2;
    }).map(labelOf);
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
      if (!oxAuto && cs.textOverflow !== "ellipsis" && el.clientWidth > 0 && el.scrollWidth > el.clientWidth + 2) {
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
    if (hSel) {
      const hEl = document.querySelector(hSel);
      if (hEl && isVis(hEl)) {
        const r = hEl.getBoundingClientRect();
        heroPct = +(100 * Math.max(0, Math.min(r.right, vw) - Math.max(r.left, 0)) * Math.max(0, Math.min(r.bottom, vh) - Math.max(r.top, 0)) / vpArea).toFixed(1);
      }
    }
    const visBtns = [...document.querySelectorAll("button,[role=button]")].filter(isVis);
    const maxBtnW = visBtns.length ? Math.max(...visBtns.map((el) => Math.round(el.getBoundingClientRect().width))) : 0;
    const maxBtnH = visBtns.length ? Math.max(...visBtns.map((el) => Math.round(el.getBoundingClientRect().height))) : 0;
    return {
      width: vw, height: vh, ratio, ratioBand, overflowX,
      overlaps: overlaps.slice(0, 6), spills: spills.slice(0, 6), offscreen: offscreen.slice(0, 6),
      minFont: isFinite(minFont) ? +minFont.toFixed(1) : null, chromePct, heroPct, maxBtnW, maxBtnH,
      interactiveCount: interactive.length,
      beforePositions: interactive.map((el) => el.getBoundingClientRect().top),
    };
  }, heroSel);

  await page.keyboard.press("Tab");
  await page.waitForTimeout(80);
  const maxShift = await page.evaluate((before) => {
    const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      return !el.disabled && r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
    });
    let maxD = 0;
    for (let i = 0; i < Math.min(before.length, vis.length); i++) {
      const d = Math.abs(vis[i].getBoundingClientRect().top - before[i]);
      if (d > maxD) maxD = d;
    }
    return +maxD.toFixed(1);
  }, metrics.beforePositions);

  let focusAudit = null;
  if (auditFocus) {
    await page.evaluate(() => { window.__gpFocusIds = new WeakMap(); window.__gpFocusSeq = 1; window.__gpLastFocusEl = null; });
    const steps = Math.min(Math.max(metrics.interactiveCount + 2, 4), 32);
    const visited = new Set(), traps = [], obscured = [], missingRing = [];
    let streak = 0;
    for (let i = 0; i < steps; i++) {
      await page.keyboard.press("Tab");
      await page.waitForTimeout(20);
      const info = await page.evaluate(() => {
        const el = document.activeElement;
        if (!el || el === document.body || el === document.documentElement) return null;
        if (!window.__gpFocusIds) { window.__gpFocusIds = new WeakMap(); window.__gpFocusSeq = 1; }
        if (!window.__gpFocusIds.has(el)) window.__gpFocusIds.set(el, window.__gpFocusSeq++);
        const uid = window.__gpFocusIds.get(el);
        const sameAsPrev = window.__gpLastFocusEl === el;
        window.__gpLastFocusEl = el;
        const label = el.tagName + (el.id ? "#" + el.id : el.className && typeof el.className === "string" ? "." + el.className.trim().split(/\s+/)[0] : "") + "@" + uid;
        const r = el.getBoundingClientRect();
        const vw = window.innerWidth, vh = window.innerHeight;
        const hit = document.elementFromPoint(Math.min(vw - 1, Math.max(1, r.left + r.width / 2)), Math.min(vh - 1, Math.max(1, r.top + r.height / 2)));
        const obs = (r.right <= 0 || r.bottom <= 0 || r.left >= vw || r.top >= vh) || (hit && hit !== el && !el.contains(hit) && !hit.contains(el));
        const cs = getComputedStyle(el);
        const hasRing = (cs.outlineStyle !== "none" && parseFloat(cs.outlineWidth || "0") > 0) || (cs.boxShadow && cs.boxShadow !== "none");
        return { uid, label, sameAsPrev, obscured: !!obs, hasRing: !!hasRing };
      });
      if (!info) continue;
      visited.add(info.uid);
      if (info.obscured && !obscured.includes(info.label)) obscured.push(info.label);
      if (!info.hasRing && !missingRing.includes(info.label)) missingRing.push(info.label);
      if (metrics.interactiveCount > 1 && info.sameAsPrev) {
        streak++;
        if (streak >= 2 && !traps.includes(info.label)) traps.push(info.label);
      } else {
        streak = 0;
      }
    }
    focusAudit = {
      totalInteractive: metrics.interactiveCount, visitedCount: visited.size,
      traps: traps.slice(0, 6), obscured: obscured.slice(0, 6), missingRing: missingRing.slice(0, 6),
      ok: traps.length === 0 && obscured.length === 0 && (metrics.interactiveCount === 0 || visited.size > 0),
    };
  }

  let motionAudit = null;
  if (auditMotion) {
    await page.waitForTimeout(240);
    motionAudit = await page.evaluate(() => {
      const m = window.__gpMotion || { cls: 0, longTasks: 0, frameDeltas: [] };
      const deltas = m.frameDeltas.slice(1);
      const maxFrameMs = deltas.length ? +Math.max(...deltas).toFixed(1) : 16.7;
      const cls = +m.cls.toFixed(4);
      return { cls, maxFrameMs, longTasks: m.longTasks, ok: cls <= 0.05 };
    });
  }

  if (shotsDir) {
    await page.screenshot({ path: path.join(shotsDir, `${w}x${h}.png`), fullPage: false });
  }

  const ok = errors.length === 0 && !metrics.overflowX && metrics.overlaps.length === 0 && metrics.spills.length === 0
    && metrics.offscreen.length === 0 && maxShift <= 1
    && (!focusAudit || focusAudit.ok) && (!motionAudit || motionAudit.ok);
  if (!ok) anyFail = true;
  summary.push({
    viewport: `${w}x${h}`, width: w, height: h, ratio: metrics.ratio, ratioBand: metrics.ratioBand,
    stress, zoomPct, ok, errors, overflowX: metrics.overflowX, overlaps: metrics.overlaps,
    spills: metrics.spills, offscreen: metrics.offscreen, minFontPx: metrics.minFont,
    tabLayoutShiftPx: maxShift, chromePct: metrics.chromePct, heroPct: metrics.heroPct,
    maxBtnW: metrics.maxBtnW, maxBtnH: metrics.maxBtnH, focusAudit, motionAudit,
  });
  await ctx.close();
}

await browser.close();
if (reportPath) {
  fs.mkdirSync(path.dirname(path.resolve(reportPath)), { recursive: true });
  fs.writeFileSync(reportPath, JSON.stringify({
    schemaVersion: "4.0", engine: "web", stage, target: rawTarget, pass: !anyFail, viewports: summary,
  }, null, 2));
}
console.log(JSON.stringify(summary, null, 2));
process.exit(anyFail ? 1 : 0);
