# Sea-Glass Cove: game-polish audit (rework 3)

Skill: `~/.claude/skills/game-polish/` (declare, build, audit, report). File: `index.html`, edited in place. The previous version is `index.v2.html` and its audit is `audit.v2.md`.

## How the evidence was gathered

The folder was served with `python3 -m http.server 8731` and played through Playwright in headless Chromium. Each scenario is one script in `/Users/namnh/Desktop/Projects/.playwright-mcp/sgc/`.

- Every script opens a fresh browser context and clears storage.
- The game is driven only through real input: touch taps, mouse clicks and key presses.
- Game state was only read, never written. For example, `findMove(G.grid)` was read to know where a legal swap is.
- Every script logged page errors, and any request that went somewhere other than localhost or Google Fonts. Every run logged none of either.

The scripts:

- `a.js`: phone 390×844, touch. Covers splash, map, tasks, claim (double tap), bag, shop (double-tap buy), a locked level, the level-start popup, quick buy, play, quick buy from the tray, an invalid swap and playing to the end. Ends with overlap and small-text scans.
- `b.js`: desktop 1440×900, keyboard only.
  - Settings toggles, and that they persist after a reload.
  - Map chips, and a task claim with a double Enter.
  - Map to level 11, the level-start popup, quick buy and Esc.
  - Hammer by key, then playing to the continue offer.
  - Esc on the offer, continue from the bag, a second offer bought with coins, then the win.
- `c.js`: phone, keyboard.
  - Sound and music audio-graph checks.
  - A forced fail with too few coins: refused buy, Give up, fail screen, Try again.
  - Claim by keyboard, and where focus lands after Back.
- `d.js`, `d2.js`: a sweep over 320×568, 390×844, 844×390, 1280×800, 1440×900 and 2560×1080. Each size at 100% and 200% text, with every string doubled, on every screen and dialog.
- `e.js`: phone with reduced motion. Claim without the coin flight; the first tap completes the win summary and the second goes on.
- `f.js`: game-screen layout at 320×568, 390×844 and 844×390, at 100% and 200% text.
- Contrast: the WCAG formula applied to the token hex values, in a Python one-off. Figures are quoted inline.

Screenshots are in `shots/` (a01–a18, b01–b13, c01–c05, d-*, e01–e02, f-*). I looked at each one I cite.

## Legend

- **PASS**
- **FAIL→FIXED**: failed in this build or in the inherited version, then fixed and re-checked.
- **FAIL (open)**: not fixed; see Open questions.
- **N/A**
- **NOT VERIFIED**: needs a human look, or can't be heard or felt headless.
- **†**: measured in the previous audit, on code this rework did not change. I re-read the code to confirm it is unchanged, but did not measure it again.

---

## 1. Declare

```
Cases: ui/any-screen, hud, menus (title, pause), settings, popup-dialog (level start, continue offer, quick buy,
  pause, confirm, settings), shop-purchase, inventory-lists (bag, level map, daily task list), reward-claim (daily tasks,
  win coins and gift), level-result (win, fail, continue offer as the revive), loading-empty-error, tutorial-ftue;
  components/button, text-and-numbers, icon, panel-card, controls, bar-meter-timer (score bar, task bars);
  cross-cutting/* (all nine); moments/any-moment, turn-based-puzzle, pickup-currency-levelup, purchase-build-open, win-lose.
  Not opened: attack-melee, attack-ranged, hit-landed, take-damage, death-respawn, block-parry-charge-ability,
  jump-land-dash (no such events).
Direction: a tide pool at dusk. Dark sea-water (teal "tide" ramp) behind everything, sun-bleached sand panels,
  glossy sea-glass pebbles lit from the top left, brass gold for anything earned. Fredoka for display, buttons and
  numbers; Nunito for body. Feel: "a calm, tactile pebble puzzle: clear first, juicy second, big only when you win."
Targets: portrait phones 320×568–430×932 (touch), landscape phone 844×390, desktop 1280×800–2560×1080
  (mouse, keyboard), standard gamepad optional. English only. Text size 100–200%.
Per screen (primary · states · default focus · back):
  Splash/title: Play · ideal, font-loading gate, storage blocked · Play · none (root)
  Map: Play in level panel (opens level start) · ideal, locked selected, task badge on/off · current node ·
    top-left arrow to title
  Level start (dialog): Play · goals, picks owned/selected/none (quick buy) · Play · X / Esc back to the opener
  Quick buy (dialog over start or game): Buy 1 · affordable, short (reason + where coins come from) ·
    Buy, or "Not now" when unaffordable · Esc back to the pick or tray tile that opened it
  Game: swap pebbles · playing, busy, targeting, low moves, paused · board · pause button/Esc
  Continue offer (alertdialog): bag +5 if owned, else coin buy · bag/no bag, affordable/short · that primary,
    or Give up when unaffordable · first Back focuses Give up, second Back gives up
  Fail: Try again · with/without boosters in bag · Try again · map icon
  Win: Next level · summary animating (first press completes), complete, save failed · Next level · map icon
  Bag: detail of the focused item · empty (first use, used up), owned · last cell · top-left arrow
  Shop: Buy per offer · affordable, short (lock + how many + where), bought, not saved · first affordable Buy ·
    top-left arrow
  Daily tasks: Claim (first claimable row) · claimable, in progress (Go), collected (dimmed, check, no button),
    all collected, new day · first Claim else first Go · top-left arrow
  Settings (dialog): Done · ideal, after reset (undo) · Done · Esc
Per element: buttons rest, hover (fine pointer only), pressed (down + darker), focused (3px ring with dark gap),
  selected (aria-pressed: kelp face + inset ring + "Taking 1"), disabled with a reason (aria-disabled + lock/words).
  No loading state: nothing is async. Pebbles: rest, hover, picked, cursor, targeted.
  Task row: progress (Go), claimable (gold-lit sand row + Claim), collected (dark row, check + "Collected", no button).
Per moment (tier · layers):
  T1 pick, cursor step, menu tick, task claim: pose, sound tick, haptic tick; claim adds coins flying to the pill.
  T2 swap and match: overshoot swap, staggered pop, sparks, rising pitch, thump, score float; a collect goal
    reaching 0 pops its chip and plays the goal sound.
  T2 invalid swap: swap and return, small shake, dull sound, double pulse, lane line; nothing lost.
  T3 line/prism, hammer, chain ≥ 2: beam, board flash (≤ 2/s), trauma² shake, speed-up after chain 3.
  T4 level won: 0.9 s freeze (skippable), flash, confetti, ripple, fanfare, music ducked, then summary beats
    (stars, score, goals, coins, gift).
  Level lost: soft two-note sound, continue offer (no timer); declining leads to a quiet fail screen, Retry first.
Per transition: screen in 220 ms cubic-bezier(.2,.8,.2,1) opacity + translateY, out 150 ms ease-in, an interrupt
  cancels and jumps; dialog in 220 ms scale .94→1 + opacity, out 140 ms; a stacked dialog hides the one below;
  press 90 ms; swap 150 ms; pop 170 ms; fall ≤ 416 ms; coin count 450 ms; score count 600 ms; goal chip bump
  260 ms; reduced motion turns every move into a fade.
Colour (one meaning each):
  tide = water, neutral surfaces and text; sand = panels, secondary and tertiary buttons;
  coral = the primary action only (the current map node moved from coral to kelp in this rework);
  gold = earned (coins, stars, score, rewards), and also the get-more "+" badge on a zero count (collision);
  kelp blue = selection, focus, current position, owned-count badges;
  rose = warning or shortfall, always with an icon and words;
  gem hues = pebble identity only, always with a distinct shape.
  Collisions: gold stars vs gold coins (both earned, intended); gold "+" (get more) vs gold (earned), kept apart
  by the "+" glyph and the count position.
HUD: overlay, except score floats (spatial, on the board).
```

---

## 2. Audit, every item

### ui/any-screen
- **PASS**: one primary per screen.
  - Title: Play. Map panel: Play. Start popup: Play. Win: Next. Fail: Try again.
  - Offer: bag or buy, with one coral button.
  - Tasks: the claimable row's Claim is the only coral; Go is tertiary sand. With 2+ claimable tasks there would be several coral Claims (Open question 5).
  - Screenshots a03, a12, b11.
- **PASS**: screen states designed. Loading (font gate †), empty bag (a06), all tasks collected (a05), storage blocked †, offline (single file). Partial is N/A: data is local.
- **PASS**: states on every interactive element (see Button). The new pick tiles have rest, focus, pressed, selected (aria-pressed + ring + "Taking 1") and none (gold "+" badge + price).
- **PASS**: one element focused on open. Logged in a.js, b.js and c.js: b-play, current node, first Claim, b-go, b-qbuy, board, b-contbag or b-giveup, b-next, b-retry.
- **PASS**: Back closes one layer, and the way back is in the same place.
  - A top-left arrow on map, bag, shop and tasks; a map icon on the results; X on the start popup; Esc everywhere.
  - c.js: Esc on tasks goes to the map with focus on b-tasks; Back from the bag focuses b-inv.
- **PASS**: says where you are ("Daily Tasks", "Level N", "Out of moves", "Level N cleared" / "not cleared").
- **PASS**: safe area. `#app` is padded by `env(safe-area-inset-*)`; layout is flex and grid.
- **PASS**: narrowest and widest checked: 320×568 to 2560×1080, plus 844×390 (d.js, d2.js).
- **PASS**: minimum text. The smallText scan found nothing under 14px on any screen or dialog (a.js, b.js).
- **PASS**: contrast of the new pairs.
  - Count, white on kelp-700: 6.84.
  - "Collected", kelp-200 on tide-850: 10.15.
  - Goal heading: 6.29.
  - Reset line on the brightest glow: 5.62.
  - Shortfall, rose-700 on sand: 6.31.
- **FAIL→FIXED**: the gold "+" badge was gold-800 on gold-400 (3.86). It is now ink on gold-400 (7.66).
- **PASS**: no meaning by colour alone. Task states differ by row surface and control (Claim / Go / check + "Collected"). Zero is the "+" glyph, a done goal is a check, a selected pick has a ring and "Taking 1".
- **FAIL→FIXED**: one meaning per colour. The current map node was coral, the same as the primary button. It is now kelp with an inset ring. The gold "+" collision is listed in the colour table.
- **PASS**: tabular numbers in reserved slots: coin pill, moves, goal counts, task progress, the task clock (hh:mm:ss).
- **PASS**: labels fit translation growth. Doubled strings were swept on every new screen (d2.js result `{}`).
- **PASS**: radii and spacing from the scales, and concentric. New panels use `--r-s` 8px inside 24px frames with 16px padding (24 − 16 = 8).
- **PASS**: tighter inside groups. Task-row internals are 4–8px; rows are 12px apart.
- **PASS [look]**: aligned edges. In a03, a12 and b11, heading, text and controls share the panel's left edge.
- **PASS**: one icon family, no emoji. New i-plus, i-tasks, i-clock and i-gift use the same 24-unit line style.
- **PASS**: every failing action ends in a visible result.
  - Short of coins on quick buy or the offer: a rose line naming the shortfall and where coins come from, plus a shake (c.js).
  - Locked level: Play opens nothing and the panel says "Clear level N to open" (a.js).
- **PASS**: destructive actions confirmed or undoable. Give up needs the Give up button or a deliberate second Back. Quit and restart confirm †. Settings reset has undo †.
- **PASS**: feedback < 100 ms. Press transform on pointerdown †. A claim updates the pill on the press (e.js: 60 → 100 within 80 ms).
- **PASS**: no animation blocks input.
- **PASS [look]**: UI from the world (sand panels, sea-glass art in picks, tasks and goal chips).
- **PASS [look]**: squint test. In a12 the goals panel reads first, then Play; in b11 the primary continue button dominates.
- **PASS**: zero, max and overflow. Coins 999,999 show "999.9K" (d-* shots). A count of 0 shows "+", 100+ shows "99+" †. Task progress is capped at the goal.
- **PASS**: no overlap or clipping at the extremes (d2.js at 320 and 390 @200% with doubled strings: `{}`; f.js after the HUD fixes below).
- **FAIL→FIXED**: sentences built from current values.
  - Offer: "You need 1,100 points more." or "… 10 green triangle pebbles more", built by `remainingText()`.
  - Fail line: "You were 280 points short." (c.js).
  - Bag button: "(1 left)". Quick buy: "You have none."; "Need 30 more coins".

### ui/hud
- **PASS**: readable over any gameplay. The HUD sits above the board on the water backdrop and never overlaps it.
- **FAIL→FIXED**: glance values are bars. The score bar printed "0 / 2,500" while its fill ran to the 3-star threshold, so the fill didn't match the printed fraction. It now prints the score only, with star ticks marking the thresholds.
- **PASS**: persistent status at the top; score floats near the action.
- **PASS**: decision info only: level, moves, goals, lane, boosters.
- **PASS**: empty elements fade. The lane is blank when idle; a done goal becomes a check.
- **PASS**: elements classified (brief).
- **PASS**: spatial info in the world, abstract info on the overlay.
- **N/A**: no hard-to-read in-world readout.
- **PASS**: casual density.
- **PASS**: inside the safe zone and anchored.
- **PASS**: ultrawide cap. `#stage` is at most 760px wide; the d-2560 shots are centred.
- **PASS**: thumbs. Tray and board are low; goals and moves are high.
- **PASS**: neighbours differ in shape (sand moves tile, dark goal plates, pill score bar, tray tiles).
- **PASS**: a state change is signalled once. A collect goal reaching 0 pops once, with a sound and a lane line. Low moves †.
- **N/A**: health ghost; cooldowns.
- **PASS †**: no HUD shake.
- **PASS**: tabular counters.
- **PASS**: effects never cover the HUD (no toasts).
- **N/A**: background behind on-screen text (no text over gameplay).
- **PASS**: HUD scale via Text size 100–200%.
- **N/A**: low-health flash.
- **PASS**: display type by use. Goals and moves are in the overlay; booster counts are on the tray tiles.
- **FAIL→FIXED**: one count position, and zero is one get-more sign not in the primary colour. Counts were drawn differently on the tray, bag and shop, and zero showed "None". Now there is one `.cnt` badge at top-right everywhere: kelp with a number, gold "+" at zero, a check when done (a15).

### ui/menus (title, pause)
- **PASS**: Play is first and focused (a.js: b-play).
- **PASS †**: Resume first, Quit last; destructive items confirm with focus on "Keep playing".
- **PASS**: Settings reachable from the title (b.js).
- **PASS**: Back closes one layer (b.js: Esc closed settings and returned to b-settings1).
- **PASS**: way back always shown; says where.
- **PASS †**: wraps.
- **PASS**: restores last focus. Returning from Bag, Shop or Tasks focuses the chip that opened it (c.js).
- **PASS, with one exception**: legend in one constant place, matching the device. On desktop the keyboard strip is always there (b10, b11), and on the offer it reads "Esc Give up". On touch screens 640px tall or less, the empty strip isn't laid out until a key or pad is used. That causes one layout shift, once, and buys a larger board (Open question 3; documented in the CSS).
- **PASS †**: item gap.
- **PASS [look]**: display face and materials (a01).
- **PASS**: menu text size and contrast.
- **PASS**: a moving background can be stopped. Music is the only always-on element and has a switch; there is no visual idle loop.
- **PASS †**: the pause press can't activate Resume; open and close take under 300 ms.
- **PASS**: accessibility settings reachable from the title.
- **PASS [look]**: not a web page (a01, a02).

### ui/popup-dialog (level start, continue offer, quick buy, pause, confirm, settings)
- **PASS**: takes focus, keeps it, blocks input behind it. a.js: with d-start and d-buy stacked, focus stayed in d-buy on b-qbuy.
- **PASS**: closing returns focus to the opener.
  - Quick buy Esc returns to the Prism pick (b.js, c.js).
  - Quick buy opened from the tray returns to the Hammer tile, and the game un-pauses (a.js: paused true → false).
- **PASS**: a destructive dialog opens on the safe option. The offer opens on the continue button, not Give up.
- **PASS**: one primary; the destructive option is not primary. b.js classes: `btn primary`, `btn secondary`, `btn tertiary` (Give up).
- **PASS**: destructive and safe separated. On desktop Give up is at top 614, against 486 + 52 for the buy button, with the after-state line between them.
- **PASS**: consistent order. Stacked dialogs (start, offer, quick buy) put the primary on top. The older side-by-side dialogs keep secondary first, primary last †.
- **PASS**: copy names object and consequence.
  - Offer: "Give up: level 11 ends uncleared, and this try's 2,500 points are lost."
  - Quick buy: the title names the booster, the body says what you own, the button is "Buy 1" with the coin price.
- **PASS †**: cheap actions use undo.
- **PASS**: one popup at a time. Quick buy hides the start popup beneath it (a13).
- **PASS**: close visible at once, and the decline is neutral (X; "Not now"; "Give up").
- **PASS**: scales from .94, 220 ms ease-out; exits in 140 ms.
- **PASS**: the opening press can't activate a button (`_openedAt` guard; a double tap on a pick opened quick buy once and bought nothing).
- **PASS**: no double submit. `qBusy`; the second offer charged once (b.js: 540 → 420).
- **PASS, see note**: Back closes the dialog and nothing else. On the offer the first Back only focuses Give up, and the second gives up (Open question 7).
- **PASS**: concentric corners (8px inside 24 − 16).
- **PASS [look]**: even line breaks (b11).
- **PASS**: the scrim keeps text at full contrast (opaque sand panels).
- **N/A**: error dialogs. Short of coins is an inline line with recovery text.
- **FAIL→FIXED**: a level-start popup shows goal, then boosters, then Play, with no banner. There was no level-start popup; it is new. a.js measured top positions: title 207, "Goals" 275, goal chips 300, "Take in" 416, picks 441, Play 595. No banner.
- **FAIL→FIXED**: a paid continue names its gain and price, shows the after-state of declining, runs no timer, and has a text decline in thumb reach.
  - Before: there was no offer; running out of moves went straight to fail.
  - Now: the button reads "+5 moves" with coin 60/120/180, the wallet pill is in the header, there is an after-state line, and there is no timer.
  - Give up is a text button, 52px tall, at top 578 of 844 on the phone (lower half; c.js).
- **PASS [look]**: the dim layer reaches all four edges (c.js: scrim 390×844 = viewport; b11).

### ui/settings
- **FAIL→FIXED (brief requirement)**: baseline set. There were no Sound or Music toggles and no music. Added Sound, Music and Vibration switches at the top, a generative music bed and a Music volume slider.
- **PASS †**: the rest of the set (volumes, shake, flash, reduced motion, speed, contrast, text size, keyboard remap).
- **FAIL (open) †**: controller remap.
- **PASS**: saved across a restart. b.js after a reload: `{"sound":true,"music":true,"haptics":false}` matched the toggled state.
- **PASS**: reachable before play.
- **PASS**: one-line descriptions. They change when muted ("Muted by Sound off").
- **PASS**: previews while changing (c.js). Music off: gain 0, timer stopped. Music on: gain 0.194, timer running.
- **PASS**: volume split into music, game and menu. Sound off mutes the sfx and ui buses (c.js: gain 0).
- **PASS †**: shake and flash sliders go to 0; haptics have a switch and a strength slider.
- **N/A**: subtitles.
- **FAIL (open) †**: full remap (pad).
- **PASS †**: glyphs follow bindings.
- **N/A**: holds.
- **PASS**: UI scale exists and layouts survive it; text goes to 200%.
- **PASS †**: high contrast; colour options change tokens.
- **PASS**: sliders don't trap (b.js moved up and down through toggles and sliders).
- **PASS †**: reset with inline undo; changes apply live.
- **N/A**: tabs.
- **PASS †**: defaults from the device.

### ui/shop-purchase (shop, quick buy, continue buy)
- **PASS**: price on the button with the coin icon (shop Buy, quick buy "Buy 1 · coin 50", offer "+5 moves · coin 60").
- **N/A**: odds.
- **PASS**: no accidental purchase. Buy buttons are away from back and close. Quick buy opens on "Not now" when the player can't afford it.
- **PASS**: fires once (a.js double-tap buy: 100 → 60, one Shuffle).
- **PASS**: no fake urgency. The offer has no timer, and the 60/120/180 price steps are shown on the button.
- **PASS**: close visible; neutral decline.
- **N/A**: purchased currency.
- **PASS**: unaffordable is shown by colour, a lock icon and words (a09; the offer buy has aria-disabled and a rose line).
- **PASS**: says what is missing and where to get it: "Need 30 more coins. Coins come from clearing levels and daily tasks." (c.js).
- **PASS**: the same coin pill everywhere, including the tasks header and the quick buy and offer dialogs.
- **PASS †**: balances round down; costs are never abbreviated.
- **PASS**: prices never truncated (doubled sweep).
- **PASS**: owned items tagged ("N in bag" and the count badge).
- **N/A**: rarity.
- **PASS**: result visible. Success: bump and count update. Failure: shake and a line. Not saved †.
- **PASS**: granted before the celebration; state changes in the press handler.
- **PASS**: stored balance changes on the press; the pill drains over 450 ms.
- **N/A**: reward sequence in the shop; real money.
- **PASS †**: no undo inside something that expires.
- **PASS**: no offer during onboarding. The offer appears only when moves run out; level 1 has 20 moves and was won in every run. The shop opens only on request.

### ui/inventory-lists (bag, level map, daily task list)
- **N/A**: sort and filter (5 boosters in 2 groups).
- **PASS**: detail updates on focus.
- **N/A**: stat comparison.
- **PASS**: grids don't wrap; the task list wraps.
- **PASS**: removal goes to a defined neighbour. After a claim, focus goes to the next Claim, else the next Go, else Back (b.js, c.js). Bag items at 0 stay as "+" cells.
- **PASS**: remembers its last cell.
- **N/A**: rarity.
- **PASS**: lock icon and "Clear level N to open" (a11).
- **PASS**: tagged ("Next" on the map †; task states are shown by their control).
- **PASS [look]**: silhouettes (a10).
- **PASS**: counts tabular, top-right.
- **PASS**: empty bag explains and offers Shop / Play (a06).
- **N/A**: skill tree; map legend (a 12-node level select on one screen with the current node pre-selected †); leaderboard; numeric columns; pooling; too much data.
- **PASS**: tried 0, 1 and many (500+ N/A).
- **N/A**: drag and drop.
- **PASS**: cells vary by state and art (a03, a10).

### ui/level-result (win, fail, continue offer)
- **PASS**: one dominant next step, focused (b-next, b-retry).
- **PASS**: the fail screen offers Retry before selling. The fail screen sells nothing; the paid continue comes before it and can be declined.
- **PASS**: Replay secondary, Map tertiary.
- **PASS**: count-ups in fixed time and skippable.
- **PASS**: beats: stars, score, goals row, coins, then the gift row last (its label stays hidden until its value appears).
- **PASS**: any press completes. e.js: the first tap moved the score from "0" to "3,820" and stayed on s-win; the second tap opened the next level's start popup.
- **PASS**: input not blocked.
- **PASS †**: the press that ended the level can't activate a result button.
- **PASS**: tabular scores in reserved width.
- **PASS**: win and lose differ by title ("cleared" / "not cleared"), icon (stars / wave) and sound.
- **PASS**: first clear announced once ("First clear · +20 bonus coins and a gift", e01).
- **PASS [look]**: heading on one line (e01).
- **PASS**: rewards granted first. The gift and coins are added in `winSequence` (e.js: inventory had Shuffle 1 when the result showed).
- **PASS †**: save failure shows a line and "Save again".
- **PASS**: no ratings or permission prompts.
- **PASS**: sentences true at 0, 1 and many (fail line; booster sentence †).
- **FAIL→FIXED**: the level-start screen shows the goal first and ends in Start (see popup-dialog).
- **FAIL→FIXED**: the revive offer says what it buys, shows before and after, and has a text Give up in reach.
  - The button says "+5 moves"; the wallet pill shows the balance before, and the button shows what it costs.
  - The after-state of declining is a line of text.
  - Give up is text in the lower half (c.js: top 578 of 844, 52px tall).
  - There are no lives or streak, so the moves before (0 in the HUD) and the gain (+5) stand in for them.
- **FAIL→FIXED**: the result shows the same goals, score and moves as the HUD, and the HUD is final before it opens.
  - The offer and the win recap now render goals with the same `goalsHTML` as the HUD.
  - b.js: HUD goals text equals offer goals text. e.js: win goals "2,500" equal HUD goals "2,500". Moves are 0 in both.
  - `checkEnd` runs after the last cascade settles.
- **FAIL→FIXED [look]**: empty stars are recesses. They were grey outline copies. They are now tide-850 with a lighter lower edge (edge contrast 3.7:1), keeping the filled star's silhouette (e01).

### ui/reward-claim (daily tasks, win coins and gift)
- **PASS**: granted before the animation. A claim adds coins and saves on the press (e.js: the pill showed 100 within 80 ms).
- **PASS**: any press skips (win summary). Claim flights block nothing.
- **PASS**: in beats.
- **PASS**: coins fly from the row's reward icon to the tasks pill, and the pill counts when they land (a04 mid-flight, a05 landed).
- **PASS**: fixed-time count-ups (450 ms).
- **PASS**: strength follows importance (claim T1, win T4).
- **NOT VERIFIED [look]**: sounds on contact. They fire in the arrival callback, but I couldn't listen.
- **PASS †**: repeat sounds rate-limited and varied.
- **FAIL→FIXED**: the claim button can't fire twice.
  - A double tap was already fine: one grant, 60 → 100 (a.js).
  - A fast double Enter also claimed once, but the repeat landed on the next row's Go (focus had moved there) and opened a level-start popup (b.js).
  - Go now ignores presses during the 400 ms claim lock. Re-check: double Enter gave 60 → 100, focus on Go, no dialog; a later deliberate Enter opened the popup.
- **N/A**: daily reward cycle and streak. These are daily tasks, not a login calendar. The reset time is shown ("New tasks in hh:mm:ss").
- **N/A**: battle pass.
- **PASS**: the badge leads to something claimable and clears. The map's Tasks badge showed "1" before the claim and was hidden after it (a.js).
- **PASS, see note**: badges propagate. The claimable row feeds the map chip badge, and the map is treated as home; there is no badge on the title (Open questions, skill notes).
- **PASS**: amounts tabular, one formatter.
- **N/A**: rarity.
- **PASS †**: flashes under 3 per second; full-screen effects scaled by the Flashes setting.
- **PASS**: with reduced motion the reward is still announced. e.js: the pill jumps with a bump and a sound; the summary shows final values.
- **PASS**: in progress, claimable and collected are different controls, claimable sorted first, collected dimmed.
  - a.js rows: `st-claim` "Claim", `st-prog` "Go", `st-prog` "Go", `st-done` "Collected" (no button).
  - The order is not changed under the finger; c.js re-entry order was in-progress first, then collected.
  - The initial state is one claimable, one collected, two in progress, as the brief asks.

