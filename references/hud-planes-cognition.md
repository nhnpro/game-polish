# HUD Presentation Planes, Cognitive Load & Play-First FTUE

Stage 0 cognitive UX rules for deciding where each piece of gameplay information lives (Diegetic, Spatial, Meta, or Non-Diegetic), respecting foveal vs. peripheral vision, and teaching players through interactive play instead of text walls.

## Contents

- §1 Assign every HUD cue to its optimal presentation plane (Diegetic, Spatial, Meta, Non-Diegetic)
- §2 Match foveal vs. peripheral vision to combat check frequency
- §3 Clamp spatial off-screen threats and objectives to safe edge pointers
- §4 Keep meta screen-edge effects readable and non-obstructive
- §5 Deliver a 10-second play-first FTUE using spotlight signifiers, never text walls
- §6 Cap active combat HUD cognitive load to <= 4 simultaneous urgent reads
- §7 Teach new mechanics via a two-beat in-board spotlight and surgical cell cutout
- §8 Anchor combat HP, segmented ammo, carrier count and ultimate readiness directly to characters in world space
- §9 Pair ability screens with live preview clips, chunk HP into fixed ticks, and expose persistent ally status in team games
- §10 Contextual keyword glossary rails, diegetic loadout budget meters and progressive grid discovery

## §1 Assign every HUD cue to its optimal presentation plane (Diegetic, Spatial, Meta, Non-Diegetic)

**Rule:** Before drawing a single HUD widget, classify each gameplay cue across the four Fagerholt & Lorentzon planes by player task urgency:
- **Diegetic** *(in-fiction, in-world)* for atmospheric or embodied state (ammo readout on weapon, stamina glow on gear);
- **Spatial** *(outside fiction, in-world)* for fast combat anchors tied to actors (enemy health bars, floating damage, target rings, world interact prompts);
- **Meta** *(in-fiction, on-screen)* for immediate visceral status without reading digits (low-health edge pulse, hit-direction arc, frost/burn rim);
- **Non-Diegetic** *(outside fiction, on-screen)* for precise quantitative metrics read between beats (match timer, minimap, score, ability cooldown tray).

**Why:** Dumping every status into flat corner widgets breaks immersion and forces constant eye travel; forcing tiny diegetic text for high-speed combat stats hurts legibility and accessibility.

**Check:** Inspect `hudPlanes[]` in `screen_flow.json` or `ui_architecture.md`: every gameplay datum declares a justified plane and preserves accessibility scaling/contrast (`[value]`).

**Wrong → Right:** Putting enemy HP, reload progress, incoming grenade direction and weapon heat all as tiny text rows in the top-left corner → spatial enemy bar + reload arc beside reticle, meta red hit-direction arc, and clean non-diegetic timer/score at edges.

**Source:** https://publications.lib.chalmers.se/records/fulltext/111921.pdf ; https://www.gamedeveloper.com/design/user-interface-design-in-video-games

## §2 Match foveal vs. peripheral vision to combat check frequency

**Rule:** Place high-frequency action cues checked every 1–3 seconds (reload progress, dash/parry readiness, low-health warning, active combo/charge) inside or immediately adjacent to the player's **foveal focus zone** (reticle, character feet, or active board lane); relegate calm strategic data (wave timer, minimap, match score, settings pause) to the **peripheral corners**.

**Why:** Human foveal vision covers only ~2°–5° of sharp detail; forcing eyes to jump 800 px from the action center to a screen corner during combat causes missed dodges and unnecessary player deaths.

**Check:** During live gameplay, trace eye travel for the top 3 combat checks: critical urgent states read near the focal action without requiring corner-staring (`[look]`).

**Wrong → Right:** Hiding dash cooldown and low-HP warnings exclusively in opposite outer corners of an ultrawide screen → crisp radial dash pip near the avatar/reticle + peripheral cooldown tray for exact seconds.

