# Visual QA & Perceptual Verification Protocol

Deterministic visual, color-vision, zoom, focus-graph, and motion checks that close the gap between code inspection and rendered player perception.

## Contents

- §1 Eight-pixel blur squint-test contact sheet
- §2 Greyscale value-hierarchy spread
- §3 Automated color-vision deficiency (CVD) simulation & palette Delta-E
- §4 200% text-scale runtime verification
- §5 Programmatic focus-graph & focus-not-obscured audit
- §6 Live motion stability & layout-shift telemetry
- §7 Evidence-grounded visual inspection protocol
- §8 Stage A to Stage B non-regression geometry diff

## §1 Eight-pixel blur squint-test contact sheet

**Rule:** Before signing off any screen's visual hierarchy, generate an 8 px Gaussian-blur squint-test contact sheet alongside the live render and confirm the Hero and primary action remain the strongest luminance landmarks (squint focal contrast ≥ 18 luminance units; tuning start).

**Why:** Sharp outlines and micro-decorations trick designers into thinking a crowded screen reads clearly; blurring out detail exposes flat hierarchy and competing focal weights immediately.

**Check:** Run the perceptual QA script over captured viewport screenshots and inspect the 8 px squint panel (`[look]`).

**Wrong → Right:** Reviewing sharp mockups only and missing that three chrome badges out-glow the Hero → Generating an 8 px squint contact sheet where the Hero and primary CTA dominate at a glance.

**Source:** Consensus UI hierarchy craft; https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html

## §2 Greyscale value-hierarchy spread

**Rule:** Verify every screen in luminance-only greyscale: confirm surface tiers (background, container, interactive control, primary CTA, text) separate by value alone with a 5th-to-95th percentile luminance spread of at least 35 units (tuning start).

**Why:** Hue contrast collapses on dim displays, outdoor glare, and color-vision deficiencies; value contrast carries structure universally.

**Check:** Inspect the greyscale panel and `lumaSpread` metric from the perceptual QA script (`[value]` metric + `[look]` tier read).

**Wrong → Right:** Relying on saturated red vs saturated green at identical lightness to separate panels and badges → Building distinct dark/mid/light value steps so every zone reads cleanly in monochrome.

**Source:** WCAG 2.1 Use of Color 1.4.1 https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §3 Automated color-vision deficiency (CVD) simulation & palette Delta-E

**Rule:** Simulate every finished screen and semantic/rarity color set through Machado linear-RGB transforms for deuteranopia, protanopia, and tritanopia; require minimum perceptual distance ΔE ≥ 12 (tuning start) between distinct role colors or a mandatory shape, icon, or pattern secondary cue, plus ≥ 0.75 luminance-spread retention under deuteranopia.

**Why:** Roughly 8% of male players experience red-green deficiency; testing live palettes through physical LMS simulation catches colliding rarity tiers, health/damage states, and team colors before release.

**Check:** Run the perceptual QA script with semantic/rarity palette tokens and inspect the deuteranopia and tritanopia contact-sheet panels (`[value]`).

**Wrong → Right:** Shipping green heal vs orange buff vs red hazard cards that collapse into one olive band under deuteranopia → Auditing CVD ΔE upfront and pairing each role with a distinct silhouette icon and luminance step.

**Source:** Machado, Oliveira & Fernandes (2009) physiologically-based CVD simulation https://www.inf.ufrgs.br/~oliveira/pubs_files/CVD_Simulation/CVD_Simulation.html; https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html

## §4 200% text-scale runtime verification

**Rule:** Sweep every primary screen at 200% text scaling in the runtime geometry gate and require zero horizontal overflow, zero sibling overlaps, zero clipped text spills, and zero off-screen controls.

**Why:** Low-vision, couch-distance, and handheld players rely on large text modes; fixed pixel containers that look tidy at 100% shatter when text doubles.

**Check:** Run the runtime geometry gate at 200% text scale across target viewports (`[value]`).

**Wrong → Right:** Fixed-height 32 px badges that slice off half the label at 200% text scale → Intrinsic-sizing flex/wrap containers and responsive compaction that stay legible and unclipped at 200%.

**Source:** WCAG 2.1 Resize Text 1.4.4 https://www.w3.org/WAI/WCAG21/Understanding/resize-text.html; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §5 Programmatic focus-graph & focus-not-obscured audit

**Rule:** Walk keyboard and directional focus across every screen and modal programmatically; require zero focus traps, 100% reachability of visible interactive controls, zero obscured focused controls (viewport-clipped or covered by floating chrome), and clean focus restoration on modal dismissal.

**Why:** Manual spot-clicks miss invisible focus loops, sticky headers covering focused cards, and stranded focus after closing dialogs.

**Check:** Run the runtime geometry gate with focus-graph auditing enabled across all interactive views (`[value]`).

**Wrong → Right:** Assuming tab order works because buttons exist in the tree, while a sticky bottom bar covers the focused item → Walking every focusable node programmatically and proving zero traps and zero obscured centers.

**Source:** WCAG 2.2 Focus Not Obscured (Minimum) 2.4.11 https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108

## §6 Live motion stability & layout-shift telemetry

**Rule:** Instrument UI transitions, tab switches, and reward bursts during runtime audits and require cumulative layout shift CLS ≤ 0.05 with zero unrequested control displacement (> 1 px) when switching pointer/keyboard modes or opening overlays.

**Why:** Layout-property animations and late-mounting banners cause micro-jitter, mis-taps, and frame drops that break tactile trust even when static screenshots pass.

**Check:** Run runtime motion telemetry across screen transitions and active focus sweeps (`[value]`).

**Wrong → Right:** Animating height/margin on tab indicators so sibling text jitters 4 px every click → Animating compositor transforms only and holding CLS ≤ 0.05.

**Source:** Core Web Vitals Cumulative Layout Shift https://web.dev/articles/cls; https://arxiv.org/abs/2604.26148

## §7 Evidence-grounded visual inspection protocol

**Rule:** Never mark any `[look]` checklist item as passing from source code alone; every `[look]` verdict must cite either a captured viewport/contact-sheet artifact inspected directly or a live playtest pass, and any uninspected `[look]` item must be reported under "Not verified — needs a human look".

**Why:** Code-only reasoning routinely hallucinates visual passes on overlapping layers, flat contrast, and broken rhythm that are obvious in a single rendered frame.

**Check:** Review the final audit report and verify every passed `[look]` item cites rendered evidence (`[look]`).

**Wrong → Right:** Marking "visual hierarchy reads cleanly" as passed after reading stylesheet values without opening a screenshot → Citing the captured 390×844 & 1440×900 renders and 5-panel QA contact sheets for every `[look]` claim.

**Source:** VLM game & UI visual QA research https://arxiv.org/abs/2408.08396; https://arxiv.org/abs/2604.26148

## §8 Stage A to Stage B non-regression geometry diff

**Rule:** Diff the Stage B skinned geometry gate report against the locked Stage A monochrome greybox gate report across every viewport; fail Stage B if any new overlap, text spill, or off-screen defect appears, if Hero screen-area share drifts by more than 3.0 percentage points (tuning start), or if primary buttons breach size ceilings.

**Why:** Expressive display fonts, thick ornate borders, glow padding, and skin textures silently inflate containers and break verified Stage A proportions unless diffed automatically.

**Check:** Run the automated stage-diff script comparing Stage A and Stage B gate JSON reports (`[value]`).

**Wrong → Right:** Verifying greybox once, then letting Stage B decorative frames shrink the Hero from 52% to 41% and clip a pill → Machine-diffing Stage A vs Stage B gate reports on every skinning pass.

**Source:** W3C Design Tokens Community Group Format 2025.10 https://www.designtokens.org/tr/2025.10/format/; consensus greybox-first game UI pipeline
