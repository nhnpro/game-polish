# HUD

Rules for the in-play overlay: what to show, where to put it, how to keep it readable over any gameplay frame and under thumbs, and how bars, meters and cooldowns behave.
Not covered here: contrast ratios, text sizes, safe-area inset values, touch target sizes and animation timings. Those live in the contrast, typography, responsive and motion references.

## Contents

- §1 Readable over the worst background
- §2 No text-only readout for glance values
- §3 Big, stark, value in fill or brightness
- §4 Persistent at the edges, moment-critical near the action
- §5 Inside the safe zone, anchored not absolute
- §6 Only information that changes a decision
- §7 Fade what carries no information
- §8 Separate neighbours by shape and spacing
- §9 Signal state changes, calibrated
- §10 Nothing critical under the thumbs
- §11 Cooldown shows progress and time left
- §12 Bars drop at once and leave a delayed chunk
- §13 The HUD does not shake with the camera
- §14 Classify each element on two axes
- §15 Spatial information in the world, abstract status in overlay
- §16 Overlay wins when in-world readouts are hard to read
- §17 HUD density follows how competitive the game is
- §18 Optional adjustable background behind on-screen text
- §19 HUD presets the player can choose
- §20 Choose in-world or overlay per piece of information, and test it
- §21 A bar's fill matches its number
- §22 The play view is the hero; bars stay thin
- §23 Each value appears once on a screen
- §24 Clamp world-space markers by distance and pin off-screen targets to the safe edge

## §1 Readable over the worst background
**Rule:** Give every HUD glyph and text its own contrast treatment (outline, drop shadow or backing plate) and verify it over the worst gameplay frame, not an average one.
**Why:** Gameplay backgrounds are unpredictable, and contrast over a non-solid background is measured against its lowest-contrasting area. Plain text vanishes the moment the camera faces a bright sky or a white explosion.
**Check:** Read the text style: it has an outline, shadow or plate. Then composite the HUD over pure white, pure black and the busiest in-game frame; every element must pass the project's contrast thresholds in all three.
**Wrong → Right:** Plain white text straight on the scene, or grey text on a semi-transparent grey panel → white fill with a black outline, or a double outline (black, then white) that survives both dark and light scenes, checked on all 3 test backgrounds.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §2 No text-only readout for glance values
**Rule:** Represent every value the player tracks while looking elsewhere (health, stamina, ammo state) with a bar or a single large character, never only a string of text or a multi-digit number.
**Why:** Text is nearly unreadable in peripheral vision because letters crowd each other. The player has to look away from the fight to read it.
**Check:** List each value read during action; each has a non-text representation. On screen: stare at the screen centre and confirm the value is still readable.
**Wrong → Right:** "HP: 73/100" as the only health display → a fill bar that shows the same value, with the number as an optional secondary label.
**Source:** https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision

## §3 Big, stark, value in fill or brightness
**Rule:** Make any element meant to be read peripherally large and high-contrast, and encode its value in fill amount or brightness, not in small detail or hue.
**Why:** Vision beyond about 2 degrees from the fixation point handles motion, flashes and light/dark contrast well, and handles fine detail, form and colour poorly. A thin bar or a colour shift is invisible there.
**Check:** Read the bar's thickness and the fill/track brightness difference. Then blur a screenshot heavily; the bar's state must still be readable.
**Wrong → Right:** A 4 px thin bar and a small numeric readout in a screen corner → a thick bar whose filled and empty parts differ clearly in brightness and still read after a heavy blur.
**Source:** https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision

## §4 Persistent at the edges, moment-critical near the action
**Rule:** Anchor persistent status to screen edges and corners, and put moment-critical feedback (hit confirm, reload, interact prompt, damage direction) next to the reticle or character.
**Why:** The eye stays on the action and every look at an edge costs a fraction of a second. A prompt in a corner is missed; a permanent panel in the centre covers what the player is aiming at. The edge/centre split itself is practitioner convention (unverified).
**Check:** Read each element's anchor. Nothing the player needs within one second (convention, unverified) sits in a corner; nothing permanent sits in the centre third (convention, unverified) of the screen.
**Wrong → Right:** Interact prompt in a bottom corner and a permanent panel in the middle of the screen → interact prompt beside the target or reticle, panels anchored to the edges, centre third empty of permanent elements.
**Source:** https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision (placement split unverified)