**Source:** https://publications.lib.chalmers.se/records/fulltext/111921.pdf ; https://www.uichallenges.design/guides/game-ui-design

## §3 Clamp spatial off-screen threats and objectives to safe edge pointers

**Rule:** Whenever an active objective, teammate, boss, or incoming off-screen threat leaves the visible camera frame, project a compact **directional edge indicator** clamped strictly inside the screen safe area, scaling opacity or pulse intensity with proximity and collapsing cleanly once the target enters view.

**Why:** Players lose spatial orientation quickly in fast top-down, arena or 3D games when objectives vanish off-screen without directional signifiers.

**Check:** Move the camera or spawn threats beyond every screen edge: directional pointers hug the inner safe-area margin without clipping behind notches, HUD bars or rounded screen corners (`[look]`).

**Wrong → Right:** Letting off-screen bosses or quest targets disappear completely (or letting markers draw underneath the top status bar) → clamped safe-area edge chevrons that transition smoothly into world-space markers upon entering view.

**Source:** https://www.gamedeveloper.com/design/game-ui-discoveries-what-players-want ; https://developer.apple.com/design/human-interface-guidelines/layout

## §4 Keep meta screen-edge effects readable and non-obstructive

**Rule:** Restrict meta-plane overlays (low-health pulse vignette, speed lines, freeze/poison borders, hit-direction arcs) strictly to the outer **10–15% screen perimeter** (tuning start), keeping the central sightline and interactive controls 100% unobstructed and offering a clean intensity or reduced-motion toggle in Settings.

**Why:** Heavy blood-splatter or full-screen blur overlays punish already-injured players by blinding them right when precision matters most and can trigger motion sensitivity.

**Check:** Trigger low-HP and status effects in play: central playfield clarity stays intact, interactive HUD remains legible over the vignette, and reduced-motion tones down pulsing cleanly (`[look]`).

**Wrong → Right:** Covering 60% of the screen in opaque red blood haze when HP drops below 25% → clean 12% perimeter pulse vignette + subtle heartbeat audio cue leaving center visibility sharp.

**Source:** https://www.uichallenges.design/guides/game-ui-design ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §5 Deliver a 10-second play-first FTUE using spotlight signifiers, never text walls

**Rule:** Put new players into a real interactive gameplay beat within **10 seconds** of launch, teaching **one mechanic at a time** via live spotlight masks, animated gesture pointers and safe early victories—never blocking first contact behind multi-paragraph tutorial popups, forced lore walls or five consecutive tip cards.

**Why:** Working memory is tiny during novel tasks; players retain mechanics learned through immediate physical action with instant feedback, whereas upfront walls of text are skipped blindly and forgotten immediately.

**Check:** Start a fresh profile from Launch: the player performs their first meaningful core action within 10 seconds with at most one concise prompt (≤ 10 words) active at once (`[look]`).

**Wrong → Right:** Opening a fresh launch with a 4-page "How To Play" modal before showing the board → dropping straight into a 1-lane guided turn with a glowing card spotlight, animated drag arrow, and instant victory celebration.

**Source:** https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction ; https://www.nngroup.com/articles/onboarding-tutorials/

## §6 Cap active combat HUD cognitive load to <= 4 simultaneous urgent reads

**Rule:** During active real-time or timed play, display at most **3–4 concurrent high-urgency HUD clusters** (tuning start, e.g., Health/Shield, Primary Resource/Cooldown, Wave/Timer, Active Threat/Score), hiding secondary inventory, chat logs, build stats and meta progress until paused or explicitly toggled.

**Why:** Human working memory holds roughly 3–4 active chunks under stress; exceeding that ceiling forces visual scanning overhead and degrades both decision speed and immersion.

**Check:** Count independent HUD groups visible during peak gameplay action: total active urgent clusters stay `<= 4` (`[value]`).

