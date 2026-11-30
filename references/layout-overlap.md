# Layout and overlap

Rules that keep elements from colliding, clipping or covering each
other. Overlap is rarely visible in the one configuration the builder
looked at; it appears at another screen shape, text scale or language,
so most checks here are "repeat at the extremes". For safe-area and
aspect-ratio numbers see touch-responsive; for text growth see
typography-numbers.

## Contents

- §1 No two sibling elements intersect
- §2 Check overlap at the extreme screen shapes
- §3 Check overlap at the largest text and UI scale
- §4 Check overlap with the longest strings
- §5 Containers grow with content; neighbours move
- §6 Hit areas do not overlap
- §7 Text never leaves its container
- §8 Layer order is defined, not accidental
- §9 Floating elements stay on screen and off their trigger
- §10 Nothing covers the focused element
- §11 One modal at a time
- §12 Transient messages have their own lane
- §13 World-anchored labels are de-conflicted and clamped
- §14 Decoration never covers information
- §15 Nothing pressable moves on its own
- §16 A dimming layer covers the whole screen
- §17 Content that continues past an edge shows that it does

## §1 No two sibling elements intersect
**Rule:** At every target resolution, the bounding rectangles of sibling UI elements do not intersect unless the overlap is drawn on purpose (a badge on an icon, an avatar stack).
**Why:** Overlapping labels and buttons are unreadable and make presses land on the wrong control; players read it at once as broken.
**Check:** Compute or dump the on-screen rectangle of every visible element and test each pair of siblings for intersection; on screen, look for touching or crossed edges.
**Wrong → Right:** A coin counter that grows to "1,250,000" and runs under the settings button → the counter has a reserved width and the button is anchored outside it, leaving a gap from the spacing scale.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; overlap test stated as a check in the research (convention, unverified)

## §2 Check overlap at the extreme screen shapes
**Rule:** Repeat the overlap check at the narrowest and widest target aspect ratios: 4:3, 16:10, 16:9, about 20:9, 21:9, and 32:9 where ultrawide is supported.
**Why:** Elements anchored to different edges approach each other as the screen narrows; a layout that is clean at 16:9 collides at 4:3.
**Check:** Render every screen at each ratio and run the §1 test; on screen, look at the corners and the centre column.
**Wrong → Right:** Left and right HUD clusters positioned for 16:9 that meet in the middle at 4:3 → clusters anchored to their corners with a minimum gap, dropping to a compact form below a set width.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://partner.steamgames.com/doc/steamdeck/compat ; ultrawide specifics (unverified)

## §3 Check overlap at the largest text and UI scale
**Rule:** With text scaled to 200% and the UI scale option at its maximum, no text is clipped, no elements overlap, and no screen needs scrolling in two directions.
**Why:** Players who need large text are the ones who cannot work around a clipped label.
**Check:** Set both options to maximum on the densest screens (inventory, settings, shop) and run the §1 test.
**Wrong → Right:** Fixed-height rows whose text spills into the next row at 200% → rows that grow with their text, pushing the content below down.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §4 Check overlap with the longest strings
**Rule:** Run the overlap check with every short string doubled in length and with the longest shipped language.
**Why:** A layout sized to English labels collides once labels grow 200–300%.
**Check:** Pseudo-localise (double all short strings) and view every button, tab and row; nothing clips or touches its neighbour.
**Wrong → Right:** Two buttons side by side, each sized to its English label, that collide in German → buttons that share the row by proportion, with labels allowed to wrap to 2 lines or the row to stack.
**Source:** https://www.w3.org/International/articles/article-text-size

## §5 Containers grow with content; neighbours move
**Rule:** Size containers from their content plus padding, and position neighbours relative to that container, not at fixed coordinates.
**Why:** Fixed positions are the cause of nearly all overlap: when one element grows, nothing tells the next one to move.
**Check:** Look for hard-coded positions and sizes on elements that hold variable text or numbers; change a value to its maximum and confirm neighbours shift.
**Wrong → Right:** A player name at a fixed x with a level badge at a fixed x beside it → name, then a fixed gap, then badge, laid out in sequence, with the name truncating at a maximum width.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games (convention, unverified)

## §6 Hit areas do not overlap
**Rule:** The pressable areas of neighbouring controls do not intersect, including invisible padding added to reach the minimum target size.
**Why:** Overlapping hit areas make one press ambiguous, and the control drawn on top wins without the player seeing why.
**Check:** Draw the hit areas as a debug overlay; no two intersect and each meets the platform minimum.
**Wrong → Right:** Two 24 px icons 4 px apart, each padded to a 44 px hit area, so the areas overlap by 16 px → icons spaced so the padded areas meet without crossing, or padded only away from each other.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107

## §7 Text never leaves its container
**Rule:** Every text element either fits its container, wraps inside it, or truncates with an ellipsis; no glyph is drawn outside the container's bounds or cut off by it.
**Why:** Text crossing a panel edge or sliced through the middle of a letter is the most visible layout failure there is.
**Check:** Compare each text element's rendered size with its container's inner size at the longest string; on screen, look for letters touching or crossing borders, and for cut descenders or stacked marks.
**Wrong → Right:** A 14-character item name overflowing a 96 px tile → the name truncates with "…" at the tile's inner width and the full name shows in the detail panel.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §8 Layer order is defined, not accidental
**Rule:** Assign every UI layer a fixed order (world markers, HUD, panels, popups, tooltips, system messages, transitions) and place each element in its layer by name.
**Why:** Without a declared order, a tooltip opens under its panel or a toast covers a confirm button, depending on what was created last.
**Check:** Find the list of layers in the project and confirm each element names one; open a tooltip, a popup and a toast together and confirm the order holds.
**Wrong → Right:** A tooltip that is clipped by its parent scroll area → the tooltip is drawn in the tooltip layer above all panels and positioned from its trigger.
**Source:** No source located in the research (convention, unverified)

## §9 Floating elements stay on screen and off their trigger
**Rule:** Tooltips, dropdowns and popovers are flipped or shifted so they stay fully inside the safe area, and they do not cover the element that opened them.
**Why:** A tooltip that runs off the edge loses its text; one that covers its trigger hides what the player is asking about.
**Check:** Open each floating element from a control in every corner of the screen; it is fully visible and beside, not over, its trigger.
**Wrong → Right:** A tooltip always placed below-right, cut off for items in the bottom row → it flips above when there is no room below.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html (convention for placement, unverified)

## §10 Nothing covers the focused element
**Rule:** The focused or selected element is never hidden, in whole or in part, by a sticky bar, legend, toast or another panel.
**Why:** A player navigating by controller or keyboard who cannot see the focus cannot tell what the next press will do.
**Check:** Move focus through every element on a scrolling screen; each is fully visible when focused.
**Wrong → Right:** The last list row sitting under the button legend when focused → the list scrolls with a bottom inset equal to the legend's height.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html

## §11 One modal at a time
**Rule:** Show at most one modal popup; queue the rest by priority and show the next when the current one closes.
**Why:** Stacked dialogs each add a scrim, darken the screen toward black and hide which one is active.
**Check:** Trigger several popups at once (login rewards, offer, notice); one shows, the others follow in order.
**Wrong → Right:** Three dialogs opened together at login, overlapping → one dialog, then the next, with a cap on how many appear in a row (queue mechanics are convention, unverified).
**Source:** https://www.pocketgamer.biz/pgc-digital-how-to-enhance-the-first-time-user-experience (unverified)

## §12 Transient messages have their own lane
**Rule:** Give toasts, pickup notices and system messages a reserved region where they stack in order, away from controls, from text the player is reading and from the centre of play, on a background opaque enough that the text under it never shows through. Dismiss active transient messages when switching screens, changing tabs, opening a modal/sheet or entering active play so stale notices never bleed into the new view.
**Why:** A message that appears over a button or over the action blocks a press or hides a threat at the moment it matters, and a toast left alive across a screen or modal transition often lands on top of the new screen's controls or distracts from combat.
**Check:** Fire several notices in a row during play and on a busy menu (a shop list scrolled to the top is the usual failure); they stack inside their region and cover no control and no heading or body text. Trigger a notice, then immediately open a modal or start gameplay; the stale notice clears instead of covering the new view.
**Wrong → Right:** An achievement banner sliding in over the pause button, or a shop error toast lingering over a newly opened gear sheet or combat HUD → banners appear in a top-centre lane inside the safe area, below the status bar, stacking downward up to a set count, and clear immediately on screen, tab or modal transitions.
**Source:** No source located in the research (convention, unverified)