## §5 Inside the safe zone, anchored not absolute
**Rule:** Keep all HUD text and interactive elements inside the platform safe zone and anchor them to it; let only backgrounds bleed to the screen edge.
**Why:** Televisions crop the edges, and phones have rounded corners and a camera housing. An element pinned to the raw screen corner gets cut off or sits under the notch.
**Check:** Read every HUD anchor: it is relative to the safe rectangle, never a raw screen coordinate. On screen: overlay the safe rectangle for each target (inset values in the responsive reference); nothing essential crosses it.
**Wrong → Right:** Counter hard-anchored at (0,0) so the notch covers the currency bar → counter anchored to the safe rectangle's corner; only the bar's background extends to the edge.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv ; https://developer.apple.com/design/human-interface-guidelines/designing-for-games

## §6 Only information that changes a decision
**Rule:** Show in the HUD only information that changes a decision in the next few seconds; move everything else to a menu or pause screen.
**Why:** Every HUD element competes for limited attention. A screen full of permanent counters hides the one value that matters right now.
**Check:** For each element, write the decision it informs; delete any element without one.
**Wrong → Right:** Frame-rate counter, level, experience, coordinates and 3 currencies all permanently visible → health, the current resource and the current objective visible; the rest shown in the pause menu.
**Source:** https://bugnet.io/blog/how-to-design-a-readable-hud (unverified; also recalled from Hodent, "The Gamer's Brain")

## §7 Fade what carries no information
**Rule:** Fade or hide a HUD element while it carries no current information, and bring it back the moment its value changes.
**Why:** Screen space and attention are limited. A full, unchanging health bar during exploration is noise that also breaks immersion. Contextual fade as a rule is convention (unverified).
**Check:** Read the visibility logic: each element has a "nothing to report" condition and a "changed" trigger. On screen: at full health, out of combat, the HUD is visibly reduced; taking damage restores it at once.
**Wrong → Right:** Every element at full opacity for the whole session → health bar hidden at full health out of combat, shown again on the first change.
**Source:** https://gamedeveloper.com/design/user-interface-design-in-video-games ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 (contextual fade unverified)

## §8 Separate neighbours by shape and spacing
**Rule:** Make neighbouring HUD elements differ in shape, size or position, with clear space between them, not only in colour.
**Why:** Clutter and crowding make peripheral objects harder to recognise, and colour is weak in the periphery and absent for colour-blind players. Identical bars get confused under pressure.
**Check:** Read the layout: no two adjacent meters share the same shape and size. On screen: in greyscale, every element is still identifiable by silhouette and position.
**Wrong → Right:** 3 identical bars stacked, differing only in colour → bars of different length or thickness, each with its own icon, separated by a visible gap.
**Source:** https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §9 Signal state changes, calibrated
**Rule:** Mark each important state change (low health, ability ready, objective updated) with a brief, distinct motion or flash that can be reduced or disabled, and leave steady states still.
**Why:** Motion and flashes capture attention without an eye movement. Too subtle goes unnoticed; too strong, or constant, pulls the eyes off the action and stops meaning anything.
**Check:** Read the code for each state change: it triggers a one-shot cue, and a reduce-motion setting affects it. On screen: no element pulses while its state is unchanged.
**Wrong → Right:** Values change silently, or everything pulses constantly → a short flash on the health bar when it crosses into low health, nothing moving while the state holds.
**Source:** https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

