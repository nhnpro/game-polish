# Motion and feedback

UI motion (durations, easing, interruption), response time and input handling during animation, sound and haptic pairing, and UI juice (count-up, fly-to-counter, celebration sequences, skipping, restraint).
Gameplay-moment feel (attack, hit, damage): see game-feel. Reduced motion and intensity settings: see accessibility.

## Contents

- §1 UI motion durations by type
- §2 Animations are interruptible and never block input
- §3 Every input gets feedback within 100 ms
- §4 Never animate from zero scale
- §5 Ease-out for anything that enters or responds to input
- §6 Exits are faster than entrances
- §7 No animation on high-frequency actions
- §8 Popovers grow from their trigger
- §9 Press scale is small
- §10 Input is never dropped during a transition
- §11 Stagger briefly, once
- §12 Do not animate sizes that layout depends on
- §13 Delay the first tooltip, not the next ones
- §14 Every UI event class has its own sound and haptic
- §15 Repeated sounds are rate-limited and varied
- §16 Sound lands on the visual contact frame
- §17 Feedback strength follows event importance
- §18 Overshoot is small, squash preserves volume, one thing moves at a time
- §19 Count-ups take a fixed short time
- §20 Rewards fly from their source to the live counter
- §21 Celebrations are sequenced in beats
- §22 Any press skips a reward sequence
- §23 Juice never hides state or moves a target
- §24 At most one idle loop per screen
- §25 Game state changes at once; presentation follows
- §26 UI time keeps running during pause and hit-stop
- §27 Every transition is specified before it is built
- §28 Dragged items lift, show where they can go, and never get lost
- §29 Use three haptic patterns consistently

## §1 UI motion durations by type
**Rule:** Use about 100 ms for press and toggle feedback, 125–200 ms for small transitions (hover, tooltip, dropdown), 200–300 ms for modal, panel and screen transitions, 400 ms only for large moves on big screens, and never more than 500 ms.
**Why:** Above 300 ms a menu starts to feel slow, and at 500 ms it drags; the player waits on the UI instead of using it.
**Check:** List every tween duration on UI elements; flag anything over 0.3 s and reject anything over 0.5 s (celebration sequences excepted). On screen: open and close each panel repeatedly; none feels like a wait.
**Wrong → Right:** Default 0.5 s or 1 s tweens on every element → 100 ms press, 180 ms dropdown, 250 ms popup.
**Source:** https://www.nngroup.com/articles/animation-duration/ ; https://emilkowal.ski/ui/7-practical-animation-tips

## §2 Animations are interruptible and never block input
**Rule:** Let a new input interrupt any running UI animation and start the new animation from the current value; never disable input for the length of a transition.
**Why:** Queued or uninterruptible animations make the UI feel laggy, and fast input leaves stuck half-open states.
**Check:** Find where input is disabled during transitions and remove it; confirm each new tween stops the existing one on the same target and starts from the current value. On screen: spam open/close, tab-switch and back during transitions; no stuck half-states, no ignored inputs, no jump back to the start value.
**Wrong → Right:** Input disabled for the full 300 ms of every transition, stacked tweens fighting → input accepted at any time, running tween replaced and retargeted from where it is.
**Source:** https://vercel.com/design/guidelines ; https://emilkowal.ski/ui/great-animations

## §3 Every input gets feedback within 100 ms
**Rule:** Show a visible response to every input within 100 ms, targeting the next frame, and when the real result takes longer show an immediate acknowledgement first.
**Why:** 0.1 s is the limit for feeling instantaneous; feedback that waits for the network or for a wind-up animation makes the press feel missed, and the player presses again.
**Check:** Confirm the press response is triggered by the input event, not by a response callback or after a delay. On screen: high-speed capture and count frames from input to first pixel change; the budget is 1–3 frames at 60 fps.
**Wrong → Right:** Button reacts only after the server responds, or after a 0.2 s anticipation move → pressed state on the next frame, then a loading state until the result.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/

## §4 Never animate from zero scale
**Rule:** Start entrance animations from a scale of about 0.9–0.95 with opacity 0, never from scale 0.
**Why:** Nothing real appears from a point; a popup growing from zero looks cheap and travels too far for its duration.
**Check:** Search for zero scale as a tween start value on popups, tooltips and menus. On screen: step through the first frames of each entrance; the element is already near full size.
**Wrong → Right:** Popup tweens scale from 0 to 1 with a bouncy curve → popup tweens scale from 0.93 to 1 while fading in.
**Source:** https://emilkowal.ski/ui/7-practical-animation-tips

