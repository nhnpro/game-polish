# States

Element states (default, hover, pressed, focused, selected, disabled, loading, result) and screen states (loading, empty, partial, error, offline, too much data).
Contrast of disabled text: see colour-contrast. Press timing on touch: see touch-responsive. Focus indicator: see focus-navigation.

## Contents

- §1 Every interactive element has every state that applies to it
- §2 Focused, selected and pressed are three different looks
- §3 State is never shown by colour alone
- §4 A disabled control says why and what unlocks it
- §5 Disabled-but-informative items stay focusable
- §6 Do not disable a confirm button without a visible reason
- §7 A loading button keeps its label and width
- §8 Every action that can fail ends in a visible result
- §9 Design every screen state before the ideal one
- §10 Three kinds of empty, each with its own next action
- §11 Never show the empty message while loading
- §12 Match the loading indicator to the wait
- §13 Delay the loading indicator, then hold it
- §14 Skeletons mirror the final layout
- §15 Errors say what, why and how to fix, with a recovery action
- §16 Partial data renders what arrived
- §17 Offline is a designed state
- §18 Too much data is a designed state
- §19 Design for zero, maximum-length and overflow values
- §20 The screen does not change without the player
- §21 Sentences about the player's state are built from the state
- §22 A recap shows the same state as the screen behind it
- §23 Progress items show each state as a different control

## §1 Every interactive element has every state that applies to it
**Rule:** For every type of interactive element, define a visibly different look for each state that applies to it on the declared input devices — from default, hover, pressed, focused, selected, disabled and loading — and name each state left out with its reason (no hover on touch-only builds, no selected state on a one-shot button).
**Why:** Each state answers a different question (can I act, am I acting, is it chosen, did it work). A control with only default and hover gives a controller or touch player nothing: focus is invisible and presses feel dead.
**Check:** List every button, tab, slot, toggle and list-row type; for each, find the style values for all 7 states and confirm no two are identical (most often the focused/selected colour equals the default colour). On screen: step through each state and screenshot it.
**Wrong → Right:** A button style with 2 states (default, hover), focused colour equal to default colour → the same button with 7 distinct states, each reachable in a debug view.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113

## §2 Focused, selected and pressed are three different looks
**Rule:** Give "focused" (where input goes), "selected" (persistent choice) and "pressed" (momentary) three separate visual treatments that can appear on different items at the same time.
**Why:** On a tab bar the active tab and the focused tab are often different items. With one shared "highlight" style the player cannot tell which tab is open and which one the next press will act on.
**Check:** Confirm the three states use different properties (for example ring for focus, fill or marker for selected, scale or darken for pressed), not one shared style. On screen: put focus on a non-active tab and take a greyscale screenshot; both the active tab and the focused tab must be identifiable.
**Wrong → Right:** 1 highlight style reused for hover, focus and selected → 3 treatments: focus ring, selected fill plus marker, pressed scale-down.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/113 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §3 State is never shown by colour alone
**Rule:** Add a second signifier (shape, icon, text, weight, size or pattern) to every state or category that is expressed through colour.
**Why:** Colour-vision deficiency, poor TVs and sunlight remove colour differences; the player then cannot tell error from success, locked from unlocked, or one rarity or team from another.
**Check:** For each state and category, name its non-colour signifier in the style data. On screen: desaturate a screenshot; selected, error, disabled, rarity tier and team must all still be identifiable.
**Wrong → Right:** Red text for error, green for success, grey for disabled, 0 icons or labels → error has an icon and message, success has a tick, disabled has a lock icon and a reason line.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://gameaccessibilityguidelines.com/full-list/