## §10 Nothing critical under the thumbs
**Rule:** On touch devices, keep status readouts, prompts and tooltips out from under the thumbs and out of the lower corners where virtual sticks and buttons sit.
**Why:** The hand hides what it touches. Grip data is contested: the 49 percent one-handed figure (67 percent of those using the right thumb) dates from 2013 and its author now calls the classic thumb-zone map outdated, so treat "controls low, status high" as a default, not a fixed heat map. The occlusion rule itself is convention (unverified).
**Check:** Read the positions of status elements against the control zones; none overlap or sit directly above a virtual stick. On screen: place two thumb-sized circles over the control zones in a screenshot; no status element or popup is hidden.
**Wrong → Right:** Health bar directly above the virtual joystick and a tooltip that opens under the finger → health bar at the top edge, tooltip opening above or beside the touch point.
**Source:** https://gamedeveloper.com/design/how-to-design-for-thumbs-in-the-era-of-huge-screens (occlusion rule unverified)

## §11 Cooldown shows progress and time left
**Rule:** Show a cooling-down ability with a radial wipe over its icon plus the remaining seconds, and mark the moment it becomes ready.
**Why:** A number alone cannot be read at a glance, and a dimmed icon alone gives no idea how long is left. The player presses a dead button or stares at the HUD waiting.
**Check:** Read the ability widget: it has a fill driven by remaining/total time, a seconds label, and a ready cue. On screen: the state is identifiable in a greyscale screenshot.
**Wrong → Right:** Cooldown shown only as a number, or only as a dimmed icon → radial wipe that sweeps as time passes, remaining seconds on top, and a flash when ready.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://arxiv.org/abs/2011.09201

## §12 Bars drop at once and leave a delayed chunk
**Rule:** When a health or resource bar loses value, drop the main fill immediately and leave a trailing segment in a second colour that holds, then drains.
**Why:** The instant drop tells the truth at once; the lagging chunk shows how much was just lost and makes big hits feel harder even though total damage is the same. Without it the player cannot tell a small hit from a large one.
**Check:** Read the bar: it has two fills, the true value set on the damage frame and a trailing value that holds about 0.3–0.6 s (convention, unverified) then drains over about 0.3–0.5 s (convention, unverified). On screen: after a hit, a differently coloured chunk is visible, then shrinks.
**Wrong → Right:** The bar slides slowly to its new value, so the real health is unknown during the slide → main fill snaps to the new value; trailing chunk holds about 0.3–0.6 s then drains over about 0.3–0.5 s (convention, unverified).
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation (timings unverified)

## §13 The HUD does not shake with the camera
**Rule:** Keep HUD elements that must be read out of camera shake; shake the world view, not the overlay.
**Why:** Shake is feedback for the scene. If the overlay shakes too, text and bars become unreadable exactly when the player most needs them.
**Check:** Read how shake is applied: the offset goes to the gameplay camera or world layer and the HUD layer is not a child of it. On screen: trigger the heaviest hit; HUD text stays still.
**Wrong → Right:** Shake applied to the whole screen including the HUD → shake applied to the gameplay view only, with a strength setting from 0 to 100 percent.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games (search snippet, page not read)

## §14 Classify each element on two axes
**Rule:** Before drawing any HUD element, classify it on two axes, "is it part of the fiction?" and "is it in the 3D space?", and record the choice with a one-line reason.
**Why:** The two axes give four kinds: overlay (neither), meta (fiction, not spatial, such as blood on the screen), spatial (in the world, not fiction, such as outlines and waypoint beacons) and diegetic (both). Each suits different information; skipping the decision produces flat rectangles for everything.
**Check:** The design notes list every element with its cell and reason.
**Wrong → Right:** Every element is a flat overlay rectangle and no decision was made → a table of elements, each assigned to 1 of the 4 cells with a reason.
**Source:** https://publications.lib.chalmers.se/records/fulltext/111921.pdf ; https://gamedeveloper.com/design/user-interface-design-in-video-games

## §15 Spatial information in the world, abstract status in overlay
**Rule:** Show information with a location (enemy position, objectives, interactables) as a marker in the world, and show abstract status (currency, quest text) in the overlay.
**Why:** In-world elements are especially suited to environmental and navigational information. A text line makes the player translate words into a direction; a world-space currency counter drifts out of view.
**Check:** No objective is communicated only by a text line where a world marker is possible; no abstract counter is attached to a world position.
**Wrong → Right:** A text line "Objective: go north" with no marker → a waypoint marker in the world, with the text as a secondary label.
**Source:** https://publications.lib.chalmers.se/records/fulltext/111921.pdf

