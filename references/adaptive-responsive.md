# Adaptive and auto-responsive game UI

Progressive compaction, orientation shell morphing, container-aware reflow, bottom sheets,
priority-ordered collapsing (panel shrink, icon-only collapse, reordering) and fluid sizing
so every screen looks intentional, readable and complete at any viewport size or ratio.
For touch target sizes and safe-area insets see touch-responsive; for overflow policies see layout-overlap.

## Contents

- §1 Define a four-stage progressive compaction ladder for every bar and panel
- §2 Transform shell topology across portrait, short landscape, tablet and desktop
- §3 Make panels and cards container-aware, not only viewport-aware
- §4 Use fluid clamped sizing with explicit readability floors and width ceilings
- §5 Present contextual overlays as bottom sheets on portrait phones and cards on wide screens
- §6 Rank screen data by priority so shrinking never hides Tier-1 play state
- §7 Reorder controls for thumb reachability in portrait and split-thumb comfort in landscape
- §8 Size the playfield dynamically from remaining safe space without stretching or dead bands
- §9 Reflow multi-column grids and comparison tables without horizontal page scrolling
- §10 Keep foldable hinges, cutouts and dynamic mobile browser chrome clear
- §11 Collapse labels to icon-only only when silhouettes are unmistakable and discoverable
- §12 Verify live continuous adaptation across a five-point responsive matrix
- §13 Invert control topology across PC and mobile instead of shrinking desktop HUDs

## §1 Define a four-stage progressive compaction ladder for every bar and panel
**Rule:** Give every HUD bar, toolbar and panel an explicit four-stage compaction ladder as space narrows—Stage 0 (spacious: icon + full label + secondary stat), Stage 1 (fluid shrink: tighter scale spacing and clamped panel widths while keeping text readable), Stage 2 (compact: abbreviate numbers and collapse secondary labels to icon-only with badges, keeping primary action verbs), and Stage 3 (priority+ reorder and fold: move lowest-priority controls into a single overflow drawer or More button)—never clipping text or shrinking it below the platform minimum.
**Why:** Fixed layouts break on 320 px phones, split-screen windows and short landscape screens, while naive uniform scaling turns readable buttons into microscopic fuzz. Progressive compaction preserves both legibility and full functionality at every size.
**Check:** Inspect layout rules for every HUD bar, navigation strip and panel: each defines how it shrinks, compacts to icon-only and folds overflow as width or height decreases. Resize continuously from 1440 px down to 320 px; zero clipping, zero jagged multi-row header wraps and zero unreadable micro-text appear.
**Wrong → Right:** A 6-button top bar that wraps into two crooked rows or shrinks labels to 8 px at 320 px → Stage 1 tightens gaps and abbreviates counters (`12,500` → `12.5K`), Stage 2 collapses Settings/Bag/Tasks to icon + badge, Stage 3 folds secondary utilities into one More button.
**Source:** https://css-tricks.com/the-priority-navigation-pattern/ ; https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout ; https://m3.material.io/foundations/layout/understanding-layout/overview

## §2 Transform shell topology across portrait, short landscape, tablet and desktop
**Rule:** Morph the outer UI shell when orientation or window class changes rather than stretching one layout everywhere: portrait phones use a thin top bar (≤ 20% height) + hero playfield (≥ 55% height) + bottom thumb dock; short landscape phones (height ≤ 480 px) convert stacked top/bottom bars into slim left/right vertical thumb rails and corner pills so the playfield keeps ≥ 75% vertical height; tablets and unfolded screens expand single-pane drill-downs into 2-pane master-detail layouts; desktops and ultrawides cap menu and HUD width to a central ergonomic band.
**Why:** Stacking a portrait top bar and bottom tab bar onto an 844 × 390 landscape phone crushes gameplay into an unusable horizontal slit, while stretching a phone single-column list across an iPad or 27-inch monitor wastes space and feels amateurish.
**Check:** Open every screen at 390 × 844 (portrait phone), 844 × 390 (landscape phone), 768 × 1024 (tablet) and 1440 × 900 (desktop); verify that short landscape uses side rails/corner pills instead of double horizontal bars, tablet opens side-by-side detail panes where helpful, and the playfield stays dominant in every mode.
**Wrong → Right:** Keeping a 90 px top bar + 72 px bottom tab bar on an 844 × 390 phone, leaving 228 px for play → morphing tabs into a 64 px left rail and action tray into a right thumb cluster, giving the playfield ~360 px (92% height).
**Source:** https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout ; https://developer.android.com/games/large-screen/build-large-screen-games ; https://m3.material.io/foundations/layout/understanding-layout/overview