## §4 A disabled control says why and what unlocks it
**Rule:** Show, inline or on focus/hover, the reason a control is disabled and the condition that enables it, plus a non-dimming marker such as a lock icon or label.
**Why:** A silently greyed button is a dead end: the player presses it, nothing happens, and they do not know whether the game is broken or what to do next.
**Check:** For every place a control is set non-interactive, find the reason string and the marker that go with it. On screen: every disabled control shows text such as "Requires level 12" or "Not enough gold: 40/100". In a greyscale screenshot, a disabled button cannot be mistaken for a secondary or quiet button: dimming alone is not a disabled state.
**Wrong → Right:** Control set non-interactive at 50% opacity with no text → dimmed control with a lock icon and "Not enough gold: 40/100" under the label.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §5 Disabled-but-informative items stay focusable
**Rule:** Keep locked or unavailable items in the controller navigation path so the reason can be read; pressing confirm on them gives a "denied" response instead of activating.
**Why:** If focus skips locked items, controller players can never read the unlock condition that mouse players get on hover.
**Check:** Confirm disabled items are not removed from the navigation graph and that confirm on them triggers a denied sound or shake. On screen: move focus onto a locked item with the d-pad; the reason appears, and confirm is answered, not silent.
**Wrong → Right:** Locked shop item skipped by d-pad navigation → locked item takes focus, shows "bundle only", and confirm plays a denied sound.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §6 Do not disable a confirm button without a visible reason
**Rule:** Either show next to a disabled confirm button exactly what is missing, or leave it enabled and on press show what is wrong and move focus to the first problem; disable silently only while a request is in flight.
**Why:** A confirm button greyed "until valid" hides which input is wrong. Sources disagree on the fix (one says never pre-disable; game practice prefers a disabled "Buy" with the shortfall shown), so the safe rule is that the reason is always visible.
**Check:** For each confirm/submit/buy button, find either a reason string bound to its disabled state or a validation path that runs on press. On screen: press confirm with invalid input; the error appears beside the offending field and focus lands on it.
**Wrong → Right:** "Buy" greyed with no text when the player cannot afford the item → "Buy" greyed with "Need 40 more gold" beside it.
**Source:** https://vercel.com/design/guidelines

## §7 A loading button keeps its label and width
**Rule:** While a button's action is in flight, keep its label and width, add a spinner beside the label, and ignore further presses.
**Why:** Swapping the label for a spinner loses the context of what is happening and makes the button shrink, which shifts the layout around it.
**Check:** Confirm the loading state adds an indicator without replacing the label and that the button's width is fixed across states. On screen: trigger the action on a slow connection; width is unchanged, the label is readable, a second press does nothing.
**Wrong → Right:** "Claim reward" replaced by a spinner, button narrows → "Claim reward" plus a spinner beside it, same width, presses ignored until the result.
**Source:** https://vercel.com/design/guidelines

## §8 Every action that can fail ends in a visible result
**Rule:** Apply cheap, reversible, likely-to-succeed actions (equip, favourite, toggle) immediately, and on failure revert visibly with an error and a retry; never apply purchases or irreversible actions before they are confirmed.
**Why:** Immediate application removes perceived lag, but a silent rollback is worse than a spinner: the player believes the item is equipped and it is not.
**Check:** For each action applied before the server answers, find its failure path: revert plus error message plus retry. On screen: force a failure; the control returns to its previous state and an error with retry is shown.
**Wrong → Right:** Favourite toggles on, the request fails, the icon silently toggles off later → favourite toggles on, the request fails, the icon reverts and "Could not save. Retry" appears beside it.
**Source:** https://vercel.com/design/guidelines

## §9 Design every screen state before the ideal one
**Rule:** For each data-backed screen or panel, build loading, empty, partial, error, offline, ideal and too-much-data states, and make each one forceable from a debug control.
**Why:** The populated state is the least common one on first launch. Without the others the player sees a blank panel and assumes the game is broken.
**Check:** For each list, grid and panel, find a code path and layout for all 7 states and a debug switch for each. On screen: force each state in turn; none is a blank panel.
**Wrong → Right:** Inventory screen with 1 state (populated); an empty inventory renders as a blank panel → 7 states, each selectable from a debug menu.
**Source:** https://vercel.com/design/guidelines ; https://www.nngroup.com/articles/empty-state-interface-design/ ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §10 Three kinds of empty, each with its own next action
**Rule:** Give first-use empty, no-results empty and failed-to-load empty different copy, each made of a status sentence, a line saying what the area is for or why it is empty, and one button that fixes it.
**Why:** The same blank panel has three causes with three different fixes (create, clear the filter, retry). A generic "No items" leaves the player guessing which one applies.
**Check:** Find 3 separate empty variants per list, each with a status line, an explanation and exactly 1 action. On screen: trigger each cause and confirm the button resolves it.
**Wrong → Right:** "No items" for all 3 causes, 0 buttons → first use: "No friends yet" plus "Add friend"; no results: "No matches for this filter" plus "Clear filter"; load failure: "Could not load friends" plus "Retry".
**Source:** https://www.nngroup.com/articles/empty-state-interface-design/

## §11 Never show the empty message while loading
**Rule:** Decide between "empty" and "populated" only after the fetch has completed; until then show the loading state.
**Why:** "No records" flashing during a load tells the player their data is gone; some leave before the content arrives.
**Check:** Find where the empty state is shown; the condition must include "load finished", not only "item count is 0". On screen: throttle the network; the empty copy never appears before the data.
**Wrong → Right:** Empty state shown when count is 0, evaluated before the fetch returns → empty state shown only when the fetch has completed and count is 0.
**Source:** https://www.nngroup.com/articles/empty-state-interface-design/

## §12 Match the loading indicator to the wait
**Rule:** Show nothing under 0.1 s, no indicator (or a delayed one) from 0.1 to 1 s, a spinner or skeleton from 1 to 10 s, and determinate progress with an estimate and a cancel above 10 s.
**Why:** 0.1 s feels instantaneous, 1 s keeps the flow of thought, 10 s is the attention limit. A spinner on a 50 ms operation is noise; an endless spinner on a long download looks frozen.
**Check:** Measure the median and 95th-percentile time of each async operation and compare the indicator type to the bucket; anything over 10 s must have percent or steps and a way out. On screen: time each wait and note what is shown.
**Wrong → Right:** The same indeterminate spinner on a 50 ms operation and on a 40 s download → nothing on the 50 ms operation; a percent bar with time estimate and "Cancel" on the 40 s download.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/ ; https://www.nngroup.com/articles/skeleton-screens/

## §13 Delay the loading indicator, then hold it
**Rule:** Wait 150–300 ms before showing a spinner or skeleton, and once shown keep it visible for at least 300–500 ms.
**Why:** An indicator that appears for 80 ms reads as a glitch or flicker, not as loading.
**Check:** Find the show delay and minimum display time on every loading indicator; flag any toggled directly on request start and end. On screen: with a fast response no indicator appears; with a 350 ms response the indicator does not blink for a single frame.
**Wrong → Right:** Spinner shown at request start and hidden at request end, visible for 80 ms → spinner shown only after 150–300 ms and then held for at least 300–500 ms.
**Source:** https://vercel.com/design/guidelines

## §14 Skeletons mirror the final layout
**Rule:** Use a skeleton only for whole-screen loads and make its blocks match the loaded layout's positions and sizes; use a spinner for a single module and a progress bar for downloads, uploads and long jobs.
**Why:** A skeleton that does not match makes the layout jump when content arrives and tells the player nothing; a frame-only skeleton is no better than a spinner.
**Check:** Compare skeleton block rectangles to the loaded element rectangles; confirm no skeleton is used for a file operation. On screen: overlay the skeleton screenshot on the loaded screenshot; the blocks align.
**Wrong → Right:** 3 generic grey bars for every screen → skeleton with the same card grid, avatar circle and text-line positions as the loaded screen.
**Source:** https://www.nngroup.com/articles/skeleton-screens/ ; https://vercel.com/design/guidelines

## §15 Errors say what, why and how to fix, with a recovery action
**Rule:** Write every error as what happened, why, and how to fix it; place it where the problem occurred, style it apart from other text, and attach a recovery action (retry, back or edit).
**Why:** "Something went wrong" with only an OK button leaves the player stuck; raw exception text or a toast that vanishes is no better.
**Check:** For each error string, confirm it contains a cause and is paired with an action button; inline errors sit beside their field and focus moves to the first error. On screen: force each error and confirm one press starts the recovery.
**Wrong → Right:** "Something went wrong." plus "OK" → "Could not reach the server, so your purchase was not made. Check your connection." plus "Retry" and "Back".
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115 ; https://vercel.com/design/guidelines

## §16 Partial data renders what arrived
**Rule:** When part of a screen's data is late or fails, show the parts that loaded and give the missing module its own loading or error state with its own retry.
**Why:** Blocking or failing the whole screen because one module is missing hides content the player could already use, and a full-screen error does not show where the problem is.
**Check:** Confirm each independently fetched module has its own loading and error handling, and that one module failing does not replace the whole screen. On screen: fail one module's request; the rest of the screen stays usable and the failed module shows an error and retry in place.
**Wrong → Right:** Profile screen replaced by a full-screen error because 1 of its modules (the leaderboard rank) failed → profile shown, the rank module alone shows "Could not load rank" plus "Retry".
**Source:** https://www.nngroup.com/articles/skeleton-screens/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115

## §17 Offline is a designed state
**Rule:** When the connection drops, say what still works, explicitly queue or block each networked action, and recover automatically when the connection returns.
**Why:** Mobile and handheld games lose connection constantly. Without this state the player gets an infinite spinner or a purchase button that does nothing.
**Check:** For each networked screen, find the offline branch: a status message, a defined behaviour per action (queued or blocked with a reason), and a reconnect handler. On screen: turn on airplane mode on every networked screen; no infinite spinner, no silent failure; turn it off and the screen recovers without a restart.
**Wrong → Right:** Shop offline shows a spinner forever → shop offline shows "You are offline. Purchases are unavailable; owned items still work", buy buttons disabled with that reason, and the shop reloads on reconnect.
**Source:** General practice, no primary source in the research (unverified)