## §5 Ease-out for anything that enters or responds to input
**Rule:** Use an ease-out curve (fast start, soft landing) for entrances and input responses, never linear for movement, and for exits use ease-out or an ease-in no longer than 150 ms.
**Why:** Ease-out moves on the first frame so it feels responsive; linear looks mechanical; ease-in delays the visible response. Exit easing is contested (one source recommends ease-in for exits, another ease-out for both), so the safe choice is ease-out or a very short ease-in.
**Check:** List the easing of every position and scale tween; flag linear and default curves, and ease-in on input-triggered motion. On screen: slow playback to check that motion starts fast and settles.
**Wrong → Right:** Linear slide, or the library default ease-in-out on everything → ease-out on entrances and responses; exits ease-out or ease-in of 150 ms or less.
**Source:** https://www.nngroup.com/articles/animation-duration/ ; https://emilkowal.ski/ui/7-practical-animation-tips

## §6 Exits are faster than entrances
**Rule:** Make each element's exit animation no longer than its entrance, for example in 300 ms and out 200–250 ms.
**Why:** The player has already decided; the leaving element is only in the way of the next screen.
**Check:** Compare open and close durations for each popup and panel; close is less than or equal to open. On screen: closing never feels slower than opening.
**Wrong → Right:** Popup in 300 ms, out 300 ms with a slow fade → popup in 300 ms, out 200 ms.
**Source:** https://www.nngroup.com/articles/animation-duration/

## §7 No animation on high-frequency actions
**Rule:** Do not animate actions repeated constantly or driven by held-input repeat (moving focus through a list, cycling tabs, typing, scroll steps); move the focus highlight instantly or within about 80–100 ms (convention, unverified).
**Why:** The more often an action happens, the more an animation on it becomes a delay; a sliding cursor falls behind a held d-pad.
**Check:** Find tweens on the focus highlight, tab switch and list refresh; durations are 0 or within the figure above, and list items do not replay their entrance on tab switch. On screen: hold the d-pad down a list; the highlight keeps up with the repeat rate with no trailing.
**Wrong → Right:** 250 ms slide on the selection cursor → cursor moves instantly.
**Source:** https://emilkowal.ski/ui/great-animations ; https://www.nngroup.com/articles/animation-duration/ (80–100 ms figure unverified)

## §8 Popovers grow from their trigger
**Rule:** Set the scale origin of popovers, dropdowns and context menus to the element that opened them, not to their own centre.
**Why:** Motion explains where a thing came from; a menu that grows from its own centre looks detached from the button that opened it.
**Check:** Read the pivot or origin of each anchored popup; it is at the anchor edge. On screen: open a dropdown at each screen corner; it expands away from its anchor.
**Wrong → Right:** Dropdown scaling from its centre → dropdown scaling from the edge that touches its button.
**Source:** https://emilkowal.ski/ui/7-practical-animation-tips ; https://vercel.com/design/guidelines

## §9 Press scale is small
**Rule:** Scale a pressed button to about 0.97 (range 0.95–0.98 (convention, unverified)), applied on press-down and released on press-up, and never below about 0.9 for a standard button.
**Why:** That is enough to feel tactile; a large squash blurs the label and makes neighbours appear to shift.
**Check:** Read the pressed-state scale value on each button style. On screen: press and hold; the label stays crisp and nothing around it moves.
**Wrong → Right:** Pressed scale 0.8 → pressed scale 0.97.
**Source:** https://emilkowal.ski/ui/7-practical-animation-tips (range unverified)

## §10 Input is never dropped during a transition
**Rule:** During a transition either act on input immediately by interrupting, or buffer it for about 100–200 ms (convention, unverified) and apply it when the screen is ready; never lock input longer than the animation that justifies it.
**Why:** Experienced players move through menus from muscle memory faster than the animations; dropped presses feel like a broken controller.
**Check:** Find input locks and compare their length to the animation; find the buffer or interrupt path. On screen: enter a known menu path at maximum speed (for example down, confirm, down, down, confirm); it ends in the same place as doing it slowly, and no press fires twice.
**Wrong → Right:** Screen set non-interactive for the full 300 ms transition, presses lost → presses during the transition interrupt it or are buffered and applied.
**Source:** https://vercel.com/design/guidelines (buffer window unverified)

## §11 Stagger briefly, once
**Rule:** Stagger list or grid entrances by 20–50 ms per item for only the first 8–10 items, cap the whole sequence at about 300–400 ms (all convention, unverified), keep items interactive during it, and never stagger on re-sort or refresh.
**Why:** A stagger shows structure once; a long cascade delays access to the content every time the screen opens.
**Check:** Multiply per-item delay by item count and compare to the cap; confirm input is not blocked during the stagger. On screen: time from screen open to last item interactive is 0.4 s or less.
**Wrong → Right:** 100 ms x 30 items = 3 s cascade with input blocked → 30 ms x 10 items = 300 ms, remaining items appear with the last, input live throughout.
**Source:** Motion-guideline convention, source not fetched in the research (unverified)

## §12 Do not animate sizes that layout depends on
**Rule:** Animate properties that do not trigger layout (position offset, scale, rotation, opacity) and drive them from events; do not animate sizes that a layout container reads, and do not run always-on animations on idle UI.
**Why:** Animating layout-driving sizes recomputes the layout of the whole container every frame, which shows up as stutter and neighbours jittering.
**Check:** Find tweens on width, height or layout sizes inside layout containers, and animation components running while a menu is idle. On screen: profile an idle menu; no layout rebuilds occur.
**Wrong → Right:** Tweening a panel's height inside an auto-layout group every frame → tweening the panel's scale and opacity while its layout size stays fixed.
**Source:** https://vercel.com/design/guidelines ; https://emilkowal.ski/ui/great-animations ; https://unity.com/how-to/unity-ui-optimization-tips

## §13 Delay the first tooltip, not the next ones
**Rule:** Delay the first tooltip by about 300–700 ms (convention, unverified), then show neighbouring tooltips instantly and without animation while the pointer stays in the same group.
**Why:** The delay stops tooltips flickering as the pointer passes over; removing it afterwards lets the player scan a row quickly.
**Check:** Find the tooltip delay and the "already showing in this group" bypass. On screen: hover along a toolbar; the first tip is delayed, the rest are immediate.
**Wrong → Right:** Every tooltip delayed and faded identically, or zero delay causing flicker → first tooltip delayed, neighbours instant.
**Source:** https://emilkowal.ski/ui/7-practical-animation-tips ; https://vercel.com/design/guidelines (delay value unverified)

## §14 Every UI event class has its own sound and haptic
**Rule:** Pair each meaningful UI event with a sound and, where hardware exists, a haptic, distinct per class: focus move, confirm, back, denied/error, toggle, success; never make the haptic the only channel.
**Why:** A silent, static button feels dead, and at TV distance sound is the confirmation that a press landed. One click sample for everything cannot tell the player confirm from denied.
**Check:** List UI event classes and the sound and haptic assigned to each; 6 classes map to distinct sounds. On screen: with eyes closed, tell confirm from back from error by ear.
**Wrong → Right:** 0 UI sounds, or 1 click sample for all 6 event classes → 6 distinct sounds, each with a matching haptic where the device supports it.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv ; https://developer.apple.com/design/human-interface-guidelines/game-controls ; https://gameaccessibilityguidelines.com/full-list/

## §15 Repeated sounds are rate-limited and varied
**Rule:** Keep the focus-move sound short and quiet, rate-limit it so it does not stack during fast scrolling, and vary the pitch of sounds that repeat rapidly.
**Why:** A focus tick fired on every repeat step machine-guns during a held d-pad, and identical repeated sounds tire the ear.
**Check:** Find a minimum interval or voice limit on the focus sound and pitch variation on repeated pickups. On screen: hold the d-pad down a long list; the ticks stay separate and quiet; rapid pickups rise in pitch.
**Wrong → Right:** Focus tick played on every repeat step with full overlap → tick rate-limited; rapid coin pickups step up in pitch.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; pitch variation is convention, not fetched in the research (unverified)

## §16 Sound lands on the visual contact frame
**Rule:** Trigger an impact or arrival sound on the frame the visual makes contact, not when the animation starts.
**Why:** A sound that plays before its visual lands reads as lag between the two.
**Check:** Confirm the sound is triggered by the arrival event of the animation, not by the input handler. On screen: step frame by frame; the coin "ding" plays on the frame the coin reaches the counter.
**Wrong → Right:** Sound plays on tap while the visual lands 400 ms later → sound plays on the landing frame.
**Source:** Convention, source not fetched in the research (unverified)

## §17 Feedback strength follows event importance
**Rule:** Rank UI events by importance (focus move, button press, purchase, level-up, rare drop) and make feedback intensity and duration increase with rank, using the top tier rarely.
**Why:** If every button gets the same bounce and particle burst, a rare drop feels no different from a tab switch: when everything shakes, nothing reads.
**Check:** Write the ranking and the feedback assigned to each rank; intensity and duration rise monotonically. On screen: play the events in order; each feels bigger than the last.
**Wrong → Right:** The same overshoot punch plus particle burst on all 5 event ranks → tick for focus, small press for buttons, burst for purchase, full sequence for level-up and rare drop.
**Source:** https://www.youtube.com/watch?v=Fy0aCDmgnxg ; https://www.youtube.com/watch?v=AJdEqssNZ-U (unverified, videos not fetched)

## §18 Overshoot is small, squash preserves volume, one thing moves at a time
**Rule:** Keep overshoot to about 5–10% (convention, unverified) and settled inside the duration budget, pair squash on one axis with stretch on the other, and run only one focal animation at a time.
**Why:** Uniform scale "bounce" looks programmatic instead of physical, and several elements animating together leave the eye with nothing to follow.
**Check:** Read the peak value of overshoot curves; confirm squash tweens change the two axes in opposite directions; count simultaneous focal animations. On screen: slow playback shows one clear subject.
**Wrong → Right:** Uniform scale bounce on 5 elements at once → one element at a time, squashing on one axis while stretching on the other, settling within the budget.
**Source:** Animation-principles convention, source not fetched in the research (unverified)

## §19 Count-ups take a fixed short time
**Rule:** Run number count-ups for a fixed duration of about 0.3–1.0 s (convention, unverified) regardless of amount, with ease-out, ending on the exact value, and show the delta separately.
**Why:** Counting per unit makes large rewards take forever and blocks the next action; a rounding error at the end shows the player a wrong balance.
**Check:** Confirm the count-up interpolates over a fixed time, not by a fixed step, and sets the exact final value at the end. On screen: award 5 and 5,000,000; both finish in the same time and the final number equals the true value.
**Wrong → Right:** Counter incrementing by 1 per tick, taking 20 seconds → 0.3–1.0 s ease-out count ending on the exact value, with "+250" shown beside it.
**Source:** https://vercel.com/design/guidelines (durations unverified)

## §20 Rewards fly from their source to the live counter
**Rule:** Spawn reward items at their source, move them to the current on-screen position of the matching counter, and tick and pulse the counter on arrival; grant the true value before the animation starts.
**Why:** The flight teaches where the currency lives and what caused the gain. If the value is granted at the end, a crash mid-animation loses the reward.
**Check:** Confirm the flight target is read from the counter's live position, not a fixed coordinate, and that the stored value changes before the animation. On screen: check the landing point on several aspect ratios; the displayed value equals the true value when the animation ends.
**Wrong → Right:** The number just changes, or particles fly to a hard-coded position → coins fly from the chest to the counter's live position, and the counter ticks up and pulses as they land.
**Source:** Convention, no written source found in the research (unverified)

## §21 Celebrations are sequenced in beats
**Rule:** Reveal a result, then the rewards one by one with the rarest last, then the call to action, never two important elements in the same frame; accept input on the call to action as soon as it appears.
**Why:** Staging gives each element its moment of attention; everything popping at once is unreadable, and a long lockout is a tax.
**Check:** Find the sequence timeline: ordered beats, rarest reward last, and the continue button interactive on its first frame. On screen: watch once at full speed and name each reward shown.
**Wrong → Right:** Everything pops at once, or a 6-second lockout before continue → result, rewards one by one with the rarest last, then a continue button that works the moment it appears.
**Source:** Convention, no written source found in the research (unverified)

## §22 Any press skips a reward sequence
**Rule:** Let any press fast-forward a reward, level-up or results sequence to its end state, with the continue action available immediately or within about 0.5 s (convention, unverified) and final values correct after a skip.
**Why:** The third time a player sees a 4 s chest animation it is a tax on their time.
**Check:** Find the skip handler on every sequence; it jumps to the end state and applies exact final values; no chain of fixed waits disables the buttons. On screen: mash confirm through every reward and results screen; control returns within about 0.5 s and the totals are right.
**Wrong → Right:** 4 s chest animation with buttons disabled until it ends → any press jumps to the opened chest with all rewards shown and continue active.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116 ; https://gameaccessibilityguidelines.com/full-list/ (0.5 s figure unverified)

## §23 Juice never hides state or moves a target
**Rule:** Keep effects off anything the player must read or hit: no shake on text being read, no particles over prices or buttons, no bounce or idle scale loop on an element that must be pressed precisely, and no hit area that moves with a visual effect.
**Why:** An effect that covers the price or moves the buy button makes the player misread or mis-press at the moment it matters most.
**Check:** Confirm hit areas are separate from animated visuals, particle layers do not overlap prices or buttons, and readable text is not a child of anything that shakes. On screen: during every effect, read the number and press the button.
**Wrong → Right:** Idle "breathing" scale loop on the purchase button, so its hit target moves → the button holds still; the effect is on a glow behind it and the hit area is fixed.
**Source:** https://gameaccessibilityguidelines.com/full-list/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

## §24 At most one idle loop per screen
**Rule:** Limit idle or attract loops to one element per screen, with a slow period of at least 1.5–2 s (convention, unverified), and stop them under reduced motion.
**Why:** Several pulsing buttons and badges compete for attention and read as noise, so none of them draws the eye.
**Check:** Count simultaneously looping UI animations per screen (gameplay excluded); the count is at most 1, and each checks the reduced-motion setting. On screen: only one thing on the screen pulses.
**Wrong → Right:** Every badge, button and icon pulses → 1 slow pulse on the single primary call to action.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 (numbers unverified)

## §25 Game state changes at once; presentation follows
**Rule:** Apply every change to game or economy state on the frame of the action (coins deducted, item granted, score added), and run counters, flying coins and ghost bars afterwards as presentation that reads from that state.
**Why:** When the state waits for an animation, a second press during the animation sees stale values, buys twice or loses the reward if the screen closes.
**Check:** Find where each value changes and confirm it is not inside an animation callback or completion handler; close the screen mid-animation and confirm the value is still correct.
**Wrong → Right:** Gold subtracted when the coin-fly animation finishes, so a fast second tap buys with money already spent → gold subtracted on the tap; the counter rolls down to the new value over 300–600 ms.
**Source:** Practitioner specification supplied with this skill (docs/research/peer-spec.txt) (convention, unverified)

## §26 UI time keeps running during pause and hit-stop
**Rule:** Drive UI animation, UI timers, cooldown displays and menu transitions from real (unscaled) time, not from game time that hit-stop, slow-motion or pause can stop.
**Why:** If menus run on game time, a pause menu opened during hit-stop or slow-motion freezes or crawls, and the game feels broken.
**Check:** Find the time source each UI animation uses; pause the game and set game speed to 0, then confirm menus still animate and respond.
**Wrong → Right:** The pause menu fades in over 250 ms of game time, so with the game paused it never appears → the fade uses real time and appears in 250 ms.
**Source:** Practitioner specification supplied with this skill (docs/research/peer-spec.txt) (convention, unverified)

## §27 Every transition is specified before it is built
**Rule:** For each transition, write down its duration in ms, easing curve, the property it animates and what happens if it is interrupted, instead of "animate smoothly".
**Why:** An unspecified animation gets a default: linear, the wrong length, and blocking input. Writing the four values forces the decision.
**Check:** Each animation in the code has an explicit duration and easing, and the brief lists interrupt behaviour for each screen transition.
**Wrong → Right:** "Popup animates in" → "popup: 220 ms, ease-out, scale 0.93→1 plus opacity, a back press mid-way reverses it from the current value".
**Source:** Practitioner specification supplied with this skill (docs/research/peer-spec.txt) (convention, unverified)

## §28 Dragged items lift, show where they can go, and never get lost
**Rule:** When an item is picked up, lift it (scale about 1.1, shadow, drawn above everything), highlight valid drop slots and dim invalid ones; on release over a valid slot snap it in with a short settle (about 100 ms), and over an invalid one spring it back to where it came from.
**Why:** Without a lift the player is unsure the item was grabbed; without highlights they guess where it fits; an item that vanishes or stays where it was dropped is an item lost.
**Check:** Drag an item over valid, invalid and empty areas and release each time; it snaps or returns, never disappears, and valid targets were marked during the drag by more than colour.
**Wrong → Right:** An item dropped on an invalid slot stays at the cursor position or disappears → it springs back to its origin slot over about 200 ms with a soft sound.
**Source:** Practitioner specification supplied with this skill (docs/research/peer-spec.txt); tap-to-select alternative per touch-responsive §15 (values convention, unverified)

## §29 Use three haptic patterns consistently
**Rule:** Define three haptic patterns and use each for one meaning across the game: a light tick (focus moves, scroll steps), a medium thump (confirm, slot snap), and a sharp double pulse (rejected or locked).
**Why:** Haptics only carry meaning if the same feeling always means the same thing.
**Check:** List every haptic call and the pattern it uses; no event uses a pattern outside its meaning, and all are scaled by the haptics setting.
**Wrong → Right:** The same long buzz for hover, purchase and error → tick, thump and double pulse respectively.
**Source:** Practitioner specification supplied with this skill (docs/research/peer-spec.txt) (convention, unverified)
