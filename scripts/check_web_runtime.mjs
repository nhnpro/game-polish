#!/usr/bin/env node
/**
 * Optional Playwright runtime auditor for web/HTML game builds.
 * Checks console/page errors, horizontal overflow, interactive element overlap,
 * minimum font size, and layout shift when switching pointer <-> keyboard input.
 *
 * Usage:
 *   node scripts/check_web_runtime.mjs <url-or-file-path> [--sizes 320x568,390x844,1280x800,1440x900] [--shots DIR]
 *
 * Requires: playwright installed in Node (npm i -D playwright).
 */
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
if (!args.length || args[0] === "-h" || args[0] === "--help") {
  console.log("Usage: node scripts/check_web_runtime.mjs <url-or-html-path> [--sizes WxH,...] [--shots DIR]");
  process.exit(0);
}

const target = /^https?:\/\//i.test(args[0]) ? args[0] : pathToFileURL(path.resolve(args[0])).href;
const sizesIdx = args.indexOf("--sizes");
const sizes = (sizesIdx >= 0 && args[sizesIdx + 1] ? args[sizesIdx + 1] : "320x568,390x844,844x390,768x1024,1440x900")
  .split(",")
  .map((s) => s.split("x").map(Number));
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

  await page.goto(target, { waitUntil: "networkidle" });

  const metrics = await page.evaluate(() => {
    const overflowX = document.documentElement.scrollWidth > window.innerWidth + 1;
    const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[tabindex]")].filter((el) => {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      return r.width > 0 && r.height > 0 && cs.visibility !== "hidden" && cs.display !== "none" && cs.opacity !== "0";
    });
    const rects = vis.map((el) => ({ el: el.tagName + (el.id ? "#" + el.id : ""), r: el.getBoundingClientRect() }));
    const overlaps = [];
    for (let i = 0; i < rects.length; i++) {
      for (let j = i + 1; j < rects.length; j++) {
        const a = rects[i].r, b = rects[j].r;
        const ox = Math.min(a.right, b.right) - Math.max(a.left, b.left);
        const oy = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (ox > 2 && oy > 2 && !vis[i].contains(vis[j]) && !vis[j].contains(vis[i])) {
          overlaps.push(`${rects[i].el} x ${rects[j].el}`);
        }
      }
    }
    let minFont = Infinity;
    for (const el of document.querySelectorAll("*")) {
      const hasText = [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
      if (!hasText) continue;
      const r = el.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) continue;
      const fsPx = parseFloat(getComputedStyle(el).fontSize);
      if (fsPx > 0 && fsPx < minFont) minFont = fsPx;
    }
    const beforePositions = vis.map((el) => el.getBoundingClientRect().top);
    return { overflowX, overlaps: overlaps.slice(0, 5), minFont: isFinite(minFont) ? +minFont.toFixed(1) : null, beforePositions };
  });

  // Check layout shift on keyboard Tab switch (layout-overlap §15)
  await page.keyboard.press("Tab");
  const maxShift = await page.evaluate((before) => {
    const vis = [...document.querySelectorAll("button,a,input,select,[role=button],[tabindex]")].filter((el) => {
      const r = el.getBoundingClientRect();
      const cs = getComputedStyle(el);
      return r.width > 0 && r.height > 0 && cs.visibility !== "hidden" && cs.display !== "none" && cs.opacity !== "0";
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

  const ok = errors.length === 0 && !metrics.overflowX && metrics.overlaps.length === 0 && maxShift <= 1;
  if (!ok) anyFail = true;
  summary.push({ viewport: `${w}x${h}`, ok, errors, overflowX: metrics.overflowX, overlaps: metrics.overlaps, minFontPx: metrics.minFont, tabLayoutShiftPx: maxShift });
  await ctx.close();
}

await browser.close();
console.log(JSON.stringify(summary, null, 2));
process.exit(anyFail ? 1 : 0);
