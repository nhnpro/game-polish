# Focus and navigation

Focus indicator, focus order and management, and controller, keyboard and remote navigation: default focus, traps, wrap, device switching, button glyphs and prompts.
Element state looks: see states. Minimum text sizes: see typography-numbers. Indicator contrast against art: see colour-contrast.

## Contents

- §1 Every screen opens with a default-focused element
- §2 A focus indicator is always visible
- §3 The focus indicator is thick and high-contrast
- §4 Focus moves deterministically when its element disappears
- §5 A modal takes focus, traps it, and blocks what is behind
- §6 Closing a modal restores focus to its opener
- §7 A destructive dialog opens with focus on the safe option
- §8 Every screen works with digital input alone
- §9 Navigation links are explicit outside simple grids
- §10 There is always something to focus
- §11 No focus traps; sliders do not eat navigation
- §12 Lists wrap, grids do not
- §13 Screens and tabs remember their last focus
- §14 Show the focus ring only for the active input type
- §15 The focused element is never covered
- §16 Focus order follows visual order
- §17 Navigation updates when the layout changes
- §18 Primary actions are not behind long lists
- §19 Confirm, back, tab and page mappings are the same everywhere
- §20 The button legend sits in one constant place
- §21 Prompts switch with the input device, live
- §22 Glyphs match the controller family and the current bindings
- §23 The character inside a glyph meets the text minimum
- §24 Confirm and cancel are bound by meaning, not position
- §25 No stick-driven cursor in menus
- §26 Tolerate mouse and controller input at the same time
- §27 Held directions repeat; one stick flick is one step
- §28 The controller works with zero configuration
- §29 Text entry works with a controller
- §30 One focus stop per row on TV and console

## §1 Every screen opens with a default-focused element
**Rule:** On every screen, popup and tab open, set focus explicitly to the element the player is most likely to act on first; never leave focus on nothing.
**Why:** With nothing focused, the first d-pad press does nothing or jumps somewhere arbitrary, and the player thinks the controller is not working.
**Check:** For every screen and popup, find the code that sets initial focus (not only for the first screen of the game), and assert the focused element is non-null after every transition. On screen: open each screen with a controller; a focus indicator is present before any input.
**Wrong → Right:** Initial focus set for the title screen only, every later screen opens with nothing focused → each screen names its default element (typically top-left, top-right in right-to-left locales) and focuses it on open.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113

## §2 A focus indicator is always visible
**Rule:** Show exactly one focus indicator on a visible, on-screen element at all times during controller or keyboard use, on every background.
**Why:** Without a visible indicator the player cannot tell what confirm will do. Focus landing on a hidden or off-screen element looks like frozen input.
**Check:** Confirm every focusable element type has a focused style and that focus can never be assigned to a hidden, inactive or off-screen element. On screen: move through every screen; there is never a moment with zero visible focus; test over light, dark and image backgrounds.
**Wrong → Right:** Focus shown as a 5% tint change that vanishes on bright art, or focus sitting on a button behind a panel → focus shown as ring plus fill change on a visible element.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113 ; https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions

## §3 The focus indicator is thick and high-contrast
**Rule:** Make the focus indicator at least equal to a 2 px-thick perimeter (about 3 px if drawn inside the element), with at least 3:1 contrast between focused and unfocused and at least 3:1 against adjacent colours, and combine methods (outline, fill change, scale, weight).
**Why:** A 1 px low-contrast ring or a soft glow disappears on bright art and at TV distance, so the player loses their place.
**Check:** Read the ring thickness and measure both contrast ratios; confirm the ring is drawn outside the element's layout box so it does not shift neighbours. On screen: find the focused item in under a glance on the busiest background.
**Wrong → Right:** 1 px ring at low contrast → 2 px outer ring at 3:1 or more, plus a fill change and a slight scale-up.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html ; https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113

