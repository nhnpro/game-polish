# Touch and responsive layout

Touch targets, press behaviour and gestures; safe areas, aspect ratios, TV and handheld sizing, UI scale, orientation, right-to-left mirroring and platform defaults.
Minimum text sizes per platform: see typography-numbers. Controller navigation and glyphs: see focus-navigation. Text scaling to 200%: see accessibility.

## Contents

- §1 Touch targets meet the platform minimum
- §2 The hit area is larger than the visual
- §3 Targets have dead space between them
- §4 Interactive content stays inside the platform safe area
- §5 Controls stay out of system gesture zones
- §6 The pressed state appears on touch-down
- §7 Menu controls activate on release
- §8 Nothing exists only on hover
- §9 Layouts hold across the aspect-ratio range
- §10 The HUD is capped on ultrawide
- §11 TV content stays inside the title-safe area
- §12 TV screens use 10-foot sizing and density
- §13 Handheld PC layouts are checked at 1280x800
- §14 Frequent actions sit low, status and rare actions sit high
- §15 Every gesture has a single-tap alternative
- §16 Virtual controls follow the hand and can be adjusted
- §17 A UI scale option exists and every layout survives it
- §18 Layout survives rotation, resize and split-screen
- §19 Right-to-left locales mirror layout and navigation
- §20 Defaults come from the device
- §21 Bars hold the edges; the main view takes everything between
- §22 Space for an unused input device costs nothing

## §1 Touch targets meet the platform minimum
**Rule:** Make every menu touch target at least 44x44 pt on Apple platforms (about 7 mm) or 48x48 dp on Android (about 9 mm), and every eyes-off gameplay button at least 15 mm on phones and 24 mm on tablets.
**Why:** Fingertip contact is about 7–10 mm; smaller targets get missed or hit the neighbour. Gameplay buttons are pressed without looking and under time pressure, so they need the larger size. Published minimums diverge widely (a 24x24 px web floor up to 15 mm), so use the larger figure for the context.
**Check:** Convert every interactive rectangle to physical units at the target pixel density: menu items at least 44 pt / 48 dp; gameplay buttons at least 15 mm (59 px at 100 DPI, 118 px at 200 DPI, 236 px at 400 DPI). On screen: press each control with a thumb without looking closely.
**Wrong → Right:** 24–32 px icon buttons and a 20 px close "X" in a popup corner → 48 dp targets for menu controls; 15 mm attack button on a phone.
**Source:** https://developer.apple.com/design/human-interface-guidelines/accessibility ; https://developer.apple.com/design/human-interface-guidelines/game-controls ; https://support.google.com/accessibility/android/answer/7101858 ; https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107

## §2 The hit area is larger than the visual
**Rule:** Where a visual is smaller than the minimum target, extend its invisible hit area to the minimum instead of enlarging the visual, without letting hit areas overlap.
**Why:** This keeps the layout dense while the control stays easy to press; a hit area equal to a small icon's bounds is missed constantly.
**Check:** Read each control's hit rectangle separately from its image bounds, or draw a hit-area debug overlay; no target is under the minimum and none overlap. On screen: press just outside a small icon; it still activates.
**Wrong → Right:** 24 dp icon whose hit area is its 24 dp bounds → 24 dp icon with padding forming a 48 dp target.
**Source:** https://support.google.com/accessibility/android/answer/7101858 ; https://vercel.com/design/guidelines

## §3 Targets have dead space between them
**Rule:** Separate touch targets by at least 8 dp, and surround gameplay controls with inactive space.
**Why:** With gaps of a few pixels a slightly off press activates the neighbouring control.
**Check:** Measure the gaps between adjacent hit areas; as a floor test, 24 px circles centred on undersized targets must not intersect. On screen: press between two neighbours; neither fires.
**Wrong → Right:** Icon row with 2–4 px gaps → icon row with gaps of 8 dp or more.
**Source:** https://support.google.com/accessibility/android/answer/7101858 ; https://developer.apple.com/design/human-interface-guidelines/accessibility ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html

## §4 Interactive content stays inside the platform safe area
**Rule:** Read the safe-area insets from the platform at runtime and keep text and interactive elements inside them, while backgrounds extend to the physical screen edges.
**Why:** Notches, camera cutouts, rounded corners and the home indicator clip or cover content; hard-coded margins break on the next device, and insetting the whole screen leaves black bars.
**Check:** Confirm margins come from the platform's reported insets, not constants, and that only the content layer is inset. On screen: run on device profiles with cutouts on each side and rotate both landscape ways; nothing is clipped and the background reaches every edge.
**Wrong → Right:** Bottom buttons with a fixed 20 px margin, or the whole screen inset with black bars → content layer inset by the reported safe area, background drawn edge to edge.
**Source:** https://developer.apple.com/design/human-interface-guidelines/layout ; https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://vercel.com/design/guidelines

