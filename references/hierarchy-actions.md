# Hierarchy and actions

Visual hierarchy of actions (one primary, button levels, squint test) and action safety (destructive actions, confirm vs undo, hold-to-confirm, double activation, button order).
Default focus on Cancel in destructive dialogs: see focus-navigation. Loading and disabled looks: see states.

## Contents

- §1 One primary action per view
- §2 Three button levels, told apart by fill
- §3 Destructive actions are not primary on the page
- §4 Destructive and safe actions are spatially separated
- §5 Every destructive or irreversible action has confirm or undo
- §6 Undo for cheap actions, confirm for irreversible ones
- §7 Confirm copy names the object and the consequence
- §8 Hold-to-confirm always has a press alternative
- §9 An action cannot be submitted twice
- §10 The press that opens a screen does not activate it
- §11 Confirm and cancel sit in the same order everywhere
- §12 Squint test: the most important thing is seen first
- §13 Build hierarchy with weight and colour before size
- §14 Labels are quieter than their values
- §15 A heading and its subtitle do not repeat each other
- §16 Unsaved changes are guarded and settings can be reset
- §17 The only undo is never inside something that expires
- §18 A level-start screen shows the goal first
- §19 A popup that opens on its own ignores carried-over input

## §1 One primary action per view
**Rule:** Style exactly one action per screen, and one per modal or panel, as primary; make every other action visibly secondary or tertiary.
**Why:** Several equally loud buttons force the player to read and decide every time; on a controller the primary action is also the natural default focus, so it must be unambiguous.
**Check:** Count primary-styled buttons per screen and per modal; the count is 1. Three or more buttons sharing one style is a failure. On screen: blur the screenshot; exactly one button stands out.
In a list where every row has the same action (Buy, Claim, Go), the row action uses a secondary style. At most one row, the most relevant one such as the first claimable reward, may use the primary style, and then the screen has no other primary.
**Wrong → Right:** 3 filled accent buttons in a row → 1 filled button, 1 outlined, 1 text-only. A shop with six green Buy buttons → Buy in the secondary style, with the green primary saved for the one act-now action.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §2 Three button levels, told apart by fill
**Rule:** Use three button levels distinguished by fill, not only by colour: primary (solid, high contrast), secondary (outline or low-contrast fill), tertiary (text only), and assign levels by action importance.
**Why:** Levels that differ only in hue collapse in greyscale and for colour-blind players, so every button looks equally important.
**Check:** Read the button styles: 3 levels exist and differ in fill treatment. On screen: in a greyscale screenshot each level is still distinguishable.
**Wrong → Right:** 3 solid buttons in blue, green and grey → solid, outline and text-only buttons.
**Source:** Practitioner convention, source not fetched in the research (unverified)

## §3 Destructive actions are not primary on the page
**Rule:** Style a destructive action as secondary or tertiary where it sits among other actions, and reserve the bold red treatment for the confirmation step, where destruction is the primary action.
**Why:** A large red "Delete" at the same weight as the main action competes with it for attention and invites a mis-press.
**Check:** On every screen, confirm no destructive button has primary weight next to the main action; in the confirmation dialog the destructive button may be primary. On screen: blur the screen; the destructive action is not the most visible button.
**Wrong → Right:** Red "Delete" at the same size as "Save" → "Delete" as a text-only button; bold red appears only on the "Delete save" confirm dialog.
**Source:** Practitioner convention, source not fetched in the research (unverified)

## §4 Destructive and safe actions are spatially separated
**Rule:** Do not place a destructive action directly adjacent to the main safe action at equal size.
**Why:** Adjacent equal-size buttons turn a small aiming error or a one-step focus slip into data loss.
**Check:** Read the layout: the destructive button is in a different group, row or side from the primary action. On screen: the two are visibly apart.
**Wrong → Right:** "Delete" and "Save" side by side at the same size → "Save" in the action row, "Delete" apart from it at lower weight.
**Source:** Practitioner convention, source not fetched in the research (unverified)

## §5 Every destructive or irreversible action has confirm or undo
**Rule:** Guard every destructive or irreversible action (delete save, sell rare item, spend premium currency, overwrite, dismantle) with a review-and-confirm step or an undo.
**Why:** One accidental press must not cost the player hours of progress or real money.
**Check:** List every destructive action in the game; each maps to a confirm dialog or an undo path. On screen: trigger each one and confirm nothing permanent happens on the first press.
**Wrong → Right:** "Sell" removes a rare item on one press → "Sell" opens a confirm dialog, or the sale can be undone.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115 ; https://vercel.com/design/guidelines

