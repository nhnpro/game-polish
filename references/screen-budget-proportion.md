# Screen budget, visual weight and aspect-ratio proportion

How to divide a screen's 100% area among its Hero, primary action, supporting panels and breathing room, size every component by importance and frequency, and redistribute those regions cleanly as the viewport's width-to-height ratio changes from narrow portrait to ultrawide.
For progressive bar compaction see adaptive-responsive; for button fills and action safety see hierarchy-actions; for spacing tokens see radius-spacing.

## Contents

- §1 Declare a 100% screen-area budget and one Hero per screen
- §2 Match screen-area budgets to the screen archetype
- §3 Size components on a three-tier visual weight scale (Hero, Supporting, Ambient)
- §4 Size interactive targets by frequency and consequence (Fitts's Law & CTA weight)
- §5 Redistribute layout axes across four width-to-height aspect-ratio bands
- §6 Balance visual weight across the central axis
- §7 Preserve active negative space in menus and keep the playfield sightline open
- §8 Cap component growth on wide screens so buttons, cards and lines never balloon
- §9 Express featured versus equal choices through deliberate scale contrast
- §10 Keep inside-group spacing tighter than between-group spacing
- §11 Lock intrinsic aspect ratios of art, portraits, minimaps and arenas during redistribution
- §12 Audit rendered area shares across every aspect-ratio band
- §13 Keep 3-choice game comparisons side-by-side on phones and wide screens; re-template cleanly only below 350 px
- §14 Lock internal card zones to identical X and Y rails across all siblings
- §15 Build game cards like games, not SaaS app widgets (colour-coded zones, chunky icons, zero pill soup)
- §16 Center-clamp playfields with orbiting wide-screen HUD anchors, active-tab expanding docks, and shop section jump bars

## §1 Declare a 100% screen-area budget and one Hero per screen
**Rule:** Every screen has exactly 100% of usable safe area; before placing widgets, name the **one Hero** of that scene (the live playfield, character/stage preview, featured offer or active decision cards) and allocate explicit percentage shares to **Hero**, **Primary Action**, **Supporting Chrome / Navigation**, and **Breathing Room** so the parts sum to 100% with the Hero unmistakably dominant.
**Why:** Without an explicit area budget, headers, currency strips, promotional banners and thick borders steadily expand until the actual game or focal object is squeezed into a leftover corner, or every panel claims equal space and nothing leads the eye.
**Check:** Read the screen's Declare brief: one Hero is named and the screen's 100% area breakdown is stated. On screen: measure the rendered bounding boxes; the Hero holds the largest single contiguous share and wins a 5 px blur squint test immediately.
**Wrong → Right:** A home hub where a giant banner, 2-row currency bar, event ticker and stacked menu buttons eat 70% of the viewport, leaving a 30% cramped hero preview → Hero stage takes 50–55%, compact top status takes 10%, primary Play CTA takes 14%, bottom nav takes 11%, and 10–15% breathing space frames the scene.
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://www.nngroup.com/articles/principles-visual-design/

## §2 Match screen-area budgets to the screen archetype
**Rule:** Allocate the 100% screen budget according to the cognitive job of the screen *(tuning start / convention)* rather than reusing one rigid template everywhere:
- **Active Gameplay HUD:** Playfield 80–90% on desktop/console or 72–85% on mobile; persistent HUD chrome ≤ 10–15%; peripheral touch controls ≤ 12–18% (semi-transparent, off the centre sightline).
- **Home / Lobby / Chapter Hub:** Hero stage or character preview 45–60%; top status strip 8–12%; primary Play CTA + mode selector 12–18%; navigation dock or side rail 10–14%; breathing room 10–15%.
- **Shop / Featured Offers:** Featured Hero offer 35–45%; secondary catalog grid 35–45%; header, wallet and navigation 15–20%.
- **Inventory / Loadout / Character Sheet:** Primary stage (character model or selected item inspector) 40–55%; item grid/list 35–45%; header, tabs and filters 10–15%.
- **Decision Modal / Roguelite Draft:** Scrim and outer breathing margin 20–30%; centered decision cards 55–70%; title and Reroll/Skip footer 10–15%.
- **Settings / Lists:** Header and category tabs 12–18%; width-capped scrollable body 70–80%; sticky footer or reset bar 8–12%.
**Why:** Players spend roughly 80% of visual attention on gameplay and 20% on HUD; a gameplay screen with lobby-sized chrome blinds the player, while a settings screen with a giant decorative hero forces endless scrolling through a tiny viewport.
**Check:** Classify each screen by archetype and compare rendered region heights/areas against its target band; any HUD chrome exceeding 20% area or lobby hero falling below 40% is flagged and rebalanced.
**Wrong → Right:** A mobile shooter HUD whose top bar, skill strip and oversized joystick consume 42% of the screen → compact top strip (8%), unobtrusive lower-corner controls (12%), leaving 80% unobstructed arena.
**Source:** https://generalistprogrammer.com/tutorials/game-ui-design-complete-interface-guide-2025 ; https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts

## §3 Size components on a three-tier visual weight scale (Hero, Supporting, Ambient)
**Rule:** Restrict every screen to **at most three visual size tiers**—**Tier 1 Hero** (largest area and highest contrast: the focal stage/artwork plus the single primary CTA; at most 1–2 large elements per screen), **Tier 2 Supporting** (medium footprint, roughly 40–65% of the Hero's visual weight *(convention)*: secondary cards, stat summaries, nav tabs, secondary buttons), and **Tier 3 Ambient / Metadata** (compact chrome: resource pills, level badges, timestamps, utility icons)—ensuring each tier is unmistakably distinct while staying above minimum legibility floors.
**Why:** When five different widgets compete at the same medium-large scale, the player has no visual entry point and must read every box in sequence; limiting big elements to 1–2 makes the focal point effortless to spot.
**Check:** Inventory the visible elements on each screen and assign each to Tier 1, 2 or 3: at most 2 elements occupy Tier 1, and Tier 3 metadata pills are visibly smaller and quieter than Tier 2 controls.
**Wrong → Right:** A character screen where the hero portrait, stat box, equip buttons, currency counters and settings icon all occupy similar-sized heavy boxes → large hero silhouette + single primary Upgrade CTA (Tier 1), crisp equip slots (Tier 2), compact corner resource pills and settings icon (Tier 3).
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/

## §4 Size interactive targets by frequency and consequence (Fitts's Law & CTA weight)
**Rule:** Scale interactive controls proportionally to how often they are used and how central they are to the player's current goal: make the primary CTA noticeably larger in surface area than neighbouring utility buttons *(convention: primary CTA height ≥ 1.25× secondary controls and area ≥ 1.5–2.2× adjacent utility buttons)* and place high-frequency verbs closest to resting thumbs or cursors; keep rare or destructive actions (Settings, Retreat, Reset, Delete) compact—still meeting the ≥ 44–48 dp hit-target floor—and physically separated from rapid-tap areas.
**Why:** Fitts's Law shows that target acquisition time drops as target size grows and travel distance shrinks; giving frequent primary verbs greater surface area speeds core loops while keeping low-frequency utilities small preserves screen budget and prevents mis-taps.
**Check:** Measure the primary CTA against adjacent secondary/utility buttons on every screen: the primary CTA has larger rendered height/area and sits closer to the natural thumb or pointer rest zone, while rare/destructive controls remain compact and separated.
**Wrong → Right:** "Deploy", "Chapter Info" and "Settings" rendered as three identical-sized buttons in a row → prominent brass "Deploy" CTA in the lower thumb zone (≥ 56 dp tall, generous width), flanked by compact secondary arrows and a small top-corner Settings icon.
**Source:** https://www.nngroup.com/articles/fitts-law/

## §5 Redistribute layout axes across four width-to-height aspect-ratio bands
**Rule:** Drive major space redistribution from the viewport's **width-to-height ratio (`W / H`)**, not only pixel width, so surplus horizontal or vertical space is actively converted into better composition:
- **Tall Portrait (`W / H < 0.75`, e.g. `320 × 568`, `390 × 844`):** Stack regions vertically (thin top status → tall Hero stage → thumb-zone CTA + bottom dock); open item details in bottom sheets so vertical reach stays natural.
- **Near-Square / Tablet Portrait / Foldables (`0.75 ≤ W / H ≤ 1.25`, e.g. `768 × 1024`, unfolded screens):** Switch from single-column stacks to balanced two-zone compositions—either a 50/50 split pane or a centered Hero above a 2–3 column grid—so content uses the wider middle without towering voids.
- **Standard Landscape (`1.25 < W / H ≤ 1.9`, e.g. `1280 × 800`, `1440 × 900`, `16:9`):** Convert vertical stacks into an asymmetric horizontal split where the Hero/primary pane takes **60–70% of width** (aligned with golden ~62/38 and large-screen 70/30 canonical splits) and supporting actions, stats or item details occupy the **30–40% side pane**.
- **Ultra-Wide & Short Mobile Landscape (`W / H > 1.9`, e.g. `844 × 390` phone landscape, `21:9` / `32:9` monitors):** Never stretch one stack across the full width. On **short mobile landscape** (height ≤ 480 px), collapse top/bottom bars into slim vertical edge rails (≤ 14% width each) and place Hero + CTA side-by-side. On **desktop ultrawide** (`21:9`+), let the game world bleed edge-to-edge while clamping menus and critical HUD inside a centered ergonomic frame (≤ 16:9 equivalent width) so eyes and pointers never traverse extreme corners.
**Why:** Portrait screens are height-rich and width-poor, while landscape and ultrawide screens are width-rich and height-poor; keeping a vertical layout on a wide screen crushes vertical height and stretches buttons into awkward ribbons, while keeping a wide layout on a portrait screen crushes columns unreadable.
**Check:** Inspect every screen across all four ratio bands (`320 × 568` / `390 × 844`, `768 × 1024`, `1440 × 900`, and `844 × 390` + `1920 × 820` / `21:9`); confirm the primary axis flips from vertical stack to horizontal asymmetric split as `W / H` crosses 1.25, and ultrawide clamps menus/HUD cleanly inside a central band.
**Wrong → Right:** A lobby that stays a vertical stack on `844 × 390` (crushing the hero to 140 px tall) and stretches a single CTA 1,800 px wide on `21:9` → vertical stack in portrait, left thumb rail + 62/38 Hero-and-CTA horizontal split in landscape, and center-clamped ergonomic frame over edge-to-edge world art on `21:9`.
**Source:** https://developer.android.com/develop/adaptive-apps/guides/canonical-layouts ; https://us.ktcplay.com/blogs/technology-hub/stretched-ui-21-9-ultrawide-monitors ; https://www.nngroup.com/articles/golden-ratio-ui-design/

## §6 Balance visual weight across the central axis
**Rule:** Distribute visual mass (area × contrast × density) purposefully across the screen's central axis using one deliberate balance mode per screen—**symmetrical** for calm, formal focal screens (title screen, victory/defeat, equal-choice drafts), **asymmetrical** for energetic hubs and master-detail screens (one large Hero on one side balanced by a cohesive cluster of CTA + key stats on the opposite side), or **radial** for active gameplay HUDs (clear centre playfield framed by evenly weighted corner clusters)—so no half of the viewport feels lopsided or abandoned.
**Why:** Visual balance depends on occupied area and contrast mass, not raw item count; piling every heavy panel onto the left edge while leaving an unplanned gap on the right makes even high-art screens feel unfinished or misaligned.
**Check:** Draw an imaginary centre line (vertical in landscape, horizontal in portrait) across each screen screenshot: verify that mass on both sides balances cleanly according to the declared symmetry mode with no accidental dead corner.
**Wrong → Right:** A landscape loadout screen with character, stats and buttons all crowded into the left 45% while the right 55% is empty background → character preview occupying the left ~60% balanced against a crisp equipment-and-upgrade panel in the right ~38%.
**Source:** https://www.nngroup.com/articles/principles-visual-design/

## §7 Preserve active negative space in menus and keep the playfield sightline open
**Rule:** Keep **20–35% of menu, lobby, shop and modal area as deliberate breathing space** *(convention)*—surrounding the Hero, separating unrelated groups, and padding inside cards—and in active gameplay HUDs keep the **central 60–70% sightline** completely free of persistent panels or opaque widgets.
**Why:** Negative space is an active hierarchy tool: giving the Hero extra surrounding room increases its visual prominence without louder colours or heavier borders, whereas wall-to-wall filled boxes spike cognitive load and make every control feel claustrophobic.
**Check:** Inspect rendered menus and HUDs: unrelated sections have open breathing space between them (rather than border-to-border touching boxes), the Hero has generous visual framing, and the gameplay HUD leaves the central action window completely unobstructed.
**Wrong → Right:** Every stat, tip, and button wrapped in touching opaque boxes filling 96% of a modal → open breathing room framing the Hero and CTA, with crisp spacing replacing redundant inner boxes.
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://generalistprogrammer.com/tutorials/game-ui-design-complete-interface-guide-2025

## §8 Cap component growth on wide screens so buttons, cards and lines never balloon
**Rule:** Pair every fluid width with an explicit maximum ceiling so wider viewports add **more columns, side-by-side detail panes or calmer framing** rather than oversized stretched components *(convention)*:
- Primary CTA button width: `160–440 px` max (full width only on compact phones ≤ 420 px, never a 1,000 px-wide bar on desktop).
- Catalog / offer / loadout cards: `150–420 px` per column.
- Confirm and detail dialogs: `≤ 520–640 px` wide (3-card draft overlays `≤ 960–1120 px`).
- Readable prose blocks: `45–75` characters per line.
**Why:** Pure percentage widths without caps make a clean mobile button look comically stretched on a 1440 px laptop or 2560 px ultrawide monitor and force excessive horizontal eye travel.
**Check:** Open every screen at `1440 × 900` and `1920 × 820` (`21:9`): measure rendered button widths, card widths and dialog widths; none exceed their ceilings, and extra horizontal space cleanly feeds multi-column grids or 2-pane layouts.
**Wrong → Right:** A "Deploy" button stretching 1,380 px across a desktop window → Deploy CTA capped at ~320–400 px inside a balanced side command column or centered lower band.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://m3.material.io/foundations/layout/canonical-examples/feed

## §9 Express featured versus equal choices through deliberate scale contrast
**Rule:** Match relative card size to decision weight: when one offer, chapter or reward is **featured or recommended**, express its priority structurally through **clear scale contrast** (such as spanning 2 grid columns or taking 1.25–1.5× the area of standard cards *(convention)*); when choices are **strictly equal** (such as a 3-card roguelite level-up draft or fair team pick), size all options identically so layout never biases the player unfairly.
**Why:** Scale is the fastest pre-attentive priority cue; slapping a loud badge onto an identical-sized tile adds clutter without structural hierarchy, while accidentally giving one equal draft card extra width nudges players toward it subconsciously.
**Check:** Inspect shops, battle passes and draft modals: featured items have deliberate structural area dominance (not only a sticker), and equal-choice drafts share identical card dimensions within 1 px.
**Wrong → Right:** Six identical shop boxes where one has a blinking "HOT" sticker → one 2-column Featured Vault Hero card paired with tidy compact standard supply cards below; conversely, three level-up power-up cards all locked to identical 1/3 width and height.
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://m3.material.io/foundations/layout/canonical-examples/feed

## §10 Keep inside-group spacing tighter than between-group spacing
**Rule:** Enforce a clear **inside-to-outside spacing ratio** *(convention: between-group gap ≥ 1.5–2× inside-group gap)* so related elements (an icon and its counter, a card's title and price, a label and its slider) sit tightly together (`4–12 px`) while unrelated groups stay cleanly separated (`16–32 px`), letting proximity create structure before adding borders or nested boxes.
**Why:** Equal gaps everywhere dissolve Gestalt grouping, forcing players to guess which label belongs to which control and tempting designers to wrap every cluster in heavy nested frames.
**Check:** Measure internal padding/gaps inside component clusters versus margins separating distinct sections: between-group spacing is at least 1.5× internal spacing, and no cluster uses nested boxes purely because its spacing was ambiguous.
**Wrong → Right:** 16 px gap between a card's title and subtitle AND 16 px gap between two separate cards, separated by thick double borders → 6–8 px gap inside each card and 16–24 px open gap between cards.
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/

## §11 Lock intrinsic aspect ratios of art, portraits, minimaps and arenas during redistribution
**Rule:** When redistributing space across aspect ratios, change **panel placement, split ratios and column counts** rather than non-uniformly stretching artwork, character portraits, icons, minimaps, circular meters or game arenas; preserve intrinsic proportions (`1:1` slots and gauges, `3:4` or `2:3` portraits/cards, `16:9` scene banners) and let atmospheric backgrounds extend or crop cleanly.
**Why:** Squashed portraits and ovalized circular cooldown rings instantly read as broken scaling when moving from 9:19.5 phones to 4:3 tablets or 21:9 monitors.
**Check:** Measure width-to-height ratios of circular meters, square inventory slots, character portraits and minimaps at `320 × 568`, `768 × 1024`, `844 × 390` and `1920 × 820`: rendered ratios match their intrinsic ratios within 2%.
**Wrong → Right:** A circular radar minimap or 1:1 weapon icon turning into a wide oval on 21:9 ultrawide → fixed 1:1 aspect ratio container anchored cleanly inside the corner HUD while the wider viewport reveals more surrounding world.
**Source:** https://us.ktcplay.com/blogs/technology-hub/stretched-ui-21-9-ultrawide-monitors

## §12 Audit rendered area shares across every aspect-ratio band
**Rule:** Measure actual rendered area shares (`Hero %`, `Chrome/Nav %`, `Primary CTA width/area`, and `Unobstructed Playfield %`) across tall portrait, near-square tablet, standard landscape, short mobile landscape, and ultrawide (`21:9`) so proportional regressions—like chrome creeping past 25% on short viewports or buttons ballooning past width caps on wide screens—are caught automatically before release.
**Why:** Eye-balling one reference resolution hides proportional drift across the other three aspect-ratio bands; measuring area percentages turns "looks balanced" into an objective, repeatable check.
**Check:** Run runtime measurements across narrow portrait (`320 × 568`), phone portrait (`390 × 844`), phone landscape (`844 × 390`), tablet (`768 × 1024`), desktop (`1440 × 900`) and ultrawide (`1920 × 820`); verify Hero dominance, HUD chrome bounds and button width caps hold across every band.
**Wrong → Right:** Verifying only zero overlap while shipping a 30% header on landscape phone and a 1,100 px-wide button on ultrawide → automated proportion audit checking area shares and button ceilings across all aspect-ratio bands.
**Source:** https://developer.android.com/docs/quality-guidelines/adaptive-app-quality ; https://us.ktcplay.com/blogs/technology-hub/stretched-ui-21-9-ultrawide-monitors

## §13 Keep 3-choice game comparisons side-by-side on phones and wide screens; re-template cleanly only below 350 px
**Rule:** Keep 3-choice game comparisons (roguelite level-up skill choices, 3-chest picks, 3-card drafts) side-by-side in **3 equal columns** across desktops, tablets and standard portrait phones (down to `~350–360 px` viewport width *(convention)*) by using concise game copy (3–10 words) and zero redundant side pills. Only on ultra-narrow viewports (`< 350 px`, where each card would drop below ~100 px) switch to a **re-templated 2-track horizontal row card** (`[fixed-width emblem slot left]` + `[one vertical text stack right]`)—never flip a vertical card's flat children into 3–4 arbitrary horizontal flex columns.
**Why:** Comparing three equal choices in one horizontal eye sweep is core to roguelite and action-game feel; collapsing a 3-card skill draft to a stacked list at 600 px is a web-blog reflex, and flipping vertical card children to horizontal flex scrambles reading order into uneven narrow word towers.
**Check:** Open every 3-choice draft at standard portrait phone (`390 × 844`), mid-width (`560 × 700`) and desktop (`1440 × 900`): all three cards sit side-by-side in one equal-width row; on `320 × 568` ultra-narrow screens, any stacked fallback uses exactly two horizontal tracks (fixed emblem + unified vertical text column).
**Wrong → Right:** Collapsing a 3-card Level-Up draft into a 1-column horizontal-flex stack at `560 px` (`RARE | +1 Orbit Blade | Orbit Sawblade | Spins...`) → 3 equal side-by-side game cards even on `390 × 844` portrait phones, with a clean 2-track fallback reserved only for `< 350 px` ultra-narrow widths.
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://m3.material.io/foundations/layout/canonical-examples/feed

## §14 Lock internal card zones to identical X and Y rails across all siblings
**Rule:** Divide sibling choice/item cards into **fixed, identical internal zones** so every recurring part aligns on shared horizontal and vertical rails regardless of text length:
- **Side-by-side game cards:** Lock identical card height, identical header-band height, identical emblem stage height, an **identical-height recessed description textbox zone** (so a 1-line buff and a 3-line weapon description occupy the exact same grey/tinted box rectangle), and a bottom-locked progression/stat strip (such as 5 upgrade stars or price CTA) on one horizontal baseline (`≤ 2 px` drift).
- **Stacked horizontal row cards:** Give the leading visual slot (icon or portrait) one fixed width across every row so titles and descriptions start on the exact same vertical X-rail (`≤ 2 px` drift).
**Why:** Floating descriptions of different heights and variable-width leading pills (`RARE` vs `COMMON`) create ragged stair-stepped rows that break visual rhythm and make screens feel unpolished.
**Check:** Measure the top and bottom `y` coordinates of the header band, description box, and bottom star/CTA strip across all cards in a horizontal row (spread `≤ 2 px`), and measure title `x` offsets across stacked rows (spread `≤ 2 px`).
**Wrong → Right:** Three cards where short descriptions pull the bottom badge upward and variable-width rarity pills stagger every row → identical-height header band, centered emblem zone, fixed-height recessed description well, and bottom-locked 5-star strip aligned pixel-for-pixel across all three cards.
**Source:** https://www.nngroup.com/articles/principles-visual-design/ ; https://m3.material.io/foundations/layout/canonical-examples/feed

## §15 Build game cards like games, not SaaS app widgets (colour-coded zones, chunky icons, zero pill soup)
**Rule:** Communicate card category, tier and state **visually through structure and colour**—a full-bleed colour-coded header band (e.g. gold for active weapon, emerald for passive supply), a large multi-colour illustrated icon with a crisp dark outline, a recessed description well with a subtle category watermark, a progression star/pip strip and an unobtrusive corner `New!` flag—instead of stacking uppercase SaaS metadata pills (`RARE`, `EPIC`, `+1 Tag`) beside small monochrome wireframe icons and multi-column text soup. Where players make choices mid-run, show relevant decision context (such as the live loadout slot bar) directly above the cards over the dimmed playfield rather than trapping everything in a generic dark-mode form dialog.
**Why:** Players read game cards in under half a second by colour band, silhouette and star pips; uppercase pill badges and naked monochrome text boxes consume scarce mobile width, create clutter and make a game feel like an admin dashboard.
**Check:** Inspect every upgrade, skill, loot and shop card: category/tier is readable at a glance from colour band + icon silhouette without redundant text-pill clutter, icons are rich drawn game art (not tiny thin wireframes), reading flow is strictly single-column top-to-bottom (Title → Art → Recessed Description → Stars/Stat), and zero short labels wrap into multi-line word towers.
**Wrong → Right:** A grey app modal listing `[RARE] [+1 / Orbit / Blade] [Orbit / Sawblade] [Spins...]` with no artwork → an open ribbon banner + live weapon/passive loadout bar above three bold side-by-side game cards with gold/green title banners, chunky multi-colour icons, matched recessed grey description boxes and 5-star upgrade tracks.
**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://www.nngroup.com/articles/principles-visual-design/

## §16 Center-clamp playfields with orbiting wide-screen HUD anchors, active-tab expanding docks, and shop section jump bars
**Rule:** When adapting a vertical mobile-first playfield (such as a 3-lane card board or puzzle grid) to `16:9` or `21:9` landscape screens, **center-clamp the playfield as the Hero** instead of stretching lanes edge-to-edge, and **orbit compact HUD anchors** (such as energy orbs, turn/stakes cubes or side action triggers) into the left and right margins to reclaim vertical height for the board and hand. On dense 5-tab mobile bottom docks, expand **only the active tab** with a visible label and raised silhouette while keeping inactive tabs icon-only. In long multi-section vertical shops, pair 3-up colour-banded offer shelves with a **sticky icon section-jump bar** directly under the top currency header.
**Why:** Stretching a portrait board horizontally flattens vertical card room and breaks spatial muscle memory; orbiting secondary anchors into wide margins preserves board ergonomics while making widescreen feel native. Expanding only the active tab saves precious portrait width, and sticky shop section jumps eliminate tedious scrolling.
**Check:** Compare portrait (`390 × 844`) vs desktop (`1440 × 900` / `1920 × 820`): the playfield preserves its Hero proportions centered while floating HUD anchors orbit cleanly into side margins; dense 5-tab docks stay uncrowded with one labeled active tab; vertical shops provide instant section jumping across 3-up colour-banded shelves.
**Wrong → Right:** Stretching a 3-lane board across 1,920 px with tiny squashed cards and 5 truncated bottom-nav labels colliding at 390 px → center-clamped playfield with left Energy Orb and right Stakes Cube on landscape, active-only labeled dock tab on portrait, and 3-up colour-banded shop shelves with a top icon jump strip.
**Source:** https://www.tiffanysmart.com/work/marvel-snap ; https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction

