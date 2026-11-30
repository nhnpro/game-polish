# Responsiveness: never let the player feel stuck

Rules for waits, heavy work and transitions. A game that goes still
without explanation looks frozen, and a player who thinks it is frozen
presses again, and again. Every rule here exists to prevent that
moment. Loading indicators as element and screen states are in states;
press feedback timing is in motion-feedback.

## Contents

- §1 Acknowledge every press at once, even when the result is slow
- §2 Match the indicator to the length of the wait
- §3 Delay the indicator, then hold it
- §4 A busy control ignores further presses and shows that it is busy
- §5 Heavy work never stops the frame
- §6 A loading screen shows motion, progress and what is happening
- §7 Long waits can be cancelled or left
- §8 Screen changes are covered by a transition, never a dead frame
- §9 Input during a wait is handled on purpose
- §10 Saving and syncing do not block play
- §11 Slow results arrive without moving what the player is using
- §12 Failure ends the wait with a way forward
- §13 Pool high-frequency feedback objects to prevent GC frame hitches
- §14 Avoid per-frame full-layout rebuilds on ticking counters

## §1 Acknowledge every press at once, even when the result is slow
**Rule:** Show that a press was received within 100 ms (pressed look, sound, or the control entering a busy state), whether or not the action it starts takes longer.
**Why:** 0.1 s is the limit for an action to feel instantaneous; past it, with nothing on screen, the player assumes the press was missed and presses again.
**Check:** For every control that starts slow work, find the code that runs on the press itself and confirm it changes something visible before the work begins; on screen, press and watch for an immediate change.
**Wrong → Right:** "Start level" does nothing visible for 1.5 s while assets load → the button enters its busy state on the press and the transition begins within 100 ms.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/

## §2 Match the indicator to the length of the wait
**Rule:** Show nothing for waits under 0.1 s, no indicator (or a delayed one) from 0.1 to 1 s, a spinner or skeleton from 1 to 10 s, and determinate progress with an estimate above 10 s.
**Why:** 1 s is the limit for keeping the player's train of thought and 10 s the limit of attention; each band needs a different amount of reassurance.
**Check:** Measure or estimate each wait on the slowest target device and confirm the indicator fits its band.
**Wrong → Right:** A 15 s first load behind an endless spinner → a progress bar with a percentage or step count.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/

## §3 Delay the indicator, then hold it
**Rule:** Wait 150–300 ms before showing a spinner or skeleton, and once shown keep it for at least 300–500 ms.
**Why:** A spinner that flashes for one frame on a fast response reads as a glitch; one that never appears on a slow response reads as a freeze.
**Check:** Read the delay and minimum-display values in the loading code; on screen, trigger a fast and a slow response.
**Wrong → Right:** Spinner shown immediately and removed after 40 ms, flickering → no spinner for the fast case; for the slow case it appears at 200 ms and stays at least 400 ms.
**Source:** https://vercel.com/design/guidelines

## §4 A busy control ignores further presses and shows that it is busy
**Rule:** While a control's action is in flight, ignore repeat activations, keep the control's label and width, and show a busy mark on it.
**Why:** Without a busy state the player presses again; without the guard, each extra press buys twice, sends twice or starts the level twice.
**Check:** Find the in-flight flag for every action that calls a server, saves, loads or spends; confirm a second press during flight has no effect and the control looks busy.
**Wrong → Right:** Five taps on "Buy" during a slow purchase charge five times → the first tap puts the button in its busy state and the next four do nothing.
**Source:** https://vercel.com/design/guidelines

## §5 Heavy work never stops the frame
**Rule:** Run loading, generation, saving, pathfinding and other heavy work off the main loop, or split it into slices across frames, so the game keeps drawing and keeps reading input while it runs.
**Why:** A frozen frame is indistinguishable from a crash: animations stop, the spinner stops, and presses made during the freeze are lost or all fire at once afterwards.
**Check:** For each heavy operation, confirm it is asynchronous or time-sliced and that no single frame does unbounded work; on screen, the loading animation keeps moving throughout.
**Wrong → Right:** Level generation runs in one blocking call and the spinner stands still for 3 s → generation yields every few milliseconds and the spinner animates the whole time.
**Source:** No source located in the research (convention, unverified)

## §6 A loading screen shows motion, progress and what is happening
**Rule:** Give any full-screen load something that keeps moving, a progress readout that only moves forward, and a short line saying what is loading or what comes next.
**Why:** Movement proves the game is alive; forward-only progress keeps trust; a bar that jumps back or sits at 99% destroys both.
**Check:** Confirm the progress value is monotonic and reaches 100% only when the load is done; on screen, watch a full load for any still period longer than about a second.
**Wrong → Right:** A static "Loading…" label for 8 s → an animated mark, a bar that fills steadily, and "Building the dungeon".
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/ (forward-only rule is convention, unverified)

