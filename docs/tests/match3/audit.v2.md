# Sea-Glass Cove — game-polish audit

Skill: `~/.claude/skills/game-polish/` (SKILL.md workflow: declare → build → audit → report).
Original file kept at `audit/index.original.html`; the fixed game is `index.html`.
Evidence: play-test scripts in `audit/` (`play1.py` … `play6.py`, `lib.py`, `contrast.py`, `capcheck.js`), screenshots in `audit/shots/`.
All play-testing used a private headless Chrome (Playwright, `channel="chrome"`) launched by those scripts, with real input:
touch taps and CDP touch swipes on a 390×844 phone, mouse drags/clicks and keyboard on 1280×800, a mocked standard-mapping
Gamepad API (button presses driven through `navigator.getGamepads`), and switches between them mid-level
(touch → keyboard → touch; mouse → keyboard → mouse; pad → mouse). Game state was only *read* from the page (e.g. `findMove(G.grid)` to know where a legal swap is); every action went through input events.

Legend: **PASS**, **FAIL→FIXED** (failed on the original, fixed, re-checked), **FAIL (open)** (failed, not fixed — needs a decision, see Open questions), **N/A**, **NOT VERIFIED** (a `[look]`/sensory item I could not judge).

---

## 1. Declare — brief for what the game already is

```
Cases: ui/any-screen, ui/menus (title + pause), ui/hud, ui/settings, ui/popup-dialog (pause, confirm, settings),
  ui/shop-purchase, ui/inventory-lists (booster bag, level map), ui/level-result (win, fail), ui/reward-claim (win coins),
  ui/loading-empty-error (empty bag, storage blocked, font load), ui/tutorial-ftue (first-level hint, special-pebble hints),
  components/button, text-and-numbers, icon, panel-card, controls, bar-meter-timer (score bar),
  cross-cutting/* (input-and-focus, responsive, no-overlap, colour, never-stuck, localisation, motion-timing, anti-slop, accessibility),
  moments/any-moment, turn-based-puzzle (swap, match, cascade, invalid swap, shuffle, hammer), pickup-currency-levelup (chain counter,
  coins flying to the counter), purchase-build-open (shop purchase), win-lose.
  Not opened (nothing like them in the game): attack-melee, attack-ranged, hit-landed, take-damage, death-respawn,
  block-parry-charge-ability, jump-land-dash.
Direction: a tide pool at dusk. Materials: dark sea-water (teal "tide" ramp) behind everything, sun-bleached sand panels,
  glossy sea-glass pebbles with a top-left highlight, brass-gold for things earned. Type roles: Fredoka (rounded display:
  titles, buttons, numbers) + Nunito (body, labels). Feel: "a calm, tactile pebble puzzle — clear first, juicy second,
  big only when you win."
Targets: portrait phones first (320×568 … 430×932, touch; landscape phone 844×390 supported), tablets 1024×768, desktop
  1280×800 … 1920×1080 and ultrawide 2560/3840×1080 with mouse + keyboard; standard gamepad optional. English only.
Per screen (primary action · states · default focus · back):
  Title: Play · ideal, storage-blocked note, font-loading · Play · none (root)
  Map: Play/Replay in level panel · ideal, locked level selected · current level node · back arrow top-left → Title
  Game: swap pebbles · playing, busy (resolving), targeting (hammer), low moves, paused · board · Esc/B/pause button → Pause
  Bag: use/get boosters · empty (first use and used-up), owned · empty: "Open the Shop"; owned: last cell · back top-left
  Shop: Buy (one primary per offer panel) · affordable, unaffordable (lock + "Need N more coins"), bought, not-saved · first affordable Buy · back top-left
  Win: Next level · summary animating, complete, save failed · Next level · map icon top-left
  Fail: Try again · with/without +5 Moves in bag · Try again · map icon top-left
  Pause / Confirm / Settings dialogs: Resume / Keep playing (safe) / Done · — · that button · Esc/B closes one layer
Per element: buttons have rest, hover (fine pointers only), pressed (down + darker), focused (keyboard/pad ring), selected
  (aria-pressed: kelp face + inset ring), disabled-with-reason (aria-disabled + lock icon + text). Loading state omitted:
  no button triggers async work. Pebbles: rest, hover (fine pointer), picked (lifted + neighbours dashed), keyboard cursor, targeted (hammer).
Per moment (tier · layers):
  T1 pick / cursor step / menu tick: pose (lift), sound tick, haptic tick.
  T2 swap + match clear: pose (overshoot swap), staggered pop, sparks, rising-pitch sound, haptic thump, score float (interface).
  T2 invalid swap: swap-and-return, small shake, dull sound, double haptic, hint line; nothing lost.
  T3 line/prism activation, hammer, chain ≥2: adds beam, board flash (≤2/s), camera shake (trauma²), faster resolution after chain 3.
  T4 level won: freeze beat 0.9 s (skippable), full-screen flash, confetti, board ripple, fanfare, then the summary beats.
  Level lost: soft two-note sound, "Out of moves" note, 0.65 s, Retry first.
Per transition: screen in 220 ms cubic-bezier(.2,.8,.2,1) opacity+translateY, out 150 ms ease-in, interrupt = cancel and
  jump to the new screen; dialog in 220 ms scale .94→1 + opacity, out 140 ms; button press 90 ms ease-out translateY;
  swap 150 ms overshoot; pop 170 ms; fall ≤416 ms with bounce; coin count-up 450 ms; score count-up 600 ms; any press
  during resolution fast-forwards (×0.4); reduced motion swaps every move for a fade.
Colour (one meaning each):
  tide (teal ramp) = water / neutral surfaces and text; sand = panels and secondary buttons;
  coral = the primary action (and the "next level" node, which is the same action) — collision listed, kept apart by shape (disc vs button);
  brass gold = earned rewards (coins, stars, score fill, chain text);
  kelp blue = selection, focus, current position, owned-count badges;
  rose = warning / shortfall, always with an icon and words;
  gem hues (red, amber, green, blue, purple, pearl) = pebble identity only, always paired with a distinct shape.
  Collision: purple gem vs no UI purple; gold stars vs gold coins (both "earned", intended).
HUD classification: everything is non-diegetic overlay except score floats, which are spatial (on the board).
```

---

## 2. Audit — every item