## §4 Focus moves deterministically when its element disappears
**Rule:** When the focused element is removed, disabled or hidden, move focus to the next sibling, else the previous sibling, else the container's default element (fallback order is convention, unverified).
**Why:** Otherwise focus sits on a destroyed object and all controller input dies until the player touches the mouse.
**Check:** Find every place items are removed, sold, deleted or refreshed; each must reassign focus. On screen: sell or delete the focused item, the last item and the only item; focus is valid and visible in all 3 cases.
**Wrong → Right:** Selling the focused item leaves focus null → focus moves to the next item; if it was last, to the previous; if it was the only one, to the panel's default button.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113 (fallback order unverified)

## §5 A modal takes focus, traps it, and blocks what is behind
**Rule:** When a modal opens, move focus to its first sensible control, keep focus inside it while it is open, and block pointer and navigation input to everything behind it.
**Why:** If focus stays on the button underneath, the d-pad drives the hidden screen and the player activates things they cannot see.
**Check:** Confirm the modal sets focus on open, restricts navigation to its own elements, and blocks pointer input behind it. On screen: open a dialog, hold each d-pad direction and press the tab key 20 times; focus never reaches the screen behind, and clicks behind do nothing.
**Wrong → Right:** Popup shown while focus stays on the button under it → focus moves into the popup and cannot leave until it closes.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113 ; https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html

## §6 Closing a modal restores focus to its opener
**Rule:** When a modal or sub-screen closes, return focus to the element that opened it.
**Why:** Otherwise the player restarts from the top of the screen every time, or focus is left on a destroyed object.
**Check:** Confirm the opener is stored on open and re-focused on close, with the §4 fallback if it no longer exists. On screen: open and close each popup from 3 different triggers; focus returns to each trigger.
**Wrong → Right:** Closing a dialog resets focus to the first element or to nothing → closing it returns focus to the button that opened it.
**Source:** Dialog-pattern convention, not fetched in the research (unverified); consistent with https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113

## §7 A destructive dialog opens with focus on the safe option
**Rule:** Set the default focus of every destructive confirmation dialog to Cancel (the safe choice).
**Why:** A player mashing confirm must not delete a save by accident.
**Check:** Read the default-focus assignment of each destructive dialog; it must not be the destructive button merely because it is first in the hierarchy. On screen: open each destructive dialog and press confirm immediately; nothing destructive happens.
**Wrong → Right:** "Delete" pre-focused because it is the first child → "Cancel" focused by default.
**Source:** Platform convention, no primary source in the research (unverified)

## §8 Every screen works with digital input alone
**Rule:** Make every screen fully operable with d-pad or arrow keys plus confirm and back; treat the analog stick and the mouse as optional extras.
**Why:** A close button, tooltip, drag-and-drop or scroll area that only a mouse can reach locks out controller, remote and many accessibility-device players.
**Check:** List every interaction on each screen and name its d-pad path. On screen: unplug the mouse and complete: start the game, change every setting, buy, equip, quit.
**Wrong → Right:** Popup closable only by clicking a corner "X" → popup closes with back, and every control is reachable by d-pad.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://gameaccessibilityguidelines.com/full-list/ ; https://partner.steamgames.com/doc/steamdeck/compat

## §9 Navigation links are explicit outside simple grids
**Rule:** Define up, down, left and right neighbours explicitly for every element in a non-grid layout; do not rely on automatic nearest-neighbour navigation.
**Why:** Automatic navigation leaves elements unreachable (a centre element between four corners), crosses panels, and jumps to hidden or inactive controls.
**Check:** Dump or visualise the navigation graph; every focusable element has an inbound and an outbound link, and no link points to a hidden or off-screen object. On screen: walk every direction from every element.
**Wrong → Right:** Automatic navigation where the middle button cannot be reached and "right" jumps to an inactive tab → explicit links with every element reachable and none pointing at hidden controls.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-SelectableNavigation.html

## §10 There is always something to focus
**Rule:** Give every popup, info panel and toast-with-action at least one focusable control, or make it dismissable by the global back action.
**Why:** With no focusable element, focus has nowhere to go and a controller player cannot dismiss the popup.
**Check:** For each popup and panel, count focusable controls; zero is allowed only if back closes it. On screen: dismiss every popup with a controller.
**Wrong → Right:** Text-only info popup closable only by clicking the backdrop, 0 focusable elements → the same popup with a focused "OK" button and back also closing it.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions

## §11 No focus traps; sliders do not eat navigation
**Rule:** Make every focusable control leavable in every direction with the same input that entered it, and never place a slider where the axis that changes its value is also the only way past it.
**Why:** A horizontal slider between two buttons in a row consumes left/right, so focus is stuck on it; a text field that swallows back does the same.
**Check:** For each slider, list, text field and scroll view, find the exit link in each direction; horizontal sliders must be in a vertical stack so up/down leave them. On screen: leave each one in every direction with the d-pad only.
**Wrong → Right:** Volume slider placed in a horizontal row between two buttons → slider on its own row in a vertical list: left/right change the value, up/down move focus.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-SelectableNavigation.html

## §12 Lists wrap, grids do not
**Rule:** Make one-axis lists loop from last to first, and make two-axis grids stop at their edges (or move to the adjacent panel).
**Why:** Wrapping saves presses in a list, but in a grid it teleports focus to an unpredictable place.
**Check:** Read the edge links: a list's last item links to its first; a grid row's last cell does not link to row 1. On screen: hold down on a vertical list and it wraps; hold right at the end of a grid row and it stops.
**Wrong → Right:** No wrap anywhere, or wrap on everything including grids → vertical menu loops, inventory grid stops at its edges.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §13 Screens and tabs remember their last focus
**Rule:** When the player returns to a screen or tab, restore the last focused item and scroll it into view instead of resetting to the default.
**Why:** Going back and forth between shop and inventory otherwise restarts at item 1 every time.
**Check:** Confirm last focus is stored per screen and per tab and that "focus the first element" does not run on every re-show. On screen: focus item 7, open its detail, go back; item 7 is focused and visible.
**Wrong → Right:** Returning from item detail focuses item 1 → returning focuses item 7, scrolled into view.
**Source:** Console convention, no primary source in the research (unverified)

## §14 Show the focus ring only for the active input type
**Rule:** Hide the focus ring while the last input was mouse or touch, and show it on a sensible element the instant a d-pad, stick or key is used.
**Why:** A permanent ring under a mouse cursor produces two competing highlights: hover on one button and a stale focus on another.
**Check:** Confirm focus visibility is driven by the last input device. On screen: move the mouse and only hover shows; press the d-pad and a ring appears on a real element, not on nothing.
**Wrong → Right:** Hover highlight on one button and a stale focus highlight on another at the same time → 1 highlight at a time, following the device in use.
**Source:** Derived (derived) from keyboard-only focus semantics; https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions

## §15 The focused element is never covered
**Rule:** Keep the focused element fully clear of sticky headers, footers, banners and non-modal overlays, scrolling it into view when focus reaches it.
**Why:** A focused row hidden under an action bar or HUD overlay is the same as no focus indicator.
**Check:** Confirm scroll views scroll the focused item fully inside the unobstructed area. On screen: move focus to the last item of a scroll view that has a sticky footer; it is entirely visible, and on TV it stays inside the safe area.
**Wrong → Right:** Last list row focused while hidden under a sticky action bar → the list scrolls so the focused row sits fully above the bar.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html ; https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv

## §16 Focus order follows visual order
**Rule:** Make the focus sequence match the reading order on screen, and keep repeated components in the same relative order on every screen.
**Why:** When hierarchy order differs from visual order, pressing down jumps sideways or backwards and the player loses track.
**Check:** Walk the focus stops and number them; compare to the visual layout after every layout change. On screen: the numbering matches reading order.
**Wrong → Right:** Focus goes title, footer, body because of hierarchy order → focus goes title, body, footer, matching the layout.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §17 Navigation updates when the layout changes
**Rule:** Rebuild navigation links whenever UI scale, resolution or orientation changes the visual layout.
**Why:** Links authored for a 4-column grid point at the wrong cells when the grid reflows to 3 columns, so "down" lands diagonally.
**Check:** Find hard-coded neighbour links on reflowing containers; they must be recomputed on layout change. On screen: change UI scale or rotate, then re-walk the grid with the d-pad.
**Wrong → Right:** Fixed up/down neighbours on a grid that reflows from 4 columns to 3 → neighbours recomputed from the current column count.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §18 Primary actions are not behind long lists
**Rule:** Place important actions before a long list or bind them to face or shoulder buttons, so common tasks take the fewest presses and crossing a TV screen edge to edge takes at most 6.
**Why:** Controller players cannot jump: an action bar below a 50-row list is 51 presses away.
**Check:** Count presses from default focus to each primary action on every screen. On screen: reach "Confirm" from the default focus of a long list in a few presses.
**Wrong → Right:** "Confirm" under a 50-row list, 51 presses away → "Confirm" bound to a face button and shown in the legend, 1 press away.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv

## §19 Confirm, back, tab and page mappings are the same everywhere
**Rule:** Keep confirm, back/cancel, tab-switch (bumpers) and page (triggers) on the same inputs on every screen, and make back work on every screen and popup.
**Why:** A visible "Back" button with the back input unbound, or back working on only some screens, breaks the muscle memory the player uses to move through menus.
**Check:** Confirm one shared action map drives all screens and every screen and popup handles back. On screen: press back on every screen and popup; switch tabs with bumpers on every tabbed screen.
**Wrong → Right:** A visible "Back" button on a screen where the back input is unbound → back input handled on every screen and every popup.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://developer.apple.com/design/human-interface-guidelines/game-controls

## §20 The button legend sits in one constant place
**Rule:** Show a persistent on-screen legend of the available actions (confirm, back, tab, page, context actions) in the same position on every screen.
**Why:** If prompts move between corners, the player has to search for them on each screen and misses actions that are available.
**Check:** Confirm one legend component is reused with one anchor. On screen: flip through all screens; the legend does not change corner.
**Wrong → Right:** Back prompt bottom-left on one screen and top-right on another → legend bar in the same corner on every screen.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §21 Prompts switch with the input device, live
**Rule:** Detect the active input device continuously and update every prompt within one frame of the first input from a new device, with no settings change needed.
**Why:** Players swap between pad, keyboard and mouse mid-session; a "Press E" prompt while holding a controller tells them nothing. Handheld certification requires glyphs to match the inputs in use.
**Check:** Search for prompt text or images chosen once at startup or hard-coded; all prompts must resolve from the current device. On screen: press a key, then a pad button, then move the mouse; every prompt, including tutorials and tooltips, updates each time.
**Wrong → Right:** Hard-coded "Press E" string → prompt built from the action's current binding and the device last used.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat ; https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices ; https://developer.apple.com/design/human-interface-guidelines/game-controls

## §22 Glyphs match the controller family and the current bindings
**Rule:** Ship glyph sets for each supported controller family and for keyboard and mouse, fall back to a generic or platform-supplied glyph for unknown pads, and show remapped bindings in every prompt.
**Why:** Showing A/B on a pad labelled Cross/Circle, or the old button after a remap, sends the player to the wrong button.
**Check:** Confirm prompts are not baked into localised strings or textures and are looked up by action and device. On screen: remap confirm to another button and every prompt and tutorial updates; connect a different pad family and its own face-button symbols appear.
**Wrong → Right:** Prompt art baked into a texture with one pad's letters → prompt assembled at runtime from action, binding and controller family.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices

## §23 The character inside a glyph meets the text minimum
**Rule:** Size button glyphs so the letter or symbol inside the glyph meets the platform minimum text size (see typography-numbers), and scale glyphs with text.
**Why:** A glyph whose outer circle looks large enough can still contain an unreadable letter.
**Check:** Measure the height of the character inside the glyph, not the glyph's outer shape. On screen: read every prompt at the target viewing distance.
**Wrong → Right:** 18 px glyph whose inner "X" is 11 px → glyph enlarged until the inner character reaches the platform text minimum.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §24 Confirm and cancel are bound by meaning, not position
**Rule:** Bind menus to semantic confirm and cancel actions and draw the legend from the binding; never hard-code "bottom face button = confirm" into art or copy.
**Why:** Controller families disagree on which face button confirms (convention, unverified), so a hard-coded layout swaps confirm and cancel for some players.
**Check:** Search UI code for direct button references; menus must read confirm/cancel actions, and the legend must read the binding. On screen: test on a pad with the opposite face-button layout.
**Wrong → Right:** Menu code that checks the bottom face button directly → menu code that checks the "confirm" action, mapped per platform.
**Source:** Console layout facts not fetched in the research (unverified); https://developer.apple.com/design/human-interface-guidelines/game-controls