### ui/loading-empty-error
- **PASS †**: every state designed.
- **PASS**: empty kinds: first use and used up (bag); all tasks collected (rows stay, with the reset clock).
- **PASS**: no empty message while loading (data is synchronous).
- **PASS †**: the indicator matches the wait; delayed 250 ms and held ≥ 400 ms.
- **N/A**: skeletons.
- **PASS**: errors say what, why and how to fix it.
- **N/A**: partial data.
- **PASS**: offline.
- **N/A**: too much data.
- **PASS**: zero and max values tried.
- **N/A**: loading buttons.
- **PASS**: an optimistic change that fails is kept with a "Not saved" line (claims added `#taskSaveErr`).
- **PASS †**: no jump when content arrives.
- **PASS**: error not shown by red alone.
- **PASS**: a way back is kept.

### ui/tutorial-ftue
- **PASS**: teaches by doing.
  - Level 1: "Line up 3 to score".
  - First collect goal: "New goal: clear the pebbles shown above…" (b.js).
  - With starters: "Started with a Line Pair".
- **PASS**: one mechanic at a time (collect goals start at level 2; picks are optional).
- **N/A**: forced steps.
- **PASS**: no ratings, permissions, purchases or starter offer during onboarding.
- **PASS**: one popup at a time.
- **PASS**: hint size ≥ 14px.
- **PASS**: hints sit on the HUD backdrop.
- **PASS**: prompts match the device (b.js: "Pick a pebble · Esc cancels"; touch †).
- **PASS**: highlights don't rely on colour; no pulsing.
- **PASS**: the first-use empty state explains the feature and offers an action.
- **PASS**: accessibility before the first step.
- **N/A**: subtitles.
- **PASS**: no long blocking animations.

### components/button
- **PASS †**: cap-height centring, icon on cap centre, triangle by centroid. The new buttons reuse `.btn`/`.lbl`/`icon-end`.
- **PASS**: states present. Loading is omitted because nothing is async.
- **PASS [look]**: focus, selected and pressed differ (b08 focus ring vs a14 selected pick).
- **PASS**: second cues for selected (ring + "Taking 1") and disabled (lock + words).
- **PASS**: a disabled button says why.
- **N/A**: loading button.
- **PASS †**: pressed on down, fires on release; the press moves 3px over 90 ms and can be interrupted.
- **PASS**: feedback < 100 ms; the face moves down and darkens.
- **PASS [look]**: volume on Claim, Go, Play and Give up (a03, b11).
- **FAIL (open)**: board hit area.
  - Menu controls are all ≥ 48px (Give up 52px, continue 58px).
  - Board cells are 27px at 320×568 (height-limited since the goals row was added) and 42.8px at 390×844. They were 36px at 320 in the previous build. Open question 1.
- **PASS**: ≥ 8px dead space between targets.
- **PASS**: no double fire (claimBusy, qBusy, buy lock, Go guard).
- **PASS**: level shown by fill; one primary.
- **PASS**: Give up is tertiary and set apart.
- **PASS**: translation growth.
- **PASS**: focus ring.
- **PASS**: sounds and haptics, including a deny sound and shake on a refused buy.
- **PASS**: contrast of every state (white on coral 4.92; disabled 5.9 †).
- **PASS**: price on the button.

### components/text-and-numbers
- **PASS**: tabular digits in reserved slots; display past the max (`fmt`, 99+).
- **PASS**: time zero-padded. The new reset clock shows hh:mm:ss in tabular digits; the label is now joined to it with a no-break space.
- **PASS**: currency is icon, gap, amount.
- **PASS**: one formatter; balances round down; locale-aware formatter.
- **FAIL→FIXED**: number and unit not split. "Stars at 2,400, 3,250, 4,100" broke inside a number at 200% on 320 (d-320 shot: "3," / "250"). Each threshold is now a no-wrap span (f-320-200-start).
- **PASS**: numeric columns right-aligned.
- **PASS †**: tried 0, 999, 999,999 and max; abbreviations shared.
- **PASS**: smallest text ≥ 14px.
- **PASS**: text over art has a plate.
- **PASS**: contrast.
- **FAIL→FIXED**: overflow policy. The HUD level name used `overflow-wrap:anywhere` and broke "Level 4" letter by letter at 200% on 320 (f shot). It is now `break-word`, and a container query gives the name its own row when the HUD is narrower than 17rem.
- **PASS**: no auto-shrink; containers sized for growth.
- **PASS**: line length ≤ 80; line height 1.45 for body, 1.05–1.1 for headings; text over 3 lines is start-aligned.
- **PASS [look], minor**: headings balanced. "Get 3 stars on a / level" in a03 leaves one word on its last line, because the action column fixes the title width. Accepted.
- **PASS**: last line of a paragraph holds ≥ 2 words.
- **PASS**: short all-caps labels with tracking.
- **PASS**: no weight change for state.
- **PASS**: two font families, weights ≥ 500.
- **PASS**: no baked text; English glyphs; typographic characters (’ · …).
- **PASS [look]**: shared baselines.
- **PASS**: label quieter than the value.

### components/icon
- **PASS**: no emoji; one family; one stroke width (non-scaling stroke on the new icons); resized icons keep their stroke; no stretching.
- **FAIL (open) †**: whole-pixel positions.
- **PASS [look]**: silhouettes of the new icons (a03, e01).
- **PASS**: keylines (clock r=10).
- **PASS [look]**: stroke matches the label stems.
- **PASS**: inline icon ≈ 1.45× cap height; centred on the cap centre; pointed glyphs by centroid.
- **PASS**: filled vs outline means earned vs not.
- **PASS**: names on demand ("Collect 11 blue diamond pebbles, 11 left").
- **PASS**: icon contrast ≥ 3:1.
- **PASS**: glyphs match the device; glyph characters ≥ 14px.
- **PASS**: icon-only controls at 52px.
- **PASS**: lock and tag used for locked and new.
- **FAIL→FIXED [look]**: empty star as a recess (see level-result).
- **FAIL→FIXED**: one count position, one get-more sign (see hud).

### components/panel-card
- **PASS**: radius and spacing scales; nested radius = outer − gap; no child rounder than its parent; rings follow the radius.
- **PASS**: tighter inside groups.
- **FAIL→FIXED**: card inside a card. The first build of the start popup put goal chips as cards inside the goal panel inside the dialog. The chips are now flat plates, and the goal panel is a tinted area.
- **PASS**: shadows from above, in fixed levels, tinted.
- **N/A**: sliced bitmaps; patterned edges.
- **PASS**: one panel scale.
- **PASS [look]**: same light direction; shared edges; world materials.
- **PASS †**: gem area matching.
- **PASS**: secondary text tinted (brown on sand, tide on the dark collected row).
- **N/A**: images and avatars.
- **PASS**: no uniform card wall (a03).

### components/controls
- **PASS**: sliders don't trap.
- **PASS †**: a held direction repeats.
- **PASS**: lists wrap, grids don't; screens remember focus; same inputs everywhere.
- **PASS**: toggles show position plus On/Off.
- **PASS**: a list row is one focus stop.
- **PASS**: the focused row is kept in view.
- **N/A**: pooling.
- **PASS**: no primary after a long list.
- **PASS**: nothing hover-only.
- **N/A**: tooltips.
- **PASS**: settings preview and save; one-line descriptions; toggles readable without colour; focus moves not animated; empty list explained.
- **N/A**: too many items.

### components/bar-meter-timer (score bar, task bars)
- **PASS**: bars for glance values.
- **PASS [look]**: stark gold fill on a dark track (a17, a03).
- **N/A**: ghost chunk.
- **PASS**: state not by colour alone; readable.
- **N/A**: cooldown.
- **PASS**: the task clock is zero-padded and tabular.
- **PASS**: reserved slot.
- **N/A**: energy.
- **PASS**: fixed-time fill; state change signalled once.
- **N/A**: low-health flash.
- **PASS**: no shake; neighbouring meters differ; anchored; concentric fill.
- **N/A**: idle fade.
- **N/A (Open questions, skill notes)**: a non-gameplay timer that can be extended. The only one is the real daily reset clock.
- **FAIL→FIXED**: fill share equals the printed value. Score: see hud. Tasks (a.js, filled px of track px):

  | Printed | Fill |
  |---|---|
  | 150/150 | 61 of 61 |
  | 1/3 | 20 of 61 |
  | 0/2 | 0 |
  | 1/1 | 66 of 66 |

### cross-cutting/input-and-focus
- **PASS**: every screen opens focused.
- **PASS**: indicator visible.
- **PASS †**: indicator 3px plus gap, ≥ 3:1.
- **PASS**: fully operable by digital input. b.js played everything by keyboard: settings, map, claim, start popup, quick buy, the Esc chain, Hammer by "1", swaps by arrows + Enter, both offers, and the win.
- **PASS**: every element reachable.
- **PASS**: focus order follows the visual order.
- **PASS**: a defined neighbour when an element disappears.
- **PASS**: modal focus kept inside; focus returns to the opener; destructive dialogs open on the safe option.
- **PASS**: lists wrap, grids don't; same mappings everywhere; Back closes one layer.
- **PASS, with exception**: legend in a constant place (see menus).
- **PASS †**: prompts switch live; mouse and pad together work; pad works with no setup.
- **PASS**: no stick-driven cursor.
- **N/A**: text entry.
- **PASS**: navigation rebuilt on layout change.
- **FAIL→FIXED**: the press that opened something can't activate something on it. A claim repeat used to activate Go (see reward-claim).
- **PASS**: input during transitions kept.
- **PASS**: ≤ 6 presses to cross a screen.
- **PASS**: switching input moves nothing (desktop and tall touch screens).

