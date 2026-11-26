# Research: Interaction, States, Motion, Input, Adaptivity (game UI focus)

Compiled 2026-11-26. Format per rule: **Rule** / Why / Check / AI failure / Source.

Source tags:
- **[V]** = number or claim read from the cited page during this research session.
- **[U]** = unverified: from general knowledge, or the page could not be fetched (JS-rendered, 404, video). Treat numbers as conventions, not citations.

Source short names (full URLs at the bottom): XAG-1xx (Xbox Accessibility Guidelines), WCAG, GAG (gameaccessibilityguidelines.com), DECK (Steam Deck compat), HIG (Apple), VERCEL (Web Interface Guidelines), EMIL (Emil Kowalski), NNG, UWP-TV / UWP-PAD (Microsoft 10-foot docs), UGUI (Unity).

---

## A. Element states

**1. Every interactive element defines all of: default, hover, pressed, focused (keyboard/gamepad), selected/on, disabled, loading. Missing states are bugs, not polish.**
- Why: Each state answers a different question (can I act? am I acting? is it mine? did it work?). A control with only default+hover is unusable on gamepad and touch.
- Check: List every Selectable/button type; for each, show a screenshot or style rule for all 7 states. In Unity, check Selectable transition has Highlighted, Pressed, Selected, Disabled all visibly different.
- AI failure: Ships default + hover only; Unity buttons left with Selected colour == Normal colour, so gamepad focus is invisible.
- Source: XAG-113 [V]; UGUI Selectable [U].

**2. Focused, selected and pressed must be three visually different things.**
- Why: "Focused" = where input will go; "selected" = persistent choice (active tab, equipped item); "pressed" = momentary. On a tab bar the active tab and the focused tab are often different items at the same time.
- Check: Put focus on a non-active tab. Can you tell which tab is active and which has focus, in a greyscale screenshot?
- AI failure: One "highlight" style reused for hover, focus and selected.
- Source: XAG-113 [V] (focus indicator), XAG-103 [V] (not colour alone).

**3. State is never communicated by colour alone; add shape, icon, text, weight or size.**
- Why: Colour-vision deficiency, cataracts, bad TVs, sunlight. XAG requires a second signifier (shape, pattern, iconography, text) for anything expressed through colour.
- Check: Desaturate the screenshot. Every state (selected, error, disabled, rarity tier, team) still identifiable?
- AI failure: Red/green for error/success, grey for disabled, with no icon or label.
- Source: XAG-103 [V]; GAG "no essential information conveyed by a fixed colour alone" [V].

**4. Disabled controls show why they are disabled and what unlocks them; greying alone is not allowed.**
- Why: A silent disabled button is a dead end. XAG: if greying indicates unavailability, another method is also used (lock icon, "Not available", "Bundle only").
- Check: For each disabled control, is there a reason visible on focus/hover or inline ("Requires level 12", "Not enough gold: 40/100")? Does it have a lock/label in addition to dimming?
- AI failure: `interactable = false` + 50% alpha, no explanation; disabled item also removed from navigation so the player cannot even read why.
- Source: XAG-103 [V]; XAG-102 [V].

**5. Disabled/inactive text still meets 3:1 contrast.**
- Why: Players must be able to read what they cannot yet use. XAG sets 3:1 minimum for text on inactive elements (WCAG exempts disabled controls; XAG does not).
- Check: Measure disabled label vs background; >= 3:1.
- AI failure: Disabled = opacity 0.3, giving ~1.5:1.
- Source: XAG-102 [V].

**6. Keep disabled-but-informative items focusable on gamepad (so the reason can be read); they just do not activate.**
- Why: If focus skips them, controller users can never see the unlock condition that mouse users get on hover.
- Check: D-pad onto a locked item; a reason appears; pressing confirm gives a "denied" sound/shake, not silence.
- AI failure: Disabled items removed from the navigation graph.
- Source: XAG-102 Sea of Thieves example ("when a player moves focus over an item that cannot be purchased... 'bundle only'") [V].

**7. Loading buttons keep their label and width; show a spinner beside the label, do not replace it.**
- Why: Replacing the label loses context and causes layout shift.
- Check: Trigger the async action; button width unchanged, label still readable, second press ignored.
- AI failure: Label swapped for a spinner, button shrinks; or no loading state at all.
- Source: VERCEL [V].

**8. Do not pre-disable a submit/confirm button to signal invalid input; let the press happen and show what is wrong. Disable only once the request is in flight.** (contested, see Contested section)
- Why: A disabled submit hides the reason. Letting the press through surfaces validation next to the field.
- Check: Press confirm with an invalid form: errors appear next to fields and focus moves to the first error.
- AI failure: Submit greyed until valid with no hint which field is wrong.
- Source: VERCEL [V].

**9. Activate on release (up event), not on press, for pointer and touch UI; allow cancel by sliding off.**
- Why: Lets the player abort a mis-touch. Required by WCAG 2.5.2 (A) and XAG-107. Exception: where down-event is essential (piano key, fire button, in-gameplay action buttons).
- Check: Press a menu button, drag off it, release: nothing happens.
- AI failure: `onPointerDown` used for menu actions "for responsiveness".
- Source: XAG-107 [V]; WCAG 2.5.2 [V].

**10. Give the pressed state on the down event though: visual change within one frame of touch-down.**
- Why: Activation waits for release, but feedback must not. Apple: every virtual button needs a visible press state that stays visible when the finger covers it, paired with sound and haptics.
- Check: Record at 60/120 fps; pressed visual starts on the frame after input. The pressed effect is visible around a fingertip (glow/scale outside the finger).
- AI failure: Feedback only on click completion; press effect is a subtle colour change hidden under the thumb.
- Source: HIG game-controls [V].

## B. Screen-level states

**11. Every data-backed screen designs: loading, empty, partial, error, offline, ideal, and too-much. Draw all of them before building the ideal one.**
- Why: The ideal state is the least common one on first launch.
- Check: For each list/grid/panel, can you force each state in a debug menu?
- AI failure: Only the populated state exists; empty list renders as a blank panel.
- Source: VERCEL ("design empty, sparse, dense, and error states") [V]; NNG empty states [V].

**12. Distinguish three kinds of empty: first-use ("nothing here yet"), no-results (filter/search returned nothing), and error-empty (failed to load). Each has different copy and a different next action.**
- Why: Same blank panel, three different causes, three different fixes (create / clear filter / retry).
- Check: Each empty variant has (a) status sentence, (b) what this area is for or why it is empty, (c) one button that fixes it.
- AI failure: Generic "No items" for all three; or no message at all.
- Source: NNG empty states (status + learning cue + direct pathway) [V].

**13. Never show the empty message while still loading.**
- Why: "No records" during load erodes trust; users leave before content arrives.
- Check: Throttle network; the empty copy must not flash before data.
- AI failure: `if (items.Count == 0) ShowEmpty()` evaluated before the fetch completes.
- Source: NNG empty states [V].

**14. Loading feedback by duration: <0.1 s show nothing; 0.1–1 s no indicator needed (or a delayed one); 1–10 s spinner/skeleton; >10 s determinate progress with estimate and a cancel.**
- Why: 0.1 s feels instantaneous, 1 s keeps flow of thought, 10 s is the attention limit.
- Check: Measure each async operation's p50/p95; indicator type matches the bucket. Anything >10 s has percent/steps and a way out.
- AI failure: Spinner on everything, including 50 ms operations; indeterminate spinner on a 40 s download.
- Source: NNG response times [V]; NNG skeleton screens [V].