## §7 Long waits can be cancelled or left
**Rule:** Give any wait that can exceed 10 s a cancel or a way back, and give every wait on a network a timeout that ends in an error with a retry.
**Why:** A wait with no exit and no end is the definition of stuck; the only move left to the player is to quit the game.
**Check:** For each long or network-bound wait, find the cancel path and the timeout value; on screen, start the wait with the network off.
**Wrong → Right:** Matchmaking spinner with no button and no timeout → "Searching… 0:12" with Cancel, and after the timeout "No match found" with Retry.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/

## §8 Screen changes are covered by a transition, never a dead frame
**Rule:** When changing screens or scenes, start a transition (fade, wipe, slide) on the press and do the loading under it, so there is no moment where the old screen sits unresponsive or a blank frame shows.
**Why:** The gap between pressing and the new screen appearing is where players conclude the press failed.
**Check:** Trace the path from the press to the new screen: the transition starts first and loading happens during it; on screen, watch for a hitch or blank frame.
**Wrong → Right:** Pressing "Shop" freezes the menu for 400 ms, then the shop pops in → the menu starts fading on the press and the shop fades in when ready.
**Source:** https://www.nngroup.com/articles/animation-duration/ (convention for the load-under-transition pattern, unverified)

## §9 Input during a wait is handled on purpose
**Rule:** Decide for each wait whether input is queued, ignored or allowed, and show it: block with a visible busy state or scrim when ignoring, and never let presses made during a wait fire all at once when it ends.
**Why:** Presses that silently pile up and then replay cause the worst accidents: skipped dialogs, double purchases, a menu choice the player never saw.
**Check:** Press several buttons during each wait and confirm what happens afterwards matches the decision; nothing fires that the player could not see.
**Wrong → Right:** Taps during a 2 s save are buffered and close the next two dialogs unseen → input is ignored while a small "Saving" mark shows, and the next dialog needs a fresh press.
**Source:** No source located in the research (convention, unverified)

## §10 Saving and syncing do not block play
**Rule:** Save and sync in the background with a small non-blocking mark, and block the screen only when leaving would lose data.
**Why:** Stopping play for a routine save teaches the player that the game hangs.
**Check:** Confirm autosave does not open a modal or pause input; a save mark appears in a fixed corner and clears.
**Wrong → Right:** A full-screen "Saving…" overlay every checkpoint → a corner mark for about a second while play continues.
**Source:** No source located in the research (convention, unverified)

## §11 Slow results arrive without moving what the player is using
**Rule:** When late content arrives, place it without shifting the control under the player's finger or cursor, by reserving its space in advance.
**Why:** Content that loads and pushes a button down makes the player press the wrong thing.
**Check:** Confirm placeholders have the final size; on screen, load a screen slowly and watch the controls for movement.
**Wrong → Right:** An offer banner loads late and pushes "Play" down as the player taps → the banner's space is reserved from the first frame.
**Source:** https://vercel.com/design/guidelines

## §12 Failure ends the wait with a way forward
**Rule:** End every failed wait in a visible state that says what happened and offers retry or back; never leave an indicator spinning after the work has failed.
**Why:** An eternal spinner after a silent failure is a wait that will never end.
**Check:** Force each operation to fail and confirm the indicator stops and an error with an action appears.
**Wrong → Right:** The leaderboard request fails and the spinner turns forever → "Could not load scores" with Retry.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/

## §13 Pool high-frequency feedback objects to prevent GC frame hitches
**Rule:** Pre-allocate and reuse (object-pool) high-frequency UI and gameplay feedback nodes—such as floating damage numbers, impact sparks, coin flyers and toast slots—instead of instantiating and garbage-collecting them every hit or frame.
**Why:** Spawning and destroying dozens of UI nodes during a combo triggers garbage-collection spikes and allocation stutters right when frame pacing matters most.
**Check:** Inspect spawning code for damage numbers, particles and currency flyers; bursts reuse pooled objects or canvas arrays with bounded capacity rather than creating and tearing down scene nodes per event.
**Wrong → Right:** Creating and destroying 30 new label nodes per second during rapid combat causing 40 ms GC stutters → fixed ring buffer / pool of 32 recycled damage-number elements.
**Source:** https://www.gamedeveloper.com/programming/programming-responsiveness

## §14 Avoid per-frame full-layout rebuilds on ticking counters
**Rule:** Isolate frequently updating HUD readouts (countdown timers, score roll-ups, health fills) inside fixed-size slots or transform/scale-animated layers so ticking values never trigger full-screen layout recalculations every frame.
**Why:** Measuring text width and re-laying out ancestor containers 60 times a second wastes main-thread frame time and causes visible sub-pixel jitter on mobile and handheld devices.
**Check:** Inspect timer, score and bar update loops; changing a counter updates text/transform inside a pre-sized container without mutating structural layout dimensions every frame.
**Wrong → Right:** Resizing the entire top HUD bar width every frame as a timer counts down → fixed-width tabular slot (`min-width`) and transform-scaled bar fill causing zero layout thrash.
**Source:** https://www.gamedeveloper.com/programming/programming-responsiveness ; https://vercel.com/design/guidelines