## §3 Make panels and cards container-aware, not only viewport-aware
**Rule:** Let reusable components (shop cards, quest rows, inventory cells, upgrade panels, HUD gauges) adapt to their own container's available width—reflowing cleanly between horizontal row, stacked card and compact tile—instead of hard-coding assumptions about full-screen width.
**Why:** A shop offer or item row might render full-width on a phone, inside a half-width split pane on a tablet, or in a 3-column grid on desktop; viewport-only breakpoints leave embedded components cramped or stretched.
**Check:** Place each card or row component in narrow (≤ 260 px), medium (260–420 px) and wide (≥ 480 px) slots; each switches cleanly between stacked/compact and horizontal layouts without truncating prices, titles or buttons.
**Wrong → Right:** A horizontal shop row (`icon | title + description | buy button`) that squeezes the title to 3 characters wide inside a 2-column grid → container-aware card that stacks description and full-width buy button when its slot narrows below 300 px.
**Source:** https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout ; https://m3.material.io/foundations/layout/understanding-layout/overview

## §4 Use fluid clamped sizing with explicit readability floors and width ceilings
**Rule:** Size panel widths, grid gaps, padding and display headings smoothly using fluid clamped scales (minimum, preferred proportional size, maximum) so elements breathe across screen sizes without ever collapsing below readable minimums or stretching past comfortable line/card limits.
**Why:** Hard jumps at two fixed breakpoints leave awkward gaps or tight crushes at in-between sizes (such as 360 px Android phones, 500 px split-screen panes and 1024 px tablets), and uncapped cards stretch awkwardly across large displays.
**Check:** Inspect sizing rules for panels, cards, grids and headings: widths and gutters use bounded fluid sizing, cards have a sensible max-width cap (convention: ~360–480 px for single offer cards, ~60–75 ch for prose), and text never drops below platform minimums.
**Wrong → Right:** A 320 px fixed dialog that clips on small screens and looks tiny on tablets, or a 100%-width modal stretching 1,300 px wide on desktop → clamped panel width (`min 288 px, 92% viewport, max 520 px`) with fluid spacing scale.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://unicoconnect.com/blogs/responsive-mobile-app-design

## §5 Present contextual overlays as bottom sheets on portrait phones and cards on wide screens
**Rule:** On compact portrait phones, present contextual previews, item details, quick-buy prompts, filters and short menus as thumb-reachable bottom sheets anchored to the bottom safe edge (with a grab handle, swipe-to-dismiss with velocity snap, and a tap-outside/close fallback); present the same overlay as a centered dialog card or anchored side drawer on landscape phones, tablets and desktop.
**Why:** Centered modals on tall phones force thumb gymnastics to reach top-corner close buttons and disconnect details from the lower thumb zone; bottom sheets on short landscape screens cover the entire playfield vertically.
**Check:** Open contextual overlays in portrait phone (390 × 844) and landscape/desktop (844 × 390, 1440 × 900); portrait anchors smoothly at the bottom safe edge with dismiss handle and tap fallback, while landscape/desktop switches to a centered card or side panel.
**Wrong → Right:** Tiny centered popup with a top-right X on a 6.7-inch phone, or a tall bottom sheet covering 95% of a 390 px-tall landscape screen → bottom sheet in portrait, compact side drawer or centered card in landscape and desktop.
**Source:** https://www.nngroup.com/articles/bottom-sheet/ ; https://m3.material.io/foundations/interaction/gestures

## §6 Rank screen data by priority so shrinking never hides Tier-1 play state
**Rule:** Assign every piece of HUD and screen information a priority tier before building—Tier 1 (always visible at every screen size: primary resource, moves/health, active goal, primary CTA), Tier 2 (compactable to icon + abbreviated number or badge), and Tier 3 (deferred to tap-inspect, tooltip or overflow drawer on compact viewports)—and verify no Tier-1 datum disappears at the narrowest viewport.
**Why:** Without explicit priority tiers, ad-hoc responsive hiding accidentally drops crucial state (like remaining moves or wallet balance) while leaving decorative level titles or tip banners on screen.
**Check:** Compare the 1440 × 900 view against 320 × 568 and 844 × 390: every Tier-1 value and primary action stays immediately visible and legible, while Tier-2 compacts cleanly and Tier-3 moves into secondary inspection.
**Wrong → Right:** Shrinking to 320 px hides the Moves counter or Buy price while keeping a decorative subtitle banner → decorative subtitle folds away first, currency abbreviates, and Moves + primary goal stay prominent.
**Source:** https://developer.android.com/design/ui/mobile/guides/layout-and-content/adapt-layout ; https://primer.style/product/ui-patterns/progressive-disclosure/

