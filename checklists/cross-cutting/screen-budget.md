# Screen budget, sizing balance and aspect-ratio proportion

Use when: always, for every UI screen in both prototype and ship profiles.

- [ ] [value] Every screen declares one Hero and an explicit 100% area budget (Hero, Primary Action, Supporting Chrome, Breathing Room) before layout begins. (screen-budget-proportion §1)
- [ ] [value] Rendered area shares match the screen archetype (gameplay HUD chrome ≤ 15–20% and playfield ≥ 72–90%; lobby Hero 45–60%; shop/inventory primary stage 35–55%, tuning start). (screen-budget-proportion §2)
- [ ] [look] Every screen uses at most three visual size tiers (Hero, Supporting, Ambient) with at most 1–2 large Tier-1 elements so nothing competes equally. (screen-budget-proportion §3)
- [ ] [value] The primary CTA is larger in height and area (≥ 1.25× height / ≥ 1.5× area, convention) and closer to resting thumb/pointer reach than adjacent rare or destructive controls. (screen-budget-proportion §4)
- [ ] [look] Layout axes redistribute cleanly across all four width-to-height aspect-ratio bands (< 0.75 vertical stack, 0.75–1.25 balanced 2-zone, 1.25–1.9 asymmetric 60/40–70/30 horizontal split, > 1.9 side rails on short landscape or center-clamped frame on 21:9 ultrawide). (screen-budget-proportion §5)
- [ ] [look] Visual mass (area × contrast × density) balances deliberately across the central axis using symmetrical, asymmetrical or radial balance with no accidental dead corner. (screen-budget-proportion §6)
- [ ] [look] Menus, lobbies and modals preserve 20–35% active negative space around the Hero and between groups (convention), while gameplay HUDs keep the central 60–70% sightline open. (screen-budget-proportion §7)
- [ ] [value] Fluid buttons, cards, dialogs and prose blocks enforce max-width ceilings on wide viewports (primary CTA ≤ 440 px, cards ≤ 420 px, dialogs ≤ 640 px, lines 45–75 ch, convention) instead of ballooning edge-to-edge. (screen-budget-proportion §8)
- [ ] [look] Featured offers use structural scale contrast (e.g. 2-column span or 1.25–1.5× area, convention) rather than identical tiles with stickers, while equal choices (such as roguelite drafts) stay strictly identical in size. (screen-budget-proportion §9)
- [ ] [value] Spacing between distinct component groups is at least 1.5–2× tighter inside-group padding/gaps (convention), creating clear grouping without nested box-in-box borders. (screen-budget-proportion §10)
- [ ] [value] Artwork, character portraits, icons, minimaps and circular meters preserve their intrinsic aspect ratios within 2% across all viewport ratios. (screen-budget-proportion §11)
- [ ] [value] Rendered area shares (Hero %, Chrome %, max button width) are audited across narrow portrait, phone portrait, phone landscape, tablet, desktop and ultrawide (21:9). (screen-budget-proportion §12)
- [ ] [value] Three-choice game comparisons stay side-by-side in 3 equal columns down to standard portrait phone widths (~350–360 px, convention), switching to a 2-track aligned row card only below that threshold rather than raw horizontal flex children. (screen-budget-proportion §13)
- [ ] [value] Sibling cards lock internal zones (header band, emblem stage, identical-height recessed description well, bottom star/CTA strip) to shared X and Y rails within 2 px. (screen-budget-proportion §14)
- [ ] [look] Game choice and item cards communicate category/tier through colour-coded header bands, chunky multi-colour icons, recessed description boxes and star/pip tracks rather than SaaS uppercase rarity-pill soup. (screen-budget-proportion §15)
- [ ] [look] Wide-screen adaptations center-clamp vertical playfields with side-orbiting HUD anchors, dense 5-tab mobile docks expand only the active tab's label, and long shops pair 3-up colour-banded shelves with a sticky top section-jump icon bar. (screen-budget-proportion §16)