## §6 Undo for cheap actions, confirm for irreversible ones
**Rule:** Use undo for cheap or reversible actions and reserve confirmation dialogs for irreversible ones; do not put a dialog on trivial actions.
**Why:** Confirm dialogs on everything train players to mash through them, so the one dialog that matters is dismissed without being read.
**Check:** List every confirmation dialog and classify its action as reversible or irreversible; dialogs on reversible actions are replaced by undo. On screen: routine actions complete in one press.
**Wrong → Right:** "Are you sure?" on unequipping an item → unequip happens at once and can be reversed; the dialog is kept for "Delete save".
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115 ; https://vercel.com/design/guidelines

## §7 Confirm copy names the object and the consequence
**Rule:** Write each destructive confirmation so the title names the object and the consequence and the button names the action; never use a bare "Are you sure?" with Yes/No.
**Why:** Generic copy looks the same for every dialog, so the player cannot tell from the text what they are about to lose.
**Check:** Read every confirm dialog's strings: the object, the consequence and a verb-labelled button are present. On screen: the dialog can be understood without remembering the previous screen.
**Wrong → Right:** "Are you sure?" with "Yes" / "No" → "Delete save 'Slot 2 – 14h'? This cannot be undone." with "Delete save" / "Cancel".
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115

## §8 Hold-to-confirm always has a press alternative
**Rule:** If a destructive action uses hold-to-confirm, show fill progress, cancel on release, keep the hold short (about 0.5–1.5 s (convention, unverified)), and provide a press-based alternative through a setting or a second dialog.
**Why:** Hold guards against accidental presses, but some players cannot hold a button. This is contested: game convention uses hold as the guard, while the Xbox guideline says not to require button holds to confirm destructive actions and to provide alternatives; the safe option is hold by default with a press alternative.
**Check:** For every hold interaction, find the progress indicator, the release-cancels path and the alternative (a "hold actions become presses" option or a confirm dialog). On screen: enable the alternative and complete the action without holding.
**Wrong → Right:** Hold-to-delete with no progress indicator and no alternative → hold with a radial fill that cancels on release, plus a setting that replaces holds with press and confirm.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://gameaccessibilityguidelines.com/full-list/ (hold duration unverified)

## §9 An action cannot be submitted twice
**Rule:** Ignore repeat activations while a request is in flight, and make the server call idempotent.
**Why:** A double tap on a slow purchase buys twice.
**Check:** Find the in-flight guard on every button that starts a request, and an idempotency key on purchase and spend calls; do not rely on a popup covering the button soon enough. On screen: press the button 10 times rapidly on a throttled connection; exactly 1 request is sent.
**Wrong → Right:** 10 rapid presses on "Buy" send 10 requests → 10 rapid presses send 1 request.
**Source:** https://vercel.com/design/guidelines

## §10 The press that opens a screen does not activate it
**Rule:** Consume the press that opened a screen so it cannot also activate the default item on the new screen; require a release and a fresh press.
**Why:** Instant default focus plus buffered or held input lets a single long press confirm twice, for example opening a shop and buying its first item.
**Check:** Confirm the new screen ignores confirm until the input has been released. On screen: hold confirm through a screen transition; the new screen's default button is not triggered until release and re-press.
**Wrong → Right:** Holding confirm opens the dialog and immediately triggers its default button → the dialog opens and waits for a new press.
**Source:** Convention, no primary source in the research (unverified)

## §11 Confirm and cancel sit in the same order everywhere
**Rule:** Use one order for the confirm and cancel buttons in every dialog of the game, following the target platform's convention.
**Why:** Platforms differ (some desktop systems place the primary button left of Cancel, others place it on the right (convention, unverified)); mixing orders inside one game makes the player press the wrong button from habit.
**Check:** Confirm all dialogs are built from one shared template with one button order. On screen: open every dialog; the confirm button is always on the same side.
**Wrong → Right:** Confirm on the left in the quit dialog and on the right in the purchase dialog → confirm on the same side in every dialog.
**Source:** Platform convention, not fetched in the research (unverified); https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §12 Squint test: the most important thing is seen first
**Rule:** Blur each screen and confirm that the most important element is the first thing visible and the next most important is second.
**Why:** If decoration (a gradient, glow or illustration) is the most salient thing, or all cards weigh the same, the player has no entry point and scans the whole screen.
**Check:** Apply a gaussian blur of about 5–10 px, or downscale the screenshot to about 10% and scale it back up (convention, unverified); rank the visible blobs and compare to the intended priority order. In a HUD, threat, health and objective outrank frame decoration.
**Wrong → Right:** After blur, the background glow is the brightest blob and the cards are evenly weighted → after blur, the primary button is first and the screen title second.
**Source:** Widely taught heuristic, no primary source in the research (unverified)