### ui/any-screen
- PASS — exactly one primary per screen/panel: Title Play; Map panel Play; Bag empty "Open the Shop"; Shop one Buy per offer panel; Win Next; Fail Try again; dialogs Resume / Keep playing / Done (code + screenshots).
- PASS — screen states designed: empty bag, storage blocked (`p4-08`), partial N/A (local data), offline works (local file + font fallback); loading added (FIXED below under loading-empty-error).
- PASS — every interactive element has its states (see Button).
- PASS — one element focused on open: `show()` focuses `[data-focus]` / last focused; play1/2 STATE traces show focus on b-play, current node, board, b-next, b-retry.
- PASS — back closes one layer, shown in the same place (top-left arrow/map/pause icon; Esc/B): shop→map→title traced in play4.
- PASS — screen says where you are: headings "The Cove", "Booster Bag", "Tide Shop", "Level N", result titles.
- PASS — safe area: `#app` padded by `env(safe-area-inset-*)`, layout is flex/grid anchored.
- PASS — checked at narrowest and widest: 320×568 … 3840×1080, 844×390, 1024×768 (play3 sweep).
- FAIL→FIXED — text minimum size: smallest text was .72rem (11.5px; 14.4px on the 125% desktop default, under the PC 18px floor). Raised every label to ≥ .9rem (14.4px phone / 18px desktop). Re-checked: sweep reports no text < 12px.
- PASS — text contrast: `audit/contrast.py`, all text pairs ≥ 4.5:1 (lowest 4.92 white on coral, 5.60 coral-300 tag), measured on the brightest part of the background gradient.
- PASS — no meaning by colour alone: locked = lock icon, low moves = "Last" label + ring, unaffordable = lock + text, stars filled vs outline, gems = shapes (greyscale screenshot `p5-game-grey.png`).
- PASS — colour meanings kept, collisions listed (colour table above).
- PASS — changing numbers use tabular digits (`.num`) in reserved slots (coin pill 4.2ch, moves 2ch, tally 6ch).
- FAIL→FIXED — labels fit translation growth: pseudo-localised (doubled) strings overflowed map chips, map Play, bag detail heading, shop note, confirm buttons, bag cell names. Fixed with wrapping containers (see no-overlap). Re-checked in sweep3.
- FAIL→FIXED — radii/spacing from scales, concentric: buttons (16px) inside 24px panels with 16px padding were not concentric. `--r-s` is now 8px (= 24 − 16) and used for buttons/art on panel padding; highlight radius follows the button radius.
- PASS — tighter spacing inside groups than between (4–8px inside rows, 12–24px between).
- PASS [look] — aligned to intentional edges (screenshots p1-*, p2-*).
- PASS — icons one family, no emoji (inline SVG sprite, 24-unit line icons).
- PASS — every failing action ends in a visible result: invalid swap message, locked level nudge, unaffordable flash, save failure lines.
- PASS — destructive actions confirmed or undoable: quit/restart confirm dialogs; settings reset has undo.
- PASS — feedback < 100 ms: pressed transform measured 32 ms after pointerdown (play4).
- PASS — no animation blocks input: screens/dialogs are interruptible; board input during resolution is queued/fast-forwards.
- PASS [look] — UI from the world (sand panels, sea-glass pebbles, tide water).
- PASS [look] — squint test: greyscale/blurred view keeps board, moves box and primary buttons first.
- PASS — zero / max / overflow: coins 0, 999, 999,999 ("999.9K"), 12,345,678 ("12.3M") fit without moving the title (play5); 0 boosters, 99+ cap.
- FAIL→FIXED — no overlap or clipping at extremes: at 200% text on 320×568 the map Play button, "Level 4" HUD title ("Le…"), confirm buttons and bag detail clipped. Fixed (see no-overlap); sweep3 re-run clean except intentional overlaps.
- FAIL→FIXED — sentences built from values: fail screen said "Your boosters are still in the bag." even with an empty bag. Now "Boosters from the Shop can help next time." / "You have 1 booster…" / "You have N boosters…".

### ui/hud
- PASS — readable over brightest/darkest: HUD sits on the plain water backdrop, never over the board.
- PASS — glance values are bars: score bar with star ticks.
- PASS — persistent status at the edges (top), moment info near the action (score floats on the board).
- PASS — only decision info: level, moves, score/goal, message lane, boosters.
- PASS — elements with no info fade: the message lane is empty when there is nothing to say.
- PASS — each element classified (brief: overlay except spatial score floats).
- PASS — spatial info in world (score floats), abstract on overlay.
- N/A — no in-world readout that competes with the overlay.
- PASS — density matches a casual puzzle.
- PASS — HUD in safe zone, anchored top/bottom.
- PASS — ultrawide cap: `#stage` max 760px; 2560×1080 and 3840×1080 screenshots centred.
- PASS — nothing critical under thumbs: thumbs rest on the board/tray; moves and score are at the top.
- PASS — neighbours differ in shape: sand moves tile vs pill score bar vs tray tiles.
- FAIL→FIXED — state change signalled once at matching strength, through more than one sense: low moves was a colour change + a toast that covered the score bar, no sound. Now: ring + "Last" label + one pop + a soft two-note sound + tick haptic + message in the HUD lane (once).
- N/A — health ghost chunk (no health).
- N/A — cooldowns.
- PASS — HUD does not shake: shake is applied to `#board` only.
- PASS — counters fixed-width.
- FAIL→FIXED — effects never cover HUD: shop/locked/no-booster toasts sat at top:76px and covered the score bar during play (`p1-09-game.png`, `p1-20-low-moves.png`). Toasts removed; in-game messages use a reserved 2-line HUD lane; menu messages are inline.
- N/A — optional background behind on-screen text: no HUD text is drawn over gameplay (floats have an outline; board notes a plate).
- PASS — HUD scale: Text size 100–200% scales the HUD.
- N/A — low-health flashing.

### ui/menus (title + pause)
- PASS — Play first, focused, one input away.
- PASS — Pause: Resume first, Quit last.
- PASS — Quit/Restart confirm with focus on "Keep playing" (play1 STATE focus b-confno).
- PASS — Settings reachable from the title.
- PASS — Back closes one layer (Esc from confirm → pause → game, traced).
- PASS — way back always shown in the same place (top-left).
- PASS — each screen says where.
- PASS — menu wraps last → first (`data-wrap` on title menu, pause stack, settings list, shop list).
- PASS — returning restores last focused item (`_last` per screen; pause → settings → back focuses Settings).
- FAIL→FIXED — legend in one constant place matching the device: the legend strip appeared only after the first key press and pushed the board/tray up 7–44px (play2: "LAYOUT SHIFT on first key"). Now the strip is always laid out (height = taller of keyboard/pad versions), keyboard glyphs on desktop, pad glyphs with a pad, invisible but reserved on touch. Re-checked: shift {} on key and on mouse.
- PASS — gap between menu items: label-to-label spacing ≈ 74px ≈ 3.5× text height on big tiles (≥ 2×).
- PASS [look] — Fredoka logo with sand bevel and pebbles.
- PASS — menu text size/contrast (≥ 4.5:1 over the background).
- PASS — no moving background.
- PASS — the press that opened pause cannot activate Resume (click guard `_openedAt`; Enter key repeat ignored).
- PASS — open/close interruptible and < 300 ms (220 / 140 ms).
- PASS — accessibility settings reachable from the title.
- PASS [look] — does not look like a web page (screenshots).