**15. Avoid flash-of-loading: delay showing a spinner/skeleton ~150–300 ms, and once shown keep it at least ~300–500 ms.**
- Why: A spinner that appears for 80 ms reads as a glitch.
- Check: With a fast response, no indicator appears; with a 350 ms response, indicator does not blink for one frame.
- AI failure: Indicator toggled directly on request start/end.
- Source: VERCEL [V]. (NNG's coarser version: under 1 s use neither. [V])

**16. Skeletons mirror the final layout exactly; use them for whole-screen loads, spinners for a single module, progress bars for uploads/downloads/long jobs.**
- Why: A skeleton that does not match causes a layout jump and tells the user nothing. Frame-only skeletons are no better than a spinner.
- Check: Overlay skeleton screenshot on loaded screenshot; blocks align. No skeleton used for a file operation.
- AI failure: Generic three grey bars regardless of content.
- Source: NNG skeleton screens [V]; VERCEL [V].

**17. Errors state what happened, why, and how to fix it, are placed where they occurred, and are visually distinct from other text; every error has a recovery action (retry, back, edit).**
- Why: XAG: the error and the method to correct it are described; errors are emphasised where they occurred.
- Check: Each error message contains a cause and an action button; inline errors sit next to the field; focus lands on the first error.
- AI failure: "Something went wrong." with only an OK button; raw exception text; toast that vanishes.
- Source: XAG-115 [V]; VERCEL [V].

**18. Offline / disconnected is a designed state: say what still works, queue or block actions explicitly, and auto-recover when the connection returns.**
- Why: Mobile and handheld games lose connection constantly.
- Check: Toggle airplane mode on every networked screen; no infinite spinner, no silent failure.
- AI failure: Infinite spinner; purchase button that does nothing.
- Source: [U] (general practice; no primary source fetched).

**19. Too-much-data is a designed state: virtualise long lists, provide sort/filter/search, and give gamepad paging (bumpers/triggers).**
- Why: A 50-item list takes 51 d-pad presses to get past. XAG wants more than one way to locate content in large inventories.
- Check: Load 1,000 items; frame time holds; a controller user can reach item 500 and the buttons after the list in a few presses.
- AI failure: Non-pooled ScrollRect with 500 instantiated children; action buttons placed after a long list.
- Source: UWP-PAD (51-clicks example, triggers = page up/down, bumpers = page left/right) [V]; XAG-112 [V]; VERCEL (virtualise) [V].

**20. Context does not change without player initiation; if it must (load finished, lobby started), announce it.**
- Why: Unprompted screen changes disorient and break screen readers.
- Check: No screen auto-advances while the player may be reading, except with a visible notice.
- AI failure: Auto-advancing reward/tutorial screens on a timer.
- Source: XAG-114 [V].

## C. Focus: visibility

**21. A focus indicator is visible on every focusable element, at all times, on every background.**
- Why: WCAG 2.4.7 (AA). XAG: one focus visual is always on screen and never moves to an invisible or off-screen element.
- Check: Tab/d-pad through every screen; at no point is there zero visible focus. Test over light, dark and image backgrounds.
- AI failure: `outline: none`; focus is a 5% tint change; focus lands on an element hidden behind a panel.
- Source: WCAG 2.4.7 [V]; XAG-113 [V]; UWP-PAD [V].

**22. Focus indicator strength: at least a 2 px-thick perimeter equivalent, with >= 3:1 contrast change between focused and unfocused, and >= 3:1 against adjacent colours. Inset rings need ~3 px.**
- Why: WCAG 2.4.13 (AAA) defines the measurable bar; 1.4.11 (AA) covers contrast against neighbours. For 10-foot/game UI, combine methods: outline + fill change + scale + weight.
- Check: Measure ring thickness and both contrast ratios. Use `outline` + `outline-offset` rather than a border that shifts layout.
- AI failure: 1 px low-contrast ring; glow that disappears on bright art.
- Source: WCAG 2.4.13 understanding [V]; WCAG 1.4.11 [V]; XAG-113 (combine border, size, weight) [V].

**23. Web: style `:focus-visible`, not `:focus`; use `:focus-within` for grouped controls. Never remove the outline without a replacement.**
- Why: `:focus` shows rings on mouse click (noise) which pushes people to delete them entirely; `:focus-visible` shows only for keyboard-like input.
- Check: Grep for `outline: none` / `outline: 0` without a paired `:focus-visible` rule.
- AI failure: Global `*:focus { outline: none }`.
- Source: VERCEL [V].

**24. The focused element is never fully covered by sticky headers, footers, banners or non-modal overlays.**
- Why: WCAG 2.4.11 (AA).
- Check: Tab to the last item in a scroll view with a sticky footer; it scrolls fully into view (scroll-padding). On TV, focused item stays inside the title-safe area.
- AI failure: Focused row hidden under a sticky action bar or HUD overlay.
- Source: WCAG 2.4.11 understanding [V]; UWP-TV (keep focus visual in TV-safe area) [V].

**25. In games, hide the focus ring when the last input was mouse/touch, show it the instant a d-pad/stick/key is used.**
- Why: Equivalent of `:focus-visible`. A permanent ring under a mouse cursor gives two competing highlights.
- Check: Move the mouse: only hover shows. Press d-pad: ring appears on a sensible element, not on nothing.
- AI failure: Both hover highlight and stale selected highlight visible at once on different buttons (classic uGUI bug).
- Source: [U] (derived from :focus-visible semantics; UWP-PAD notes focus visual shows for gamepad but not keyboard by default [V]).

## D. Focus: order and management

**26. Focus order follows visual/meaning order, and repeated components appear in the same relative order on every screen.**
- Why: WCAG 2.4.3 (A); XAG-112.
- Check: Tab through and number the stops; the sequence matches reading order. Back/confirm prompts are in the same corner on every screen.
- AI failure: DOM/hierarchy order differs from visual order after layout tweaks.
- Source: WCAG 2.4.3 [V]; XAG-112 [V].

**27. Opening a modal moves focus into it (to the first sensible control), traps focus inside while open, and blocks everything behind it.**
- Why: XAG: when a dialog appears focus moves to the first interactable control in it, and it is not possible to move focus to anything else while open.
- Check: Open a dialog, hold d-pad in each direction and Tab 20 times; focus never reaches the screen behind. Mouse clicks behind do nothing.
- AI failure: Popup shown but focus stays on the button underneath; d-pad navigates the hidden screen.
- Source: XAG-113 [V]; WCAG 2.4.11 understanding (modal dialogs should take focus) [V].

**28. Closing a modal/screen restores focus to the element that opened it.**
- Why: Otherwise the player restarts from the top of the screen, or focus is on a destroyed object.
- Check: Open and close each popup from 3 different triggers; focus returns to each trigger.
- AI failure: Focus reset to first element, or null.
- Source: [U] (WAI-ARIA dialog pattern; not fetched). Consistent with XAG-113 "focus always visible" [V].

**29. Focus must be escapable: any control you can focus you can leave with the same input method; no traps.**
- Why: WCAG 2.1.2 (A); XAG-112. Classic trap: a horizontal slider between two buttons in a row eats left/right.
- Check: For each slider, list, text field, scroll view: can you leave in every direction with d-pad only?
- AI failure: Slider placed in a horizontal row; text input that swallows Back.
- Source: WCAG 2.1.2 [V]; XAG-112 [V]; UWP-PAD focus trapping [V]; UGUI (sliders ignore the arrow axis that changes their value) [V].

**30. Default focus for a destructive confirmation dialog is the safe option (Cancel).**
- Why: Mashing confirm must not delete a save.
- Check: Open each destructive dialog and press confirm immediately: nothing destructive happens.
- AI failure: "Delete" pre-focused because it is first in the hierarchy.
- Source: [U] (widely applied platform convention; no primary source fetched).

## E. Gamepad / keyboard / remote navigation

**31. Every screen is fully operable by digital input alone (d-pad/arrow keys + confirm + back). Analog stick and mouse are optional extras.**
- Why: XAG-112 and XAG-107; GAG basic: all UI reachable with the same input method as gameplay. Also a Steam Deck requirement (default controller config accesses all content).
- Check: Unplug the mouse. Complete: start game, change every setting, buy, equip, quit.
- AI failure: A close "X" button, tooltip, drag-and-drop or scroll area that only a mouse can reach.
- Source: XAG-112 [V]; XAG-107 [V]; GAG [V]; DECK [V].

**32. Every screen sets an explicit default-focused element on open, chosen as the most likely first action; never open a screen with nothing focused.**
- Why: With no selection, the first d-pad press does nothing or jumps somewhere arbitrary. Microsoft: place initial focus on the element the user would act on first, typically top-left (top-right for RTL).
- Check: Open every screen/popup with a gamepad; a focus ring is present before any input. In Unity: `EventSystem.current.currentSelectedGameObject != null` after every transition.
- AI failure: Relies on EventSystem "First Selected" for the first screen only; all later screens open with null selection.
- Source: UWP-PAD initial focus [V]; XAG-113 [V].

**33. There is always at least one focusable element on screen; no text-only popups without a focusable button.**
- Why: Focus has nowhere to go and the player cannot dismiss.
- Check: Every popup, toast-with-action and info panel has a focusable control or is dismissed by the global back action.
- AI failure: Info popup with only a mouse-clickable backdrop.
- Source: UWP-PAD ("don't use pop-ups with only text and no focusable elements") [V].

**34. Define navigation explicitly for any non-grid layout; do not trust automatic nearest-neighbour navigation.**
- Why: Automatic XY navigation leaves elements unreachable (centre element between four corners), mis-sizes hit regions, and fails on overlapping controls.
- Check: Visualise the nav graph (Unity: Selectable > Visualize). Every selectable has an inbound and outbound edge; no arrow points to a hidden or off-screen object.
- AI failure: Leaves Navigation = Automatic; arrows cross panels, jump to inactive tabs, or skip the middle button.
- Source: UWP-PAD inaccessible UI + three common failure reasons [V]; UGUI navigation modes [V].

**35. Wrap-around: linear lists (one axis) loop last-to-first; 2D grids do not loop. Offer a toggle for looping if you can.**
- Why: XAG-112 states this split explicitly. Wrapping in a grid teleports focus unpredictably.
- Check: Hold down on a vertical list; it wraps. Hold right at the end of a grid row; it stops (or moves to the adjacent panel), it does not jump to row 1.
- AI failure: No wrap anywhere, or wrap everywhere.
- Source: XAG-112 [V].

**36. Remember focus per screen and per tab: returning to a screen restores the last focused item, not the default.**
- Why: Back-and-forth between shop and inventory otherwise restarts at item 1 every time.
- Check: Focus item 7, open detail, back: item 7 focused and scrolled into view.
- AI failure: Re-runs "select first" on every OnEnable.
- Source: [U] (standard console practice; not stated numerically in fetched sources).

**37. When the focused element is removed, disabled or hidden (item sold, row deleted, list refreshed), move focus deterministically: next sibling, else previous, else the container's default.**
- Why: Otherwise focus is on a destroyed object and all input dies until the mouse is touched.
- Check: Sell/delete the focused item, last item, and only item; focus is valid in all three cases.
- AI failure: No handling; `currentSelectedGameObject` becomes null.
- Source: XAG-113 (indicator must never move to invisible elements / always visible) [V]; specific fallback order is [U].

**38. If layout changes (UI scale, resolution, orientation), navigation order updates to match the new visual layout.**
- Why: Explicit links authored for a 4-column grid are wrong when it reflows to 3.
- Check: Change UI scale / rotate; re-walk the grid with d-pad.
- AI failure: Hard-coded explicit up/down neighbours on a reflowing grid.
- Source: XAG-112 [V].

**39. Keep important actions off the far side of long lists; place them against the scroll direction or bind them to face/shoulder buttons.**
- Why: Controller users cannot jump; an action bar below a 50-row list is 51 presses away.
- Check: Count presses from default focus to each primary action; common tasks in the fewest presses; edge-to-edge of a TV screen <= 6 presses.
- AI failure: "Confirm" button under a long scroll list with no shortcut.
- Source: UWP-PAD path of least clicks [V]; UWP-TV six clicks [V].

**40. Global conventions are fixed across the whole game: confirm, back/cancel, tab-switch (bumpers), page (triggers), and a persistent on-screen button legend in a constant position.**
- Why: XAG-112: interaction mechanisms consistent throughout; persistent route back from every submenu.
- Check: Back works on every screen including popups. Legend bar present and in the same corner everywhere.
- AI failure: Back works on some screens only; a visible "Back" button but B/Esc unbound.
- Source: XAG-112 [V]; HIG game-controls (A activates, B cancels/back, shoulders = prev/next section, sticks/d-pad move selection) [V].

**41. Sticks and held d-pad repeat with an initial delay then a faster repeat; analog stick uses a dead zone and one-step-per-flick.**
- Why: Without repeat, long lists are painful; without a dead zone and gating, focus skitters two items per flick.
- Check: Hold down: one step, pause (~0.4–0.5 s), then steady repeat (~8–12/s). Flick the stick once: exactly one step.
- AI failure: Custom nav reading raw axis every frame.
- Source: [U] (values are common engine defaults, e.g. Unity input module repeat delay 0.5 s; not fetched).

**42. Detect the active input device continuously and switch prompts within one frame of the first input from the new device; never require a settings change.**
- Why: Steam Deck Verified: glyphs must match the inputs being used, and mouse/keyboard glyphs must not show when not the active input. Players swap mid-session.
- Check: Press a key, then a pad button, then move the mouse; every prompt on screen (including tutorials and tooltips) updates each time.
- AI failure: Hard-coded "Press E" / Xbox "A" sprites; prompts decided once at startup.
- Source: DECK [V]; Steam Input best practices [V]; HIG game-controls (match the connected controller's labelling) [V].

**43. Ship glyph sets for Xbox, PlayStation, Switch, Steam Deck/Steam Controller, keyboard+mouse; fall back to a generic or platform-supplied glyph for unknown pads; reflect remapped bindings in every prompt.**
- Why: XAG-107: when a control is remapped, the new mapping is shown correctly across all hints, tips and tutorials.
- Check: Remap confirm to another button; every prompt and tutorial string updates. Connect a DualSense on PC: Cross/Circle shown, not A/B.
- AI failure: Prompts baked into localised strings or textures.
- Source: XAG-107 [V]; Steam Input best practices (choose art by controller type, fall back to Steam art) [V].

**44. Glyphs are sized so the character inside the glyph meets the platform minimum text size, and the glyph still fits the line.**
- Why: XAG-101: text inside icons/glyphs must meet minimum size; scale with text up to 200%.
- Check: Measure the letter inside the button glyph, not the glyph's outer circle.
- AI failure: 18 px glyph whose inner "X" is 11 px.
- Source: XAG-101 [V].

**45. Confirm/cancel position differs by platform; never hard-code "south = confirm" into art or copy.**
- Why: Xbox and modern PlayStation confirm on the bottom face button (A / Cross); Nintendo confirms with A on the right and cancels with B on the bottom; older Japanese PlayStation titles used Circle = confirm. Dialog button order also differs (Windows: primary left of Cancel; macOS/iOS: primary on the right).
- Check: Confirm/cancel are bound by semantic action (Submit/Cancel) and the legend reads from the binding. Test on a Switch-layout pad.
- AI failure: Assumes Xbox layout; Switch players get confirm/cancel swapped.
- Source: [U] for the console-layout facts (platform TRCs are under NDA; not fetched). HIG game-controls [V] for "A activates, B cancels".

**46. Avoid virtual-cursor (stick-driven mouse pointer) menus; use focus navigation. Use cursor mode only for inherently free-form surfaces (maps, drawing) and scope it to that control.**
- Why: Microsoft "highly recommends" turning mouse mode off and optimising for XY navigation; cursor emulation is slow, imprecise, and excludes digital-only inputs (XAG-107/112).
- Check: Is any menu only usable by steering a cursor? If a map uses a cursor, is there a list alternative (XAG-112: text list of points of interest)?
- AI failure: Ports a mouse UI to console by adding a stick-driven pointer.
- Source: UWP-PAD mouse mode [V]; XAG-112 [V]; GAG ("make interactive elements that require accuracy stationary") [V].

**47. If a cursor mode exists, targets snap/magnetise and are large; and the UI must tolerate simultaneous mouse + gamepad input (Steam Deck trackpads/gyro).**
- Why: Steam Input can emit mouse and gamepad together; games that switch modes on every event flicker glyphs and hide the cursor.
- Check: Wiggle the mouse while holding a stick: no prompt flicker (add hysteresis), no lost focus.
- AI failure: Device-switch logic that toggles every frame under mixed input.
- Source: Steam Input best practices (test simultaneous gamepad/mouse) [V]; hysteresis advice [U].

**48. Text entry works with a controller: open the platform on-screen keyboard and keep the field visible above it.**
- Why: Deck requirement: use a Steamworks text-entry API or provide controller-only entry.
- Check: Enter a name using only a gamepad on Deck/console.
- AI failure: InputField that needs a physical keyboard.
- Source: DECK [V].

## F. Primary actions, confirmation, safety

**49. One primary action per view, visually dominant; everything else is secondary or tertiary.**
- Why: Two equally loud buttons force a read-and-decide every time; on gamepad the primary is also the default focus.
- Check: Squint/blur test: exactly one button stands out per screen or dialog.
- AI failure: Three filled accent buttons in a row.
- Source: [U] (HIG/Material convention; not fetched this session).

**50. On handheld touch, put frequent actions in the thumb zone (lower corners in landscape, bottom third in portrait); put rare/destructive actions (menu, settings, quit) at the top.**
- Why: Apple: frequently used buttons near the thumb, secondary controls like menus at the top; left side movement, right side camera.
- Check: Overlay a thumb-arc template on the layout; primary gameplay controls fall inside; nothing important under the palm or in the centre-top.
- AI failure: Primary CTA centred at the top; desktop layout scaled down.
- Source: HIG game-controls [V].

**51. Destructive or irreversible actions (delete save, sell rare item, spend premium currency, overwrite) require review + confirm, or provide undo. Prefer undo for cheap/reversible things, confirm for irreversible ones.**
- Why: XAG-115: offer a mechanism to review, confirm and undo permanent or destructive actions. Confirm dialogs on everything train players to mash through them, so reserve them.
- Check: List all destructive actions; each has confirm or undo. Confirm copy names the object and consequence ("Delete save 'Slot 2 – 14h'? This cannot be undone").
- AI failure: Either no confirmation, or "Are you sure?" with Yes/No on trivial actions.
- Source: XAG-115 [V]; VERCEL (confirm or Undo within a safe window) [V].

**52. Hold-to-confirm is fine as a default guard for destructive actions, but always provide a non-hold alternative (setting or second dialog).** (contested)
- Why: Hold guards against accidental presses, but XAG-115 says "Don't require button holds for confirmation of destructive actions. Provide alternate options." and XAG-107/GAG ask for alternatives to holds.
- Check: Is there a "hold actions -> press" accessibility option? Hold shows a radial fill, can be released to cancel, and is short (unverified convention ~0.5–1.5 s).
- AI failure: Hold-to-confirm with no progress indicator and no alternative.
- Source: XAG-115 [V]; XAG-107 [V]; GAG (avoid / provide alternatives to holds) [V].

**53. Prevent double-submit: ignore repeat activations while a request is in flight, and make the server call idempotent.**
- Why: Double-tap on a slow purchase buys twice.
- Check: Rapid-fire the button 10 times on a throttled connection: one request.
- AI failure: No in-flight guard; relies on button being covered by a popup "soon enough".
- Source: VERCEL (disable during request, idempotency key) [V].

**54. Use optimistic UI for cheap, reversible, likely-to-succeed actions (equip, favourite, toggle); on failure roll back visibly and explain. Do not use it for purchases or anything irreversible.**
- Why: Removes perceived latency; but a silent rollback is worse than a spinner.
- Check: Force a failure: UI reverts and an error with retry appears.
- AI failure: Optimistic update with no failure path.
- Source: VERCEL [V].

**55. Unsaved changes are guarded on exit, and settings screens have "reset to default".**
- Why: XAG-115 cites both as required practice.
- Check: Change a setting and press back: prompt to apply/discard. Reset-to-defaults exists per page.
- AI failure: Settings silently discarded or silently applied.
- Source: XAG-115 [V].

**56. Settings persist, and a changed option shows a live preview where the effect is visual (subtitles, UI scale, colour-blind palette).**
- Why: GAG basic: all settings saved/remembered. XAG-104/114: provide a visual simulation of the setting.
- Check: Change subtitle size: preview updates on the same screen. Relaunch: setting kept.
- AI failure: Options with no preview; settings lost on restart.
- Source: GAG [V]; XAG-104 [V]; XAG-114 [V].

## G. Motion: timing and easing

**57. UI motion durations: press/toggle feedback ~100 ms; small transitions (hover, tooltip, dropdown) 125–200 ms; modal/panel/screen transitions 200–300 ms; reserve 400 ms for large moves on big screens; 500 ms is the ceiling where it starts to drag.**
- Why: NNG: most animations 100–500 ms, simple feedback ~100 ms, substantial changes 200–300 ms. Emil Kowalski: UI animations generally under 300 ms; a 180 ms select feels better than a 400 ms one.
- Check: Grep all tween durations; flag anything > 0.3 s on a UI element and anything > 0.5 s outright (excluding celebratory sequences).
- AI failure: Default 0.5 s or 1 s tweens everywhere; `transition: all 0.3s` on everything.
- Source: NNG animation duration [V]; EMIL tips [V].

**58. Exits are faster than entrances (e.g. in 300 ms, out 200–250 ms).**
- Why: The user has already decided; the leaving element is in the way.
- Check: Compare open/close durations for each popup; close <= open.
- AI failure: Symmetric timings, or slow fade-outs that block the next screen.
- Source: NNG animation duration [V].

**59. Easing: ease-out (fast start, soft landing) for anything entering or responding to input; never linear for movement; avoid ease-in for input-triggered UI.** (exit easing contested)
- Why: Ease-out moves on the first frame so it feels responsive. Linear looks mechanical. Ease-in delays the visible response.
- Check: Grep for Linear / default eases on position/scale tweens. Entering elements use OutCubic/OutQuart/OutBack-class curves.
- AI failure: DOTween default or `ease-in-out` on everything; `Ease.Linear` on slides.
- Source: NNG [V] (ease-out in, ease-in out); EMIL [V] (ease-out for both; avoid ease-in; built-in CSS curves too weak, use custom).

**60. Do not animate from scale 0; start from ~0.9–0.95 plus opacity 0.**
- Why: Nothing in the real world appears from a point; scale(0) looks cheap and travels too far for the duration.
- Check: Grep for `scale(0)` / `localScale = Vector3.zero` as a tween start on popups, tooltips, menus.
- AI failure: Every popup pops from scale 0 with OutBack.
- Source: EMIL tips (0.9+, example 0.93) [V].

**61. Set transform-origin / pivot to the trigger: popovers, dropdowns and context menus grow from the button that opened them, not from their own centre.**
- Why: Motion explains where the thing came from. Default centre origin is "wrong in most cases".
- Check: Open a dropdown at each screen corner; it expands away from its anchor.
- AI failure: Centre pivot on all popups.
- Source: EMIL tips [V]; VERCEL ("anchor motion to where it physically starts") [V].

**62. Press feedback scale ~0.97 (range 0.95–0.98), applied on down, released on up.**
- Why: Enough to feel tactile, small enough not to move the label or reveal gaps.
- Check: Measure; nothing below ~0.9 for standard buttons. Text stays crisp (pixel-snapped) at rest.
- AI failure: 0.8 squash that makes text blur and neighbours appear to shift; or no press state.
- Source: EMIL tips (0.97) [V]; range is [U].

**63. Animations are interruptible and retarget from their current value; a new input never waits for a tween to finish.**
- Why: Queued or uninterruptible animations make the UI feel laggy and cause state desync on fast input.
- Check: Spam open/close, tab-switch, and back during transitions: no stuck half-states, no ignored inputs, no jump to start value. In DOTween: kill/complete existing tweens on the target before starting new ones, and tween from the current value.
- AI failure: Input disabled for the duration of every transition; stacked tweens fighting.
- Source: VERCEL [V]; EMIL great-animations [V].

**64. No animation on high-frequency or keyboard/gamepad-repeat actions (moving focus through a list, tab cycling, typing, scrolling steps); focus highlight moves instantly or in <= ~80–100 ms.**
- Why: Emil: never animate keyboard-initiated actions repeated hundreds of times a day. NNG: the more frequent, the shorter and subtler.
- Check: Hold d-pad down a list; highlight keeps up with repeat rate with no trailing/lerp lag.
- AI failure: 250 ms slide on the selection cursor; staggered re-entrance of list items on every tab switch.
- Source: EMIL great-animations [V]; NNG [V]; the 80–100 ms figure is [U].

**65. Stagger list/grid entrances briefly (unverified convention: 20–50 ms per item, total sequence capped ~300–400 ms, only first ~8–10 items); never stagger on re-sort or refresh.**
- Why: Stagger shows structure once; long cascades delay access to content.
- Check: Time from screen open to last item interactive <= 0.4 s; items are interactive during the stagger.
- AI failure: 100 ms x 30 items = 3 s cascade with input blocked.
- Source: [U] (Material motion guidance; m3.material.io could not be fetched).

**66. Animate only transform and opacity (web); in Unity avoid animating layout-driving properties and isolate animated elements on their own Canvas.**
- Why: Layout-affecting properties cause reflow/Canvas rebuilds and jank. Never `transition: all`.
- Check: Grep `transition: all`; grep tweens on width/height/top/left, or on LayoutElement sizes each frame.
- AI failure: Animating width/height or sizeDelta inside a LayoutGroup.
- Source: VERCEL [V]; EMIL great-animations [V]; Unity canvas-splitting advice [U].

**67. Tooltips: delay the first one (unverified convention ~300–700 ms), then show neighbours instantly with no animation while the pointer stays in the group.**
- Why: Delay prevents flicker on pass-through; removing it afterwards makes scanning fast.
- Check: Hover along a toolbar: first tip delayed, the rest immediate.
- AI failure: Every tooltip delayed and animated identically; or zero delay causing flicker.
- Source: EMIL tips [V]; VERCEL [V]; delay value [U].

**68. Hover/focus-revealed content must be dismissible, hoverable and persistent, and must have a non-hover equivalent.**
- Why: WCAG 1.4.13 (AA). Touch and gamepad have no hover.
- Check: Every hover-only affordance (tooltip, reveal-on-hover buttons, stat comparison) is reachable by focus on gamepad and by tap/long-press on touch.
- AI failure: Item stats only in a mouse-hover tooltip; row actions that appear only on hover.
- Source: WCAG 1.4.13 [V].

## H. Reduced motion, shake, flashing

**69. Honour reduced-motion: web `prefers-reduced-motion`; games an in-game "Reduce motion" option (read the OS setting as the default where available). Under reduced motion, replace slides/zooms/bounces with short fades or instant changes; do not just delete feedback.**
- Why: WCAG 2.3.3 (AAA): motion triggered by interaction can be disabled. Apple: replace x/y/z transitions with fades, tighten springs, cut repetitive and peripheral motion.
- Check: Enable the setting; no translation > a few px, no parallax, no bounce, no auto-playing loops; state changes still perceivable.
- AI failure: No reduced-motion path at all; or all feedback removed so presses feel dead.
- Source: WCAG 2.3.3 [V]; HIG accessibility [V]; VERCEL [V]; EMIL [V].

**70. Screen shake, camera bob, motion blur, flashes and full-screen effects each have an intensity slider that goes to 0 (not just an on/off).**
- Why: XAG-117: avoid camera shake, bobbing, motion blur or provide an option to turn them off; cites Halo Infinite's 0–100% sliders for shake, blur, full-screen effects.
- Check: Settings contain separate controls; at 0 the effect is fully gone, including UI-layer shake.
- AI failure: Hard-coded DOShakePosition on the canvas with no setting.
- Source: XAG-117 [V].

**71. Menu backgrounds that move, blink or auto-update behind text can be paused or disabled.**
- Why: XAG-117; WCAG 2.2.2 pattern (motion > 5 s alongside content needs pause/stop/hide).
- Check: "Animate background" style option exists; auto-scrolling tickers can be stopped.
- AI failure: Looping particle/video background behind settings text with no off switch.
- Source: XAG-117 [V]; VERCEL (5 s rule) [V]; GAG ("option to turn off / hide background movement") [V].

**72. No flashing more than 3 times per second over ~20%+ of the screen; saturated red flashes are stricter; avoid high-contrast stripe patterns over large areas.**
- Why: Photosensitive seizure risk (~1 in 4,000). XAG-118 defines a flash as a 10% luminance change with the darker value below 0.8; red flash when R/(R+G+B) >= 0.8.
- Check: Review hit-flash, low-health pulse, reward bursts, loading strobes frame by frame; run a Harding-type test on worst cases.
- AI failure: Full-screen white flash on every hit; rapid red low-HP vignette pulse.
- Source: XAG-118 [V]; WCAG 2.3.1 [V]; GAG [V].

## I. Game juice

**73. Juice is layered feedback on a meaningful event: anticipation -> impact (squash/stretch, scale punch, flash, particles, sound, haptic) -> settle. Scale it to the importance of the event.**
- Why: The talk "Juice it or lose it" shows the same game transformed by tweening, squash/stretch, particles, shake and sound; "The Art of Screenshake" does the same with a shooter. The inverse also holds: if everything shakes, nothing reads.
- Check: Rank events by importance (focus move < button press < purchase < level-up < rare drop). Feedback intensity and duration increase monotonically with rank. The top tier is used rarely.
- AI failure: Same OutBack punch + particle burst on every button; or none anywhere.
- Source: Jonasson & Purho, "Juice it or lose it" (GDC Europe 2012) [U, video not fetched]; Nijman, "The Art of Screenshake" (2013) [U, video not fetched].

**74. The 12 animation principles that matter for UI: timing, slow-in/slow-out (easing), anticipation (tiny counter-move before a big move), follow-through/overshoot (settle past target by a few %), squash and stretch (preserve volume), staging (one thing moves at a time), secondary action (subordinate to the main one), arcs for travelling objects (coins flying to the counter).**
- Why: They are the vocabulary that makes motion read as physical rather than programmatic.
- Check: Overshoot <= ~5–10% and settles within the total duration budget; squash on X pairs with stretch on Y; only one focal animation at a time.
- AI failure: Uniform scale "bounce" with no volume preservation; five things animating simultaneously.
- Source: Disney's 12 principles (Thomas & Johnston) [U, not fetched]; overshoot values [U].

**75. Reward sequences are skippable and never gate input: any press fast-forwards to the end state; the "continue" action is available immediately or within ~0.5 s.**
- Why: The third time a player sees a 4 s chest animation it is a tax. XAG-116/GAG: let players progress at their own pace; XAG-107: avoid forced waits/holds.
- Check: Mash confirm through every reward/level-up/results screen; time to regain control <= ~0.5 s; final values are correct after a skip.
- AI failure: Coroutine with `WaitForSeconds` chain that disables buttons until done.
- Source: XAG-116 [V]; GAG ("allow players to progress through text prompts at their own pace") [V]; the 0.5 s figure is [U].

**76. Number roll-ups: fixed short duration regardless of magnitude (unverified convention 0.3–1.0 s), ease-out, tabular/monospaced digits, end on the exact value, skippable; show the delta ("+250") separately.**
- Why: Per-unit counting makes large rewards take forever; proportional-width digits make the number jitter.
- Check: Award 5 and 5,000,000: same duration. Width of the counter does not wobble. Value after skip equals true value.
- AI failure: Increment-by-1 loops; counter width jitter; final displayed value off by rounding.
- Source: VERCEL (tabular-nums) [V]; durations [U].

**77. Juice must not hide state or block reading: no shake on text the player is reading, no particles over prices/buttons, no bounce on elements that must be tapped precisely.**
- Why: GAG: make elements that require accuracy stationary. XAG-117: moving content behind/around text is a barrier.
- Check: During any effect, can you still read the number and hit the button? Hit areas do not move with the visual bounce.
- AI failure: Idle "breathing" scale loop on the purchase button, so the hit target moves.
- Source: GAG [V]; XAG-117 [V].

**78. Idle/attract loops are limited to one element per screen, slow (unverified: >= 1.5–2 s period), and stop under reduced motion.**
- Why: Multiple pulsing CTAs compete and read as noise.
- Check: Count simultaneously looping UI animations per screen: <= 1 (excluding gameplay).
- AI failure: Every badge, button and icon pulses.
- Source: XAG-117 [V] (principle); numbers [U].

## J. Feedback latency, sound, haptics

**79. Every input gets visible feedback within 100 ms (target: next frame); state changes that take longer show an immediate acknowledgement first.**
- Why: 0.1 s is the limit for feeling instantaneous.
- Check: High-speed capture: frames from input to first pixel change. Budget 1–3 frames at 60 fps for UI.
- AI failure: Feedback starts after the network response; button press animation delayed behind a 0.2 s "anticipation".
- Source: NNG response times [V].

**80. Input is never dropped during transitions: either accept it immediately (interrupt), or buffer it (unverified convention ~100–200 ms window) and apply when the screen is ready.**
- Why: Dropped inputs during a 300 ms transition feel like a broken controller; experienced players navigate menus by muscle memory faster than the animations.
- Check: Navigate a known menu path at maximum speed (e.g. Down, A, Down, Down, A): ends in the same place as doing it slowly.
- AI failure: `canvasGroup.interactable = false` for the full transition; inputs silently lost.
- Source: VERCEL (interruptible) [V]; buffer window [U].

**81. Guard against accidental double-activation at screen changes instead: do not let the press that opened a screen also activate the default item on it (consume the input; require a fresh press).**
- Why: Buffering and instant default focus together can cause a single long press to confirm twice.
- Check: Hold confirm through a screen transition: the new screen's default button is not triggered until release + re-press.
- AI failure: Held/duplicated submit event fires on the newly selected button.
- Source: [U] (GAG lists an optional 0.5 s post-acceptance delay as an *advanced motor option* [V], which is an opt-in setting, not a default).

**82. Pair every meaningful UI event with sound and (where hardware exists) haptics, distinct per event class: focus move, confirm, back, denied/error, toggle, success.**
- Why: 10-foot UI relies on sound for confirmation. XAG-103: critical cues in more than one sensory channel. Apple: pair press states with sound and haptics.
- Check: Mute visuals mentally: can you tell confirm from back from error by ear? Focus-move sound is short and quiet, and does not stack when scrolling fast (rate-limit/pitch-vary).
- AI failure: Silent UI; or one click sample for everything; focus tick machine-gunning on held d-pad.
- Source: XAG-103 [V]; UWP-TV sound [V]; HIG game-controls [V]; GAG ("sound choices for key events distinct") [V].

**83. Haptics have an on/off and an intensity slider, and are never the only channel.**
- Why: XAG-110; GAG basic. Some players find vibration painful; many devices have none.
- Check: Setting exists; turning it off loses no information.
- AI failure: Unconditional `Handheld.Vibrate()`.
- Source: XAG-110 [V]; GAG [V].

**84. Separate volume sliders: UI/effects, music, speech.**
- Why: GAG basic.
- Check: Settings screen.
- AI failure: One master slider.
- Source: GAG [V].

## K. Touch

**85. Touch target minimums: 44x44 pt (Apple default; 28 pt absolute minimum for low-priority), 48x48 dp (Android/Material, ~9 mm), 24x24 CSS px (WCAG 2.5.8 AA floor, with spacing exception). For game controls XAG suggests 15 mm on phones and 24 mm on tablets.**
- Why: Fingertip contact is ~7–10 mm. In-game action buttons are hit without looking, under time pressure, so they need the larger XAG size.
- Check: Convert every interactive rect to physical units at target DPI. Menu items >= 44 pt/48 dp; gameplay buttons >= 15 mm (59 px @100 DPI, 118 px @200 DPI, 236 px @400 DPI).
- AI failure: 24–32 px icon buttons with hit area equal to the icon; close "X" of 20 px in a popup corner.
- Source: HIG accessibility + game-controls [V]; Android accessibility help [V]; WCAG 2.5.8 [V]; XAG-107 [V].

**86. Hit area may (and usually should) be larger than the visual; expand invisible padding instead of enlarging the icon.**
- Why: Keeps visual density while meeting target size. Android: a 24 dp icon with padding forms a 48 dp target.
- Check: Draw hit-area debug overlay; no target under minimum; overlays do not overlap.
- AI failure: Raycast target = sprite bounds.
- Source: Android accessibility help [V]; VERCEL (expand hit area if visual < 24 px) [V].

**87. Spacing between targets: >= 8 dp (Android); Apple ~12 pt padding around bezelled controls and ~24 pt around bezel-less ones; in games surround controls with inactive dead space.**
- Why: Prevents neighbour mis-taps; XAG recommends inactive space around each touch target.
- Check: Measure gaps; WCAG test: 24 px circles centred on undersized targets must not intersect.
- AI failure: Icon row with 2–4 px gaps.
- Source: Android accessibility help [V]; HIG accessibility [V]; XAG-107 [V]; WCAG 2.5.8 [V].

**88. No hover-dependent features on touch; no information or action that exists only on hover.**
- Why: Touch has no hover; sticky :hover states also persist after tap on mobile web.
- Check: Use the UI with touch only; wrap hover styles in `@media (hover: hover)`.
- AI failure: Tooltips as the only explanation of icons.
- Source: WCAG 1.4.13 [V]; media-query advice [U].

**89. Keep interactive controls out of system gesture zones: home indicator strip, notch/Dynamic Island/punch-hole, screen-edge back-swipe regions, rounded corners.**
- Why: System gestures win; the player quits the game instead of pressing the button.
- Check: Overlay safe-area insets on every screen in both landscape directions; no button or draggable begins inside them. Swipe-from-edge gameplay gestures tested on gesture-nav Android and iOS.
- AI failure: Bottom-anchored buttons with a fixed 20 px margin; left-edge drawer that fights Android back-swipe.
- Source: HIG game-controls ("keep buttons clear of safe areas, including the Home indicator and Dynamic Island") [V]; Android gesture-nav specifics [U].

**90. Anything requiring a path gesture, multi-touch, drag, long hold, rapid tapping, tilt or shake has a single-tap alternative.**
- Why: WCAG 2.5.1 (A), 2.5.7 (AA); XAG-107 mobile list.
- Check: For each gesture, name the single-tap equivalent (e.g. drag-to-equip also has tap-item then tap-slot).
- AI failure: Drag-and-drop-only inventory; pinch-only zoom.
- Source: WCAG 2.5.1 [V]; WCAG 2.5.7 [V]; XAG-107 [V]; GAG [V].

**91. Virtual controls: left side movement, right side camera/actions; floating stick appears where the thumb lands; controls are resizable/repositionable; icons depict the action, not "A/B/X".**
- Why: Apple game-controls guidance; XAG-107 asks for adjustable size, spacing and position plus presets.
- Check: HUD-layout editor or at least size/opacity/left-handed options exist.
- AI failure: Fixed-position stick with gamepad letters on touch buttons.
- Source: HIG game-controls [V]; XAG-107 [V].

**92. Mobile web/webview inputs use >= 16 px font to stop iOS zoom-on-focus; set `touch-action: manipulation` on controls.**
- Why: Auto-zoom breaks layout; double-tap zoom adds delay.
- Check: Focus each input on iOS Safari.
- AI failure: 14 px inputs.
- Source: VERCEL [V].

## L. Responsive / adaptive

**93. Respect safe areas using platform APIs (iOS safe area, Android cutout insets, `env(safe-area-inset-*)`, Unity `Screen.safeArea`); backgrounds bleed to the edges, interactive content and text stay inside.**
- Why: Notches, Dynamic Island, punch-holes, rounded corners, home indicator. Hard-coded margins break on the next device.
- Check: Run on device simulators with cutouts on each side; rotate both landscape ways; nothing clipped, no letterboxed background.
- AI failure: Fixed margins; or the whole canvas inset so the background shows black bars.
- Source: HIG layout + designing-for-games [V]; VERCEL [V].

**94. Test layouts at the extreme aspect ratios: 4:3 (iPad), 16:10 (Steam Deck 1280x800, tablets), 16:9, 19.5:9–21:9 (phones), 21:9 and 32:9 (ultrawide), and foldable inner displays (near-square). Anchor HUD to corners/edges; cap or centre HUD on ultrawide so corners are not at the periphery.**
- Why: Apple lists 16:10, 19.5:9 and 4:3 as ratios to support; Deck requires 1280x800 or 1280x720. Scaling a 16:9 layout stretches or crops on the others.
- Check: Screenshot every screen at 4:3, 16:10, 16:9, 20:9, 21:9, 32:9. No overlap, no clipped text, no stretched art; HUD width limited on 32:9 (HUD safe-zone slider).
- AI failure: Single reference resolution with "scale with screen size, match 0.5" and centre-anchored everything.
- Source: HIG designing-for-games [V]; DECK [V]; VERCEL (test ultra-wide) [V]; ultrawide/foldable specifics [U].

**95. TV: keep text and interactive elements inside the title-safe area, ~5% from each edge (Xbox UWP: 27 epx top/bottom, 48 epx sides at 960x540; tvOS: 60 pt top/bottom, 80 pt sides at 1920x1080); extend backgrounds and scrolling lists to the edge. Offer a safe-zone adjustment screen.**
- Why: Overscan still crops on some TVs.
- Check: Overlay a 90% rectangle; all text/buttons/focus rings inside; backgrounds fill outside it.
- AI failure: HUD elements 8 px from the screen edge on console.
- Source: UWP-TV [V]; HIG layout [V]. (Android TV page 404; its 5% figure is [U].)

**96. Minimum default text size by platform (XAG, body height in px): console 26 px @1080p (52 @4K); PC/VR 18 px @1080p (36 @4K); mobile/streaming 18 px @100 DPI scaling linearly (72 px @400 DPI). Apple: tvOS default 29 pt / min 23 pt; iOS default 17 pt / min 11 pt; macOS 13/10.**
- Why: Viewing distance. XAG adds that platform magnifiers are not an acceptable mitigation.
- Check: Screenshot at 1080p, measure ascender-to-descender height of the smallest text.
- AI failure: 12–14 px labels designed on a monitor and shipped to TV.
- Source: XAG-101 [V]; HIG accessibility [V]; UWP-TV (15 epx body / 12 epx minimum at 200% scale) [V].

**97. Steam Deck: no text below 9 px tall at 1280x800 (hard floor for Verified); target 12 px+; must be legible at 12 in / 30 cm. In practice follow the stricter XAG mobile/PC numbers.**
- Why: Deck Verified text-legibility requirement.
- Check: Render at 1280x800; measure the smallest glyph height in pixels (not font size).
- AI failure: PC UI at 1080p reference downscaled to 800p making 14 px text ~10 px.
- Source: DECK [V].

**98. Provide a text/UI scale option; text scales to 200% of the minimum without loss of content, without two-axis scrolling, with headers still distinct; icons/glyphs scale with it.**
- Why: XAG-101; WCAG 1.4.4 (AA); GAG "allow interfaces to be resized".
- Check: Set scale to max on the densest screen (inventory, settings): no clipping, no overlap, only one scroll direction.
- AI failure: Fixed-size text boxes with overflow hidden; scale option that only affects subtitles.
- Source: XAG-101 [V]; XAG-112 [V]; WCAG 1.4.4 [V]; GAG [V]; HIG (enlarge >= 200%) [V].

**99. Respect OS text-size / Dynamic Type on mobile where the UI is text-heavy; never clamp to a single size.**
- Why: Apple asks games to let players adjust type size; platform settings should seed game defaults (XAG reads platform settings for contrast, captions).
- Check: Set OS text size to largest; menus still usable.
- AI failure: Ignores OS setting entirely.
- Source: HIG designing-for-games [V]; XAG-102/104 (read platform settings) [V].

**100. Design for long strings: budget ~30–40% expansion over English (more for very short labels), allow wrapping or auto-shrink with a floor at the minimum text size, never truncate button labels; fonts cover every shipped language.**
- Why: German/Russian/Portuguese run long; CJK needs taller line boxes and full glyph coverage. XAG: fonts include complete character sets for all supported languages.
- Check: Pseudo-localise (e.g. +40% length, accented characters) and screenshot every screen; check CJK and Thai line heights.
- AI failure: Buttons sized to the English word; auto-size text shrinking to 6 px.
- Source: XAG-101 (complete character sets; line width <= 80 chars, 40 for CJK; line spacing >= 1.5) [V]; expansion percentages [U].

**101. RTL: mirror layout direction, navigation order, progress direction and directional icons; do not mirror media controls, clocks, numerals, or brand marks. Initial focus moves to top-right.**
- Why: Arabic/Hebrew readers scan right-to-left; Microsoft explicitly moves initial focus to top-right for RTL.
- Check: Run in an RTL locale: back arrow points right, lists start at right, d-pad left/right still match visual direction.
- AI failure: Text right-aligned but layout and nav order left-to-right.
- Source: UWP-PAD (initial focus top right for RTL) [V]; XAG-101 (alignment by language preference) [V]; mirroring exceptions [U].

**102. Support both orientations on mobile where the game allows it, and survive orientation change, split-screen/multi-window and resize without losing state or focus.**
- Why: WCAG 1.3.4 (AA); XAG-107 (mounted devices); GAG advanced. Apple: if both orientations are supported, menus must stay usable in each.
- Check: Rotate mid-dialog and mid-transition; enter split-screen; state, scroll position and focus persist.
- AI failure: Layout computed once in Start(); popup positions stale after rotation.
- Source: WCAG 1.3.4 [V]; XAG-107 [V]; HIG designing-for-games [V].

**103. 10-foot density: show roughly phone-level information density on TV, not desktop-level; interactive elements >= 32 epx at 200% scale (64 px @1080p); tvOS buttons 66 pt default / 56 pt minimum.**
- Why: Distance plus slow XY navigation.
- Check: Count focusable items per screen; measure button heights at 1080p.
- AI failure: Desktop settings table with 30 tiny rows on console.
- Source: UWP-TV [V]; HIG accessibility [V].

**104. On TV/console avoid tooltips and nested focusable elements inside focusable rows; move secondary actions to a context menu (Menu button) or face-button shortcuts.**
- Why: Tooltips on focus are distracting; nested focus is awkward with XY navigation.
- Check: No row contains more than one focus stop unless navigation inside it is explicit.
- AI failure: List rows with three small inline buttons.
- Source: UWP-TV [V].

## M. Game accessibility standards

**105. Contrast: standard text and gameplay-critical UI >= 4.5:1; large text >= 3:1 (large = 52 px console / 36 px PC at 1080p); inactive text >= 3:1; placeholder/input text >= 4.5:1; high-contrast mode >= 7:1. Measure against the lowest-contrast part of the background.**
- Why: XAG-102. HUD text sits on unpredictable backgrounds, so add an outline, shadow or backing plate.
- Check: Sample text over the brightest and darkest gameplay scenes; ratio holds in both.
- AI failure: White HUD text with no outline over a bright sky; grey placeholder at 2:1.
- Source: XAG-102 [V]; WCAG 1.4.11 (3:1 non-text) [V].

**106. No text baked into images (logos excepted).**
- Why: Cannot be scaled, recoloured, localised or narrated.
- Check: Grep sprites for baked labels.
- AI failure: Generated button art with text in the texture.
- Source: XAG-102 [V].

**107. Colour-blind support: first remove colour-only coding; then let players pick colours for key categories (enemy/ally/rarity), via presets or free choice. Full-screen filters are a weak fallback.**
- Why: XAG-103: if colour is the primary channel, the player should be able to configure those colours, "ideally free choice". Presets named deuteranopia/protanopia/tritanopia are common but XAG treats per-element colour choice as the goal.
- Check: Simulate deuteranopia/protanopia/tritanopia (Color Oracle); all categories still distinguishable by shape/icon. Colour options preview in-context.
- AI failure: A "colour-blind mode" toggle that applies a post-process filter and changes nothing structural.
- Source: XAG-103 [V]; XAG-102 [V]; "filters are weak" is [U] (community consensus, not in fetched text).

**108. Subtitles: on by default or offered before the first audio; <= 40 characters per line, <= 2 lines (3 exceptionally); mixed case; sans-serif option; speaker name on each change of speaker; size at least the platform text minimum and scalable to 200%; optional solid background with 0–100% opacity; placed so they never cover key UI; live preview in settings.**
- Why: XAG-104. GAG is stricter on size: no smaller than 46 px @1080p.
- Check: Each bullet is a setting or a measurable property. First cutscene has subtitles without visiting settings.
- AI failure: Small white un-backed text, off by default, no speaker labels, 80-character lines.
- Source: XAG-104 [V]; GAG subtitles page (46 px @1080p, 40 chars, 2 lines) [V].

**109. Captions for important non-speech sounds, with direction indicators for off-screen sources; subtitle categories toggleable separately.**
- Why: XAG-104.
- Check: Mute the game; can you still tell where the off-screen threat is?
- AI failure: Dialogue-only subtitles.
- Source: XAG-104 [V]; GAG [V].

**110. Full control remapping in-game (including stick axis inversion per stick and Esc on PC), remap by action, and prompts reflect the mapping.**
- Why: XAG-107; GAG basic.
- Check: Remap every action incl. menu confirm/back; conflicts are reported, not silently overwritten; a "restore defaults" exists.
- AI failure: Hard-coded KeyCode checks in UI scripts.
- Source: XAG-107 [V]; GAG [V].

**111. Every hold has a toggle alternative; no required simultaneous presses or rapid mashing in UI; UI operable with single non-simultaneous presses; analog sensitivity adjustable by at least +/-50%.**
- Why: XAG-107; GAG intermediate.
- Check: Options: hold/toggle for sprint/aim/etc.; QTE alternative; slider adjustable with single presses (no hold-A-while-moving).
- AI failure: "Hold to skip" as the only way to skip; chorded shortcuts as the only path.
- Source: XAG-107 [V]; GAG [V].

**112. Non-gameplay time limits (auto-dismissing tutorials, toasts with actions, idle timeouts, respawn countdowns) are avoidable: disable, extend to >= 10x default, or warn with >= 20 s to extend by a simple press. Dialogue/tutorial text advances on input.**
- Why: XAG-116; WCAG 2.2.1 (A).
- Check: List every timer outside core gameplay; each has an option. Notification duration is a setting.
- AI failure: Tutorial tooltip that fades after 3 s; toast containing the only "Undo".
- Source: XAG-116 [V]; WCAG 2.2.1 [V]; GAG [V].

**113. Accessibility settings are reachable on first launch before any content that needs them, and the path to them is itself accessible.**
- Why: XAG-112: prompt on first screen, or meet all XAGs by default.
- Check: Fresh install: can a player enable subtitles, large text, and remap before the first cutscene/tutorial?
- AI failure: Settings only reachable after an unskippable intro.
- Source: XAG-112 [V]; XAG-104 [V].

**114. UI copy for controls/settings at lower-secondary reading level; game-specific terms have a glossary/inline help; each setting has a one-line description.**
- Why: XAG-114.
- Check: Each option has helper text on focus.
- AI failure: Unexplained jargon toggles ("TAA", "Aim slowdown curve").
- Source: XAG-114 [V].

**115. Text blocks: line length <= 80 characters (40 CJK), line spacing >= 1.5, paragraph spacing >= 2x line spacing, sentence case for sentences, left/right-aligned per language (not centred or justified) for multi-line text.**
- Why: XAG-101 defaults when players cannot configure spacing.
- Check: Measure the longest description panel.
- AI failure: Centred all-caps multi-line descriptions at 1.1 line height.
- Source: XAG-101 [V].

---

## Contested or surprising points

1. **Hold-to-confirm.** Game convention uses hold as the destructive-action guard; XAG-115 says explicitly not to require button holds for destructive confirmation and to provide alternatives. Resolution used here: hold may be the default, but a press-based alternative must exist.
2. **Ease-in for exits.** NNG recommends ease-out for entrances and ease-in for exits; Emil Kowalski recommends ease-out for both and avoiding ease-in in UI because it delays the visible response. For input-triggered exits in games, ease-out (or a very short ease-in <= 150 ms) is the safer rule.
3. **Pre-disabled submit buttons.** Vercel's guidelines say do not pre-disable; let the user submit and show errors. Conventional form design (and most AI output) disables until valid. In games, a disabled "Buy" with a visible reason ("Need 40 more gold") is usually better than an enabled one that errors, so the real rule is "never disabled without a visible reason".
4. **Loading thresholds.** NNG: no indicator under 1 s. Vercel: delay 150–300 ms then hold 300–500 ms. These are compatible; Vercel's is the implementable version.
5. **Touch target sizes diverge widely.** WCAG AA floor 24 px; Apple 44 pt (~7 mm); Material 48 dp (~9 mm); XAG game controls 15 mm phone / 24 mm tablet. XAG's figure is roughly double Apple's and is the right one for eyes-off gameplay buttons.
6. **Subtitle size.** XAG ties subtitles to the general minimum (26 px console @1080p) but "encourages larger"; GAG says no smaller than 46 px @1080p.
7. **Steam Deck minimum (9 px @800p) is far below XAG's.** Passing Deck Verified does not mean text is comfortably readable; Valve itself recommends 12 px.
8. **XAG-113 links to "WCAG 2.4.11 Focus Appearance (Minimum)"**, a criterion that does not exist under that number in final WCAG 2.2: 2.4.11 is Focus Not Obscured (AA), and Focus Appearance became 2.4.13 at AAA. XAG-113 itself gives no numeric focus-ring spec; the 2 px / 3:1 numbers come from WCAG 2.4.13.
9. **XAG keeps disabled text at 3:1**, whereas WCAG exempts inactive components from contrast entirely.
10. **Wrap-around is not all-or-nothing.** XAG-112: linear menus should loop, 2D grids should not.
11. **Activation on release vs responsiveness.** XAG/WCAG require up-event activation for pointer UI (with an "essential" exemption for things like fire buttons); press *feedback* must still be on down.
12. **Input cool-down vs buffering.** GAG lists a 0.5 s post-acceptance delay between inputs as an advanced motor-accessibility option; as a default it would violate responsiveness rules. It should be an opt-in setting.
13. **Colour-blind "filter" modes.** XAG's actual requirement is no colour-only information plus configurable colours; named-deficiency presets are shown as examples but a post-process filter alone does not satisfy the guideline.
14. **Xbox UWP defaults to mouse (cursor) mode** for apps and Microsoft's own docs tell developers to turn it off.

## Could not verify this session

- Material 3 motion tokens (m3.material.io is JS-rendered). Commonly cited values, unverified: durations short 50–200 ms, medium 250–400 ms, long 450–600 ms, extra-long 700–1000 ms; emphasized-decelerate cubic-bezier(0.05, 0.7, 0.1, 1), emphasized-accelerate cubic-bezier(0.3, 0, 0.8, 0.15), standard cubic-bezier(0.2, 0, 0, 1).
- "Juice it or lose it" and "The Art of Screenshake" (video only; content cited from memory).
- Android TV overscan page (404); Android gesture-navigation exclusion specifics.
- Console confirm/cancel layout facts (Nintendo vs Xbox vs PlayStation regional history): platform requirement documents are under NDA.
- Unity Input System device-switch APIs (`PlayerInput.onControlsChanged`, `InputSystem.onActionChange`): not fetched.
- WAI-ARIA dialog focus-restoration pattern: not fetched.
- WCAG 2.5.5 (44 px AAA), 2.2.2, 3.2.1, 3.3.x, 4.1.3 normative text: page truncated before those sections.
- All numbers explicitly marked [U] inline (stagger, tooltip delay, hold duration, repeat rates, buffer window, roll-up duration, overshoot, text expansion).

## Source URLs

- XAG index: https://learn.microsoft.com/en-us/gaming/accessibility/guidelines
- XAG-101 Text display: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101
- XAG-102 Contrast: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102
- XAG-103 Additional channels: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103
- XAG-104 Subtitles and captions: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104
- XAG-107 Input: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107
- XAG-110 Haptic feedback: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/110
- XAG-112 UI navigation: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/112
- XAG-113 UI focus handling: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/113
- XAG-114 UI context: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/114
- XAG-115 Error messages and destructive actions: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/115
- XAG-116 Time limits: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/116
- XAG-117 Visual distractions and motion: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117
- XAG-118 Photosensitivity: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WCAG 2.5.8 understanding: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html
- WCAG 2.4.13 understanding: https://www.w3.org/WAI/WCAG22/Understanding/focus-appearance.html
- WCAG 2.4.11 understanding: https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html
- GAG full list: https://gameaccessibilityguidelines.com/full-list/
- GAG subtitles presentation: https://gameaccessibilityguidelines.com/if-any-subtitles-captions-are-used-present-them-in-a-clear-easy-to-read-way/
- DECK compatibility requirements: https://partner.steamgames.com/doc/steamdeck/compat
- Steam Input best practices: https://partner.steamgames.com/doc/features/steam_controller/steam_input_gamepad_emulation_bestpractices
- HIG designing for games: https://developer.apple.com/design/human-interface-guidelines/designing-for-games
- HIG game controls: https://developer.apple.com/design/human-interface-guidelines/game-controls
- HIG accessibility: https://developer.apple.com/design/human-interface-guidelines/accessibility
- HIG layout: https://developer.apple.com/design/human-interface-guidelines/layout
- Android accessibility touch target size: https://support.google.com/accessibility/android/answer/7101858
- UWP-TV Designing for Xbox and TV: https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv
- UWP-PAD Gamepad and remote control interactions: https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions
- UGUI navigation options: https://docs.unity3d.com/Packages/com.unity.ugui@2.0/manual/script-SelectableNavigation.html
- VERCEL Web Interface Guidelines: https://vercel.com/design/guidelines
- EMIL 7 practical animation tips: https://emilkowal.ski/ui/7-practical-animation-tips
- EMIL great animations: https://emilkowal.ski/ui/great-animations
- NNG response time limits: https://www.nngroup.com/articles/response-times-3-important-limits/
- NNG animation duration: https://www.nngroup.com/articles/animation-duration/
- NNG empty states: https://www.nngroup.com/articles/empty-state-interface-design/
- NNG skeleton screens: https://www.nngroup.com/articles/skeleton-screens/
- Material 3 motion (not fetched): https://m3.material.io/styles/motion/easing-and-duration/tokens-specs
- "Juice it or lose it" (not fetched): https://www.youtube.com/watch?v=Fy0aCDmgnxg
- "The Art of Screenshake" (not fetched): https://www.youtube.com/watch?v=AJdEqssNZ-U