## §25 No stick-driven cursor in menus
**Rule:** Navigate menus by focus, not by a stick-driven pointer; allow a cursor only on inherently free-form surfaces (maps, drawing), scoped to that control, with a list alternative.
**Why:** Cursor emulation is slow and imprecise and excludes digital-only inputs; the platform holder's own guidance is to turn it off and build directional navigation.
**Check:** Confirm no menu requires steering a pointer; where a map uses one, a text list of its points of interest exists. On screen: complete every menu task with the d-pad only.
**Wrong → Right:** Mouse UI ported to console by adding a stick-driven pointer → focus navigation on every menu; cursor only on the world map, with a list of locations beside it.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://gameaccessibilityguidelines.com/full-list/

## §26 Tolerate mouse and controller input at the same time
**Rule:** Make device switching stable under simultaneous mouse and controller input by not toggling mode on every single event.
**Why:** Handheld trackpads and gyro emit mouse and pad input together; switching on every event makes prompts flicker and the cursor or focus vanish.
**Check:** Confirm the device-switch logic has hysteresis (hysteresis is convention, unverified) instead of switching per event. On screen: wiggle the mouse while holding a stick; no prompt flicker, no lost focus.
**Wrong → Right:** Prompts flip between keyboard and pad glyphs every frame under mixed input → prompts stay on one device until the other is clearly in use.
**Source:** https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices (hysteresis unverified)

## §27 Held directions repeat; one stick flick is one step
**Rule:** Make a held d-pad or stick step once, pause about 0.4–0.5 s (convention, unverified), then repeat at about 8–12 steps per second (convention, unverified), and gate the analog stick with a dead zone so one flick moves exactly one step.
**Why:** Without repeat, long lists are painful; without a dead zone and gating, focus skitters two items per flick.
**Check:** Find the repeat delay, repeat rate and dead zone in the navigation input code; flag code that reads the raw axis every frame. On screen: hold down for one step, a pause, then steady repeat; flick the stick once for exactly one step.
**Wrong → Right:** Raw stick axis read every frame, focus moves 2 items per flick → dead zone plus one-step gating, with delayed repeat on hold.
**Source:** Common engine defaults, no primary source in the research (unverified)

## §28 The controller works with zero configuration
**Rule:** Accept controller input from the first screen without any setting being changed.
**Why:** A "use gamepad" toggle that needs a mouse to reach locks out exactly the players who need it, and fails handheld certification.
**Check:** Confirm there is no controller-enable option and that input is read from launch. On screen: fresh install, controller only, from launch to gameplay to quit.
**Wrong → Right:** Controller support behind a settings toggle reachable only by mouse → controller active from the title screen.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat

## §29 Text entry works with a controller
**Rule:** When a text field is focused with a controller, open the platform on-screen keyboard (or a controller-operable built-in one) and keep the field visible above it.
**Why:** A field that silently needs a physical keyboard stops a controller or handheld player at the name-entry screen.
**Check:** Find the text-field focus handler; it must request the on-screen keyboard when the active device is a controller. On screen: enter a name using only a controller.
**Wrong → Right:** Name field that accepts only physical key presses → name field that opens the on-screen keyboard on confirm and stays visible above it.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat

## §30 One focus stop per row on TV and console
**Rule:** Do not nest several focusable controls inside a focusable row; move secondary row actions to a context menu or face-button shortcuts.
**Why:** Nested focus is awkward with directional navigation: left/right inside a row fights list movement and small inline buttons are slow to reach.
**Check:** Count focus stops per list row; more than 1 is allowed only with explicit in-row navigation. On screen: act on a row's secondary action with a single shortcut press.
**Wrong → Right:** List rows with 3 small inline buttons each → 1 focus stop per row, secondary actions on face buttons listed in the legend.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv
