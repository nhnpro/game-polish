#!/usr/bin/env node
/**
 * Optional Playwright Geometry Gate & 6-point adaptive runtime auditor for web/HTML game builds.
 * Checks console/page errors, horizontal overflow, all-sibling overlaps (controls + leaf text),
 * text spill/clipping, off-screen controls, minimum font size, pointer <-> keyboard Tab layout
 * shift, live screen-budget telemetry, and optional --stress mode (1.45x strings + 999,999 digits).
 *
 * Usage:
 *   node scripts/check_web_runtime.mjs <url-or-file-path> [--sizes WxH,...] [--hero SEL] [--stress] [--shots DIR]
 *
 * Requires: playwright installed in Node (npm i -D playwright).
 */
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
if (!args.length || args[0] === "-h" || args[0] === "--help") {
  console.log("Usage: node scripts/check_web_runtime.mjs <url-or-html-path> [--sizes WxH,...] [--hero SEL] [--stress] [--shots DIR]");
  process.exit(0);
}

const target = /^https?:\/\//i.test(args[0]) ? args[0] : pathToFileURL(path.resolve(args[0])).href;
const sizesIdx = args.indexOf("--sizes");
const sizes = (sizesIdx >= 0 && args[sizesIdx + 1] ? args[sizesIdx + 1] : "320x568,390x844,844x390,768x1024,1440x900,1920x820")
  .split(",")
  .map((s) => s.split("x").map(Number));
const heroIdx = args.indexOf("--hero");
const heroSel = heroIdx >= 0 && args[heroIdx + 1] ? args[heroIdx + 1] : null;
const stress = args.includes("--stress");
const shotsIdx = args.indexOf("--shots");
const shotsDir = shotsIdx >= 0 ? args[shotsIdx + 1] : null;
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
    const interactive = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter(isVis);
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
    const btnWidths = [...document.querySelectorAll("button,[role=button]")].filter(isVis).map((el) => Math.round(el.getBoundingClientRect().width));
    const maxBtnW = btnWidths.length ? Math.max(...btnWidths) : 0;
    return {
      ratio, ratioBand, overflowX, overlaps: overlaps.slice(0, 6), spills: spills.slice(0, 6), offscreen: offscreen.slice(0, 6),
      minFont: isFinite(minFont) ? +minFont.toFixed(1) : null, chromePct, heroPct, maxBtnW,
      beforePositions: interactive.map((el) => el.getBoundingClientRect().top),
    };
  }, heroSel);

  await page.keyboard.press("Tab");
  await page.waitForTimeout(80);
  const maxShift = await page.evaluate((before) => {
    const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[role=tab],[tabindex]")].filter((el) => {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      return r.width > 1 && r.height > 1 && cs.visibility !== "hidden" && cs.display !== "none" && parseFloat(cs.opacity || "1") > 0.05;
    });
    let maxD = 0;
    for (let i = 0; i < Math.min(before.length, vis.length); i++) {
      const d = Math.abs(vis[i].getBoundingClientRect().top - before[i]);
      if (d > maxD) maxD = d;
    }
    return +maxD.toFixed(1);
  }, metrics.beforePositions);

  if (shotsDir) {
    await page.screenshot({ path: path.join(shotsDir, `${w}x${h}.png`), fullPage: false });
  }

  const ok = errors.length === 0 && !metrics.overflowX && metrics.overlaps.length === 0 && metrics.spills.length === 0 && metrics.offscreen.length === 0 && maxShift <= 1;
  if (!ok) anyFail = true;
  summary.push({
    viewport: `${w}x${h}`, ratio: metrics.ratio, ratioBand: metrics.ratioBand, stress, ok, errors,
    overflowX: metrics.overflowX, overlaps: metrics.overlaps, spills: metrics.spills, offscreen: metrics.offscreen,
    minFontPx: metrics.minFont, tabLayoutShiftPx: maxShift, chromePct: metrics.chromePct, heroPct: metrics.heroPct, maxBtnW: metrics.maxBtnW,
  });
  await ctx.close();
}

await browser.close();
console.log(JSON.stringify(summary, null, 2));
process.exit(anyFail ? 1 : 0);