## §7 Reorder controls for thumb reachability in portrait and split-thumb comfort in landscape
**Rule:** Place primary actions, navigation docks and confirm buttons in the bottom 40% thumb zone on portrait phones (keeping read-only status and rare settings at the top), and split controls into left-thumb navigation/movement and right-thumb actions/confirms in landscape so neither hand crosses the centre playfield.
**Why:** Modern phones average 6.1–6.9 inches tall; top-bar primary actions require awkward two-hand grip shifts, while bottom-center controls in landscape sit awkwardly between both thumbs.
**Check:** Inspect action placement in both portrait (390 × 844) and landscape (844 × 390); primary verbs sit in comfortable thumb reach without obscuring the playfield, and destructive/rare actions stay separated from rapid-tap zones.
**Wrong → Right:** "Play" and "Upgrade" pinned to the top header on a phone, or clustered in the middle of a landscape screen → bottom thumb dock in portrait, lower-left/lower-right split thumb clusters in landscape.
**Source:** https://www.smashingmagazine.com/2016/09/the-thumb-zone-designing-for-mobile-users/ ; https://10turtle.com/blog/mobile-game-ui-design-trends-for-2026/

## §8 Size the playfield dynamically from remaining safe space without stretching or dead bands
**Rule:** Compute the interactive playfield, board or viewport size from the live remaining safe rectangle *after* active bars or side rails take their compact footprint, preserving true aspect geometry and letting atmospheric art bleed edge-to-edge with zero dead bands or distorted tiles.
**Why:** Hard-coding board dimensions for one phone size leaves giant empty bands on 21:9 phones and clips boards behind trays on compact 16:9 phones or embedded frames.
**Check:** Measure the playfield across 320 × 568, 390 × 844, 844 × 390, 768 × 1024 and 1440 × 900: pieces stay unstretched, no empty band wider than the standard spacing gap sits between playfield and bars, and the playfield grows smoothly whenever viewport space grows.
**Wrong → Right:** A fixed 320 × 320 px puzzle board floating near the top of a 390 × 844 screen with a 200 px blank gap below → board computed from `min(availWidth, availHeight)` inside the live flex middle slot with atmospheric background reaching every edge.
**Source:** https://developer.android.com/games/large-screen/build-large-screen-games ; https://gamedevcheatsheet.com/screen-reference

## §9 Reflow multi-column grids and comparison tables without horizontal page scrolling
**Rule:** Adjust grid column counts automatically to available container width (for example 2 columns on compact phones, 3 on large phones/landscape, 4–5 on tablets/desktop) and reflow multi-column stat tables or comparison rows into stacked key-value cards on narrow viewports so no screen ever requires horizontal page scrolling.
**Why:** Fixed 4-column inventory or shop grids shrink cells below touch minimums on phones, while wide stat tables force awkward sideways panning.
**Check:** Open shop, inventory, leaderboard and settings screens at 320 × 568, 390 × 844, 768 × 1024 and 1440 × 900; column counts adapt cleanly, touch targets stay ≥ 44–48 dp, and horizontal scroll width never exceeds viewport width.
**Wrong → Right:** A fixed 4-column shop grid creating 70 px cramped cards at 320 px → auto-fit fluid grid shifting cleanly from 1–2 columns on narrow phones to 3–4 columns on tablets and desktop.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://m3.material.io/foundations/layout/understanding-layout/overview

## §10 Keep foldable hinges, cutouts and dynamic mobile browser chrome clear
**Rule:** Use live dynamic viewport height (accounting for collapsing mobile browser address bars and OS keyboards), keep primary controls and centered dialogs clear of foldable screen hinges/creases, and re-run layout smoothly when split-screen bounds change without resetting active state.
**Why:** Static 100vh sizing hides bottom action trays behind mobile Safari/Chrome toolbars, and placing a confirm modal across a foldable crease makes it awkward to read and tap.
**Check:** Test with shortened dynamic viewport heights (e.g., 390 × 664 simulating mobile browser chrome) and mid-session window resizes: bottom trays remain fully above browser chrome, dialogs stay intact, and play/scroll state never resets.
**Wrong → Right:** Bottom tab bar cut in half behind mobile browser chrome due to static full-screen height → dynamic viewport sizing (`100dvh` / live safe-area rect) keeping the entire tray cleanly visible.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://developer.android.com/blog/posts/google-play-adaptive-quality-standards

