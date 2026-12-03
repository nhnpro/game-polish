# Adaptive and auto-responsive layout

Use when: always, for every UI screen in both prototype and ship profiles.

- [ ] [value] Every HUD bar, toolbar and panel defines a four-stage compaction ladder (fluid shrink, abbreviate, icon-only collapse, priority+ fold) without clipping or shrinking text below minimums. (adaptive-responsive §1)
- [ ] [look] Shell topology morphs across form factors: thin top/bottom bars in portrait, slim side rails in short landscape (≥ 75% playfield height), 2-pane layouts on tablets and capped width on desktop. (adaptive-responsive §2)
- [ ] [value] Reusable cards, shop offers and stat rows adapt to their own container width (horizontal row to stacked card to compact tile). (adaptive-responsive §3)
- [ ] [value] Panel widths, gutters, grids and display headings use fluid clamped scales with readable minimums and sensible max-width ceilings. (adaptive-responsive §4)
- [ ] [value] Contextual overlays present as thumb-reachable bottom sheets (with dismiss handle and tap fallback) on portrait phones and centered cards or side drawers on wide screens. (adaptive-responsive §5)
- [ ] [value] Every HUD datum is ranked Tier 1 (always visible), Tier 2 (compactable) or Tier 3 (deferred to inspect/drawer), and no Tier-1 value disappears at 320 px. (adaptive-responsive §6)
- [ ] [value] Primary actions and navigation sit in the bottom 40% thumb zone in portrait and split cleanly to lower-left/lower-right thumb zones in landscape. (adaptive-responsive §7)
- [ ] [look] The playfield sizes dynamically from the remaining safe rectangle with unstretched geometry and zero dead bands across aspect ratios. (adaptive-responsive §8)
- [ ] [value] Multi-column grids and comparison tables reflow column counts or stack cleanly on narrow viewports with zero horizontal page scrolling. (adaptive-responsive §9)
- [ ] [value] Dynamic viewport height and live resize keep bottom trays above mobile browser chrome and keep dialogs clear of foldable hinges. (adaptive-responsive §10)
- [ ] [value] Icon-only compaction is used only on recognizable silhouettes with accessible names and focus/long-press labels, never on obscure jargon verbs. (adaptive-responsive §11)
- [ ] [look] Every screen is verified across the five-point adaptive matrix (320×568, 390×844, 844×390, 768×1024, 1440×900) with intentional layout at every size. (adaptive-responsive §12)
- [ ] [look] Complex strategy and auto-battler HUDs invert topology across PC and mobile rather than shrinking desktop bars: collapsible top shop drawer freeing the bottom touch bench, bottom-left/bottom-right thumb econ wings (>= 44 dp), slide-out 2D item trays and compact icon+count side rails. (adaptive-responsive §13)