**Wrong → Right:** Packing 9 separate live telemetry widgets (FPS, DPS graph, 6-row buff log, mini quest tracker, chat box, 12-slot bag, XP %, HP, timer) onto a live combat screen → 3–4 calm, glanceable clusters during action with detailed breakdowns behind Pause/Tab.

**Source:** https://www.uichallenges.design/guides/game-ui-design ; https://www.nngroup.com/articles/short-term-memory-and-web-usability/

## §7 Teach new mechanics via a two-beat in-board spotlight and surgical cell cutout

**Rule:** Whenever introducing a new obstacle, enemy or counter-play mechanic mid-progression, deliver it in **two brief in-board beats** rather than a multi-paragraph modal: (1) a dimmed-screen center reveal (`~75%` scrim, tuning start) spotlighting the single new element with an arched title and a **one-sentence callout card** highlighting only the mechanic noun and action verb in a bold accent colour; followed immediately by (2) a **surgical cutout mask** isolating only the `3–5` playable tiles (tuning start) plus any reactive character portrait, guided by an animated pointer hand with the concise 1–2 line caution card placed in the non-overlapping half of the board.

**Why:** Players skip explanatory modals and forget rules they only read; pairing a 2-second visual reveal with a forced, zero-clutter live move cements active threats (such as blockers that destroy or trap power-ups) through muscle memory in one turn.

**Check:** Trigger every mid-game mechanic unlock: Beat 1 fits on one scannable line with bold keyword emphasis, Beat 2 unmasks only the active move and reactive portrait, the hint card never overlaps the highlighted tiles, and executing the move dismisses the overlay seamlessly (`[look]`).

**Wrong → Right:** Popping up a 4-bullet `"New Obstacle Rules!"` text dialog with an `"OK"` button before returning to an unhighlighted board → dimmed center reveal (`"Hit LASER 3 times with Power-Ups!"`) followed by a surgical 5-tile cutout + pointing hand that lets the player fire their first counter-move immediately.

**Source:** https://www.theexperimentation.group/our-work/field-notes ; https://www.nngroup.com/articles/onboarding-tutorials/

## §8 Anchor combat HP, segmented ammo, carrier count and ultimate readiness directly to characters in world space

**Rule:** In top-down or isometric real-time arena combat, eliminate corner-glancing by stacking the player's highest-frequency reads directly on the character in world space: a compact overhead plate (**Name** colour-coded by team → **Numeric HP + HP bar** → **segmented ammo pips** directly underneath + **objective carrier counter** right below), paired with a **diegetic ground ring around the character's feet** that telegraphs ultimate/super readiness (such as a glowing pulsing yellow ring) and powered-up state (flaming aura) to both the player and opponents, plus brief high-contrast **non-verbal emote bubbles** for quick social communication without chat-log clutter.

**Why:** In fast 2–3 minute mobile arena fights, glancing to a corner HUD bar costs reaction frames and breaks spatial awareness; keeping HP, ammo, objective count and ultimate readiness inside the foveal action zone lets players track every combatant at once.

**Check:** Observe live multi-unit combat in normal vision and colour-vision deficiency simulation: self vs. ally vs. enemy plates read cleanly, segmented ammo refills visibly under HP, ultimate readiness is unmistakable via the foot-ring pattern/glow, and carried objective counts never collide with corner HUD (`[look]`).

**Wrong → Right:** Putting player HP in the top-left corner, ammo in the bottom-right, gem counts in a top scoreboard and hiding enemy ultimate readiness → tight overhead Name + HP + 3-pip ammo + carrier badge paired with a glowing ground ring around any character holding a ready Super.

**Source:** https://www.deconstructoroffun.com/blog/2024/9/30/4-x-reasons-why-squad-busters-suffers-while-brawl-stars-soars ; https://pixune.com/blog/best-examples-mobile-game-ui-design/

## §9 Pair ability screens with live preview clips, chunk HP into fixed ticks, and expose persistent ally status in team games