## §16 Overlay wins when in-world readouts are hard to read
**Rule:** Use a plain overlay element whenever an in-fiction or in-world readout cannot be read at gameplay camera distance in the worst lighting.
**Why:** In-world UI is not automatically better. It helps immersion, but a readout nobody can read fails at its only job.
**Check:** View each in-world readout at the normal gameplay camera distance in the darkest and brightest scenes; if it is not readable, an overlay version exists.
**Wrong → Right:** An "immersive" ammo readout on a tiny in-world prop nobody can read → the same value as an overlay element, the prop kept as decoration.
**Source:** https://gamedeveloper.com/design/user-interface-design-in-video-games

## §17 HUD density follows how competitive the game is
**Rule:** Set HUD density by genre: a competitive game exposes exact numbers at all times, a narrative game hides them until needed.
**Why:** A game's level of competition should be reflected in its UI. Competitive players need information first; narrative players need the fiction reinforced first. One template fits neither.
**Check:** The design notes state where the game sits and the HUD matches: exact values visible in a competitive game, reduced HUD in a narrative one.
**Wrong → Right:** One generic template (health bar top-left, score top-right) regardless of genre → a competitive game showing exact health and cooldown numbers; a narrative game showing them only in combat.
**Source:** https://publications.lib.chalmers.se/records/fulltext/111921.pdf

## §18 Optional adjustable background behind on-screen text
**Rule:** Offer a setting that puts a solid background of adjustable opacity behind on-screen text (subtitles, chat, objectives), with a live preview.
**Why:** No fixed treatment survives every scene and every player's eyesight. A fixed faint scrim fails on bright scenes, and the player has no way to fix it.
**Check:** Read the settings: a background-opacity option exists with a range of 0 to 100 percent, and the preview updates as it changes.
**Wrong → Right:** No option, or a fixed 20 percent scrim that fails on bright scenes → a background opacity slider from 0 to 100 percent with a live preview.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §19 HUD presets the player can choose
**Rule:** Provide HUD presets (for example default, light, disabled) or a HUD opacity option, each with a preview.
**Why:** Players differ in how much overlay they want, and a preview lets them choose without trial and error in play.
**Check:** Read the settings: a HUD preset or opacity option exists and its preview shows the result before the player confirms.
**Wrong → Right:** One fixed HUD with no option → 3 presets (default, light, disabled), each shown in a preview.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §20 Choose in-world or overlay per piece of information, and test it
**Rule:** Decide the display type separately for each value by how the player uses it, not by a blanket "diegetic where possible" rule; when in doubt, put health and status in the overlay, put counts the player reads while aiming (ammo) on the weapon or next to the reticle, and test the choice with a task measure (wrong actions, time to notice).
**Why:** In a controlled study of shooters, an ammo number on the weapon cut shots fired on an empty clip by about 35% against overlay icons, while health was read better from the overlay than from in-world cues such as blood on the screen, and a guide line or rotating mini-map beat a compass for navigation. The authors found no support for using in-world displays whenever possible. Removing the overlay entirely helped immersion only for some expert players, in small samples.
**Check:** The display table (§14) gives a reason per value; health and status are not only in-world cues; a value read while aiming sits within the aiming area. On screen: run a short task (play until empty, take damage) and note missed cues.
**Wrong → Right:** All status moved into the world for immersion, so health is only blood at the screen edge and players miss low health → health bar in the overlay, ammo count on the weapon, blood kept as a second cue.
**Source:** https://www.yorku.ca/mack/ec2018.html ; https://discovery-pp.ucl.ac.uk/1470398/1/chip0179-iacovidesA.pdf