## §5 Controls stay out of system gesture zones
**Rule:** Do not start any button or draggable element inside the home-indicator strip, the camera cutout, the screen-edge back-swipe regions or the rounded corners.
**Why:** System gestures win: the player swipes to move an item and leaves the game instead.
**Check:** Overlay the safe-area insets and edge-gesture regions on every screen in both landscape directions; no interactive rectangle begins inside them. On screen: perform every edge-adjacent drag and swipe on a gesture-navigation device.
**Wrong → Right:** Left-edge drawer opened by an edge swipe that fights the system back gesture → drawer opened by a button inside the safe area.
**Source:** https://developer.apple.com/design/human-interface-guidelines/game-controls (system back-swipe specifics unverified)

## §6 The pressed state appears on touch-down
**Rule:** Show the pressed visual within one frame of touch-down, and make it visible around the finger that covers the control.
**Why:** Activation waits for release but feedback must not; a subtle colour change hidden under the thumb looks like no response at all.
**Check:** Confirm the pressed visual is triggered by the down event and extends beyond the control (glow or scale visible outside a fingertip). On screen: record at 60 or 120 fps; the pressed visual starts on the frame after input and can be seen around the finger.
**Wrong → Right:** Feedback only when the press completes, as a colour change under the thumb → glow and scale change on the first frame after touch-down, visible outside the fingertip.
**Source:** https://developer.apple.com/design/human-interface-guidelines/game-controls

## §7 Menu controls activate on release
**Rule:** Activate pointer and touch menu controls on the up event and cancel if the finger slides off first; use the down event only where it is essential (gameplay action buttons, a piano key).
**Why:** Activating on release lets the player abort a mis-touch by sliding away.
**Check:** Search menu controls for activation bound to the down event. On screen: press a menu button, drag off it and release; nothing happens.
**Wrong → Right:** Menu button firing on touch-down "for responsiveness" → pressed visual on touch-down, action on release, cancelled by sliding off.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://www.w3.org/TR/WCAG22/

## §8 Nothing exists only on hover
**Rule:** Give every piece of information or action revealed on hover a non-hover route: focus on controller, tap or long-press on touch, or a persistent description panel on TV.
**Why:** Touch and controller have no hover, so item stats or row actions that appear only under a mouse pointer do not exist for those players. On TV, tooltips appearing on focus are also distracting.
**Check:** List every hover-triggered tooltip, reveal and comparison; each has a touch and a controller route. On screen: use the UI with touch only, then with a controller only; all the same information is reachable.
**Wrong → Right:** Item stats shown only in a mouse-hover tooltip → stats in a description panel that updates with focus, and on tap on touch.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv

## §9 Layouts hold across the aspect-ratio range
**Rule:** Anchor HUD elements to corners and edges with relative constraints, and verify every screen at 4:3, 16:10, 16:9, 19.5:9–21:9 and 32:9.
**Why:** A layout authored at one ratio stretches, crops or overlaps at the others; tablets, handhelds, tall phones and ultrawide monitors are all common.
**Check:** Confirm no element uses absolute positions from a single reference resolution or centre anchoring for edge content. On screen: screenshot every screen at 4:3, 16:10, 16:9, 20:9, 21:9 and 32:9; no overlap, no clipped text, no stretched art.
**Wrong → Right:** 1 reference resolution with everything centre-anchored → elements anchored to their nearest corner or edge, checked at 6 ratios.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://partner.steamgames.com/doc/steamdeck/compat ; https://vercel.com/design/guidelines

## §10 The HUD is capped on ultrawide
**Rule:** On 21:9 and 32:9 displays, limit or centre the HUD width so corner elements do not sit at the far periphery, and offer a HUD safe-zone adjustment.
**Why:** Corner-anchored readouts at the far edges of a 32:9 screen are outside the player's useful field of view.
**Check:** Find a maximum HUD width or a safe-zone setting. On screen: at 32:9 the health and ammo readouts can be read without turning the head.
**Wrong → Right:** HUD corners pinned to the physical corners at 32:9 → HUD constrained to a centred region, adjustable with a safe-zone slider.
**Source:** https://vercel.com/design/guidelines (ultrawide specifics unverified)

