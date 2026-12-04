# Complete Genre UI/UX Starter Blueprints

Ten battle-tested whole-game UI blueprints mapping core loop, screen topology, HUD plane allocation, 100% screen budget, and signature tactile craft so new projects start from proven ergonomics instead of blank-canvas guesswork.

## Contents

- §1 Action Roguelite / Survivor Blueprint
- §2 Collectible Card Battler / Deckbuilder Blueprint
- §3 Action RPG / Equipment & Inventory Blueprint
- §4 Casual Puzzle / Match-3 Blueprint
- §5 Live-Ops Storefront, Season Pass & Progression Track Blueprint
- §6 PC & Console 10-Foot Action / Shooter Blueprint
- §7 Landscape Mobile Action Brawler / Arena MOBA Blueprint
- §8 Action Roguelike & Build-Craft (Hades II Pattern)
- §9 Auto-Battler & Tactical Shop (Teamfight Tactics PC & Mobile Pattern)
- §10 Cyberpunk & Narrative Action RPG (Cyberpunk 2077 2.0 Pattern)

## §1 Action Roguelite / Survivor Blueprint

**Rule:** Structure Survivor / Action Roguelite games around an **82–90% unobstructed thumb-playfield** (`L0`) with a compact single-row top HUD (`<= 14%` chrome: Level/XP bar, Wave timer, Kills, Gold, Pause) and floating virtual thumb-stick on touch; present mid-run Level-Up drafts as an **open-overlay 3-up equal-column game-card row** (staying 3-up down to `~350 px`) beneath a live loadout bar over the dimmed arena; and anchor the Hub around a central Hero stage (`45–55%`), single primary `PLAY` CTA, and 4–5 tab bottom dock (morphing to a left thumb rail in mobile landscape).

**Why:** Fast survival dodging demands uninterrupted arena sightlines, while mid-run draft picks require instant horizontal comparison against current weapons and passives.

**Check:** Verify playfield area `>= 82%`, HUD chrome `<= 15–20%`, 3-up aligned Level-Up cards at `390 × 844`, and `launch -> play <= 2` taps (`[value]`).

**Wrong → Right:** Squeezing a survival arena between thick top/bottom banners and dumping Level-Up skills into a vertical SaaS list modal → full-bleed arena with thin top HUD, open-overlay 3-up colour-coded skill cards and floating thumb controls.

**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://developer.android.com/docs/quality-guidelines/adaptive-app-quality

## §2 Collectible Card Battler / Deckbuilder Blueprint

**Rule:** Structure Card Battlers around a **center-clamped playfield Hero** (3 lanes or board grid) that never stretches edge-to-edge on widescreen — orbiting Energy and Stakes/Turn anchors into left/right margins on `16:9` / `21:9` while keeping opposing angled corner actions (`Retreat` left, `End Turn` right) in the bottom thumb zone; render hero cards with **5-plane fake-3D parallax, frame-break depth and dual shape+colour Cost/Power badges**; pair Deck Building with a **pinned compact deck tray above a 4-column scrollable collection grid** (desaturating unowned cards); and use an active-tab expanding bottom dock on the Lobby.

**Why:** Card players need simultaneous board-state legibility, unmistakable Cost vs. Power scanning, tactile card handling, and effortless 1-tap deck editing on mobile and desktop alike.

**Check:** Verify center-clamped board on landscape with side-orbiting anchors, dual shape+colour stat badges, 5-plane card tilt/drag physics, and pinned deck tray above scrollable collection (`[look]`).

**Wrong → Right:** Stretching 3 lanes across 1,920 px with flat single-plane cards and a separate multi-step deck wizard → center-clamped arena, orbiting Energy/Stakes, 5-plane fake-3D frame-break cards and live top-tray deck builder.

**Source:** https://www.tiffanysmart.com/work/marvel-snap ; https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction

## §3 Action RPG / Equipment & Inventory Blueprint