### cross-cutting/responsive
- **PASS**: safe-area insets.
- **FAIL (open) †**: gesture zones.
- **PASS**: aspect range (d.js, d2.js).
- **PASS**: ultrawide cap.
- **N/A**: TV.
- **PASS**: 1280×800 checked.
- **PASS**: anchored.
- **FAIL (open)**: board cells at 320×568 are 27px. Menu controls are all ≥ 48px.
- **PASS**: frequent actions low, status high; thumbs clear.
- **PASS**: largest UI scale survives. At 200% text on phones the game screen scrolls (by 104px at 390×844, 394px at 320×568) rather than shrinking the board below `min(62vw, 240px)`. Nothing overlaps or clips (f.js).
- **PASS**: rotation and resize (1-column map at 320@200%).
- **PASS †**: defaults from the device.
- **PASS**: smallest text.
- **N/A**: sliced panels.
- **PASS**: nothing depends on hover; gestures have tap alternatives.

### cross-cutting/no-overlap
- **PASS**: no sibling overlap except the intended count badges (scans `[]` in a.js; d2.js `{}`).
- **PASS**: checked at the narrowest and widest.
- **FAIL→FIXED**: three overlaps at 200% text.
  1. 320px map nodes ran off screen. The map can now drop to 1 column.
  2. The HUD level name hit the moves box. Goals now have their own row, plus the container query (f.js: `lvlOverMoves:false` at 320, 390 and 844).
  3. The board collapsed to one visible row (f shot). It now has a minimum height, and the screen scrolls instead.
- **FAIL→FIXED**: doubled strings widened `#app` past the viewport. Fixed with `minmax(0,1fr)`; d2.js re-run clean.
- **PASS**: containers sized from content; hit areas don't intersect; no text outside its container.
- **N/A**: stacked marks.
- **PASS**: reserved widths; declared layers.
- **N/A**: tooltips.
- **PASS**: nothing covers focus; one modal at a time; notices in reserved regions.
- **PASS [look]**: no toasts.
- **PASS, see menus**: nothing pressable moves when the legend or a font appears.
- **PASS †**: score floats offset.
- **PASS**: particles don't cover controls; safe area; thumbs.
- **N/A**: character or reticle.
- **PASS [look]**: dim layer covers the full screen.

### cross-cutting/colour
- **PASS**: every new rule uses palette tokens only.
- **PASS**: meaning table with collisions listed; per-screen budget.
- **PASS**: highest saturation on interactive and reward elements.
- **PASS**: contrast measured on the worst real background (glow `#1d5560`: 5.62).
- **PASS**: control edges ≥ 3:1.
- **PASS**: no colour-only meaning; orange vs blue.
- **N/A**: rarity.
- **PASS**: disabled text ≥ 3:1 with a second cue; state contrast rises; neutrals tinted; secondary text tinted; gradients have a meaning; ramps shift hue; shadows tinted; accent not indigo.
- **NOT VERIFIED [look]**: greyscale screenshot of the new screens. Not taken this round. Task states don't depend on hue: they differ by control and by row lightness.
- **PASS [look]**: palette from the world.
- **PASS †**: colour options change tokens.
- **FAIL→FIXED**: the primary hue appears on no panel, frame or badge. The current-node disc was coral and is now kelp. A search of every `coral` use leaves only `.btn.primary` and the red pebble gem colour.

### cross-cutting/never-stuck
- **PASS**: acknowledged < 100 ms.
- **PASS †**: indicator matches the wait; delayed and held.
- **PASS**: in-flight controls ignore presses; purchases and claims fire once.
- **N/A**: busy buttons.
- **PASS**: heavy work is small. Music is scheduled by a 100 ms lookahead.
- **NOT VERIFIED [look] †**: the spinner keeps moving through the whole load.
- **PASS †**: full-screen load has motion and a line; no wait over 10 s; the font wait times out.
- **PASS**: screen change starts on the press.
- **PASS**: input during waits. A claim repeat is ignored, not replayed.
- **PASS**: opening-press guard.
- **PASS**: saving is silent, with an inline line on failure.
- **PASS**: late content doesn't move controls.
- **PASS †**: a failed load stops its indicator.
- **PASS**: no empty while loading.
- **N/A**: skeletons.
- **PASS**: no animation blocks input; next-tick response in gameplay.

### cross-cutting/localisation
- **PASS**: growth (doubled sweep including tasks, start, offer, quick buy).
- **PASS**: no baked text; fallbacks.
- **N/A**: stacked marks; CJK.
- **PASS**: ≤ 80 glyphs per line; `Intl.NumberFormat`.
- **FAIL→FIXED**: number and unit on one line.
- **PASS**: overflow policy; no auto-shrink.
- **N/A**: RTL.
- **NOT VERIFIED †**: optical centring with fallback fonts.
- **N/A**: subtitles.
- **PASS**: 200% text with doubled strings.
- **PASS**: confirm copy names object and consequence.

### cross-cutting/motion-timing
- **PASS**: durations by type; interruptible; feedback < 100 ms; entrances from .94 with ease-out; faster exits; high-frequency actions not animated.
- **N/A**: popovers.
- **PASS**: stagger plays once.
- **PASS**: no animated size that layout reads; no idle visual loop.
- **PASS**: every transition stated (brief).
- **PASS**: UI timers on real time (the task clock uses `Date`).
- **PASS**: state changes on the action frame.
- **PASS**: small overshoot.
- **PASS**: each event class has its own sound (claim, goal complete, deny, music duck).
- **PASS †**: three haptic patterns; repeated sounds varied.
- **NOT VERIFIED [look]**: sound lands on the contact frame.
- **PASS**: strength by importance.
- **PASS**: no target moves under the player (task reorder waits until the screen is re-opened).
- **PASS**: ≤ 1 idle loop.
- **PASS**: the screen doesn't change while the player reads it.
- **PASS †**: loading delay and hold.
- **PASS**: reduced-motion replacements (e.js).

### cross-cutting/anti-slop
- **PASS**: direction written; no emoji; coral accent; chosen fonts.
- **PASS [look]**: not a dashboard.
- **PASS**: no placeholders; not everything in a card; no uniform grid; under 70% centred text; varied spacing and radius; not rounded-rect + shadow everywhere.
- **PASS**: no neon; no gradient text; no glass; no stretched sprites; no generated art; no accent stripes; no big-number cards; no pure black or white.
- **PASS [look]**: not ivory and serif; squint test.
- **PASS**: game-specific copy.

### cross-cutting/accessibility
- **PASS**: no colour-only info; contrast; orange vs blue.
- **PASS †**: flashes under 3 per second.
- **PASS**: reduced motion (e.js).
- **PASS †**: shake and flash sliders.
- **PASS**: Vibration switch plus strength slider.
- **PASS**: critical cues through two senses.
- **PASS**: reachable before play.
- **N/A**: subtitles (3 items).
- **FAIL (open) †**: pad remap.
- **N/A**: holds; hold-to-confirm.
- **PASS**: single presses; 200% text.
- **PASS †**: high contrast; colour options.
- **PASS**: volume by category plus a master Sound switch.
- **N/A (skill notes)**: timers outside gameplay. The daily reset isn't an action time limit, and the offer has no timer.
- **PASS**: settings persist.
- **PASS**: perception barriers fixed before assists; boosters are optional.

### moments/any-moment
Hold back: information-first puzzle; nothing repeats many times a second.
- **PASS**: feel statement; four tiers; next-tick change; layer order; impact on contact.
- **PASS**: every event has a sound (new: claim, goal, deny, quick buy, music duck).
- **PASS †**: repeated sounds varied.
- **PASS**: eased and overshooting; the board stays readable; control isn't taken beyond what the player committed to.
- **PASS †**: buffer `G.queued`.
- **N/A**: grace windows.
- **PASS †**: forgiving input; one trauma value; directional shake.
- **PASS**: full-screen effects only on the win; traces and reactions; settings multipliers.
- Player toggles: shake ✓, flash ✓, haptics ✓, reduced motion ✓.

### moments/turn-based-puzzle
- **PASS †**: pick, commit, ordered resolution, staggered clear, escalation, pitch steps.
- **PASS**: input buffered; solved board ripples.
- **PASS**: invalid move, nothing lost (a.js: moves 17 → 17, lane says "No match: a swap needs 3 in a row").
- **PASS**: losing is soft, with the way back first (declinable offer, text Give up, Try again focused).
- **PASS**: board readable; information-first; next tick; no unskippable sequence > 1 s.
- Player toggles: speed ✓, flash ✓, haptics ✓.

### moments/pickup-currency-levelup (chain, coins, task rewards)
- **N/A**: idle pickups; XP and level-up (4 items); combo timeout and break.
- **PASS**: coins pop at the counter; rising, capped blips; counter reacts on arrival (a04/a05); burst then home; staggered arrivals.
- **PASS †**: chain pops.
- **PASS**: tabular counters; rate-limited; nothing hidden.
- Player toggles: flash ✓, haptics ✓, reduced motion → counter highlight ✓ (e.js).