## §11 TV content stays inside the title-safe area
**Rule:** On TV and console keep text, interactive elements and focus indicators at least 5% in from each edge, extend backgrounds and scrolling lists to the edge, and offer a safe-zone adjustment screen.
**Why:** Some TVs still crop the picture edges, so anything in the outer band can be cut off.
**Check:** Compare each element's edge distance to 5% of the screen dimension (one platform states 27 px top and bottom and 48 px at the sides on a 960x540 canvas; another states 60 pt top and bottom and 80 pt at the sides at 1920x1080). On screen: overlay a 90% rectangle; all text, buttons and focus rings are inside and the background fills outside it.
**Wrong → Right:** HUD elements 8 px from the screen edge on console → HUD elements at least 5% in from each edge.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv ; https://developer.apple.com/design/human-interface-guidelines/layout

## §12 TV screens use 10-foot sizing and density
**Rule:** On TV show roughly phone-level information density, not desktop-level, and make interactive elements at least 64 px tall at 1080p.
**Why:** The player sits far away and moves by directional steps, so small dense rows are both unreadable and slow to cross.
**Check:** Count focusable items per screen and measure button heights at 1080p (one platform's own buttons are 66 pt by default and 56 pt minimum at 1080p). On screen: view at 1080p from three metres.
**Wrong → Right:** Desktop settings table with 30 tiny rows on console → fewer, taller rows of at least 64 px at 1080p.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv ; https://developer.apple.com/design/human-interface-guidelines/accessibility

## §13 Handheld PC layouts are checked at 1280x800
**Rule:** Run the UI at 1280x800 and confirm the smallest character is at least 9 px tall, aiming for 12 px or more, readable at 30 cm.
**Why:** A 1080p desktop layout scaled down linearly turns 14 px text into about 10 px on a handheld screen. The 9 px floor is a certification minimum, far below comfortable sizes, so treat it as a hard stop and follow typography-numbers for targets.
**Check:** Render at 1280x800 and measure the smallest glyph height in pixels (the glyph, not the font size). On screen: read every label at 30 cm.
**Wrong → Right:** 1080p layout downscaled so 14 px text renders at about 10 px → handheld layout with the smallest character at 12 px or more at 1280x800.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat

## §14 Frequent actions sit low, status and rare actions sit high
**Rule:** On handheld touch, place frequent actions where thumbs rest (lower corners in landscape, bottom third in portrait) and rare or destructive actions such as menu, settings and quit at the top.
**Why:** Reaching the top of a large phone needs a grip change. Thumb-zone maps are contested: the data behind the classic diagram dates from 2013 and its author now calls the diagram outdated, so use this as a default, not a fixed heat map.
**Check:** List each screen's most frequent action and its position; it is in the lower region, and nothing important is under the palm. On screen: operate the screen with thumbs only, without shifting grip.
**Wrong → Right:** Primary call to action centred at the top, a desktop layout scaled down → primary action in the bottom third (portrait) or a lower corner (landscape), settings at the top.
**Source:** https://developer.apple.com/design/human-interface-guidelines/game-controls ; https://gamedeveloper.com/design/how-to-design-for-thumbs-in-the-era-of-huge-screens

## §15 Every gesture has a single-tap alternative
**Rule:** Provide a single-tap route for anything that needs a path gesture, multi-touch, drag, long hold, rapid tapping, tilt or shake.
**Why:** Players who cannot perform the gesture are locked out of the feature entirely.
**Check:** List every gesture and name its single-tap equivalent. On screen: complete each gesture-based task with single taps only.
**Wrong → Right:** Drag-and-drop-only inventory and pinch-only zoom → drag to equip plus tap item then tap slot; pinch plus zoom buttons.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://gameaccessibilityguidelines.com/full-list/

## §16 Virtual controls follow the hand and can be adjusted
**Rule:** Put movement on the left and camera or actions on the right, make the virtual stick appear where the thumb lands, let players resize and reposition controls, and label touch buttons with icons of the action, not controller letters.
**Why:** A fixed stick is missed when the thumb drifts, hand sizes differ, and "A/B/X" means nothing on a touchscreen.
**Check:** Confirm the stick origin is set from the touch-down position and that size, position or at least size, opacity and left-handed options exist. On screen: start a move with the thumb in several places; the stick appears under it.
**Wrong → Right:** Fixed-position stick and touch buttons labelled with controller letters → floating stick, action icons, and a layout editor or size and left-handed options.
**Source:** https://developer.apple.com/design/human-interface-guidelines/game-controls ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107

## §17 A UI scale option exists and every layout survives it
**Rule:** Provide a UI scale option that scales text, icons and glyphs together, and make every screen hold at its maximum without clipping, overlap or two-axis scrolling.
**Why:** Fixed-size text boxes cut off enlarged text, and a scale option that affects only subtitles leaves the menus unreadable for the players who need it.
**Check:** Confirm containers size to their content and the scale setting applies to all UI. On screen: set scale to maximum on the densest screen (inventory, settings); nothing clips or overlaps, headers stay distinct, and only one scroll direction is needed.
**Wrong → Right:** Scale option that changes subtitles only, fixed boxes clipping larger text → one scale setting for all UI, containers that grow and reflow.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://gameaccessibilityguidelines.com/full-list/

## §18 Layout survives rotation, resize and split-screen
**Rule:** Recompute layout on every orientation change, window resize and split-screen change, keeping state, scroll position and focus; where both orientations are supported, keep menus usable in each.
**Why:** A layout computed once at startup leaves popups in stale positions after rotation, and a player who rotates mid-dialog loses their place.
**Check:** Confirm layout runs on a size-change event, not only at start. On screen: rotate mid-dialog and mid-transition and enter split-screen; state, scroll position and focus persist.
**Wrong → Right:** Popup positions calculated once at start and wrong after rotation → positions recalculated on every size change, with scroll and focus preserved.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://developer.apple.com/design/human-interface-guidelines/designing-for-games

## §19 Right-to-left locales mirror layout and navigation
**Rule:** In right-to-left locales mirror layout direction, navigation order, progress direction and directional icons, move initial focus to the top-right, and do not mirror media controls, clocks, numerals or brand marks (exceptions are convention, unverified).
**Why:** Text that is right-aligned inside a left-to-right layout reads against the grain, and d-pad left/right stop matching what the player sees.
**Check:** Confirm layout direction is a single switch that flips containers and navigation links together. On screen: run in a right-to-left locale; the back arrow points right, lists start at the right, and d-pad left/right match the visual direction.
**Wrong → Right:** Text right-aligned while layout and navigation stay left-to-right → whole layout mirrored, initial focus top-right, media controls and numerals unmirrored.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 (mirroring exceptions unverified)

## §20 Defaults come from the device
**Rule:** On first launch choose defaults from what the device reports: resolution, the paired controller, and system accessibility settings (text size, high contrast, reduced motion, captions).
**Why:** A player who has already told the system they need captions or large text should not have to find the same options again in each game.
**Check:** Confirm first-launch defaults read the system settings where the platform exposes them. On screen: turn system captions on, then do a fresh launch; subtitles are on.
**Wrong → Right:** System settings ignored, subtitles off on first launch → subtitles default to on when system captions are on.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §21 Bars hold the edges; the main view takes everything between
**Rule:** Pin the top bar to the top edge and the bottom bar (tab bar, action tray) to the bottom edge, inside the safe area, and give the main view (board, map, list) all the height between them, growing its content to fill it. No empty band appears above, between or below them at any screen height, including inside an embedding frame or a browser with its own chrome.
**Why:** The main view is what the player came for. A board sized for one height and parked at the top leaves a dead band under it on taller or framed screens, pushes the controls up out of thumb reach, and makes the screen look unfinished; a fixed bar that scrolls away hides navigation exactly when it is needed.
**Check:** Open each screen at the target heights and in a shorter frame (for example 390 × 844 and 390 × 664): the top bar touches the top safe edge, the bottom bar touches the bottom safe edge, the main view fills the space between with no band of background wider than the normal gap, and the board or map grows when the height grows. Content inside the growing area stays anchored (top or centre), so selecting something or changing a card's height below it never moves the pressable items.
**Wrong → Right:** Board and tray sized from the viewport width and stacked from the top, leaving 160 px of empty background at the bottom of a phone → top bar pinned top, tray or tab bar pinned bottom, the board sized to the remaining height and centred in it.
**Source:** https://developer.apple.com/design/human-interface-guidelines/layout ; https://m3.material.io/foundations/layout/understanding-layout/overview (convention)

## §22 Space for an unused input device costs nothing
**Rule:** Do not reserve layout space for hints, legends or controls of an input device the player is not using. On a touch-first screen, keyboard or controller hints appear only once that device is used, and then inside an existing bar or over a non-interactive area, so they neither leave a blank strip nor move anything pressable.
**Why:** Reserving a strip "so nothing moves later" trades a rare layout shift for a permanent dead band on every phone. Placing the hints inside a bar keeps both promises.
**Check:** On a touch device, measure each screen: no blank strip exists for key or pad hints. If hints take over a row such as tab labels, the labels return whenever focus is in that bar. Press a key: the hints appear inside the bottom bar or over empty space, and no button changes position (compare positions before and after).
**Wrong → Right:** An invisible 90 px legend strip kept under every phone screen → no strip on touch; on the first key press the hints replace the tab labels inside the bottom bar.
**Source:** No source located in the research (convention, unverified); observed in docs/tests/match3 on a phone; see layout-overlap §15 and focus-navigation §20