## §13 Build hierarchy with weight and colour before size
**Rule:** Separate levels of importance with weight and colour first, de-emphasising secondary content instead of only enlarging primary content, using at most 2–3 text colours and at most 2 weights per view.
**Why:** With the same font, weight and colour throughout, size is the only signal and everything either shouts or disappears.
**Check:** Count distinct text colours and weights per view (at most 2–3 and 2). On screen: secondary text is visibly quieter than primary text at the same size.
**Wrong → Right:** 1 weight and 1 colour with hierarchy by font size alone → primary, secondary and tertiary text colours and 2 weights.
**Source:** https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-2.html ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md ; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §14 Labels are quieter than their values
**Rule:** Style a label lower in the hierarchy than the value it describes.
**Why:** The player is looking for the number, not the word; equal weight makes them read both every time.
**Check:** Compare label and value styles: the value has the stronger weight or colour. On screen: glance at the readout; the value is read first.
**Wrong → Right:** "Gold: 1,250" in one weight and colour → "Gold" in the secondary text colour, "1,250" in the primary colour and heavier weight.
**Source:** https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-2.html

## §15 A heading and its subtitle do not repeat each other
**Rule:** Do not let a heading and the text directly under it say the same thing.
**Why:** Repeated copy adds reading time without information and marks the screen as machine-written.
**Check:** Compare each heading with its following sibling: they share no more than 40% of their words longer than 3 letters. On screen: delete the subtitle mentally; if nothing is lost, remove it.
**Wrong → Right:** "Daily rewards" over "Claim your daily rewards every day" → "Daily rewards" over a line that adds new information, such as the time until reset.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §16 Unsaved changes are guarded and settings can be reset
**Rule:** Prompt to apply or discard when the player leaves a screen with unsaved changes, and give each settings page a reset-to-defaults action.
**Why:** Silently discarding changes loses the player's work; silently applying them commits something they may have been only trying out.
**Check:** Find the dirty-state check on back for every editable screen and a reset action per settings page. On screen: change a setting and press back; an apply/discard prompt appears.
**Wrong → Right:** Back from settings silently drops the changes → back shows "Apply changes?" with "Apply" / "Discard"; each page has "Reset to defaults".
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/115

## §17 The only undo is never inside something that expires
**Rule:** Do not make an auto-dismissing toast the only place an undo or other needed action can be taken.
**Why:** A player who reads slowly or looks away loses the chance to undo when the toast fades.
**Check:** List every timed notification that contains an action; each action is also available elsewhere, or the timer can be disabled or extended. On screen: let the toast expire and still find the undo.
**Wrong → Right:** "Item sold. Undo" in a toast that fades after 3 s, with no other undo → the same toast plus a buy-back entry that stays available.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116 ; https://www.w3.org/TR/WCAG22/

## §18 A level-start screen shows the goal first
**Rule:** Order a level-start or pre-level screen as goal, then optional tools (boosters, loadout), then the start button, and keep event, offer and secondary reward content off it (secondary content may sit behind a small tappable element that opens its own popup).
**Why:** The player is deciding how to play this level. A designer who rebuilt such a screen listed the old faults as competing focal points, no goal shown before entry, and event elements adding load; the player "enters the level without clearly understanding what to do, what to focus on, what to tap first".
**Check:** Read the screen top to bottom: the level's goal (targets and counts, or the win condition) appears before any booster or reward, the start button comes last, and no event banner, offer or second button in the start button's colour is on the screen.
**Wrong → Right:** Level title, a rewards strip, boosters, Play, then an event banner with its own green Join button, and no goal anywhere → title, "Goals: 12 crates, 15 eggs", boosters on the same inner panel, Play alone below the panel; rewards behind a small charm that opens a popup.
**Source:** https://www.behance.net/gallery/243499321/Match-Villains-UX-Driven-Pre-Level-In-Game-UI-Design (designer's stated pain points and fix; no playtest data)

## §19 A popup that opens on its own ignores carried-over input
**Rule:** A popup the player did not ask for (out of moves, level-up, offer, reward, disconnect) ignores every press for 300–500 ms after it appears (tuning start, unverified) and ignores held-key repeats; when its choices have consequences (spend any currency, give up, discard), its default focus sits on the dialog heading or body, not on any of those choices, so the first press after the guard only moves focus.
**Why:** The player is mid-input when the popup appears: still tapping the board, still pressing the confirm key. In this skill's own match-3 test, pressing Enter to swap pebbles through the last move bought a continue with all of the player's coins, because the offer opened with focus on the paid button and only guarded pointer presses.
**Check:** Repeat the gameplay confirm key every 60 ms, and tap where the paid button will appear, through the moment the popup opens: currency, inventory and run state are unchanged and the popup is still open. After the guard, the first confirm press does nothing until focus is moved onto a choice.
**Wrong → Right:** Out-of-moves offer opens with focus on "+5 moves · 60" and the next Enter buys it → offer ignores input for 400 ms, focus rests on the "Out of moves" heading, and Down or Tab moves to the choices.
**Source:** No source located in the research (convention, unverified); observed in docs/tests/match3 (third build); see moments-reward §10 and mobile-patterns §13