### ui/popup-dialog (pause, confirm, settings)
- PASS — takes focus, keeps it inside (`#stage.inert`, spatial nav limited to the top dialog), blocks input behind.
- PASS — closing returns focus to the opener (confirm → b-quit; pause → b-pause; play1).
- PASS — destructive dialog opens on the safe option.
- PASS — one primary; destructive "Quit level" is an outlined danger button.
- PASS — destructive and safe separated (24px column gap; stacked with 12px when narrow).
- PASS — same order in every dialog (secondary/destructive first, primary last).
- PASS — copy names object and consequence, verb buttons ("Quit level", "Keep playing", "Restart").
- PASS — cheap action (reset settings) uses undo, not a confirm.
- PASS — one popup at a time (stacked dialogs hide the one below).
- PASS — close control visible at once; decline neutral ("Keep playing").
- PASS — scale .94→1 ease-out 220 ms, exit 140 ms.
- PASS — opening press cannot activate a dialog button (click guard).
- PASS — confirm cannot submit twice (`confBusy`).
- PASS — Back closes the dialog only.
- FAIL→FIXED — frame corners concentric: dialog buttons were 16px inside a 24px frame with 16px padding; now 8px.
- PASS [look] — messages break into even lines (`text-wrap:pretty`; `p1-17-confirm.png`).
- PASS — scrim keeps dialog text at full contrast (dialog is opaque sand).
- N/A — error dialogs (none).
- FAIL→FIXED (extra, controls §18/§15) — Settings: the focused default button (Done) was below the fold of a scrolling dialog. Footer with Reset/Done is now sticky; `scroll-padding-bottom` keeps focused rows clear of it.

### ui/settings
- FAIL→FIXED — baseline set: had volumes, haptics, shake, flash, reduced motion, speed, contrast, text size; no control remapping. Added remappable keyboard keys (all ten actions, swap on conflict, saved). Controller remapping still missing → FAIL (open), see Open questions. Subtitles/sensitivity N/A (no speech, no aiming).
- PASS — settings saved and survive a restart (text 150% after reload; key bindings after reload — play4/play5).
- PASS — reachable before play.
- PASS — one-line description per setting.
- PASS — previews while changing (sound plays, board shakes, screen flashes, text resizes).
- PASS — volume split (game sounds / menu sounds; there is no music or voice).
- PASS — shake and flash sliders to 0 (blur/bob N/A).
- PASS — haptics switch + strength slider.
- N/A — subtitles.
- FAIL→FIXED (keyboard) / FAIL (open, controller) — controls remapping: see above.
- PASS — prompt glyphs follow bindings: legend shows "J Select" after rebinding (play5).
- N/A — no holds.
- PASS — UI scale exists and layouts survive (after the overlap fixes).
- PASS — text scales to 200% (after fixes).
- PASS — high-contrast mode.
- PASS — colour options change actual tokens, not a filter.
- PASS — sliders don't trap (up/down leave, left/right step; remapped left/right also step).
- PASS — no unsaved state (applied live); "Reset all" with inline "Undo reset" that lasts until the dialog closes.
- N/A — tabs.
- PASS — defaults from the device: reduced motion from OS, 125% text on large fine-pointer screens, input mode detected.

### ui/shop-purchase
- PASS — price on the button with the coin icon.
- N/A — odds (no random purchases).
- PASS — buy buttons away from back/close.
- PASS — fires once: double-click bought one Shuffle (coins 150→110, play4).
- PASS — no fake urgency.
- PASS — close visible immediately, neutral.
- N/A — purchased currency / real money.
- PASS — unaffordable marked by colour + lock icon + "Need N more coins".
- PASS — says what is missing and where to get it (inline note + "Coins come from clearing levels…").
- PASS — currency pill same place/order on every screen.
- PASS — balances round down (`Math.floor` in `fmt`); costs never abbreviated.
- FAIL→FIXED — prices/numbers stay with their unit: "Need 10 more coins" etc. now joined with no-break spaces; long strings wrap instead of running off screen (sweep doubled strings).
- PASS — owned shown as "N in bag" tag.
- N/A — rarity.
- FAIL→FIXED — purchase result visible without covering content: success/failure were toasts that covered the first offer's heading (`p1-07-shop-cant.png`). Now: the "N in bag" tag updates and bumps, the art bumps; failure flashes the inline "Need N more coins" note + shake + sound; a blocked save shows a persistent inline line.
- PASS — granted before the celebration (state changes on the press).
- PASS — stored balance changes on press; pill counts down 450 ms.
- N/A — reward reveal to skip.
- N/A — real-money confirm.
- FAIL→FIXED — only undo never inside something that expires: settings-reset undo lived in a 5 s toast; now an inline button that stays until the dialog closes.
- PASS — no offer in onboarding (shop only when opened).

### ui/inventory-lists (booster bag; level map)
- N/A — sort/filter: three item types.
- PASS — detail panel updates on focus (`invDetail` on focus/click).
- N/A — stat comparison.
- PASS — grids do not wrap (no `data-wrap` on the bag grid or map).
- PASS — removal: items never disappear (count 0 stays as a "None" cell).
- PASS — remembers last focused cell (`invSel`).
- N/A — rarity.
- PASS — locked levels show a lock icon + "Clear level N to open".
- PASS — "Next" tag on the current level; owned counts tagged.
- PASS [look] — booster icons read by silhouette.
- PASS — stack counts tabular, anchored top-right.
- PASS — empty bag says why and offers Shop / Play.
- N/A — skill tree.
- N/A — map legend/centre/list: the level map is a 12-node level select that fits one screen with the current node pre-selected, not a spatial world map.
- N/A — leaderboard.
- N/A — numeric columns (no tables besides the result tally, right-aligned).
- N/A — long lists / pooling.
- N/A — too much data.
- PASS — tried 0 and 3 items (500+ N/A).
- N/A — drag and drop.
- PASS — cells vary by state (owned/none/selected, different art colours).

### ui/level-result (win, fail)
- PASS — one dominant next step focused (Next level / Try again).
- PASS — fail offers Retry before anything else (the +5 Moves button spends the player's own booster, it sells nothing).
- PASS — Replay secondary, Map tertiary.
- PASS — counts up in fixed time (score 600 ms, coins 450 ms) and can be skipped.
- PASS — sequenced in beats (stars → score → coins fly).
- FAIL→FIXED — any press completes the summary: one Enter (or tap on Next) both completed it *and* started the next level, so the result was never seen (play4 "after ONE Enter": s-game). Now the first press only completes (play4: stays on s-win; play6: tap on Next completes, second tap advances).
- PASS — input not blocked while animating.
- PASS — the press that ended the level cannot activate a result button (`_openedAt` guard; keyboard arrows only move focus).
- PASS — scores tabular, reserved width.
- PASS — win/lose differ by title, icon (stars vs wave), sound.
- PASS — record/first-clear announced once in the tally line.
- PASS [look] — heading on one line ("Level 1 cleared").
- PASS — rewards granted before animation (coins added and saved in `winSequence`).
- PASS — save failure says so + "Save again" (now answers inline instead of a toast).
- PASS — no ratings/permissions prompts.
- FAIL→FIXED — sentences true at 0/1/many (fail line, see any-screen).

### ui/reward-claim (win coins)
- PASS — granted before animation.
- FAIL→FIXED — any press skips (see level-result).
- PASS — sequenced in beats.
- PASS — coins fly from the tally icon to the live pill; pill updates when the first lands.
- PASS — fixed-time count-ups.
- PASS — strength follows importance (coin ticks small; fanfare only on win).
- NOT VERIFIED — [look] sounds land on contact (sound fires in the arrival callback in code, but I could not listen in a headless browser).
- PASS — coin sounds varied (each one semitone higher, capped) and limited to 6 per reward.
- N/A — claim button (no claim).
- N/A — daily reward, streak, battle pass.
- N/A — notification badges (the Bag chip shows a count, not a "claimable" badge).
- PASS — amounts tabular, one formatter.
- N/A — rarity.
- PASS — flashes ≤ 1 per event, scaled by the Flashes setting.
- PASS — reduced motion still announces (stars appear, count jumps, coin sound).

### ui/loading-empty-error
- FAIL→FIXED — every screen state designed: there was no loading state; the title rendered in fallback fonts and re-flowed when Fredoka arrived. Now the app stays hidden until fonts load (max 1.5 s): nothing for 250 ms, then a spinner + "Gathering pebbles…" held ≥ 400 ms (play6: slow fonts spinner 0.55→1.07 s; blocked fonts revealed at 1.78 s with fallback; fast: no spinner).
- PASS — empty kinds: first-use and used-up bag share one correct message + actions; "no results" N/A.
- PASS — empty never shown while loading (data is synchronous).
- FAIL→FIXED — indicator matches the wait (see above).
- FAIL→FIXED — indicator delayed 250 ms, held ≥ 400 ms.
- N/A — skeletons.
- PASS — errors say what/why/fix: storage blocked note on title, inline notes in shop and win.
- N/A — partial data.
- PASS — offline: single file works offline; fonts fall back.
- N/A — too much data.
- PASS — zero/max values tried (play5 coins).
- N/A — loading buttons.
- PASS — optimistic change reverted visibly: purchase kept in memory with a visible "Not saved" line (nothing is lost this session).
- FAIL→FIXED — screen does not jump when content arrives: late web font re-flow removed by the font gate (play6: no button moved after reveal).
- PASS — error not red alone (icon + words).
- PASS — way back during loading/error (boot is ≤ 1.5 s; error screens keep their back buttons).

### ui/tutorial-ftue (first-level hint, special pebbles)
- PASS — teaches by doing ("Line up 3 to score" while the board is live).
- FAIL→FIXED — one mechanic at a time, when it matters: line and prism pebbles appeared with no explanation. Now the first one ever made shows "Line pebble: clears its line" / "Prism: swap to clear a colour" once (saved), with priority over chain messages.
- N/A — forced steps.
- PASS — no ratings/permissions/purchases during onboarding.
- PASS — no starter offer.
- PASS — one popup at a time.
- PASS — hint size ≥ .95rem.
- PASS — hint sits on the HUD backdrop, not over gameplay.
- FAIL→FIXED — prompts match the device: the hammer hint said "Esc cancels" on touch. Now Esc/rebound key on keyboard, "B cancels" on pad, "tap Hammer to cancel" on touch/mouse, updated live on device switch; the bag detail names the key only for keyboard/pad.
- PASS — highlights not colour alone, no pulsing.
- PASS — first-use empty state explains + offers the action.
- PASS — accessibility options before the first step (title → Settings).
- N/A — subtitles.
- PASS — no long blocking animations.

### components/button
- FAIL→FIXED — label cap height centred within 1 px: measured with font metrics (`capcheck.js`): caps sat 1.1–1.5 px low (diff above/below 2.2–3.0 px) because the Fredoka "nudge" pushed text down. Changed to lift by .06em; re-measured diff −0.58 / +0.49 / −0.01 px.
- FAIL→FIXED — icon + label: icon centre now within 0.3 px of cap centre (was 1.1–1.5 px); "Next level ▶" had the larger padding on its icon side — now `icon-end` padding.
- PASS — triangles by centroid: play glyph centroid at x=12 of 24 (bbox centre 13.75, shifted toward the point); back chevron likewise.
- PASS — states present (rest, hover on hover-capable devices, pressed, focus, selected, disabled); loading omitted: no async actions.
- PASS [look] — focus (ring), selected (kelp face + inset ring), pressed (down + darker) differ (`p2-…-09-hammer-target.png`).
- FAIL→FIXED — selected not by colour alone: a selected booster only changed colour. Added an inset 3px kelp ring + darker hint text.
- PASS — disabled shows why (lock + "Need N more coins", "Clear level N to open", "None left").
- N/A — loading button.
- PASS — pressed on down (`:active`), fires on release (native click).
- PASS — feedback < 100 ms (32 ms).
- PASS — press moves 3 px down, 90 ms, interruptible.
- PASS — face moves down and darkens.
- PASS [look] — volume: edge, top highlight, drop shadow.
- FAIL→FIXED — hit area ≥ platform minimum: toggles, segmented buttons, sliders, "Save again" were 44 px (below Android 48 dp); now 48 px. Board cells at 320 px width are 36 px → FAIL (open), see Open questions.
- PASS — ≥ 8 px dead space between targets.
- PASS — no double fire (buy lock, confirm lock, click guard).
- PASS — level by fill, one primary.
- PASS — destructive outlined, apart.
- FAIL→FIXED — translation growth: labels can now wrap (`overflow-wrap:anywhere`, `max-width:100%`), checked with doubled strings.
- PASS — focus ring 3 px + dark 3 px gap, ≥ 3:1 on water and on sand.
- PASS — press/disabled sounds and haptics (press, denied, tick/thump/double).
- PASS — contrast of every state incl. disabled ≥ 3:1 (5.90).
- PASS — price on the buy button with the coin icon.

### components/text-and-numbers
- PASS — tabular digits on all changing numbers.
- PASS — reserved slots and display past max (`fmt`: K/M; 99+).
- N/A — time display.
- PASS — currency: icon, fixed gap, right-aligned amount; icon does not move (play5 coins 0→12.3M).
- PASS — one shared formatter `fmt`.
- PASS — balances round down; costs not abbreviated.
- PASS — locale formatter `Intl.NumberFormat(navigator.language)`.
- FAIL→FIXED — number and unit not split ("2,500 points", "20 swaps", "10 more coins", "N moves left" now use no-break spaces).
- PASS — numeric columns right-aligned (tally).
- PASS — tried 0, 999, 999,999 and 12,345,678.
- PASS — abbreviations through `fmt`.
- FAIL→FIXED — smallest text (see any-screen).
- PASS — text over art has outline (score floats) or plate (board notes).
- PASS — contrast on worst background.
- FAIL→FIXED — overflow policy: HUD level name and message lane truncated with "…", hiding the distinguishing end ("Le…"); now they wrap (lane reserves 2 lines). Other text wraps; numbers never truncate.
- FAIL→FIXED — automatic shrinking: booster names used `min(.9rem, 5.2cqw)` and ignored the text-size setting; removed, names wrap.
- FAIL→FIXED — containers sized for growth (see no-overlap).
- FAIL→FIXED — body line length: tagline/empty-state/result lines were capped at 30–34ch (below 45); now 46ch (≤ 80).
- FAIL→FIXED — line height: setting descriptions were 1.35; now 1.45. Headings 1.05–1.1.
- PASS — text over 3 lines is start-aligned (dialogs, shop, detail); centred blurbs are ≤ 3 lines at default size.
- PASS [look] — headings balanced (`text-wrap:balance`).
- FAIL→FIXED — last line ≥ 2 words: "Reach 2,500 points in 20 / swaps." left an orphan (`p1-02-map.png`); no-break spaces + `text-wrap:pretty` fix it.
- FAIL→FIXED — all-caps: subtitle tracking .14em → .10em; the long caps line "FIRST CLEAR · +20 BONUS COINS" is now sentence case.
- PASS — no weight change for state.
- PASS — two families (Fredoka, Nunito), weights ≥ 500.
- PASS — no text in images.
- PASS — English glyphs; stacked marks N/A.
- PASS — curly apostrophes, "×", "—", "…".
- PASS [look] — labels share a baseline.
- PASS — label quieter than value (small caps "SCORE" vs large number).

### components/icon
- PASS — no emoji or text symbols (arrows in the legend and key boxes are SVG).
- PASS — one family, one style.
- FAIL→FIXED — one stroke width: icons used 1.2–3 viewBox stroke widths at 14–56 px (on-screen 1.5–4.2 px). Now `vector-effect:non-scaling-stroke`: every line icon draws 2 px on screen.
- FAIL→FIXED — resized icons keep stroke width (same fix).
- PASS — no stretching (square viewBoxes, equal width/height).
- FAIL (open) — whole-pixel positions: sizes are whole, but flex centring puts icons at fractional x (e.g. .31, .66, .98 px; play5). Not fixable in a fluid CSS layout without per-element rounding; see Open questions.
- PASS [look] — silhouettes identifiable at 16–24 px.
- FAIL→FIXED — keylines: alert/info circles were 17 units (keyline 20); now r=10.
- PASS [look] — stroke weight close to label stems (2 px vs Fredoka 600 stems).
- FAIL→FIXED — inline icon 1.3–1.5× cap height: 24 px icons beside 16–18 px labels were 1.9–2.1×; now 1em in buttons and 1.05em inline → measured 1.45×, and they now scale with text size.
- PASS — icon centre on cap centre (≤ 0.3 px after fix).
- PASS — pointed glyphs centred by centroid.
- PASS — filled vs outline = earned vs not (stars).
- PASS — meaningful icons labelled or named (`aria-label` on icon-only buttons; labels elsewhere).
- PASS — icons ≥ 3:1.
- PASS — prompt glyphs match device and bindings (legend: arrows/Enter/Esc ↔ D-pad/A/B; rebinding updates).
- PASS — glyph characters ≥ .9rem.
- PASS — icon-only controls 52 px.
- PASS — locked/new tagged with icon/word.

### components/panel-card
- FAIL→FIXED — nested radius = outer − gap (see any-screen).
- PASS — no child rounder than its parent.
- PASS — radius scale: 6, 8, 16, 24, pill.
- PASS — spacing scale 4–48.
- PASS — tighter inside groups.
- PASS — focus outline offset follows the element radius (browser outline radius); selection rings use spread shadows.
- PASS — no card in a card.
- PASS — shadows from above.
- PASS — elevation e1–e3 plus button edges.
- PASS — shadows tinted toward tide.
- N/A — sliced bitmap panels (CSS panels).
- N/A — patterned edges.
- PASS — one panel scale.
- PASS [look] — lit from above-left consistently.
- PASS [look] — text and icons share edges in panels.
- PASS — gem shapes matched by area (circle 76 vs square 68 ≈ 1.12).
- PASS [look] — sand/water materials.
- PASS — secondary text on sand is brown ink-soft, not grey.
- N/A — images/avatars.
- PASS — shop offers and bag cells differ by art colour and state, not a uniform wall.

### components/controls
- PASS — sliders don't trap.
- PASS — held direction repeats (pad: 380 ms then 130 ms; 900 ms hold moved 5 cells), one flick = one step.
- PASS — linear lists wrap, grids don't.
- PASS — screens remember last focus.
- PASS — same inputs everywhere.
- PASS — selected segment has a check icon; toggle has position + On/Off; no weight change.
- PASS — one focus stop per row.
- FAIL→FIXED — focused row fully in view and never covered: settings Done was focused off-screen; now sticky footer + scroll padding.
- N/A — pooling.
- FAIL→FIXED — primary after a long list (settings Done) — now sticky.
- PASS — nothing hover-only.
- N/A — tooltips.
- PASS — settings preview and save.
- PASS — one-line descriptions.
- PASS — toggle readable without colour.
- PASS — focus moves are not animated.
- PASS — empty list (bag) explained with actions.
- N/A — too many items.

### components/bar-meter-timer (score bar)
- PASS — score read from a bar.
- PASS [look] — large, stark gold fill on dark track (`p1-10`).
- N/A — damage ghost.
- PASS — star ticks fill and pop (shape + motion, not colour only).
- PASS — readable (track 9.9:1).
- N/A — cooldown.
- N/A — countdown.
- PASS — score number right-aligned in its own column; growth does not push neighbours.
- N/A — energy.
- PASS — fill animates 260 ms whatever the change.
- PASS — goal reached signalled once (sound + lane message).
- N/A — low-health flash.
- PASS — bar does not shake.
- N/A — neighbouring meters.
- N/A — idle meter fade (always relevant in a level).
- PASS — anchored at the top.
- PASS — pill fill inset 3 px in a pill track (concentric).
- N/A — non-gameplay timer.

### cross-cutting/input-and-focus
- PASS — every screen opens with focus.
- PASS — indicator visible for keyboard/pad (`.kbd :focus`, `.pad :focus`; board cursor).
- PASS — 3 px ring + 3 px dark gap (≥ 3:1 on water 9.3:1 and on sand 14.6:1 via the dark gap).
- PASS — fully operable by arrows/Enter/Esc and by pad (whole level played by keyboard in play4, by pad swaps in play4).
- PASS — spatial navigation reaches every element.
- PASS — focus order follows the visual order.
- PASS — focus moves to a neighbour when an element disappears (shop re-render keeps focus on the same/next Buy).
- PASS — modal focus kept inside.
- PASS — focus returns to opener.
- PASS — destructive dialog focuses safe option.
- PASS — lists wrap, grids don't.
- PASS — same mappings everywhere (one action map for keys and pad).
- PASS — back closes one layer.
- FAIL→FIXED — legend in the same place (see menus).
- PASS — prompts switch live (pad ↔ keyboard legend; hammer hint).
- PASS — no stick-driven cursor.
- PASS — mouse + controller together keep focus (play4).
- PASS — controller works with no setup.
- N/A — text entry.
- PASS — navigation recomputed live on layout changes.
- PASS — opening press can't activate the new screen.
- PASS — input during transitions kept (screens are interactive during their 220 ms entrance; board queues one swap).
- PASS — ≤ ~6 presses to cross a screen.
- FAIL→FIXED — switching input moves nothing and the first press hits its target: legend push measured 7–44 px; now 0 px, first click after keyboard selected the expected pebble (play2).

### cross-cutting/responsive
- PASS — safe-area insets.
- FAIL (open) — gesture zones: the board starts 16 px from the screen edges, inside Android back-swipe zones; widening the margin shrinks pebbles further. See Open questions.
- PASS — aspect range 16:9 … 21:9 phones, 4:3, 16:10, 16:9, 21:9, 32:9 (sweep3).
- PASS — ultrawide cap.
- N/A — TV title-safe and 10-foot sizing.
- PASS — handheld 1280×800 checked.
- PASS — anchored layout.
- FAIL→FIXED (menus) / FAIL (open, board at 320 px) — touch targets ≥ 48: menu controls fixed; 8×8 board cells are 36 px on a 320 px phone (44.7 px at 390).
- PASS — frequent actions low (tray, board), rare high (pause).
- PASS — nothing critical under thumbs.
- PASS — UI scale with layouts surviving 200% (after fixes).
- PASS — rotation/resize: portrait ↔ landscape layouts, map re-renders on resize.
- PASS — defaults from device.
- FAIL→FIXED — smallest text (see any-screen).
- N/A — sliced panels.
- PASS — nothing depends on hover.
- PASS — swipe has a tap-tap alternative (and keyboard/pad).

### cross-cutting/no-overlap
- FAIL→FIXED — sibling intersection: none in sweep3 except intentional ones (booster count badges overhanging their tile corner; sticky settings footer over scrolled rows).
- PASS — repeated at narrowest/widest.
- FAIL→FIXED — at 200% text: map Play button, map "Next" tag (nodes now scale with text and the map drops to 2 columns when needed), HUD title, confirm buttons, bag heading — fixed.
- FAIL→FIXED — doubled strings: chips, shop buy button and shortfall note, bag cell names, bag heading — fixed with wrap.
- FAIL→FIXED — containers from content (map panel is now flex-wrap; dialog button rows auto-fit).
- PASS — hit areas don't intersect.
- FAIL→FIXED — no text outside containers (same fixes).
- N/A — stacked marks.
- PASS — reserved widths for numbers.
- PASS — declared layers: stage < scrim 40 < dialogs 41 < flash 50 < fx 55 < boot 80.
- N/A — tooltips.
- FAIL→FIXED — nothing covers the focused element (settings Done).
- PASS — one modal at a time.
- FAIL→FIXED — toasts in a reserved lane away from controls: they covered the score bar and the shop's first offer; toasts removed, messages now live in the HUD lane, inline notes, or the legend strip ("Controller connected").
- FAIL→FIXED [look] — toasts covered text (`p1-07`, `p1-09`, `p1-20`); now there are none.
- FAIL→FIXED — nothing pressable moves when the legend or a late font appears (legend and font gate fixes).
- PASS — score floats appear at the first cleared cell of each step, rise and fade (cascade steps land in different places).
- FAIL→FIXED — particles over controls: win confetti kept falling over the result buttons; confetti now fades when the result screen opens.
- PASS — safe area.
- PASS — thumbs.
- N/A — HUD covering a character/reticle.

### cross-cutting/colour
- FAIL→FIXED — palette defined, every colour from it: stray hexes (#1d5560, #29474d, #1b363c, #ffe3e8, #fff7e0, #ffe7a3, #f7d9c4, #d4eadf, #d8e4f7, #86c2bf, #8a3c17, #1f5e47, #24497d) are now tokens; gold and kelp ramps extended (gold 6, kelp 5, coral 6 shades; tide 12+).
- PASS — meaning table with collisions (brief).
- PASS — budget: tide neutral + coral + gold + semantic rose/kelp per screen.
- PASS — highest saturation on interactive (coral, pebbles) and reward (gold).
- PASS — body ≥ 4.5:1, large ≥ 3:1.
- PASS — measured on the worst background (gradient top #1d5560).
- FAIL→FIXED — control edges ≥ 3:1: tertiary buttons (pause, back, Map) and empty booster tiles were 1.3–1.7:1 against the water; added a 2 px tide-400 outline (3.4–6:1). Locked map nodes also outlined.
- PASS — no meaning by colour alone.
- PASS — two-sided coding coral vs kelp (orange vs blue).
- N/A — rarity.
- PASS — disabled ≥ 3:1 with lock/text.
- PASS — state contrast rises (hover brighter, pressed darker/down, focus ring).
- PASS — neutrals tinted teal; no pure black/white surfaces.
- PASS — secondary text tinted.
- PASS — gradients tied to light (water glow from above, glossy pebbles) and reward (gold fill).
- PASS — ramps shift hue (tide cool when dark, greener when light).
- PASS [look] — greyscale keeps hierarchy (`p5-game-grey.png`).
- PASS — shadows tinted.
- PASS — accent not indigo.
- PASS [look] — palette from the tide-pool world.
- PASS — high contrast changes tokens.

### cross-cutting/never-stuck
- PASS — every press acknowledged < 100 ms.
- FAIL→FIXED — indicator matches the wait (font gate spinner).
- FAIL→FIXED — delayed 250 ms, held ≥ 400 ms.
- PASS — in-flight controls ignore presses (buy lock, board busy queue).
- N/A — busy buttons.
- PASS — purchases/confirms can't fire twice.
- PASS — heavy work small and synchronous (grid generation < 1 ms; no frame stalls seen).
- NOT VERIFIED — [look] spinner keeps moving for the whole load (CSS animation on the compositor; only still screenshots taken).
- PASS — full-screen load has motion and a line saying what is happening; progress bar N/A (< 10 s).
- PASS — no wait can exceed 10 s (font wait capped at 1.5 s).
- PASS — the only network wait (fonts) times out at 1.5 s and the game continues with fallback fonts.
- PASS — screen change starts on the press.
- PASS — input during waits: one swap queued, presses during resolution fast-forward, no burst replay.
- PASS — opening press guard.
- PASS — saving is synchronous and silent; failures shown inline.
- FAIL→FIXED — late content doesn't move controls (font gate).
- PASS — failed font load stops the spinner and shows the game.
- PASS — empty not shown while loading.
- N/A — skeletons.
- PASS — no animation blocks input.
- PASS — next-tick response in gameplay (swap animation starts in the press handler).

### cross-cutting/localisation
- FAIL→FIXED — containers sized for growth (doubled-string sweep).
- PASS — no baked text.
- PASS — English only ships; Fredoka/Nunito with system fallbacks.
- N/A — stacked marks / Vietnamese / Thai.
- N/A — CJK line breaking.
- PASS — ≤ 80 glyphs per line (46–60ch caps).
- PASS — `Intl.NumberFormat`.
- FAIL→FIXED — number + unit on one line.
- PASS — overflow policy per element; numbers never truncate.
- FAIL→FIXED — no auto-shrink across siblings (booster names).
- N/A — right-to-left.
- NOT VERIFIED — optical centring with fallback fonts (measured for Fredoka only; fallback appears only if fonts fail to load).
- N/A — subtitles.
- PASS — 200% text with doubled strings (sweep3).
- PASS — confirm copy names object + consequence.

### cross-cutting/motion-timing
- PASS — 90 ms press, 220 ms dialogs/screens, menus ≤ 500 ms.
- PASS — interruptible, non-blocking.
- PASS — feedback < 100 ms.
- PASS — UI entrances from .94 scale / 12 px offset with opacity.
- PASS — ease-out entrances.
- PASS — exits faster (150/140 vs 220).
- PASS — focus moves and sliders not animated.
- N/A — popovers.
- PASS — win stars stagger once per result.
- PASS — no layout-read sizes animated (bar fill is absolutely positioned); no always-on idle animation (rAF loops draw nothing when idle).
- PASS — durations/easing/property/interrupt stated (brief).
- PASS — UI timers real time.
- PASS — state changes on the action frame (moves, coins, inventory).
- PASS — overshoot small (1.13–1.22 pops, settle).
- PASS — each event class has its own sound/haptic.
- PASS — haptics: tick, thump, double pulse.
- FAIL→FIXED — repeated sounds varied: pitch varied ±3% but always one timbre; pick/swap now alternate waveforms and clears pick from three overtone ratios; rate limits 45–60 ms kept.
- NOT VERIFIED — [look] sound on the frame of contact (cannot listen headless).
- PASS — strength follows importance (tiers).
- PASS — motion never moves a target about to be pressed (board shake ≤ 3 px at default, only after specials).
- PASS — at most one idle loop (none).
- FAIL→FIXED — screen doesn't change by itself while reading: toasts appeared over the shop/score bar; removed.
- FAIL→FIXED — loading indicator delay/hold (font gate).
- PASS — reduced motion: every move becomes a fade, no confetti/shake/ripple, coins appear without flying (`p4-07`).

### cross-cutting/anti-slop
- PASS — direction written (brief).
- PASS [look] — not a dashboard.
- PASS — no emoji.
- PASS — accent coral, not indigo.
- PASS — fonts chosen (Fredoka/Nunito).
- PASS — no placeholders (range inputs and toggles styled; `window.__sim` is an unused tuning helper, invisible).
- PASS — not everything in a card (title, map, HUD, results are open layouts).
- PASS — no uniform grid of identical cards (see panel-card).
- PASS — well under 70% centred text.
- PASS — spacing/radius vary by meaning.
- PASS — not rounded-rect + shadow on everything (text, bar, map path, pill, legend have none).
- PASS — dark water theme is the declared direction, with no neon glow.
- PASS — no gradient text.
- PASS — no blurred glass.
- PASS — no stretched sprites.
- PASS — no generated images.
- PASS — no accent stripes.
- PASS — result tally is a definition list, not big-number cards.
- PASS — backgrounds tinted, never pure black/white.
- PASS [look] — not ivory/serif default.
- PASS — copy specific ("Gathering pebbles…", "Wash the board…").
- PASS [look] — squint test.

### cross-cutting/accessibility
- PASS — no information by colour alone.
- PASS — contrast.
- PASS — orange vs blue.
- PASS — flashes ≤ 1 per event, board flash throttled to ≥ 450 ms apart (< 3/s).
- PASS — reduced motion option replaces motion with fades.
- PASS — shake and flash sliders to 0 (bob/blur N/A).
- PASS — haptics switch + strength.
- FAIL→FIXED — critical cues through two senses: low moves had no sound (now sound + haptic + text); everything else already had sound + visual.
- PASS — reachable before play.
- N/A — subtitles (no speech).
- N/A — subtitle length.
- N/A — subtitle size.
- FAIL→FIXED (keyboard) / FAIL (open, controller) — full remapping.
- N/A — holds.
- N/A — hold-to-confirm.
- PASS — single separate presses (swipe has tap-tap alternative).
- FAIL→FIXED — 200% text without clipping (sweep3).
- PASS — high contrast.
- PASS — colour options change colours.
- PASS — volume split by category (game / menu; no music or voice exist).
- PASS — no timers outside gameplay now (toasts removed; undo no longer expires).
- PASS — settings persist.

### moments/any-moment
Hold back: puzzle genre is information-first, so clarity outranks impact; nothing repeats many times a second.
- PASS — feel statement (brief).
- PASS — four tiers, each adding a layer (brief).
- PASS — visible/audible change next tick (< 100 ms).
- PASS — layers in order: pose (lift/overshoot), reaction (pop), effect (sparks/beam), audio, haptic, camera (shake), time (fast-forward), interface (float/lane).
- PASS — impact layers on contact; floats trail.
- FAIL→FIXED — every event has a sound: low-moves warning was silent; added.
- FAIL→FIXED — repeating sounds varied by pitch and timbre (see motion-timing).
- PASS — eased, overshooting, nothing linear (except the spinner rotation).
- PASS — effects stay readable (sparks small, beams brief).
- PASS — control never taken beyond commitment; input buffered.
- PASS — named buffer: `G.queued` (one swap during resolution) + fast-forward.
- N/A — grace windows (not time-critical).
- PASS — forgiving input: swipe threshold 1/3 cell, whole-cell tap targets.
- PASS — one decaying trauma value, applied squared.
- PASS — directional offset, rotation ≤ .4° × amount.
- PASS — full-screen flash/confetti only on win.
- PASS — traces/reactions: falling pebbles bounce, neighbours highlight on pick, board ripples on win.
- PASS — shake, flash, haptics multiplied by settings (camera motion N/A).
- Player toggles: shake 0–100 ✓, flash 0–100 ✓, haptics on/off + strength ✓, reduced motion ✓.

### moments/turn-based-puzzle
- PASS — pick lifts (1.13 + raise) and marks valid neighbours (dashed).
- PASS — commit lands with overshoot + swap sound.
- PASS — effects resolve in order (distance-sorted stagger, creations one by one).
- PASS — staggered clear, fall with bounce.
- PASS — cascade escalates: +2 semitones per step (capped), more sparks from step 2, "Chain ×N" line.
- PASS — input during resolution buffered and fast-forwards; auto speed-up after chain 3.
- PASS — solved board ripples, confetti, fanfare.
- PASS — invalid move: return, shake, dull sound, nothing lost (moves 17→17, play1).
- PASS — losing soft, Retry first.
- PASS — board readable (effects brief, notes only when the board is not playable).
- PASS — information-first.
- PASS — pitch per chain link with cap.
- PASS — next tick.
- PASS — no unskippable sequence > 1 s (any press fast-forwards; win beat skippable).
- Player toggles: animation speed ✓, flash ✓, haptics ✓.

### moments/pickup-currency-levelup (chain counter, coins)
Hold back: routine coins get small feedback; no level-ups.
- N/A — idle pickups / magnet radius.
- PASS — coins pop at the counter (bump).
- PASS — rising blips per coin, capped at 10 steps.
- PASS — counter reacts when the first coin lands.
- PASS — coins burst outward then home in.
- PASS — staggered arrivals 70 ms apart, rising pitch.
- N/A — XP.
- N/A — level-up.
- N/A — level-up burst.
- N/A — choice screen.
- PASS — chain counter pops with rising pitch.
- N/A — combo timeout (cascades are automatic).
- N/A — combo break.
- PASS — counters tabular.
- PASS — coin sounds limited to the group.
- PASS — pickup effects hide nothing.
- Player toggles: flash ✓, haptics ✓, reduced motion → counter updates without fly ✓.

### moments/purchase-build-open (shop)
- PASS — affordability before, price state after (re-rendered).
- PASS — buy sound + pill drains.
- PASS — bought item art bumps; "N in bag" bumps (rarity N/A).
- N/A — build ghost, placement, rapid placement.
- N/A — chest, chest repeat.
- N/A — door, checkpoint.
- PASS — saving doesn't block.
- PASS — failed purchase says what is missing (inline).
- PASS — item granted before animation.
- N/A — reveal skip.
- Player toggles: flash ✓, haptics ✓, reduced motion ✓.

### moments/win-lose
- PASS — decisive beat: 0.9 s freeze with note, flash, ripple, fanfare (no music track exists).
- PASS — input guard on the banner/result.
- PASS — one flash.
- FAIL→FIXED — results sequenced and skippable without skipping past them (see level-result).
- PASS — losing shorter (0.65 s) and softer.
- PASS — differ by title, sound, icon.
- PASS — top tier only here.
- PASS — fixed-time totals.
- PASS — beats.
- FAIL→FIXED — any press completes the sequence (only completes now).
- PASS — rewards granted first.
- PASS — no > 1 s without skip.
- Player toggles: flash ✓, shake ✓, haptics ✓, reduced motion ✓.

---

## 3. Re-check after fixes
- `play1.py` (phone, touch → keyboard → touch): no toasts, lane messages, win summary; no page errors; only Google Fonts requests.
- `play2.py` (desktop, mouse → keyboard → mouse): layout shift on input switch `{}` both ways; first click after the switch selected the expected pebble; fail screen + "Use +5 Moves" by keyboard.
- `play3.py` (sweep): 320×568, 390×844, 844×390, 1024×768, 1280×800, 1920×1080, 2560×1080, 3840×1080 × text 100/200% × every screen × doubled strings: see `audit/sweep3.txt`.
- `play4.py` (pad, reduced motion, storage blocked, double-buy, latency, Enter during result): all as listed above.
- `play5.py` (cap-height centring via font metrics, number extremes, greyscale, key remap + persistence).
- `play6.py` (font loading gate; tap during the win summary).

## 4. Open questions (choices for the owner)
1. Pebble size on 320 px phones: an 8×8 board gives 36 px cells (44.7 px at 390). Options: 7×7 board on narrow screens, or accept.
2. Edge gesture zones: the board starts 16 px from the screen edge; a wider margin protects Android back-swipe but shrinks pebbles.
3. Controller remapping: keyboard keys are now remappable; the pad (A/B/X/Y/RB/Start) is fixed.
4. Whole-pixel icon positions: icons are whole-pixel sized but flex centring places some at fractional x; fixing needs per-element rounding.
5. There is no music, so there is no music volume and no "music changes" on win; add a track or keep it sound-effects only.
6. Sound timing and haptics could not be heard or felt in a headless browser.