**Rule:** On hero or class ability screens, group skills cleanly by role (`Normal`, `Active`, `Passive`, `Team-Up`) with exact input glyphs beside a **live looping in-engine preview clip** + one-sentence summary rather than multi-paragraph prose walls; divide hero health bars into **fixed numeric chunks** (e.g., `25` or `100` HP segments, convention) with distinct bonus-shield colour so burst damage reads quantitatively at a glance; and in team-based PvP or co-op shooters, provide an **optional persistent compact ally alive/critical-HP HUD strip** alongside the full `Tab` Scoreboard (which highlights the player's own row and isolates detailed hero-specific metrics in a personal footer) so support players never have to block their view just to see who needs healing.

**Why:** Watching a 3-second ability loop teaches timing and hitbox reach ten times faster than reading 80 words; chunked HP bars communicate exact kill thresholds without mental math; and forcing healers to hold Scoreboard mid-fight just to check teammate vitals is a high-friction competitive defect.

**Check:** Inspect ability screens, combat HP bars and team HUDs: every skill shows a live demonstration + crisp key glyph, HP ticks reflect fixed damage units cleanly, the Scoreboard separates personal deep telemetry into a footer, and a toggleable compact squad-status strip keeps ally vitals readable without blocking combat (`[look]`).

**Wrong → Right:** A text-only 600-word hero skill sheet, an unsegmented flat HP bar and teammate death/health hidden exclusively inside a full-screen Scoreboard → structured glyph list + live looping skill preview, 25-HP chunked white health bar + cyan bonus shield, and an optional compact corner ally strip complementing the `Tab` Scoreboard.

**Source:** https://interfaceingame.com/games/marvel-rivals/ ; https://esportsinsider.com/marvel-rivals-vs-overwatch-2

## §10 Contextual keyword glossary rails, diegetic loadout budget meters and progressive grid discovery

**Rule:** On build-craft overlays, upgrade cards and mid-run shops, keep card copy to **1–2 concise lines** and auto-populate **contextual side-rail glossary callout cards** strictly for the bolded status/mechanic keywords present on the currently focused choice (never bury definitions inside nested popups or 100-word walls); represent finite loadout capacity (such as Grasp or Perk Points) with a **diegetic radial segmented budget meter integrated into world iconography** beside an enlarged frameless center focus preview and clickable preset tabs; reveal large meta-upgrade grids **progressively via adjacency fog-of-war** instead of dumping 25 locked cards on Hour 1; and keep the **relevant spend currency visible inside every shop overlay** plus a single-row bottom input legend.

**Why:** Side-rail contextual glossaries teach complex synergies just-in-time without punishing veterans with prose bloat; a diegetic radial budget meter anchored to world art communicates remaining capacity instantaneously while reinforcing fantasy identity; adjacency reveal prevents Day-1 decision paralysis; and showing currency inside shops eliminates needless close-check-reopen loops.

**Check:** Focus a boon, shop offer or loadout card containing bolded keywords: confirm matching concise glossary cards appear cleanly in the side margin without overlapping the choice rows, verify the budget meter shows exact `used / max` radial segments + numeric readout, confirm locked grids reveal neighbors progressively, and confirm current spend balance stays visible inside shops alongside a single bottom input-prompt bar (`[look]`).

**Wrong → Right:** A 25-card loadout wall with a plain text `Points: 18/30` label, mysterious unglossed status terms like `Blitz` or `Origination` and a shop that hides the player's gold balance → progressive adjacency-revealed grid with breakout focus scale (`~1.35×`, tuning start), frameless center inspection, diegetic radial budget ring with preset deck tabs, auto-populated right-rail keyword glossary cards, and visible shop balance.

**Source:** https://interfaceingame.com/games/hades/ ; https://www.creativebloq.com/art/digital-art/hades-ii-artwork ; https://medium.com/@JoDoe/how-hades-creates-a-responsive-underworld-915715a7c2a