### moments/purchase-build-open (shop, quick buy, continue)
- **PASS**: affordability shown before, price updated after (offer 60 → 120; b.js).
- **PASS**: buy sound and the pill drains (540 → 420).
- **PASS**: the item reacts (pick selected and bumps; shop art bumps).
- **N/A**: build ghost, placement, rapid placement, chest (3 items), door, checkpoint, reveal skip.
- **PASS**: save doesn't block; a failed buy says what is missing (c.js); granted before the animation.
- Player toggles: flash ✓, haptics ✓, reduced motion ✓.

### moments/win-lose
- **FAIL→FIXED**: the decisive moment. The freeze, flash, ripple and fanfare were there; the music change wasn't, because there was no music. Music now ducks on the win.
- **PASS**: input guard; one flash; results in sequence and skippable (e.js); losing shorter and softer; title, sound and icon differ; top tier only here.
- **PASS**: fixed-time totals; beats; any press completes; rewards first; no more than 1 s without a skip.
- Player toggles: flash ✓, shake ✓, haptics ✓, reduced motion ✓.

---

## 3. Report

**Checklists run:** ui/any-screen, hud, menus, settings, popup-dialog, shop-purchase, inventory-lists, reward-claim, level-result, loading-empty-error, tutorial-ftue; components/button, text-and-numbers, icon, panel-card, controls, bar-meter-timer; cross-cutting/accessibility, anti-slop, colour, input-and-focus, localisation, motion-timing, never-stuck, no-overlap, responsive; moments/any-moment, turn-based-puzzle, pickup-currency-levelup, purchase-build-open, win-lose.

**Fixed during audit:**

Rules from the checklists:
- **Score bar:** it printed "score / goal" while the fill ran to the 3-star mark. It now prints the score only.
- **Item counts:** one top-right badge everywhere, gold "+" at zero, a check when done.
- **Map current node:** it was coral (the primary hue); now kelp.
- **Empty result stars:** now recesses instead of grey outlines.
- **"+" badge contrast:** 3.86 → 7.66.

Bugs found while playing:
- **Claim repeat:** a double Enter on Claim opened the next row's Go. Go is now covered by the claim lock.
- **Focus return:** focus didn't come back to the map chip after Bag, Shop or Tasks.
- **Class clash:** the gem art class collided with the board's `.gem` class.
- **Gift row:** its label showed before its value.

Layout at large text and long strings:
- **Doubled strings:** they widened the app grid past the viewport.
- **320px map at 200%:** nodes ran off screen.
- **HUD at 200%:**
  - The level name broke letter by letter and hit the moves box.
  - The board collapsed to one visible row.
- **Split numbers:** star thresholds and the reset clock could split across lines.
- **Task rows:** the action wrapped under the text.
- **Zero pick label:** it read "50 to buy".
- **Goal chips:** they were cards inside a card.

**Not verified (needs a human look or listen):** sounds landing on contact; music feel and level; haptics; spinner motion; optical centring with fallback fonts; a greyscale pass of the new screens.

**Not applicable:** attack-melee, attack-ranged, hit-landed, take-damage, death-respawn, block-parry-charge-ability, jump-land-dash (no such events). Within the checklists: subtitles, TV, rarity, odds, real money, skill tree, leaderboard, drag and drop, cooldowns, health, energy, XP and level-up, chests and doors, login calendar and streak.

**Open questions (yours to decide):**
1. **Board cell size on small phones.** At 320×568 the board is height-limited to 27px cells now that goals have their own HUD row. It is 42.8px at 390×844, and was 36px at 320 in the previous build. Options: a 7×7 board on short screens, goals moved beside moves, or accept.
2. **200% text on phones.** The game screen scrolls (104px at 390×844) rather than shrinking the board further.
3. **Legend on short touch screens.** On touch screens 640px tall or less, the reserved legend strip appears only on the first key or pad press, which shifts the layout once. This trades the "nothing moves on device switch" rule for board size.
4. **Gold means two things.** Gold is both "earned" and the "+" get-more sign. The skill only bans the primary colour for get-more; a third hue would break the one-accent budget.
5. **Several Claim buttons.** If several tasks are claimable, several coral Claims show at once.
6. **Continue price.** It rises 60 / 120 / 180 coins within one try of a level.
7. **Back on the continue offer.** The first Back focuses Give up and the second gives up. A literal "Back closes the dialog" would lose the run in one press.
8. **Still open from the previous audit †:** controller remapping, the gesture-zone margin, fractional icon positions.

---

## Pass 4: bars pinned, main view fills, bottom tab bar, separators (owner report from an iPhone in a framed viewer)

Backups of the previous build: `index.v3.html` and `audit.v3.md`. Screenshots for this pass are in `shots/v4/`. The `before-*` files show the build before this pass.

### 1. Declare

```
Cases: every hub screen (map, bag, shop, tasks), the game screen (HUD, board, tray), win/fail, title. New: a bottom tab bar
  (components/controls, ui/menus), bar and main-view surfaces, separators, input hints with no reserved space.
Direction: unchanged. The tide pool at dusk: sand panels, sea-glass pebbles, coral used only for the primary action, kelp for
  selection, gold for rewards. New surface roles: the bars are the dark shore (#07212a) and the main view is the lit pool
  (a tide-700 to tide-850 gradient). A 1px sea-glass hairline (tide-300 at 30%) marks every bar edge.
Targets: phones in portrait 320x568 to 430x932, including a framed viewer (390x744, 390x664); landscape phones (844x390);
  desktop 1440x900 with mouse and keyboard; controller through the existing standard mapping.
Per screen: hubs: primary = Play on the level card (map), Buy (shop), Claim (tasks), Open the Shop (empty bag). Back = top-left
  button or Esc/B, the tab bar on every hub. Game: primary = the board, back = Pause.
Per element (tab): rest, hover (fine pointer only), pressed (icon drops 2px), focused (inset 3px ring), current (kelp pill
  plus a lit top edge; the centre tab becomes a kelp disc). Not disabled: every tab always leads somewhere.
Per transition: switching tabs is a cut (0ms), because it is a high-frequency action. Other screen changes keep 150ms out and
  220ms in. An interrupted switch cancels the running fade.
Colour: no new hues. Kelp = current tab and focus, gold = claimable badge, tide-100 = count badge, coral is not used in the bar.
```

### 2. What changed

- **Frame:** `#app` is now `[stage | tab bar]`. Every screen is `top bar | .main | bottom bar`. Bars paint edge to edge, with their content inset by the safe area (`--st/--sb/--sl/--sr`). A `.band` padding trick centres content in a per-screen width `--cw` (520px hubs, 720px landscape, game `min(760, max(520, 100dvh-240))`), so backgrounds stay full-bleed on desktop.
- **Key legend strip removed (§22):** nothing is laid out for hints any more. Once a key or pad is used:
  - Hubs: the hints are drawn over the tab bar's label row (`#tabhint`). They hide while focus is inside the tab bar, so the labels come back.
  - Game: key caps sit on the three boosters and Pause (absolute overlays). Move/Pick/Pause hints show in the HUD message lane when it is idle.
  - Title, results and dialogs: a floating pill (`#legend`, pointer-events none). `placeLegend()` tries the bottom, then the top, and hides it if both would touch anything pressable.
- **Game:** the HUD and score bar now form the top bar. The board's main view is the lit pool, and the tray sits in a pinned bottom bar. The board is sized `min(100cqw, 100cqh)` of the remaining area and centred. Short phones (≤700px tall) get tighter padding. In landscape the right column (HUD over tray) is the bar and the board's pool takes the left.
- **Tab bar (mobile-patterns §2):** Shop · Bag · **Map** (centre, raised sand disc) · Tasks · Settings. It is one shared element, placed identically on every hub screen.
  - Tabs are siblings: switching resets the back stack to title > map. Back from Bag/Shop/Tasks goes to the map and focuses the tab you came from.
  - Arrow keys reach the bar from the screen above. Left/right stay inside the bar and wrap.
  - The bar is inert under dialogs.
  - The bag badge hides at 0 and updates on the shop screen when you buy.