**Rule:** Structure Action RPGs with **spatial enemy health/cast bars** in the world paired with a tight bottom-anchored skill/potion cluster (`<= 16%` HUD area) keeping central combat open; build Equipment & Inventory around a **split paper-doll + filterable item grid** on wide screens (or tabbed sheet on phones) featuring an automatic **side-by-side Equipped vs. Inspected stat-delta comparison** (`+12 ATK` green up-arrow vs `-4 DEF` red down-arrow) so players evaluate loot without memorizing numbers.

**Why:** Loot-heavy RPGs collapse into tedious back-and-forth tabbing unless players can filter quickly and see exact stat deltas against equipped gear in one glance.

**Check:** Inspect inventory & gear swap on phone and desktop: rarity is conveyed by frame/glow + icon tier, stat deltas show clear colour + directional arrows, and unequipped comparison requires zero mental math (`[look]`).

**Wrong → Right:** Full-screen spreadsheet tables requiring players to tap back and forth between Character and Bag to compare two swords → unified Equipment + Bag view with instant Equipped vs. Selected delta arrows.

**Source:** https://www.gamedeveloper.com/design/user-interface-design-in-video-games ; https://www.gameuidatabase.com

## §4 Casual Puzzle / Match-3 Blueprint

**Rule:** Structure Puzzle & Match-3 games around a **centered square or near-square Hero board (`55–68%` viewport area, tuning start)** on a low-chroma neutral checkerboard tray framed by a **3-cluster top HUD (`<= 15%`)** (recessed Moves & Goals wells with overlapping header tabs + an optional frame-break reactive character shield) and a thumb-zone **bottom Booster tray (`<= 12%`)** separating glossy square-rounded gameplay tools (`Free` / stock count / `+` top-up badges) from a distinct circular utility gear; keep the Meta Home screen focused on **passive auto-rewarded scene/poster progression** (so ignoring manual decoration never leaves the hub center stagnant) + **1 oversized `PLAY` CTA** (`launch -> play = 1` tap) and integrate high-frequency daily events directly into core level progress.

**Why:** Casual puzzle players play one-handed in 2-minute sessions; oversized moves/goals read instantly at thumb glance, passive visual progression keeps the lobby Hero alive without chore friction, and active counter-play blockers paired with zero-lag cascades sustain long-term retention.

**Check:** Verify board occupies `55–68%` cleanly with intact square tile aspect ratios (`<= 2%` distortion) and silhouette-distinct pieces, moves/goals sit top-center with tabular digits, boosters display clear 3-state badges without crowding tile edges, and hub progression advances cleanly without dead center space (`[value]`).

**Wrong → Right:** Shrinking a Match-3 board to 35% beneath promotional banners, forcing tedious manual room-tapping to advance the lobby, and greying out empty boosters → dominant centered neutral-checkerboard Hero, overlapping Moves/Goals + reactive portrait crest, 3-state `Free`/`count`/`+` boosters, and passive auto-rewarded heist/scene progression.

**Source:** https://www.theexperimentation.group/our-work/field-notes ; https://naavik.co/digest/why-good-job-games-skipped-hybridcasual/ ; https://www.artstation.com/artwork/6L01Vn

## §5 Live-Ops Storefront, Season Pass & Progression Track Blueprint

**Rule:** Structure vertical in-game Shops with **3-up equal offer cards inside colour-banded horizontal shelves** (featured bundles using structural 2-column or full-width hero scale contrast) paired with a **sticky top section-jump icon strip**; structure Season Passes with a **split Hero Reward Spotlight beside/above a scrolling milestone track** clearly separating `FREE` vs. `PREMIUM` tiers by value and badge; and require clear real-money/currency pricing with a confirm step and double-press guard.

**Why:** Long scrolling stores without section jumps cause player drop-off, while identical flat offer tiles fail to distinguish daily freebies, cosmetic spotlights and bundles.

**Check:** Verify 3-up aligned shop cards, sticky jump bar, distinct free vs. premium track cues, honest price readouts and single-transaction double-tap protection (`[look]`).

**Wrong → Right:** An unorganized single-column scroll of identical dark rectangles with unclear bundle contents and no section navigation → colour-banded 3-up shelves, sticky jump strip, featured scale contrast and spotlighted Season Pass milestones.

**Source:** https://www.tiffanysmart.com/work/marvel-snap ; https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction

## §6 PC & Console 10-Foot Action / Shooter Blueprint

**Rule:** Structure PC, Console and Handheld-PC (`1280×800` Steam Deck to `4K` living-room TV) shooters around a **5% TV overscan safe margin**, **`>= 85–90%` unobstructed combat sightline** (tuning start) with **chunked bottom-center HP/shield bars**, **keycap-paired ability cooldown wipes + corner Ultimate charge meter**, **reticle-adjacent spatial cues** (ammo arc, hit marker, directional damage indicator), a **radial ping/quick-wheel** for instant selection, an **optional persistent compact ally alive/critical-HP strip** in team modes, and **100% controller-native navigation** (bumper/shoulder tab switching, thick high-contrast focus frames, `>= 28 px` at `1080p` readable text, and live dynamic Xbox/PlayStation/Keyboard glyph swapping).

**Why:** Couch viewing distances (2–3 m) and high-speed team firefights punish mouse-centric small menus, heavy dark HUD boxes and hidden teammate vitals.

**Check:** Navigate every screen using keyboard/controller only with zero mouse touches, verify 5% safe-zone insets and `>= 85%` open combat sightline, verify chunked HP + radial ping wheel + optional ally status strip, test live input-glyph switching, and verify bumper/D-pad ergonomics (`[value]`).

**Wrong → Right:** Shipping a tiny `12 px` mouse-only inventory screen, heavy opaque HUD boxes and teammate health hidden only behind `Tab` → 5% safe margin, `>= 28 px` 1080p typography, chunked bottom-center HP, reticle-adjacent cues, radial ping wheel, optional corner ally strip and instant glyph switching.

**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://partner.steamgames.com/doc/steamdeck/recommendations ; https://interfaceingame.com/games/marvel-rivals/

## §7 Landscape Mobile Action Brawler / Arena MOBA Blueprint

**Rule:** Structure landscape mobile arena brawlers around a **centered 3D Hero Lobby (`45–60%` unobstructed character stage, tuning start)** orbited cleanly by compact left/right navigation rails, an active Mode Selector pill and an oversized bottom-right tilted **`PLAY`** CTA (`launch -> play = 1` tap); during live 2–3 minute matches, keep corner chrome ultra-minimal (`<= 12%`) by placing **Name + HP + segmented ammo + carrier badge + diegetic Super foot-ring** directly on characters in world space, controlled via a **floating left move stick** and a **right-thumb curved frequency arc** (`Attack` tap-auto/drag-aim/center-cancel → `Super` → `Gadget`/`Hypercharge`); and gate advanced build slots progressively across character levels (displaying locked future slots with unlock levels on the hero sheet rather than cluttering early combat HUD).

**Why:** Landscape two-thumb play puts both lower corners directly under thumbs and leaves the center arena wide open; world-space character telemetry eliminates corner-glancing, and progressive mastery slots keep Hour-1 onboarding effortless while sustaining multi-year depth.

**Check:** Verify lobby Hero stays centered with orbiting edge controls and 1-tap `PLAY`, live combat keeps `>= 85%` unobstructed arena with world-anchored HP/ammo/foot-ring telegraphs, right-thumb ability arc fits natural reach without overlapping safe edges, and locked mastery slots show clear unlock levels on the character screen (`[value]`).

**Wrong → Right:** Crowding a landscape brawler lobby with 12 overlapping popups, hiding ammo in the top-left corner and dumping 5 active ability buttons on a Level-1 newcomer → uncluttered 3D Hero center stage + tilted `PLAY`, world-space HP/3-pip ammo/Super foot-ring, dual-mode aim stick with center-cancel, and progressively unlocked mastery slots.

**Source:** https://www.deconstructoroffun.com/blog/2024/9/30/4-x-reasons-why-squad-busters-suffers-while-brawl-stars-soars ; https://www.deconstructoroffun.com/blog/2024/2/11/brawl-stars-to-the-moon ; https://medium.com/@matt.sullivan28/a-brief-look-brawl-stars-ux-ui-562f6225b7e3

## §8 Action Roguelike & Build-Craft (Hades II Pattern)