## §18 Too much data is a designed state
**Rule:** For lists that can grow large, create only the visible rows, provide sort, filter or search, and give controller players page-jump inputs on the triggers and bumpers.
**Why:** A 50-item list takes 51 d-pad presses to get past, and creating every row at once drops the frame rate.
**Check:** Confirm long lists reuse a small pool of row objects and that sort/filter and page inputs exist. On screen: load 1,000 items; frame time holds, and a controller player can reach item 500 and the buttons after the list in a few presses.
**Wrong → Right:** 500 rows created at once, no paging → a small reused pool of rows, sort and filter, triggers page up/down.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/input/gamepad-and-remote-interactions ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://vercel.com/design/guidelines

## §19 Design for zero, maximum-length and overflow values
**Rule:** Test every label, counter and container with zero, with the longest allowed content and with a value larger than expected, as well as with average content.
**Why:** Layouts built around the average case clip, overlap or overflow the first time a player has a long name or a very large balance.
**Check:** For each text or number field, find its maximum length or value and what the layout does at that limit. On screen: fill fields with short, average and very long content and with 0; nothing clips or overlaps.
**Wrong → Right:** Currency counter laid out for 1,250 that overflows its plate at 10,000,000 → counter tested at 0, 1,250 and 10,000,000 with a defined behaviour at each.
**Source:** https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c ; https://vercel.com/design/guidelines

## §20 The screen does not change without the player
**Rule:** Do not change screen or context unless the player initiated it; where a change must happen on its own (load finished, lobby started), show a visible notice first.
**Why:** Unprompted screen changes disorient the player mid-read and break screen readers.
**Check:** Search for timers that advance or close screens; each must be removed, player-controlled or preceded by a notice. On screen: wait on every reward, tutorial and results screen; none advances while the player may be reading.
**Wrong → Right:** Reward screen that auto-advances on a timer → reward screen that stays until the player presses continue.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §21 Sentences about the player's state are built from the state
**Rule:** Any line that states what the player has, owes or has left ("your boosters are still in the bag", "3 lives left", "you can afford this") is generated from current values, has wording for zero, one and many, and is never fixed copy.
**Why:** Fixed copy is true for the case the writer imagined and false at the edges, usually zero. A screen that tells the player something false about their own inventory makes them distrust every other number on it.
**Check:** List every sentence that mentions the player's items, currency, lives, moves or progress. Set each underlying value to 0, 1 and many, open the screen, and read the sentence; each reads true.
**Wrong → Right:** An out-of-moves screen that always says "Your boosters are still in the bag" while the bag is empty → "You have 2 boosters left: try a Shuffle" when there are some, and "Boosters are in the shop" when there are none.
**Source:** No source located in the research (convention, unverified)

## §22 A recap shows the same state as the screen behind it
**Rule:** A popup or summary that recaps progress (goals met, score, stars, items) reads the same values the HUD or screen behind it shows at that moment, and the HUD is updated to its final values before the recap opens.
**Why:** When a result popup ticks a goal that the HUD behind it still counts as unfinished, the player cannot tell which is true. This was found in a published level-complete design.
**Check:** Finish a level with a goal completed by the final move. Freeze the frame when the result opens: every value the recap shows matches the HUD behind it (goal counts at zero, final score, final moves).
**Wrong → Right:** Result popup ticks the balloon goal while the dimmed HUD behind it still reads "8" balloons → the HUD shows 0 and its own tick before the popup opens.
**Source:** https://www.behance.net/gallery/252711573/Level-Completed-Pop-up-Leaderboard-Gameplay-UI (observed defect; convention unverified)

## §23 Progress items show each state as a different control
**Rule:** A task, quest, achievement or pass reward has distinct controls per state: in progress (a "Go" action or plain progress), ready to claim (a claim button, the loudest state), and collected (a tick, no button, dimmed). Ready-to-claim items sort to the top of a list.
**Why:** A tint change alone is easy to miss and fails without colour. A claimable reward buried mid-list is the one thing the player came to this screen for.
**Check:** Set one item to each state: each shows a different control or mark, not only a different colour; the claimable one appears first; the collected one is dimmed and has no button.
**Wrong → Right:** Four task rows that differ only by a green or grey bar, with the claimable one third in the list → "Go" on unfinished rows, a green "Claim" on the finished row at the top, a tick on the collected row.
**Source:** https://www.behance.net/gallery/255154601/Spinner-Evolution-Game-UI-Component-System (observed); https://www.behance.net/gallery/242385587/Cosmic-Seasonal-Pass-Mobile-Game-UI-Design (observed); convention unverified