- **Separators (visual-language §17):**
  - Hairlines on both bar edges, plus a soft edge shadow.
  - Vertical dividers between tabs, between Pause and the level name in the HUD, and between task text and its action.
  - A rule between the HUD status row and the score.
  - Result tally rows ruled edge to edge (the column gap was removed so the rules don't break).
  - Rules between map facts ("Goal 2,500 | 20 moves") and on the start dialog facts, above the level card's sentence, above shop buy rows, above the bag detail's "how to use" line, and between settings rows.
- **Map:** the old chips row is gone. The map panel fills the main view and is top-anchored, so the level card's height never shifts the nodes. In landscape the level card sits beside the map instead of under it. The map keeps a minimum of one row of levels (at 200% text the main view scrolls).
- **Lists:** the bag, shop and task lists scroll right up to both bar edges.

### 3. Measurements (touch context: hasTouch, isMobile, DPR 3; desktop with a mouse)

At 390×744 (iPhone minus the viewer bar):

| | Before | After |
|---|---|---|
| Blank band under the tray (game) | 94px (78px reserved legend + 16px padding) | 0: tray bar bottom = 744 |
| Blank band under the level card (map) | 94px | 0: tab bar bottom = 744 |
| Board | 324×324 (40.5px cells), height-limited | 358×358 (44.75px cells), width-limited, centred in a 403px pool (22px above and below) |
| Main view | stacked from the top | game 236→638; hubs 69→669 |

All target sizes (top bar top / main / bottom bar bottom, board):

| Size | Hub top bar | Hub main | Tab bar | Game top bar | Game main | Tray bar | Board |
|---|---|---|---|---|---|---|---|
| 390×744 | 0–69 | 69–669 | 669–744 | 0–236 | 236–638 | 638–744 | 358 |
| 390×664 | 0–69 | 69–589 | 589–664 | 0–228 | 228–562 | 562–664 | 319 |
| 320×568 | 0–69/70 | 69–493 | 493–568 | 0–228 | 228–466 | 466–568 | 223 (was 216) |
| 430×832 | 0–69 | 69–757 | 757–832 | 0–236 | 236–726 | 726–832 | 398 |
| 844×390 | 0–69 | 69–329 | 329–390 | right column 0–239 | left 0–390 | right column 285–390 | 366 |
| 1440×900 mouse | 0–69 | 69–825 | 825–900 | 0–236 | 236–794 | 794–900 | 535 |

- No horizontal scroll at any size. No page errors.
- **Input switch:** pressable positions were recorded on the game screen before and after the first key press at every size: 0 moved. On the 1440 map (mouse → keyboard): 0 moved. In the level-start dialog (keyboard → mouse): Play did not move.

### 4. Audit

Checklists run: ui/any-screen, ui/menus (tab bar as hub menu), ui/hud, ui/inventory-lists (map), components/controls (tab bar), components/panel-card, cross-cutting/responsive, no-overlap, input-and-focus, colour, never-stuck, motion-timing, localisation, anti-slop. Only the items this pass touches are listed. Everything else stands as in pass 3.

**ui/any-screen**
- pass [look] Bars and main view are different surfaces with a line between. Greyscale (`shots/v4/grey-390x744-*.png`): bars L≈28, main L≈45–60, a hairline at each edge.
- pass [look] Lists and label-value blocks have dividers: tally rows, settings rows, map facts, shop buy rows. Task and shop cards are separate panels.
- pass [value] Where the player is: the current tab is marked (aria-current, kelp pill, lit edge) and the title sits in the top bar.
- pass [value] Back in the same place: the top-left back button on every hub, and Esc/B. Back from a tab returns to the map with focus on that tab (tested: s-shop → s-map, focus `b-shop`).
- pass [value] Safe area: bars pad by `env(safe-area-inset-*)`, and backgrounds bleed into the insets.
- pass [value] Checked at narrowest and widest: 320×568 to 1440×900, plus 844×390.
- pass [value] Text minimum: tab labels are 14.4px, the same as the game's smallest body text, and capped there so five fit at 320px.
- pass [value] Contrast: tab labels tide-200 on #07212a ≈ 11:1; the current label is white; hint keys are tide-950 on tide-100.

**responsive / touch-responsive**
- pass §21 Bars pinned, main fills: see the table. The board grows with height (319 → 358 → 398) and centres in its pool.
- pass §22 No reserved strip: the `#legend` strip is gone. Hints only overlay a bar label row, the HUD lane or empty space, and are hidden where they would touch a control.
- pass §14 / mobile-patterns §2 Frequent hub navigation is in the bottom tab bar, within thumb reach. The core loop (Map) is the raised centre. Same order on all four hubs.
- pass §1 Tab targets ≥ 57×64px at 320px wide.
- pass [value] 200% text, 320×568:
  - Hub main views scroll between pinned bars.
  - Tab labels fit after capping.
  - The game screen scrolls by 291px (the board keeps 206px). At 390×844 at 200% it scrolls by 35px, down from 104px in pass 3.

**no-overlap**
- pass §15 Nothing pressable moves on input switch (measured above). The hint pill and the tab hints are `pointer-events:none`, so a press resolves to the control under it.
- fixed: the map nodes shifted 1–4px when the selected level's card changed height (with `align-content:space-evenly`). The map is now top-anchored.
- fixed: the hint pill was squeezed to half the viewport (`left:50%` shrink-to-fit) and wrapped to 86px. It is now `left/right:16px; width:fit-content; margin:auto`.
- fixed: the tab hint strip overflowed by 3px at 320px. Gaps were tightened; it now fits exactly at 320.
- fixed: the tab hints and the dialog pill showed together. Now only one hint set shows at a time.
- fixed: at 200% text the map panel collapsed to 0 height. It now has a minimum of one row and the main view scrolls.
- fixed: at 200% text on 320px the game bars overflowed and clipped. The game screen now scrolls.

**input-and-focus / controls / menus**
- pass Focus reaches the tab bar from the content above, with arrow keys or the d-pad.
- fixed: left from the first tab jumped to the top-left back button. Left/right are now confined to the bar.
- fixed: the tab bar did not wrap. It now wraps (Settings → Shop, tested).
- fixed: the focus ring on a tab was clipped by the screen edge. It is now drawn inset (`outline-offset:-4px`).
- pass The bar is inert under dialogs (tested with the Settings tab). Closing the dialog returns focus to `b-settings3`.
- pass The selected tab has a second cue (pill and lit edge, plus the disc for Map). The label weight doesn't change.
- fixed (motion-timing §7, controls): tab switching faded like a screen change. It is now a cut (`show(..., {instant:true})`), with exactly one `.screen.on` after a rapid switch.
- pass Prompts switch live: key caps read 1/2/3/P on keyboard and X/Y/RB/Start on a pad. The tab hints use the remapped keys.
- partial: "The button legend sits in one constant place" (focus-navigation §20). There is one place per screen family (tab bar label row, HUD lane, floating pill), not one place for the whole game. That is what §22 asks for. See open question 2.

**hud**
- pass HUD sections are divided (vertical rule after Pause, horizontal rule above Score). Counters are unchanged (tabular, reserved).
- pass Key caps on the boosters sit in the corner opposite the count badge, so the two never collide.

**colour / anti-slop**
- pass No new hues. Coral stays only on primary buttons. Kelp is used for the current tab. Neutrals are tide-tinted, never black.
- pass [look] The bars read as dark shore and the pool as lit water, not a dashboard. The centre disc reuses the map's level-disc art.

**never-stuck / localisation**
- pass Tab presses answer at once: it is a cut, and SFX.press plays.
- pass Overflow policy: tab labels are nowrap with an ellipsis as a last resort. At 320px at 100% and 200% none truncate (measured `scrollWidth ≤ clientWidth`).

### 5. Not verified (needs a human)
- A real iPhone inside the owner's viewer: safe-area insets with a notch and home indicator, and whether the viewer's own bar overlaps `env(safe-area-inset-top)`. Playwright reports 0 insets.
- [look] Whether the 14px raised Map disc above the bar edge reads as "centre tab" or as a stray overlap on the owner's device.
- [look] The hairline weight on a real 3x panel (1 CSS px = 3 device px). It may want 0.5px.
- A controller pass for the tab bar: the code path is shared with the keyboard, but no physical pad was used.
- Mouse and controller used at the same time (input-and-focus §26).

### 6. Open questions
1. **Fifth tab.** The tab bar holds Shop · Bag · Map · Tasks · Settings. Settings opens a dialog rather than a destination; it was added so Map can sit in the centre of an odd count, and because the hubs had no way to reach Settings. Alternatives: four tabs with Map off-centre, or a gear in the top bar and a different fifth destination later.
2. **Hint location varies by screen.** On hubs the key hints replace the tab labels until focus enters the bar. On the board they live in the message lane, after the first tutorial line clears. On title, results and dialogs they float, and are hidden on phone-portrait results where both spots would cover a button. Is that acceptable, or should keyboard hints be dropped on touch devices entirely?
3. **Desktop mouse users no longer see keyboard hints** until they press a key. §22 requires this, but pass 3 showed them by default.
4. **Tab labels stop growing at 14.4px**, the way platform tab bars do, so five fit at 320px with 200% text. The labels are not enlarged for those players, though aria-labels carry the names.
5. **Game top bar height.** At 236px it is about a third of a 744px screen, because it holds the 2-line message lane and the goals row. Moving goals beside Moves would give the board about 40px more on short phones.

---

## Pass 5: visual restyle, "Grumble Keep" (villain-lair family)

Backups: `index.v4.html`, `audit.v4.md`. Screenshots: `shots/v5/` (390×744 and 320×568 touch, 1440×900 mouse and keyboard, 844×390 landscape, greyscale game, map and start).

### Declare

- **Cases:** title, map, bag, shop, tasks, settings, level-start popup, game HUD and board, pause, continue offer, win, lose. Components: button, icon, panel-card, controls, text-and-numbers, bar-meter-timer.
- **Direction:** Baron Grumble's keep, a cartoon villain's lair where you spoil his schemes by matching the trinkets he hoards. The material is deep violet stone with gold-trimmed chrome. Pieces are chunky glossy toys. Feel: "a cheeky heist in a purple castle, loud but tidy."
- **Names:** the game is "Grumble Keep", the map is "The Keep", the shop is "Black Market". Boot copy reads "Unlocking the keep…". Pieces are called trinkets. The storage key `seaglass-cove-v1` and task id `pebbles` are kept for save compatibility.
- **Style values** (CSS header + `:root` tokens):
  - Light comes from the top. A raised element has a lighter top, a gold rim and a dark lip. A sunken element has a dark inset top and no rim.
  - Outer line 2px. Rim 4px, or 2px on tiles under 48px. Highlight 2px. Radii 6/14/26/pill.
  - Panel padding 12px (inner 14, tiles 6). Text 14.4/18/28px at weight 700/900; the logotype is the one exception.
- **Colour:**

  | Colour | Means |
  |---|---|
  | Violet `#1a0b3d`→`#2a1160` world; cards `#6339bf`; inner panels `#411c8d` | Surface only |
  | Gold rim (`#fff2b0`/`#ffcf3a`/`#f39a12`/`#c76506`) | Chrome only: a line, never a status |
  | Gold fill | Earned: coins, stars, score fill, claimable badge |
  | Green `#3cc81c` | Act now. At most one per screen. |
  | Red | Close button and alerts only: low moves, shortfall, danger text. Never on count badges. |
  | Sky `#8fe8ff` | Focus, selection, current tab or node, "on" |
  | White disc with dark digits | A count |
  | Lilac "+" disc | Get more. Deliberately not gold, which resolves the earned-vs-get-more ambiguity. |

- **Pieces:** each colour has its own silhouette, so the board reads in greyscale. Red bomb (round with a cap), orange crate (square), ice shard (triangle), blue diamond, pink rune (hexagon), white ghost. There is no green or purple piece, so neither competes with the button or the world.
  - Each piece is built the same way: a base, one lo-tone shadow (the shape at 0.86 scale, offset), one highlight, and a closed dark outline.
- **Type:** a heavy rounded system stack: ui-rounded → SF Pro Rounded → Arial Rounded MT Bold → Varela Round → Nunito → Trebuchet MS. Display text gets an 8-direction dark outline plus a drop shadow. There is no web font fetch.
- **Compact HUD (owner request):**
  - Row 1: [Pause 48] · [small level label above the goal tiles, one row] · [Moves plaque, the largest number].
  - Row 2: a slim score bar (Score | bar with star ticks | value / goal).
  - The message lane left the bar. It is now a toast pinned over the board's top edge (pointer-events none). Keyboard hints auto-hide after 5s.

### Board size before and after (measured, `#board` width; top bar = `.gamebar` height)

| Viewport | v4 top bar | v4 board | v5 top bar | v5 board |
|---|---|---|---|---|
| 390×744 | 236 | 358 | 122 | 374 |
| 320×568 | 228 | 223 | 113 | 304 |
| 320×568, level 4 (two collect goals) | - | - | 113 (was 162 before the narrow container rule) | 304 |
| 844×390 landscape | - | - | side panel | 366 |
| 1440×900 | - | - | 122 | 637 |

Hub top bars: 67px at 390, 320 and 1440 (320 was 81px because "Black Market" wrapped; the hub title now steps down to 18px under 360px wide).

### What changed

- **Whole stylesheet replaced.** Tokens are at the top and used everywhere.
- **Rim construction:** padding-box face plus a border-box gold gradient, with box-shadow for the outer line, hard drop, inner highlight and lip.
- **Buttons:** green primary, violet secondary, dark violet tertiary, and grey hatched disabled with a grey rim. Close is a red disc.
- **Shop:** Buy changed from primary to secondary, so the shop shows zero greens.
- **Tasks:** only the first claimable Claim is green.
- **Tab bar:** the current tab is a sunken socket with a sky ring. Home is a gold-rimmed disc. Labels use the body face, capped at 14.4px, with an outline clip margin.
- **Count badges:** white disc, lilac "+" for zero, sky check when done, gold when claimable.
- **Moves plaque:** light plaque with dark digits, plus a red ring when moves are low.
- **Board:** lavender checker with a gold rim.
- **Map nodes:** gold-rimmed discs. The current node is a white disc with a sky ring. Locked nodes are sunken with a grey rim.
- **New painted SVG art:** hammer, die (shuffle), hourglass (+5 moves), Baron Grumble crest (title), repainted coin. A new hourglass icon replaces the wave on the fail badge.
- **Level-start dialog:** Play is sticky at the bottom of the scroll on short phones.
- **Removed:** the Google Fonts links. The page makes no external requests.

### Checklist results

**colour**
- Palette with one meaning per colour: pass. See the table above.
- Green budget: pass. Counted on every screen by script: title 1, map 1, bag 1, shop 0, tasks 1, settings 1, start 1, game 0, continue 1, lose 1, win 1, at all three sizes.
- Second cue beside every colour: pass.
  - Low moves adds a red ring, the label changes to "Last", a toast reads "Only N moves left", and a sound plays.
  - Locked nodes show a lock glyph.
  - Done badges show a check.
  - Pieces are told apart by shape. Greyscale shots `grey-390x744-game.png` and `-map.png` read fully.
- Text contrast:
  - Body text on violet: pass.
  - Dark digits on white badges and the Moves plaque: pass.
  - White label on the green face, without its outline: about 2.1:1, fail on a strict reading. With the 8-direction dark outline the glyph edge sits on near-black. See open questions.

**anti-slop**
- The game has a declared direction and its own names and art: pass.
- No generic app gradients or glass: pass.
- One family of rim, lip and radius: pass.

**button**
- All states present (rest, hover, pressed, focus with a sky ring, disabled with a reason line such as "Need 10 more coins", busy guard): pass. Code and shots `320x568-shop.png`, `1440x900-kbd-*`.
- Labels centred on cap height: pass. Measured on Play and Settings: caps sit 17.8px from the face top and the baseline 16.8px from the face bottom (15.8/14.8 on Settings), a 1px skew with the 4px lip excluded. The earlier `.08em` nudge was removed.

**icon**
- One line family drawn in SVG, with painted art for boosters: pass.
- No emoji: pass.
- Stroke weight: partly fails. Line icons drawn through `<use>` scale their stroke with size, and `vector-effect` does not apply through `<use>`. Large stars were corrected to stroke 1.3.

**panel-card**
- Cards opaque with the same rim everywhere: pass.
- Nested radii concentric (outer 26 / inner 14 with 12 padding): pass.
- Dim overlay reaches all edges: pass. See `*-start.png` and `*-kbd-pause.png`.

**hud**
- Moves is the largest number: pass.
- Fixed-width digits: pass.
- Nothing in the HUD overlaps: pass. Scripted rect test on goals, count badges, Moves, Pause, label, bar and value at 320 L4, 390 L7, 844×390 L1/L4 and 1440 L4: zero overlaps.
- Dark bar surface with gold edge line and separators: pass.
- Top bar within 120px at 390×744: 122px. Two pixels over; accepted as "about 120".

**any-screen**
- No horizontal scroll at 320, 390 or 1440: pass.
- No page errors: pass.
- Tray clears the home indicator through safe-area padding: pass in code; not tested on a device.
- Settings live in the tab bar, not among the boosters: pass.
- No label below 14.4px: pass.

**Screen checklists (menus, settings, popup-dialog, shop-purchase, inventory-lists, reward-claim, level-result)**
- Flows, guards, focus order and default focus are unchanged from pass 4.
- Re-checked by playing real moves on touch at 390 and 320, and with the mouse at 1440: start → game → continue → give up → lose → retry → win → next.
- Keyboard: map focus lands on the current node; the start dialog focuses Play; pause focuses Resume; the board cursor shows a sky ring. Result: pass.
- Tab labels fit at 320 with 100% and 200% text: pass after the fix (Settings measured 58/58).
- Win screen: stars, a tally card with Score, Goals, Coins and Gift, and one green Next level: pass.

### Fixed during this pass

- The dialog close button was violet; fixed by raising its selector's specificity.
- The score-goal check icon rendered filled; the fill now applies only to `.fill`.
- The win stars' outline was too thick.
- The fail badge still used the wave icon.
- HUD count badges overlapped the level label; the old `.hudgoals` rule was removed.
- The toast overflowed at 320; it now has a max-height and shorter copy.
- The hub bar wrapped at 320.
- Two collect goals wrapped at 320; the narrow container rule fixes it. The same rule applies inside the 300px landscape column.
- "Settings" was truncated in the tab bar at 320.

### Not verified (needs a human look)

- Real-device font. Chromium on this Mac resolved Arial Rounded MT Bold or Nunito. On Android without either, the stack falls to system-ui, which is not rounded.
- Motion and feel of the restyled pieces in clears, cascades and specials. Only still frames were inspected.
- Sound and haptics are unchanged and were not re-checked.
- Safe-area behaviour on a notched device.

### Open questions

1. **Green button label contrast.** It is about 2.1:1 face-to-fill, about 4.5:1 or better counting the dark outline as the glyph edge. Should the skill count text outlines toward contrast? If not, the green needs to darken to roughly `#2a9a10`, which loses the "bright" brief.
2. **One primary in a shop of many Buys.** I made every Buy secondary and let the price carry the call. An alternative is to make the single affordable item primary.
3. **Three text sizes vs logotype and HUD numerals.** The Moves digits and the logotype sit outside the 14.4/18/28 ramp. I treated them as display exceptions.
4. **Top bar at 122px, not 120.** Trimming 2px more means a 16px score bar or a smaller Moves plaque.