**Rule:** Structure isometric action-roguelike UI around four clear pillars: (1) **Peripheral Combat HUD (`>= 80%` open arena, tuning start)** pinning HP, Magick/Charge and Death-Defiance pips to bottom-left, split dual-boss bars to top-center, compact run-gold to bottom-right, and active core build slots (`Attack`, `Special`, `Cast`, `Sprint`, `Gain` + `+N` overflow badge) as a slim far-left diamond medallion rail—never placing wide ability bars across bottom-center during high-speed dodge play; (2) **3-Choice Build-Craft Overlays** presenting exactly **3 wide horizontal choice rows** beside a **frame-breaking patron portrait** with right-aligned tabular stat deltas and live side-rail keyword glossary cards; (3) **Frame-Breaking Narrative Dialogue** floating an unboxed half-body portrait beside a sculpted nameplate crest overlapping a concise `2–3` line dialogue slab; and (4) **Diegetic Cabinet & Altar Meta Screens** (physical velvet/padlocked keepsake trays and budget-ringed card grids with persistent bottom input legends).

**Why:** Isometric bullet-chaos demands peripheral sightlines and high-luminance ground telegraphs; 3 wide horizontal boon rows scan vertically in under one second without hiding stat comparisons; and frame-breaking portraits plus diegetic display cases turn high-frequency roguelike menus into extensions of the mythic world rather than spreadsheets.

**Check:** Inspect Combat HUD, Boon/Shop Overlay, Dialogue and Meta Altar screens: verify `>= 80%` unobstructed combat arena, far-left active-slot diamond rail with `+N` overflow, exactly 3 wide horizontal build-choice rows with right-aligned tabular values, zero rectangular portrait boxes on dialogue/boon speakers, and visible spend currency inside mid-run shops (`[look]`).

**Wrong → Right:** A bottom-center MMO hotbar blocking incoming ground projectiles, a cramped 6-card boon grid full of unexplained jargon, and a square avatar icon inside a dark chat box → `>= 80%` open arena with far-left diamond build rail and bottom-left vitals, 3 wide horizontal boon cards with right-aligned tabular deltas + contextual side-rail glossary, and a full-waist frame-breaking character portrait over the dimmed live world.

**Source:** https://interfaceingame.com/games/hades/ ; https://www.creativebloq.com/art/digital-art/hades-ii-artwork ; https://medium.com/@JoDoe/how-hades-creates-a-responsive-underworld-915715a7c2a

## §9 Auto-Battler & Tactical Shop (Teamfight Tactics PC & Mobile Pattern)

**Rule:** Keep `>= 68%` (tuning start) of the isometric hex battlefield unobstructed by docking the four core auto-battler systems along the four viewport edges—top-center stage/round pip timeline (`4-2 · 24s`), far-left tier-coded hexagonal trait synergy ladder (`Prismatic > Gold > Silver > Bronze > Inactive` with highlighted active breakpoint), far-right 8-player Tactician HP & 1-click scouting rail, and a 5-card full-bleed cost-coded Champion Shop (`1g` Slate → `5g` Legendary Gold) with an elevated gold/streak arch and top-breaking `2-STAR READY` pair shimmer; during Augment selection, stage 3 tall crest-topped monolith cards with individual per-card rerolls and a `Peek Board` toggle, plus a toggleable right-side stacked Physical/Magic/True combat damage meter. On **landscape touch mobile**, **invert the topology rather than shrinking PC chrome**: move the 5-card Shop into a collapsible **top overlay drawer** toggled from a bottom-right thumb button (keeping the bottom 9-slot touch bench 100% clear of shop collisions), cluster **Buy XP** (bottom-left thumb) and **Refresh + Gold/Shop Toggle** (bottom-right thumb), replace 3D floor items with a **top-left slide-out 2D touch item drawer** with live recipe previews, compact side rails to hex-count badges and avatar+HP rings, and surface contextual **drag-to-sell drop zones** only while dragging a unit.

**Why:** Auto-battlers compress economy math, synergy tracking, 8-player scouting, bench management and frantic 30-second rolldowns onto one screen. Muted slate-and-brass chrome reserves full saturation for cost tiers and trait breakpoints, while inverting the mobile shop to the top prevents thumb-dragged bench units from colliding with the shop tray.

