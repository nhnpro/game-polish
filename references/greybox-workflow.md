# Greybox-first two-stage UI/UX workflow

Separating Stage A (platform resolution, empty-screen triage, 100% space budget, flow-tree blueprint, monochrome greybox skeleton, multi-screen relayout and deterministic geometry gate) from Stage B (world-grounded art skinning, game-card craft and tactile feel) so structural layout bugs are eliminated before any styling is painted.
For screen-area percentages and four-band aspect-ratio redistribution see screen-budget-proportion; for four-stage bar compaction see adaptive-responsive; for tactile springs and materiality see tactile-ui-feel.

## Contents

- §1 Resolve primary platform and orientation before any layout decision
- §2 Start from an empty screen and run Tier-1/2/3 triage before placing widgets
- §3 Write a 100% space budget and container flow-tree blueprint before coding
- §4 Declare worst-case content bounds before sizing any container
- §5 Build a playable five-value monochrome greybox first with zero art or juice
- §6 Separate layout geometry from visual tokens and art-handoff slots
- §7 Run a dedicated multi-screen responsive relayout and restructure pass
- §8 Enforce a deterministic Greybox Geometry Gate before Stage B art
- §9 Honour a human checkpoint at Gate A for greybox profile or artist handoff
- §10 Enforce the Stage B non-regression invariant after skinning and motion

## §1 Resolve primary platform and orientation before any layout decision
**Rule:** Before placing a single box, determine the primary target platform and orientation in strict order—(1) read project docs, config or existing screens first; (2) if unclear, ask one brief clarifying question (`Mobile Portrait`, `Mobile Landscape`, `PC`, `Console/Handheld`, or `Cross-platform`); (3) if unspecified, default to **Mobile-First** (`390 × 844` portrait or `844 × 390` landscape) and expand upward to tablet, desktop and ultrawide.
**Why:** Designing a desktop layout first and trying to shrink it down to a phone causes stacked overlaps, crushed playfields, off-screen buttons and dead bands; solving the tightest touch canvas first makes every larger screen cleaner.
**Check:** Read Step 1 of the brief: the primary platform, orientation and source of that decision (doc, user answer, or mobile-first default) are explicitly stated before any code is written.
**Wrong → Right:** Assuming a `1440 × 900` desktop mockup for an unspecified mobile shooter and shrinking it to fit `390 × 844` → defaulting to `390 × 844` portrait touch ergonomics first, then expanding to landscape rail, tablet 2-pane and desktop 62/38 split.
**Source:** https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout ; https://arxiv.org/abs/2505.09904

## §2 Start from an empty screen and run Tier-1/2/3 triage before placing widgets
**Rule:** Begin every screen from a completely blank safe rectangle and make every widget earn its pixels through an explicit three-tier cut list: **Tier 1** (always visible: core play state + one primary action), **Tier 2** (compactable or contextual: shrinks to icon + abbreviated number or appears only on trigger), and **Tier 3** (on-demand in drawer/menu/tooltip, or **cut completely**).
**Why:** You cannot balance a 100% space budget while carrying decorative banners, duplicate labels and low-value buttons; ruthless triage before layout kills HUD bloat and unnecessary giant buttons at the root.
**Check:** Inspect the brief's triage list: every visible element on screen appears in Tier 1 or Tier 2 with a stated player job, and at least one candidate filler/low-priority item is deferred to Tier 3 or cut.
**Wrong → Right:** Dumping every system counter, promotional ticker, subtitle and secondary utility onto the initial hub screen → starting blank, keeping only Hero + Level/Energy/Gold + primary Deploy + 4-tab nav in Tiers 1–2, and moving settings/details to Tier 3.
**Source:** https://generalistprogrammer.com/tutorials/game-ui-design-complete-interface-guide-2025 ; https://www.nngroup.com/articles/visual-hierarchy-ux-definition/

## §3 Write a 100% space budget and container flow-tree blueprint before coding
**Rule:** Before writing UI code, write a short quantitative blueprint naming the primary canvas, safe-area insets, **100% area split** (Hero, Primary Action, Supporting Chrome, Breathing Room summing to 100%), component size ceilings (touch targets `≥ 44–48 dp`, standard action buttons capped at `44–56 dp` height and `≤ 440 px` width *(convention)*), overflow policy per slot (`wrap`, `ellipsis`, or `scroll`), default focus, Back target, and a **nested flow-tree container structure**—banning sibling absolute coordinates for stacked or grouped controls.
**Why:** Research on hierarchical UI decomposition shows that separating coarse structural planning from code and styling improves structural layout quality by 23–48% and eliminates compounding spatial errors.
**Check:** Inspect the blueprint before coding: percentages sum to 100%, every grouped region uses flow/flex/grid containers (no hard-coded sibling pixel offsets), and if any single bar holds more than five items on a phone width, items are folded before implementation.
**Wrong → Right:** Jumping straight into styled code with hard-coded pixel positions for coins, timer and buttons → a 15-line flow-tree blueprint confirming `top(10%) + hero(56%) + cta(14%) + dock(10%) + breathing(10%) = 100%` before writing line 1.
**Source:** https://arxiv.org/abs/2505.09904 ; https://arxiv.org/abs/2603.14724