## §13 World-anchored labels are de-conflicted and clamped
**Rule:** Labels attached to things in the world (name tags, damage numbers, markers) are offset or stacked so they do not pile on one another, and off-screen markers are clamped to the safe-area edge.
**Why:** Ten damage numbers on one spot are an unreadable smear, and a marker that leaves the screen stops guiding.
**Check:** Spawn many labelled objects at one point; labels fan out or stack. Turn away from a tracked target; its marker sits at the screen edge.
**Wrong → Right:** All damage numbers spawning at the enemy's centre → each number gets a small random or alternating offset and rises, so consecutive hits stay separate.
**Source:** No source located in the research (convention, unverified)

## §14 Decoration never covers information
**Rule:** Particles, glows, vignettes and full-screen effects are drawn below, or masked away from, the text and controls the player must read.
**Why:** An effect that celebrates an event should not hide the result of that event.
**Check:** Trigger the largest effect on each screen and confirm every label and control under it stays readable.
**Wrong → Right:** A level-up burst that covers the new stat values for a second → the burst plays behind the panel, or the values appear after it clears.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 (unverified for this placement)

## §15 Nothing pressable moves on its own
**Rule:** Content that appears or disappears without the player asking — an input legend that switches with the input device, a banner, a late font or image, a counter that grows — overlays reserved space or a fixed slot and never moves an element the player can press. Resolve every press against the layout the player saw when they pressed, so a press that changes the input mode is hit-tested before the layout changes.
**Why:** When a target moves between seeing it and pressing it, the press lands on its neighbour: a different gem, a buy button instead of back. The web measures this as layout shift because it is one of the most common causes of mis-taps.
**Check:** Record the position of every pressable element, switch input device (touch → keyboard → mouse → controller), trigger each banner and legend, and load with slow fonts; no position changes. Press a target as the first action after switching input; the target pressed is the one under the pointer.
**Wrong → Right:** A key legend that appears under the board on the first key press and pushes the board up 39 px, so the next mouse click selects the gem one row above → the legend sits in a reserved strip, or overlays the bottom edge, and the board never moves.
**Source:** https://web.dev/articles/cls

## §16 A dimming layer covers the whole screen
**Rule:** A dim, blur or input-blocking layer behind a popup covers the full physical screen, safe areas and edges included, not just the content area.
**Why:** A strip left undimmed at an edge looks like a rendering fault and can leave controls under it pressable. A published case study shipped a popup whose dim layer stopped short of the screen bottom.
**Check:** Open each popup on a device or preview with safe areas: sample the colour at all four edges; each matches the dimmed colour. Tap at the very bottom edge: nothing behind the popup reacts.
**Wrong → Right:** Overlay sized to the safe content area, leaving a bright strip under it → overlay anchored to the screen's four edges.
**Source:** https://www.behance.net/gallery/234807517/Match-Villains-Case-Study (observed defect, verified by pixel sampling; convention unverified)

## §17 Content that continues past an edge shows that it does
**Rule:** Any list, grid, map or panel whose content extends past its visible edge shows that more exists: a scrollbar or position indicator, an edge fade, or a row or item cut part-way at the edge. The cue disappears when the end is reached.
**Why:** Without a cue, content below the fold is invisible, and a long list looks complete or truncated. On touch there is no hover scrollbar to reveal it.
**Check:** Open each scrolling container with more content than fits. A cue is visible at the start. Scroll to the end and the cue at that edge is gone. A list that fits entirely shows no cue.
**Wrong → Right:** A level map whose bottom row ends exactly at the panel edge, so players never learn it scrolls → the next row is shown half-cut under a soft fade, and the fade disappears at the last level.
**Source:** https://blog.makko.ai/2d-game-ui-kit-checklist/