**Check:** Verify all four peripheral clusters leave the hex board unobstructed on PC (`1440 × 810`), check pair-upgrade shimmer and per-card Augment rerolls, and verify on mobile landscape (`844 × 390`) that the Shop opens as a collapsible top drawer while the bottom 9-slot bench, two-thumb econ corners, slide-out item drawer and compact side rails remain zero-overlap with `>= 44 dp` touch targets.

**Wrong → Right:** Shrinking a 1080p bottom PC shop bar and wide text trait columns onto an `844 × 390` phone where bench drags collide with shop cards → inverting mobile layout into a collapsible top shop drawer, bottom-left Buy XP / bottom-right Refresh + Gold/Shop toggle, clear bottom 9-slot touch bench, top-left slide-out 2D item bench, and compact hex/avatar side rails.

**Source:** https://www.riotgames.com/en/news/under-hood-league-client%E2%80%99s-hextech-ui ; https://jdonahoe-79621.medium.com/test-ebfb41053dd1 ; https://medium.com/@ashwinidotx/tft-an-amazing-user-experience-6a0c2504db71

## §10 Cyberpunk & Narrative Action RPG (Cyberpunk 2077 2.0 Pattern)

**Rule:** Structure cyberpunk and optical-HUD narrative RPGs around four cohesive pillars: (1) **Curved Optical Peripheral HUD (`>= 75%` open world sightline, tuning start)** tilting corner vitals (slanted HP + distinct segmented RAM blocks) and corner district radar/yellow-diamond quest tracker gently inward, keeping decorative micro-telemetry low-contrast so it never competes with actionable controls, and providing an explicit player toggle to disable chromatic aberration; (2) **World-First Holocall & Dual-Colour Branching Dialogue** pairing a compact scanlined Holocall portrait with floating choices that reserve one primary accent colour (such as acid yellow) strictly for story-advancing actions and a secondary cool tint (cyan) for optional intel (dimming once asked), displaying attribute-check requirements (`7/7 INT`, locked `4/6 BODY`) inline; (3) **Capacity-Gated Cyberware / Augment Screen** pinning dual vertical **Capacity** (with an overclock warning zone) and **chrome-driven Armor** pillars on the far left beside an anatomical wireframe linked to tier-coded body slots by 45° ribbon-cable traces and an in-screen Tier Upgrade action; and (4) **Toggleable Optical Scanner Overlay** entering time-dilated scanning mode during combat/exploration—hiding non-essential quest clutter while surfacing a left-hand Quickhack upload queue (RAM cost + upload time) and a right-hand Target Data Dossier (affiliation, threat, weaknesses, bounty, live upload bar).

**Why:** Generic neon-blue sci-fi frames blur together and high-density decorative FUI sabotages legibility. Reserving saturated accent colours for story commitment, separating optional intel visually, tying Armor to a bounded Capacity pillar, and isolating Quickhack telemetry inside an on-demand Optical Scanner keep immersion razor-sharp without crowding core play.

**Check:** Verify open world sightline `>= 75%` (tuning start), distinct story-progression vs. optional-intel dialogue colours with inline attribute checks, an accessible chromatic-aberration toggle, far-left vertical Capacity + Armor pillars with 45° slot traces in the Ripperdoc/Augment screen, and clean quest-tracker suppression when the Optical Scanner overlay is active (`[look]`).

**Wrong → Right:** Flat dark-blue sci-fi boxes with identical-colour dialogue buttons, decorative FUI text competing with HP/RAM, and a spreadsheet implant list → crimson-obsidian/cyan/yellow semantic hierarchy, inward-tilted optical corner HUD with optional chromatic toggle, yellow-vs-cyan attribute-check dialogue + Holocall, dual vertical Capacity/Armor Ripperdoc screen, and a toggleable Quickhack Scanner overlay.

**Source:** https://interfaceingame.com/articles/cyberpunk-2077-ux-ui-critique/ ; https://www.cyberpunk.net/en/news/49129/whats-coming-in-2-0-cyberware ; https://www.cyberpunk.net/en/news/49591/update-2-1-accessibility-features