## §21 A bar's fill matches its number
**Rule:** The filled share of any progress bar or meter equals the value printed on or beside it, within a pixel or two, including when both animate. Where a bar spans multiple marked milestones (such as 1-, 2- and 3-star thresholds), place the milestone markers at their true proportional positions along the track (or label the active segment's denominator) so the fill never disagrees with the printed value.
**Why:** A bar reading 5/10 drawn two-thirds full tells the player two different things; a published pass design shipped exactly this.
**Check:** Set the value to 0, 1/10, half and full (and each milestone threshold): measure the fill width against the track width each time; it matches the printed fraction or marked milestone scale.
**Wrong → Right:** "5/10" over a bar filled to 65%, or evenly spaced star ticks for non-linear thresholds 1,000 / 2,500 / 5,000 → "5/10" at 50% fill, and star ticks placed at their true fractions along the track (20%, 50%, 100%).
**Source:** https://www.behance.net/gallery/242385587/Cosmic-Seasonal-Pass-Mobile-Game-UI-Design (observed defect; convention unverified)

## §22 The play view is the hero; bars stay thin
**Rule:** On a phone in portrait, the top bar (including the status-bar inset) takes about 20% of the screen height or less, and the board or play view takes at least about 55% (convention, unverified; observed boards sit in roughly the 22–78% height band). Put the goal, moves and score in one or two compact rows. Long tips, level names and secondary numbers go elsewhere: into a brief toast, the pause menu or the level-start popup. Never give them a permanent row.
**Why:** The player came to play the board, and every row of HUD makes the cells smaller and harder to hit. A tall bar holding a permanent tip line and a loose stack of labels wastes height the board needed, and it pushes the eye away from play.
**Check:** At 390 × 744 and 320 × 568, measure the top bar's height and the board's height as a share of the screen: top bar about 20% or less, board about 55% or more. List every row in the top bar; each one shows live game state, with no permanent tip or decoration rows.
**Wrong → Right:** A 236 px top bar on a 744 px screen (32%), with the level name, a goal chip, a tip line and the score each on its own row → a 110 px bar with Pause, the goals and a large Moves count in one row and a slim score bar under it. The board grows by 70 px.
**Source:** https://www.behance.net/gallery/234807517/Match-Villains-Case-Study (observed proportions); owner phone test of docs/tests/match3 (convention, unverified)

## §23 Each value appears once on a screen
**Rule:** Show each piece of game state (the score target, moves, a goal count, a currency) in one place on a screen. Do not repeat it in a chip and again in a label or bar. Put each count badge in one style, distinct from the alert and attention colours.
**Why:** A value shown twice costs space, makes the player check whether the two are the same thing, and drifts out of sync the first time one copy is updated and the other is not. A count badge in the alert colour reads as a warning.
**Check:** List every number and label in the top bar and the screen behind it. No value appears twice. Count badges share one style that is neither the alert colour nor the act-now colour.
**Wrong → Right:** A "★ 2,500" goal chip beside a score bar labelled "0 / 2,500", and a gold Tasks badge beside white count badges → the target only on the score bar, and every count badge a white disc.
**Source:** Owner review of docs/tests/match3, fifth build; https://www.behance.net/gallery/243499321/Match-Villains-UX-Driven-Pre-Level-In-Game-UI-Design (red used for close, count and alert at once)

## §24 Clamp world-space markers by distance and pin off-screen targets to the safe edge
**Rule:** For 3D or large-world games, clamp world-space interact prompts, nameplates and objective markers to a readable minimum and maximum screen-space size regardless of camera distance, fade or hide occluded noise, and pin critical off-screen targets cleanly to the inner safe-area edge with a directional arrow.
**Why:** Pure perspective scaling shrinks distant markers into unreadable specks on handhelds and blows up nearby tags to cover the screen; unpinned off-screen objectives force players to spin the camera blindly.
**Check:** Inspect world-space HUD projection code; projected scale is clamped between a readable floor (meeting the platform text minimum) and a ceiling, and off-screen objective indicators clamp inside the safe rectangle with an edge pointer.
**Wrong → Right:** 3D floating marker scaling down to 4 px at 40 metres and vanishing off-screen → distance-clamped screen-space marker (14–28 px) with a safe-edge directional arrow when off-screen.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat ; https://www.yorku.ca/mack/ec2018.html