## §4 Declare worst-case content bounds before sizing any container
**Rule:** Size and test every text slot, counter pill, card and list against **worst-case content**—longest localized labels (`+40–100%` expansion *(convention)*), maximum digits (`999,999` or `99.9M`), zero-item empty state and 50+ item dense state—never happy-path short labels like `"Play"` or `"HP 50"`.
**Why:** Layouts tuned on two-word English strings and two-digit scores break immediately when players earn six-digit currency or switch to German, Russian or Japanese.
**Check:** Read the worst-case bounds declared in Step 1 and verify under stress data (`1.5×` strings + `999,999` counters): zero text spills, zero overlapping neighbours, and zero broken wrapping.
**Wrong → Right:** Fitting a `"Buy"` button and `"480"` counter into a rigid 160 px strip that overflows at `"Kaufen · 999,999"` → sizing containers for max digits + 1.5× label length with explicit abbreviation and wrap policies.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §5 Build a playable five-value monochrome greybox first with zero art or juice
**Rule:** Implement the primary canvas skeleton first using **strict monochrome wireframe tokens only** (five neutral values: backdrop `#121212`, surface `#1E1E1E`, interactive card `#2C2C2C`, 1–2 px structural outline `#555555`, primary ink `#F2F2F2`, muted ink `#A8A8A8`, and high-contrast `#FFFFFF` focus ring—or an inverted light neutral ramp for bright games) with **zero gradients, zero drop shadows, zero textures and zero decorative particles**, while still implementing real interactive states, tabular digits, keyboard/controller focus paths, Back handling and double-press guards.
**Why:** Applying gradients, glows, shadows and animations before resolving spatial math masks overlapping labels, dead bands, bloated buttons and broken focus order and wastes iteration cycles.
**Check:** Inspect the Stage A greybox build: only neutral monochrome values appear, zero decorative effects exist, and every control is live, clickable, keyboard-focusable and state-complete.
**Wrong → Right:** Styling shiny brass gradients, 3D card tilt and particle bursts while the bottom button is still pushed off screen at 390 × 664 → verifying a crisp monochrome interactive skeleton first so every geometric flaw stands out immediately.
**Source:** https://arxiv.org/abs/2603.14724 ; https://arxiv.org/abs/2505.09904

## §6 Separate layout geometry from visual tokens and art-handoff slots
**Rule:** Structure the greybox so layout containers, spacing scales, sizing caps and responsive breakpoints live independently from visual skin tokens and explicit named art-slot placeholders (`[ICON:weapon_saw]`, `[9SLICE:panel_primary]`, `[ART:hero_stage]`), allowing real studio art assets or a Stage B visual pass to drop in without rewriting layout geometry.
**Why:** Hard-coding art borders, fixed image pixels and structural flex rules into the same entangled block causes every art swap to trigger layout regressions across viewports.
**Check:** Inspect the greybox source: layout rules and visual tokens are cleanly decoupled, and every art placeholder carries its target intrinsic aspect ratio (`1:1`, `3:4`, `16:9`) and container bounds.
**Wrong → Right:** Baking fixed 220 px decorative image dimensions into panel layout code → decoupled layout containers with aspect-ratio-locked art slots ready for artist handoff or Stage B skinning.
**Source:** https://arxiv.org/abs/2505.09904 ; https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts

## §7 Run a dedicated multi-screen responsive relayout and restructure pass
**Rule:** After the primary greybox works, explicitly sweep every target aspect-ratio band and stress condition—**narrow phone (`320 × 568`)**, **standard portrait (`390 × 844`)**, **mobile browser chrome (`390 × 664`)**, **short landscape phone (`844 × 390`)**, **tablet (`768 × 1024`)**, **desktop (`1440 × 900`)**, **ultrawide (`1920 × 820` / `21:9`)**, and **stress data (`1.5×` strings + `999,999` digits)**—and **restructure or relayout** (compact labels, morph bottom bars to side rails, split 1-pane into 2-pane, flip vertical stacks to 62/38 horizontal splits, cap wide-screen frames) wherever the primary topology breaks rather than uniformly shrinking fonts.
**Why:** A layout tuned for one primary screen almost always fails structurally when orientation flips or content expands; making responsive relayout a dedicated stage guarantees intentional topology at every screen ratio.
**Check:** Inspect layout behaviour across all target viewports and stress strings: each viewport uses the right topology for its width-to-height ratio with zero font shrinkage below platform floors.
**Wrong → Right:** Fixing an `844 × 390` landscape crush by shrinking all text to 9 px → morphing the bottom dock into a slim left thumb rail and placing Hero + CTA side-by-side so playfield height stays ≥ 75% at full readable type size.
**Source:** https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts ; https://developer.android.com/docs/quality-guidelines/adaptive-app-quality

## §8 Enforce a deterministic Greybox Geometry Gate before Stage B art
**Rule:** Before painting any art or tactile polish, pass a hard deterministic **Geometry Gate** across every target viewport and stress-data mode: `0` visible sibling overlaps (including text-on-button, label-on-label and toast-on-heading), `0` text spill or clipped non-scrollable children, `0` interactive or Tier-1 elements escaping viewport bounds, touch targets `≥ 44 px` with non-hero buttons capped against bloat, playfield/Hero meeting its declared area share with zero unexplained dead bands, and `≤ 1 px` layout shift on pointer-to-keyboard focus switches. Whenever any check fails, loop back to Step 4 (relayout/compact/prune) until 100% PASS.
**Why:** Automated geometric checks catch off-screen controls, subtle text clipping and sibling overlaps across six viewports in seconds—bugs that human skimming on one screen routinely misses.
**Check:** Run the deterministic runtime auditor (including `--stress` mode) and static structural check (`--profile greybox`); confirm `0` failures across all viewports before advancing to Stage B.
**Wrong → Right:** Moving straight to colours and animations with 1 clipped heading at 320 px and 1 off-screen button at 390 × 664 → looping Step 4 ↔ Step 5 until all geometric assertions report `0` defects across every viewport.
**Source:** https://arxiv.org/abs/2603.14724 ; https://web.dev/articles/cls

## §9 Honour a human checkpoint at Gate A for greybox profile or artist handoff
**Rule:** When the active profile is `greybox`—or when a team intends to plug in bespoke art assets before styling—**stop cleanly at Gate A** and deliver the verified interactive monochrome skeleton plus an Art-Slot Handoff Manifest (slot names, pixel/dp bounds, intrinsic ratios, 9-slice insets and states). Otherwise proceed to Stage B knowing the UX structure is mathematically locked.
**Why:** Giving teams an art-ready, playtested greybox avoids throwaway placeholder art and mirrors how real studios separate UI/UX engineering from UI art production.
**Check:** For `greybox` profile builds, verify Gate A passed 100%, zero speculative art/juice was added, and every placeholder slot is documented for clean asset drop-in.
**Wrong → Right:** Generating opinionated glossy placeholder art when the user asked for a layout skeleton to hand to their artist → stopping at Gate A with a verified monochrome skeleton and explicit art-slot manifest.
**Source:** https://arxiv.org/abs/2603.14724 ; https://developer.android.com/docs/quality-guidelines/adaptive-app-quality

## §10 Enforce the Stage B non-regression invariant after skinning and motion
**Rule:** During Stage B (Art Direction, Game-Card Craft, Typography, Tactile Springs, VFX and Audio), art and motion **skin** the verified Stage A containers and may **never** expand a button past its size ceiling, break concentric radii, introduce text spill via wider display fonts, or push any sibling into overlap; re-run the full multi-viewport Geometry Gate plus contrast and profile checklists after Stage B completes.
**Why:** Display fonts with wider character metrics, chunky game borders, drop shadows and entrance transforms frequently re-introduce overlaps, wrapping breaks and layout shift into a previously clean skeleton.
**Check:** Re-run `check_web_runtime.py` / `check_web_runtime.mjs` (including `--stress`), `check_contrast.py` and `check_static.py` after Stage B styling; confirm `0` geometric regressions compared to Gate A.
**Wrong → Right:** Verifying layout in greybox, then swapping in a wide display font and thick borders without re-running viewport checks → re-verifying all 6 viewports and stress strings after Stage B so visual craft never breaks structural math.
**Source:** https://arxiv.org/abs/2603.14724 ; https://web.dev/articles/cls