## §11 Collapse labels to icon-only only when silhouettes are unmistakable and discoverable
**Rule:** When Stage 2 compaction hides text labels on compact bars or rails, collapse only widely recognized icons (Home, Map, Shop, Bag, Tasks, Settings, Pause, Sound, Close, Back), always pairing them with a crisp active indicator, a programmatic accessible name and a long-press/focus tooltip—never collapse obscure or game-specific actions to unlabelled mystery symbols.
**Why:** Icon-only compaction rescues cramped mobile bars, but stripping labels off unfamiliar RPG stats or bespoke abilities forces players into trial-and-error tapping.
**Check:** Inspect every icon-only control in compact mode: each uses a high-recognition silhouette, carries an accessible label, reveals its name on focus or long-press, and keeps bespoke/primary verbs labelled.
**Wrong → Right:** Collapsing "Prestige", "Transmute" and "Ascend" into three cryptic runes with no labels → keeping bespoke verbs as short labelled buttons or inside a labelled drawer, while compacting Settings, Audio and Pause to icon-only.
**Source:** https://www.nngroup.com/articles/icon-usability/ ; https://primer.style/product/ui-patterns/progressive-disclosure/

## §12 Verify live continuous adaptation across a five-point responsive matrix
**Rule:** Test and visually verify every screen across at least five structural viewports—narrow portrait (`320 × 568`), standard portrait phone (`390 × 844`), short landscape phone (`844 × 390`), tablet/foldable (`768 × 1024`), and desktop (`1440 × 900`)—confirming intentional compaction, clean reordering, zero overlap, and zero horizontal overflow at all five.
**Why:** Checking only one phone size and one desktop size misses the two deadliest real-world failure zones: 320 px narrow widths and 390 px-tall landscape heights.
**Check:** Run automated runtime checks and inspect screenshots across all five viewports (plus a shortened browser-chrome height like `390 × 664`); every viewport looks purposefully composed rather than squeezed or stretched.
**Wrong → Right:** Testing only 390 × 844 and 1440 × 900 and shipping a broken 844 × 390 landscape view → all five matrix points verified with deliberate layout transitions between them.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://gamedevcheatsheet.com/screen-reference

## §13 Invert control topology across PC and mobile instead of shrinking desktop HUDs
**Rule:** When shipping the same complex strategy, card or auto-battler game across PC (mouse + hotkeys) and landscape mobile (two-thumb touch), **restructure widget topology around input ergonomics** rather than scaling desktop boxes down: move bottom-docked PC shop/card consoles into **collapsible top overlay drawers** on mobile whenever the bottom edge hosts a touch-draggable bench or board, split keyboard-hotkey actions (`Buy XP`, `Refresh`, `Shop Toggle`) into bottom-left and bottom-right `>= 44–48 dp` thumb wings, replace tiny 3D world pickups/items with **slide-out 2D touch trays**, compact full-text side rails into **icon + single-number** edge strips with tap-to-inspect popovers, and reveal destructive drop-zones (such as drag-to-sell) contextually only during an active drag.
**Why:** Simply scaling a 1080p mouse-and-keyboard HUD down to a `844 × 390` phone produces illegible `8 px` text, unclickable shop cards and constant accidental drags between bench and shop. True cross-platform parity requires matching each platform's natural hand posture (Riot Games *Teamfight Tactics* PC vs. Mobile pattern).
**Check:** Compare the desktop (`1440 × 810`) and landscape phone (`844 × 390`) layouts side-by-side: confirm mobile frees the bottom bench from permanent bottom shop chrome, anchors primary rolldown/action buttons in the left/right thumb corners (`>= 44 dp`), keeps text readable (`>= 11 px`), and preserves `>= 75%` open playfield when overlays collapse.
**Wrong → Right:** Scaling a permanent 1080p bottom shop tray, 180 px text trait sidebar and 3D floor item pedestals to 45% size on a phone → inverting the mobile shop into a collapsible top drawer, freeing the bottom 9-slot touch bench, placing Buy XP & Refresh/Shop in the two bottom thumb corners, and moving items into a top-left slide-out 2D drawer.
**Source:** https://jdonahoe-79621.medium.com/test-ebfb41053dd1 ; https://developer.android.com/games/large-screen/build-large-screen-games

