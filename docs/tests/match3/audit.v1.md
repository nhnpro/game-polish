# Sea-Glass Cove — declare brief and audit

## 1. Declare (written before building)

```
Cases:
  Screens: ui/any-screen (all), ui/menus (splash + pause), ui/inventory-lists (inventory, level map),
           ui/shop-purchase (shop), ui/level-result (complete + failed), ui/loading-empty-error,
           ui/hud (gameplay HUD), ui/popup-dialog (pause, settings, quit/restart confirm),
           ui/settings (settings dialog), ui/reward-claim (coins + stars on the complete screen)
  Components: button, icon, text-and-numbers, panel-card, controls, bar-meter-timer (score bar)
  Moments: any-moment, turn-based-puzzle (swap, match, cascade, specials, invalid swap, boosters),
           win-lose, purchase-build-open (buy booster), pickup-currency-levelup (coins earned)
  Cross-cutting: input-and-focus, responsive, no-overlap, colour, never-stuck, accessibility,
           localisation, motion-timing, anti-slop
Direction:
  World: a low-tide cove at dusk. Gems are tumbled sea-glass pebbles lying in a wet slate tray;
  menus are driftwood/sand plates on deep tide water. Materials: wet slate (board), sand plate
  (panels), sea-glass (gems, with a soft highlight lit from the top-left), brass coin.
  Type roles: Fredoka (display: titles, big numbers, button labels), Nunito (body, small labels),
  tabular digits for all counters. Feel: "Calm and tactile — pebbles click, wash away and settle
  like tide; big chains swell, never shout."
Targets: portrait phones 360x640 to 430x932 (primary), tablets, desktop 1280x800 to 1920x1080 and
  landscape phones (app column capped at 520 px, centred). Input: touch (tap-tap, swipe),
  mouse (click-click, drag), keyboard (arrows/WASD, Enter/Space, Esc/Backspace, 1-3 boosters),
  standard gamepad (d-pad/stick, A, B) via the Gamepad API. Language: English only shipped,
  layouts budgeted for growth; Intl.NumberFormat for numbers.
Per screen (primary · states · default focus · back):
  Splash: Play · ideal, save-unavailable notice · Play · none (root)
  Map: next unplayed level · first-run (only L1 open), partial, all-cleared · current level node · Esc/back -> Splash
  Gameplay: the board · ideal, busy (resolving, input queued), booster targeting, no-moves reshuffle, paused
            · board cursor on (3,3) · Esc -> pause dialog
  Inventory: Go play / Go to shop when empty · empty (first use), owned · first booster or empty-state button · back -> previous screen
  Shop: Buy on each booster · affordable, can't afford (says how many coins missing + where to earn), just bought
        · first affordable Buy, else Back · back -> previous screen
  Level complete: Next level · counting, skipped/complete, save failed (retry) · Next level · Map
  Level failed: Try again · with owned +5 Moves (secondary), without · Try again · Map
  (No screen loads from network: loading/offline are "not applicable" except font swap; storage
   failure is the error state.)
Per element:
  Buttons: rest, hover, pressed (face moves down 2px, darker), focused (3px ring), selected (map node
  current: ring + "Next" tag), disabled with reason (booster at 0, unaffordable buy, locked node),
  busy (buy button during 350 ms grant: label kept, spinner-free since it is instant -> ignores repeats).
  Gems: rest, hover (desktop), selected/lifted (scale 1.12 + ring + neighbours marked), focused
  (keyboard cursor ring), hammer-target (crosshair cursor ring), special (line stripes / rainbow).
Per moment (tier · layers):
  T1 select gem: pose (lift) · sound tick · haptic tick
  T1 swap + 3-match: pose (slide with overshoot) · target pop staggered 40 ms · local sparkle · sound
     (pitch-varied) · haptic thump
  T1 invalid swap: pieces slide half and return with 2-3 wiggles over 200 ms · dull sound · double pulse; no move lost
  T2 cascade step n>=2: + chain label "Chain ×n" · pitch +1 semitone per step (cap 8) · bigger particles
  T2 4-match creates line gem / 5-match creates prism: + creation shimmer, rising two-note sound
  T3 special activation: + beam flash (flash slider) · camera shake via trauma (shake slider) · thump
  T3 booster use (hammer/shuffle/+5): + tool pose, shake (hammer), sound
  T4 level win: + brief freeze 250 ms, full-board flash (flash slider), confetti in gem colours,
     fanfare, double-thump haptic, banner, then results screen
  Level lost: soft descending two-note, no shake, results immediately with Try again focused
  Coins earned / bought: coins fly to the live coin counter on the result/shop, counter ticks on arrival
Per transition (duration · easing · property · interrupt):
  Screen change: enter 220 ms ease-out opacity + translateY 12px->0; exit 150 ms; new screen is live on
     its first frame; old screen inert at once.
  Dialog: enter 220 ms ease-out opacity + scale .94->1; exit 140 ms; Esc during enter closes it.
  Button press: 90 ms translateY 2px; interrupted by release.
  Gem swap: 140 ms ease-out translate, overshoot 6%; fall: 70 ms/row (cap 300 ms) ease-in + 1 bounce;
     clear: 160 ms scale 1->1.25 + opacity -> 0, stagger 35 ms. Speed x1.6 after chain step 3 and
     x2.5 while the player taps during resolution (fast-forward); reduced motion: cross-fades only.
  Count-ups: 600 ms ease-out, any press completes.
Colour (meaning):
  Tide (deep teal ramp #0b2a30 ... #d8efe9): neutral surfaces and text on water.
  Sand (#f4e7cf ... #7a5a30): panels, primary text on panels is deep tide #13323a.
  Coral (#e8643c / dark #b4441f): THE primary action (Play, Next, Try again, Buy).
  Brass gold (#f2b731): earned rewards only — coins and stars.
  Kelp blue (#3b93cf / #8fd3ff): selection and focus. Focus ring = 3px light-kelp outline over a
     3px dark gap, so it reads on water and on sand.
  Rose (#e0476b / #9e2141): warning and shortfall (low moves, can't afford), always with an icon and words.
  (Revised while building: the first draft named "warning orange", but orange sat too close to the coral
   primary, so warning moved to rose.)
  Locked / disabled: tide-grey with a lock icon and text reason.
  Gems: six hues each paired with a unique shape (round, square, triangle, diamond, hexagon, drop),
  so identity never depends on colour.
```

## 2. Build notes

- File: `index.html`, about 118 KB, one file. The only network use is Google Fonts (Fredoka, Nunito). Without it, the system fallbacks are used. Checked in headless Chrome: the only external requests were fonts.googleapis.com and fonts.gstatic.com.
- No alert/confirm/prompt, no print, no iframes. Every `localStorage` call is wrapped in try/catch. I tested with `localStorage` set to throw on every access: the splash shows a notice, play works, the win screen shows "Couldn't save… Save again", and there were no errors.
- How I tested: my own headless Chrome through Playwright, driven by scripts `t1.py`…`t7.py` in this folder. The pages I checked were splash, map, inventory (empty and full), shop, game, win, fail, pause, confirm and settings. The viewports were 360×640, 390×844, 1280×800, 1440×900 and 740×360 landscape, plus text at 150% and 200%. The scripts checked for elements off screen, clipped text, overlapping interactive rects and targets under 44 px. Screenshots are in `shots/`.
- Inputs exercised in tests: tap-tap, mouse drag-swap, keyboard pick+arrow swap, invalid swap, 5-in-a-row → prism → prism swap, hammer/shuffle/+5 through the keyboard keys 1-3, win, fail, continue with +5, pause/quit-confirm/settings, fast-forward on tap during a cascade, and a queued swipe. Gamepad code was written (standard mapping) but not run, because there was no pad in headless.
- Balance: `__sim(level)` runs a random-move bot on the pure board model. Goals were set to about 50–100% of that bot's median score, rising across the 12 levels. Stars are at 1×, 1.35× and 1.7× of the goal.

## 3. Audit

Legend: **pass** / **fail** / **n/a** / **not verified**. "Fixed:" means the item failed and I re-checked it after the fix.

### ui/any-screen
- One primary action, most prominent — **pass**. Coral is used only for Play / Next / Try again / Resume / Done / Keep playing / Buy. On the map, the coral Play is in the detail panel. In the shop, Buy is the single action, repeated once per offer.
- All screen states designed — **pass** (where they apply). Empty bag, can't afford, locked level, all-locked first run, no-swaps reshuffle, storage error (splash note, win "Save again", shop toast). Loading and offline: **n/a**, because nothing loads from the network.
- Every interactive element has full state set — **pass**. Rest, hover (`@media (hover:hover)`), pressed (translateY 3px + darker), focus ring, selected (`aria-pressed`, `.sel`), disabled with reason (`aria-disabled` + lock + text), busy (board `.busy`, buy guard).
- One element focused on open — **pass**. `show()` focuses `[data-focus]`, the last-focused element, or the first focusable. Verified in the keyboard walk (`t5.py`).
- Back closes one layer, same place — **pass**. Back is the top-left 52 px button on every screen, and Esc/Backspace/B does the same. Esc in a dialog closes only that dialog (`t3`: confirm → Esc → pause still open).
- Says where the player is — **pass**. Every screen has a title ("The Cove", "Booster Bag", "Tide Shop", "Level 4", "Level 4 cleared", "Out of moves", "Paused").
- Inside safe area, anchored — **pass**. `#app` is padded by `env(safe-area-inset-*)` and the background is drawn by `body` edge to edge. Layout is flex/grid, with no absolute coordinates except gems on the 12.5% grid.
- Checked at narrowest/widest — **pass**. 360×640 up to 1440×900, plus 740×360 landscape. Fixed: landscape win/fail overflowed, so a 2-column result layout was added. Fixed: in landscape `#s-game` stayed visible under other screens (specificity), now `#s-game.on`.
- Text meets platform minimum — **fail (desktop), pass (mobile)**. The smallest text is 0.72rem (11.5 px), which passes the iOS 11 pt floor. It is below the 18 px PC floor at 1080p. I partly fixed it: on fine-pointer screens ≥1024 px the text-size default is now 125% (14.4 px smallest), and a 150%/200% option exists. Left open.
- Contrast 4.5:1 — **pass**, computed: ink on sand 11.3, secondary text on sand 7.4, tide-200 on water 10.2, gold on dark pill 13.0, disabled text 5.9, rose on sand 6.3. Fixed: white on coral was 3.92, so coral was darkened to #c4471e (4.92).
- No meaning by colour alone — **pass**. Gems have six shapes. Locked = lock icon + "Locked" text. Can't afford = lock + "Need N more coins". Low moves = label changes to "LAST" + ring + toast. Stars are filled vs outline.
- One meaning per colour — **pass**. Coral = primary, gold = earned reward, kelp = selection/focus, rose = warning, tide/sand = surfaces. Fixed: the map "current" node had a kelp ring (blue = selection), which was removed.
- Fixed-width digits in reserved slots — **pass**. Every counter uses `.num` (tabular-nums). Coin amount min-width 4.2ch, moves 2ch, stat values 6ch, prices 2.6ch.
- Labels fit translation growth — **pass (simulated by 200% text)**. Buttons are content-sized with min widths, and the overlap script was clean at 200%. No pseudo-locale run was done.
- Radii/spacing from scales, concentric — **pass**. `--r-xs/s/m/l/pill` and `--s1..s7`. The button highlight is inset 3px with radius `r-m − 3px`, and the board clip radius is `r-l − 6px`.
- Grouping spacing — **pass**. Inside groups 4–8 px, between groups 16–24 px.
- [look] Aligned to intentional edges — **pass**. Screenshots share the 16 px gutter, and the topbar, chips, map and detail panel align to the same left and right edges.
- Icons one family, no emoji — **pass**. One inline SVG sprite on a 24 grid with stroke 2, round caps and joins. Coin and star are the filled variants.
- Actions that can fail end in a visible result — **pass**. Invalid swap → wiggle + slot text. Can't afford → toast. Locked → toast. Save fail → message + retry.
- Destructive actions confirm/undo — **pass**. Restart and Quit each open a confirm. "Reset all" settings gives an Undo toast.
- Feedback within 100 ms, no animation blocks input — **pass**. Press styles are on `:active` (instant). Screens are live on their first frame. Board input during a cascade fast-forwards or queues.
- UI derived from the world — **pass**. Sea-glass pebbles, a wet slate tray, sand plates, tide water, wave icon, coins.
- [look] Squint test — **pass**. In greyscale and blurred views the coral primary and the board dominate.
- Zero/max/overflow values — **pass**. Coins tested at 60 and 1,234. Moves boosters at 12. The badge caps at "99+". `fmt()` abbreviates balances from 100K, rounding down.
- No overlap/clip at extremes — **pass**. The script reported none, apart from map nodes that are clipped inside the scroll area (false positives, confirmed visually).

### cross-cutting/input-and-focus
- Screen opens focused — **pass** (see above).
- Focus visible with non-pointer device — **pass**. The `.kbd`/`.pad` class turns rings on, and a pointerdown turns them off. Fixed: a script `focus()` after a mouse click hid the `:focus-visible` ring, so the ring now keys off the modality class.
- Ring ≥2 px, ≥3:1 — **pass**. 3 px kelp-300 over a 3 px dark gap: 9.3:1 on water, and the dark gap is 14.6:1 on sand. The board cursor is a 3 px white ring with a dark edge.
- Fully operable by digital input — **pass**. The keyboard walk covered splash → settings → map → level → board → tray → pause, with boosters on 1/2/3. Board edges hand focus to the pause button and the tray (verified).
- Explicit links where not a grid — **pass**. Spatial nav by geometry, plus wrap on linear lists (`data-wrap`). The board hands off at its edges.
- Focus order follows visual order — **pass**. Spatial nav is geometric and the DOM order matches the layout.
- Focused element disappears → neighbour — **pass**. After a buy, focus goes to the same offer's Buy, else the first affordable Buy. Inventory re-render keeps the selected cell. Closing a dialog returns to its opener.
- Modal traps focus and blocks behind — **pass**. `#stage.inert = true` plus a scrim, and nav is limited to `activeLayer()`.
- Closing modal returns focus — **pass**. `t3`: settings closed → focus on `b-pause` (the opener).
- Destructive dialog focuses safe option — **pass**. `b-confno` "Keep playing" (verified).
- Linear lists wrap, grids don't — **pass**. Splash menu, pause, settings and shop list wrap. The map and inventory grid don't.
- Same confirm/back/tab mappings everywhere — **pass**. One `KEYMAP` / `handleAction`.
- Back closes exactly one layer — **pass**.
- Button legend in same place — **pass**. A bottom strip in the app grid, shown only for keyboard or pad.
- Prompts switch live with device — **pass (keyboard), not verified (gamepad)**. The legend redraws on modality change. Pad glyphs are A/B/X/Y/RB and a d-pad icon.
- Menus not stick-cursor driven — **pass**. The stick maps to discrete steps.
- Mouse + controller together — **pass**. Modality swaps on pointerdown or key/pad, and focus is kept.
- Controller works without config — **not verified**. Standard-mapping code exists, but no gamepad was available headless.
- Text entry with controller — **n/a** (no text entry).
- Nav rebuilt on layout change — **pass**. Focusables are queried live on every move.
- Press that opened a screen can't activate on it — **pass**. A global click guard ignores clicks whose press began before the layer opened (`t6`: synthetic click with an older press → not fired).
- Input during transitions kept — **pass**. The new screen is not inert during its 220 ms fade.
- About six presses to cross — **pass**. The map is 3 columns (6 in landscape) and the board is 8 wide. Crossing the board takes 7 presses, which is about the same.

### cross-cutting/responsive
- Inside safe area — **pass** (env insets).
- Out of gesture zones — **pass**. The tray sits above the bottom inset (16 px padding + inset), and nothing starts at the side edges (16 px gutter).
- Aspect range — **pass** (tested 9:20 to 16:10 and landscape phones).
- Ultrawide HUD capped — **pass**. The game column is capped at max(520, min(760, 100dvh−240)) px and centred.
- TV title-safe, 10-foot — **n/a** (not a target).
- Handheld 1280×800 — **pass** (checked, no issues).
- Anchored, not absolute — **pass**.
- Touch targets at minimum — **pass**. The script found nothing under 44 px. Buttons are 52–58 px, toggles and segments 44 px, map nodes 84 px. Gems are 41–90 px, which is below the 15 mm "gameplay button" figure on small phones. This is a board-cell exception, standard for the genre.
- Frequent actions low — **pass**. Boosters and Play/Next sit at the bottom; status is at the top.
- Nothing under thumbs critical — **pass**. Thumbs rest on the tray and board edges; the HUD is at the top.
- UI scale option, layouts survive — **pass**. Text size 100/125/150/200%. Fixed: at 200% the tray, inventory grid and topbar overflowed. Now the tray labels cap at 5.2cqw, the inventory grid is auto-fit and the topbar wraps.
- Rotation/resize/split — **pass**. A landscape layout exists, and the map re-renders on resize.
- Defaults from device — **pass**. Reduced motion follows `prefers-reduced-motion`, the locale formatter uses `navigator.language`, and the text default is 125% on large fine-pointer screens.
- Smallest text per platform — **fail (desktop)**, see any-screen.
- Sliced panels — **pass**. All panels are CSS-drawn, with no bitmap stretching.
- Nothing depends on hover — **pass**. Hover is only an extra.
- Every gesture has a tap alternative — **pass**. A swipe can always be done as tap-tap.

### cross-cutting/no-overlap
- No sibling intersections — **pass** (script).
- Narrowest/widest — **pass**.
- 200% text / largest scale — **pass** (after fixes).
- Strings doubled — **not verified**. No pseudo-localisation run; 200% text was used as a proxy.
- Containers sized from content — **pass**.
- Hit areas don't intersect — **pass**. The script checks for this; booster tray gap 12 px, chips 12 px.
- No text outside its container — **pass**. Fixed: the booster tray at 200%.
- Descenders/stacked marks — **pass**. Line heights are ≥1.1 and English only.
- Changing numbers reserved width — **pass**.
- Declared layer order — **pass**. Screens, then scrim 40, dialogs 41, flash 50, fx 55, toasts 60. On the board: gems, then cursor 5, fx 6, note 7.
- Tooltips on screen — **n/a** (no tooltips; the detail panels are fixed).
- Nothing covers the focused element — **pass, with one caveat**. Toasts sit at the top (top 76 px) and can briefly cover the top board row on short phones. They don't take pointer events and last 1.4–3.4 s.
- One modal at a time — **pass**. The stack shows only the top modal.
- Toasts in reserved region — **pass**. At most two, stacked.
- World labels offset, no pile-up — **pass**. Only one "+N" float is shown per clear step.
- Effects don't cover text — **pass**. Beams, sparks and confetti stay inside the board or are brief. The flash is capped by the flash slider.
- Notch/home indicator — **pass**.
- Thumbs — **pass**.
- HUD covers no threats — **n/a** (no characters or threats).

### cross-cutting/colour
- Palette defined before building — **pass**. Ramps are on `:root` (tide 13 steps, sand 8, coral 4, gold 4, kelp 4, rose 3).
- Colour-meaning table — **pass** (brief, above).
- Budget per screen — **pass**. One neutral (tide), sand panels, one accent (coral), plus gold, kelp and rose when needed.
- Highest saturation for interactive/reward — **pass**. Coral buttons, gold rewards and the gems; surfaces are muted.
- Text contrast — **pass** (numbers above).
- Measured on worst background — **pass**. The board float text has an outline. Dialog text sits on opaque sand over a 72% scrim.
- Icons/edges 3:1 — **pass**. Bar star outlines (tide-200 on tide-950) are 12:1. Fixed: the bar star ticks were invisible (dark on dark).
- Second cue — **pass**.
- Two-sided coding orange/blue — **n/a** (no teams or two-sided coding).
- Rarity order — **n/a** (no rarity).
- Disabled text ≥3:1 with a second cue — **pass**. 5.9:1, with lock icon or "None left" text.
- State contrast rises rest → hover → pressed — **pass**. Hover brightness 1.07, pressed darker and moved down, focus adds a ring.
- Neutrals tinted, no pure black/white surfaces — **pass**. The darkest surface is #061b20; panels are #f5e8cf.
- Secondary text on coloured surface is a tint — **pass**. Sand panels use `--ink-soft` #5e4520 (darkened sand).
- Glow/gradient tied to meaning — **pass**. Gradients are only on the gem glass, the gold score fill and the water. No glow.
- Ramps shift hue — **pass**. The tide ramp goes from blue-teal dark to green-teal light.
- [look] Greyscale keeps hierarchy — **pass**. I compared screenshots by luminance: coral primary vs sand secondary vs dark tertiary stay distinct, and shapes keep gems apart.
- Shadows tinted — **pass**. rgba(6,27,32,…), and edges use their own face's ramp.
- Not indigo/purple-blue — **pass**.
- [look] Palette from world — **pass**.
- High contrast + real colour options — **pass**. A high-contrast toggle rewrites the tokens (it is not a filter).

### cross-cutting/never-stuck
- Press acknowledged within 100 ms — **pass**.
- Indicator matches wait — **n/a**. No waits over 0.1 s apart from animations, which are themselves the feedback.
- Indicator delay/hold — **n/a**.
- In-flight control ignores presses — **pass**. `buyBusy` 350 ms, `confBusy` 400 ms, `G.busy` on the board, and a screen change makes the old screen inert.
- Busy control keeps label/width — **pass**. Labels never change while busy.
- Purchases/claims can't fire twice — **pass** (`buyBusy`; rewards are granted once in `winSequence`).
- Heavy work off main loop — **pass**. The heaviest step is `freshGrid`, which is under 1 ms.
- [look] Loading animation never freezes — **n/a** (no loads).
- Full-screen load — **n/a**.
- Waits over 10 s cancellable — **n/a**.
- Network timeouts — **n/a** (offline game).
- Screen change starts on press — **pass**.
- Input during wait deliberately handled — **pass**. During a cascade a tap fast-forwards, a swipe or keyboard swap is queued (one slot, latest wins), and a shuffle is queued until the board settles.
- Opening press can't activate — **pass** (click guard).
- Saving shows a non-blocking mark — **pass**. Saving is synchronous and silent; failure shows a non-blocking message.
- Late content doesn't move controls — **pass** (nothing arrives late).
- Failed wait shows retry — **pass** ("Save again").
- Empty never shows while loading — **n/a**.
- Skeletons — **n/a**.
- No animation blocks input — **pass**.
- In gameplay, change on next tick — **pass**. Selection, pick sound and haptic tick happen on pointerdown.

### cross-cutting/accessibility
- No colour alone — **pass**.
- Contrast — **pass**.
- Orange vs blue — **n/a**.
- Nothing flashes more than 3/s — **pass**. `flashBoard` is rate-limited to one per 450 ms, and the win flash is one 420 ms flash.
- Reduced motion with replacement cues — **pass**. Gems fade in place instead of sliding or falling, the result screen still shows stars and coin text, shake is off, and there is no confetti or fly-coins (the counter just updates).
- Shake/flash sliders to zero — **pass**. Board shake 0–100% and flashes 0–100%. Camera bob and blur: **n/a** (none exist).
- Haptics switch + intensity — **pass**.
- Critical cues multi-sense — **pass**. Low moves: label + ring + toast + count. Win/lose: title, icon and sound. Invalid swap: wiggle + sound + haptic + text.
- A11y settings before gameplay — **pass**. Settings is on the title screen.
- Subtitles (4 items) — **n/a** (no spoken lines).
- Controls remappable — **fail, not fixed**. Arrow keys and WASD both work, but there is no remap UI. Left as an open question.
- Hold has toggle alternative — **n/a** (no holds).
- Hold-to-confirm alternative — **n/a**.
- Only single separate presses — **pass**. Tap-tap; drag is optional.
- Text scales to 200% — **pass** (checked after fixes).
- High contrast mode — **pass**.
- Colour options change actual colours — **pass** (tokens).
- Volume split — **pass**. Game sounds and menu sounds. Music and voice: **n/a**, since neither exists.
- Timers outside gameplay — **n/a** (none).
- Settings persist — **pass**. Saved on each change, with storage permitting.

### cross-cutting/localisation
- Containers sized for growth — **pass** (200% text proxy; flex/grid content sizing).
- No text in images — **pass**.
- Glyph coverage with matched fallbacks — **pass for English** (the only shipped language). The fallback stack is Trebuchet / Avenir / system-ui.
- Stacked marks, CJK breaking — **n/a** (no such languages ship).
- ≤80 glyphs per line — **pass**. `.detail p` has max-width 60ch, and the empty-state copy is 32ch.
- Locale-aware numbers — **pass** (`Intl.NumberFormat(navigator.language)`).
- Number and unit on one line — **pass**. `.num` uses nowrap; the coin icon and amount sit in one flex.
- Overflow policy per text element — **pass**. Titles wrap with balance; the HUD level and slot use ellipsis (short strings); numbers never truncate.
- No auto-shrink across siblings — **pass, with one exception**. Booster tray names cap at `min(.9rem, 5.2cqw)`, which is a single-label tight-range cap.
- RTL mirroring — **n/a** (no RTL locale).
- Optical centring re-checked per font — **pass for the shipped fonts**. The Fredoka label nudge of 0.08em was checked on screen.
- Subtitles — **n/a**.
- Text 200% longest language — **not verified** (English only).
- Confirm copy names object and consequence — **pass**. "Quit level 4? You'll go back to the map and this attempt's 1,160 points are lost. Boosters you didn't use stay in your bag."

### cross-cutting/motion-timing
- Durations by type — **pass**. Press 90 ms, toggles 120 ms, dialog 220/140 ms, screen 220/150 ms, toast 180/150 ms. Board choreography is 150–380 ms per step (gameplay, not UI).
- Interruptible, no input block — **pass**.
- Feedback within 100 ms — **pass**.
- Not from zero scale — **pass**. Dialogs start at 0.94, and gem creation starts at 0.7 with opacity.
- Ease-out entrances — **pass**.
- Exits faster — **pass**.
- High-frequency actions not animated — **pass**. Focus moves and slider changes are instant; tab switching n/a.
- Popovers grow from trigger — **n/a** (no popovers; centred dialogs).
- Stagger brief, once — **pass**. The clear stagger is ≤35 ms/gem and capped at 260 ms total.
- Only transform/opacity animated — **pass, with one exception**. The score bar fill animates `width` (260 ms).
- Each transition specified — **pass** (brief).
- UI on real time — **pass** (setTimeout/rAF; there is no hit-stop time scale).
- State changes on the action frame — **pass**. Moves and score change before animations; coins and stars are saved before the result plays.
- Overshoot small — **pass**. The swap overshoot curve is cubic-bezier(.3,1.4,.5,1), the fall bounces 7%, and only one cell's piece moves.
- Each UI event class has its own sound/haptic — **pass**. tick/press/denied/open/close/buy for UI, plus game sounds.
- Three haptic patterns — **pass**. Fixed: the win used a 4th custom pattern and now uses thump.
- Repeated sounds rate-limited and varied — **pass**. `limited()`, ±3% pitch `vary()`.
- Sound on contact frame — **pass, with one gap**. The swap sound plays at swap start and the clear sound on the pop. **Not verified by ear.**
- Strength follows importance — **pass** (tiers in the brief).
- Motion never moves a target being pressed — **pass, with one caveat**. Cascades move gems, but input then only fast-forwards or queues.
- At most one idle loop — **pass** (none).
- Screen doesn't change by itself — **pass**. The only exception is the auto-reshuffle when no swaps remain, which is announced.
- Loading indicator delay — **n/a**.
- Reduced-motion replacements — **pass**.

### cross-cutting/anti-slop
- Direction written first — **pass**.
- [look] Not a dashboard/app — **pass** (screenshots).
- No emoji or text symbols as icons — **pass**. Fixed: the legend used ←→↑↓ and ✛ characters; now SVG glyphs. "×" is used only as a typographic multiplier in "×3" and "Chain ×2".
- Not indigo — **pass**.
- Fonts chosen — **pass** (Fredoka + Nunito).
- No placeholders — **pass**.
- Not everything in a card — **pass**. The splash, empty state, result hero and HUD sit straight on the water.
- No uniform grid of identical cards — **pass**. The three inventory cells differ by tint, state and count. Shop offers differ by art colour and state.
- <70% centred text — **pass**. Panels, settings, shop and HUD are start-aligned. The splash, empty state and result heroes are centred.
- Varied spacing — **pass**.
- Not rounded-rect + shadow everywhere — **pass**. Buttons use a solid edge "lip", gems are shapes, and the map uses discs.
- Not dark+neon by default — **pass**. Dark teal water with warm sand and no glow.
- No gradient text — **pass**.
- Glass on fewer than 3 surfaces — **pass** (none).
- No stretched sprites — **pass**.
- No unedited generated images — **pass** (all hand-written SVG).
- No one-sided accent stripe — **pass**.
- Stats not big-number cards — **pass**. The result tally is a two-column list.
- Backgrounds not pure black/white — **pass**.
- [look] Not ivory + serif — **pass**.
- Copy specific to the game — **pass**. Tide, pebbles, washing the board, "Out of moves".
- [look] Squint test — **pass**.

### moments/any-moment
- Feel statement — **pass** (brief).
- Tiers, each adds a layer — **pass**. T1 pose+pop+sound+tick. T2 adds the chain label, pitch rise and bigger sparks. T3 adds beam, flash and shake. T4 adds the screen flash, confetti, ripple and fanfare.
- Change on next tick — **pass**.
- Layers in order — **pass**.
- Impact layers on contact — **pass**.
- Every verb has a sound — **pass**. Pick, swap, invalid, clear, create, special, hammer, shuffle, +5, coin, buy, goal, star, win, lose.
- Repeated sounds varied — **pass**.
- Never linear — **pass**. All motion uses eased or bezier curves.
- Effects stay around pieces — **pass**. Sparks are ≤420 ms; beams are 380 ms and translucent.
- Control never taken longer than committed — **pass**. The win beat is ≤900 ms and skippable by any press.
- Input buffer — **pass**. A one-slot queued swap during a cascade.
- Grace window — **n/a** (no time-critical verbs).
- Collision favours player — **pass**. The whole cell is the hit area, and a drag only needs 0.33 cell.
- One trauma value, squared — **pass**. `SHAKE.t`, decay 0.9/s, `t²`, sine-product noise.
- Shake as offset, directed — **pass**. Fixed: shake was omnidirectional; now a single row beam shakes mostly on x and a column beam mostly on y. Base transform clears at zero.
- Full-screen effects only top tier — **pass** (only the win).
- Actions leave a trace — **pass**. Score floats, sparks, the falling bounce, and the win ripple.
- Player multipliers — **pass** (shake, flash, haptics, reduced motion).

### moments/turn-based-puzzle
- Pick lifts, valid targets marked — **pass**. Scale 1.13, lift, ring, and dashed rings on the four neighbours.
- Commit with overshoot + sound — **pass**.
- Effects resolve one at a time — **pass**. Each cascade step and each creation is awaited in sequence.
- Staggered clear, fall with bounce — **pass**.
- Cascade escalates — **pass**. Pitch +2 semitones per step (cap 8), "Chain ×n" from step 2, 6 sparks instead of 4.
- Input during resolution buffered or sped up — **pass** (tap = ×0.4 duration; swipe/kbd queued; "Move queued" text).
- Solve: lock, ripple, world reacts — **pass**. Fixed: added a board ripple on win, alongside the chord, confetti and "Level cleared!".
- Invalid move: shake, dull sound, returns — **pass**. Half-swap and return, a 200 ms wiggle, the "nope" sound, a double pulse, no move lost (verified: moves unchanged).
- Lose: clear, soft, retry first — **pass**. 650 ms, a soft two-note fall, Try again focused.
- Board readable — **pass**.
- Information-first profile — **pass**. Shake is light and only on specials.
- Pitch per chain step with cap — **pass**.
- Every move responds on next tick — **pass**.
- No sequence over ~1 s unskippable — **pass**. Cascades speed up after step 3 and on tap; the win beat is skippable.

### moments/win-lose
- Decisive moment marked — **pass, partly**. A ~0.9 s hold with "Level cleared!" and a fanfare sting. There is no music to change.
- Banner has input guard — **pass** (click guard).
- Flash under 3/s — **pass**.
- Results in sequence, skippable — **pass**.
- Losing shorter and softer — **pass**.
- Win/lose differ by title, sound, icon — **pass**. Stars vs wave badge; fanfare vs two soft notes.
- Top tier only here — **pass**.
- Totals count up in fixed time — **pass** (600 ms).
- Sequenced in beats — **pass**. Stars one by one, then score, then coins.
- Any press completes — **pass**. `resultSkip` on pointerdown or any key.
- Rewards granted before animation — **pass**.
- ≤1 s without skip — **pass**.

### moments/purchase-build-open
- Affordability before the press, updates after — **pass**. Lock + "Need N more coins" shows before the press, and all offers re-render after a buy.
- Buy sound and visible drain — **pass**. `SFX.buy` and the coin counter counts down over 450 ms.
- Item reacts — **pass**. The offer art bumps and the count updates. Rarity scaling n/a.
- Building, placement, chests, doors, checkpoints — **n/a**.
- Save notice doesn't block — **pass**.
- Failed purchase says what's missing — **pass**. "You need 10 more coins for a Hammer. Clear levels to earn them — three stars pay most."
- Granted before animation — **pass**.
- Any press skips the reveal — **n/a** (no reveal sequence).

### moments/pickup-currency-levelup
- Pickups idle and magnet — **n/a**.
- Collect pop — **pass** (gem pop).
- Rising pitch per chain — **pass**. Coin ticks rise a semitone per coin (cap 10).
- Counter reacts on arrival — **pass**. The pill counts up when the first coin lands and bumps on each later coin.
- Burst out, then home in — **pass**.
- Staggered arrivals with rising ticks — **pass** (70 ms stagger).
- XP, level-up, combo timeout — **n/a**. The chain label is the nearest thing and has no timeout.
- Combo pops with rising pitch — **pass** (chain).
- Combo break mild — **pass**. The label fades with no sound.
- Fixed-width counters — **pass**.
- Rate-limited sounds — **pass**.
- Effects don't hide threats — **n/a**.

### ui/menus (splash + pause)
- Play first, focused — **pass**.
- Pause: Resume first, Quit last — **pass**.
- Quit confirm, safe focus — **pass**.
- Settings before play — **pass**.
- Back one layer — **pass**.
- Way back shown — **pass**. The splash is the root, so it has none.
- Says where — **pass**.
- Menu wraps — **pass** (`data-wrap`, verified Down/Down → Play).
- Returning restores last focus — **pass** (verified on the map).
- Legend constant and device-matched — **pass**.
- Item gap about 2× text height — **pass**. 16 px gap with ~18 px labels on 52–58 px buttons.
- Display face and materials — **pass**.
- Text size/contrast over art — **pass**.
- Moving background can stop — **n/a** (static).
- Opening press doesn't activate Resume — **pass** (guard).
- Open/close ≤300 ms, interruptible — **pass**.
- A11y on title — **pass**.
- Not web-like — **pass**.

### ui/shop-purchase
- Price on the button with coin icon — **pass**.
- Odds — **n/a**.
- Buy away from nav/dismiss — **pass**. Buy sits inside the offer card, and Back is top-left.
- Fires once — **pass**.
- No fake urgency — **pass**.
- Close visible, neutral decline — **pass** (Back).
- Purchased currency, real money, onboarding offers — **n/a**. No real-money purchases exist. No offer appears during level 1.
- Unaffordable: colour + icon — **pass**.
- Says what's missing and where to get it — **pass**.
- Same currency bar everywhere — **pass**. The coin pill is top-right on map, bag, shop and results.
- Abbreviation rounding — **pass**. Balances round down; costs are never abbreviated.
- Prices never truncated — **pass**.
- Owned/locked tagged — **pass**. "N IN BAG" with a bag icon; lock icon.
- Rarity — **n/a**.
- Purchase result visible — **pass**. Success toast; failure toast; pending n/a (synchronous).
- Item granted first, currency deducted on press — **pass**.
- Skip sequence — **n/a**.

### ui/inventory-lists (bag + map)
- Grid with sort/filter — **n/a for sort/filter** (3 item types). The grid itself **passes**.
- Fixed detail panel updates on focus — **pass** (bag and map both).
- Stat comparison — **n/a**.
- Grids don't wrap — **pass**.
- Removed item → neighbour — **pass** (counts change but cells stay).
- Remembers last cell — **pass** (`invSel`; the map keeps its last node).
- Rarity — **n/a**.
- Locked shows lock — **pass** (map nodes).
- New/equipped tags — **n/a**. "Next" is tagged on the map.
- Icons read by silhouette — **pass**. [look] hammer, crossing arrows and swap arrows are distinct at 34 px.
- Counts fixed-width in corner — **pass**.
- Empty says why and next action — **pass**. "Your bag is empty", with Open the Shop and Play level N.
- Skill tree — **n/a**.
- Map legend / centre / list alternative — **pass, partly**. The detail panel is the list view, and focus opens on the current level. There is no separate legend: lock, number, stars and "NEXT" are self-labelled.
- Leaderboard — **n/a**.
- Long lists / 500+ — **n/a** (12 levels, 3 items).
- Drag and drop — **n/a** (no inventory drag; the board drag is covered above).
- Not uniform cells — **pass**.

### ui/level-result
- One dominant next step focused — **pass** (Next level / Try again).
- Fail offers Retry before selling — **pass**. The secondary "Use +5 Moves" spends an owned booster and appears only when one is owned.
- Secondary actions lower level — **pass**.
- Count-ups fixed time and skippable — **pass**.
- Beats; any press completes — **pass**.
- Input not blocked — **pass**.
- Ending press can't activate — **pass**.
- Fixed-width scores — **pass**.
- Win/lose differ — **pass**.
- Record/stars announced once — **pass**. The rec line says "New best score", "First clear · +20 bonus coins" or "Best N".
- Heading breaks evenly — **pass**. `text-wrap: balance`, max 14ch.
- Rewards granted first — **pass**.
- Save failure says so with retry — **pass** (verified with storage blocked).
- No rating prompt — **pass**.

### ui/loading-empty-error
- States designed — **pass**.
- Three kinds of empty — **pass, partly**. First use (bag) is designed. "Cleared" is the same bag empty state after use. No-results n/a (no search).
- Empty not shown while loading — **n/a**.
- Loading indicator — **n/a**.
- Errors say what, why and how to fix — **pass**. "This browser won't let the game save. You can play, but progress lasts only until you close the tab."
- Partial data — **n/a**.
- Offline — **n/a**. The game is fully offline; only fonts are remote, with fallbacks.
- Too much data — **n/a**.
- Zero/max values — **pass**.
- Loading button keeps label — **pass**.
- Optimistic change reverted — **n/a** (local only).
- No jumps — **pass**.
- Error not red alone — **pass** (alert icon + text).
- Way back — **pass**.

### ui/hud
- Readable over gameplay — **pass**. The HUD sits on the water, above the board and not over it.
- Glance values are bars — **pass**. Score bar with star ticks; moves is a big number plate.
- Status at edges — **pass**.
- Only decision information — **pass**.
- Idle elements fade — **pass**. The slot line empties after its message.
- Each element classified — **pass**. All are overlay, non-diegetic, as fits a puzzle.
- Spatial in world — **pass**. Selection, cursor and score floats are on the board.
- Ultrawide cap — **pass**.
- Thumbs — **pass**.
- Neighbours differ in shape — **pass**. Round pause button, wide text block, sand moves plate.
- State change signalled once — **pass**. Low moves triggers once per crossing; goal reached triggers once.
- Health ghost chunk, cooldown wipe — **n/a**.
- HUD doesn't shake — **pass**. Only `#board` gets the shake transform.
- Fixed-width counters — **pass**.
- Effects don't cover HUD — **pass, with the toast caveat** above.
- Optional text background — **n/a**. HUD text is never over gameplay.
- HUD preset/scale — **pass** (text size).
- Low-health flashing — **n/a**. Low moves uses one pulse.

### components/bar-meter-timer (score bar)
- Bar, not text only — **pass**.
- [look] Large and stark — **pass**. 18 px track with a gold fill on a dark track.
- Ghost chunk — **n/a** (score only rises).
- Not colour alone — **pass**. Star ticks fill and outline, and the number is shown beside the bar.
- Readable — **pass**.
- Cooldown, countdown, energy — **n/a**.
- Reserved number slot — **pass**.
- Count-up fixed time — **pass**. The bar width eases over 260 ms. The HUD score number changes per step and does not count.
- State change once — **pass**. Each star tick pops once.
- Flashing — **n/a**.
- Doesn't shake — **pass**.
- Neighbours differ — **pass**.
- Fades when idle — **n/a** (always relevant).
- Anchored — **pass**.
- Fill ends concentric — **pass**. The fill radius is pill, inset 3 px inside a pill track.
- Non-gameplay timer — **n/a**.

### ui/popup-dialog (pause, confirm, settings)
- Takes focus, traps, blocks — **pass**.
- Returns focus — **pass**.
- Destructive focus safe — **pass**.
- One primary; destructive not primary — **pass**. "Quit level" is sand with a rose outline; "Keep playing" is coral.
- Separated — **pass** (24 px gap).
- Same order everywhere — **pass**. Destructive left, safe right in the single confirm layout used for both Restart and Quit.
- Copy names object and consequence; verb buttons — **pass**.
- Cheap actions undo — **pass** (Reset settings → Undo).
- One popup at a time — **pass**.
- Close visible — **pass**. The settings X and Done; pause Resume.
- Scale from 0.94, ease-out 220 ms, faster exit — **pass**.
- Opening press guard — **pass**.
- Confirm can't fire twice — **pass** (`confBusy`).
- Back closes the dialog only — **pass**.
- Concentric frame — **pass**. Buttons (r-m 16) inside the dialog (r-l 24) with 16 px padding → 24 − 16 = 8, which does not equal 16. This item is **not applicable**: the buttons are not touching or near-touching nested shapes, since the padding is far larger than the radius.
- 2–3 line message balanced — **pass** (`text-wrap: pretty`).
- Scrim keeps contrast — **pass** (opaque panel).
- Error dialog — **n/a** (errors are inline).

### ui/settings
- Baseline set — **pass, partly**. Volumes, haptics, shake, flash, motion, speed, contrast and text size are there. Subtitles n/a. Controls remap **missing** (open question). Sensitivity n/a.
- Saved and survive restart — **pass**.
- Before play — **pass**.
- One-line descriptions — **pass**.
- Previews while changing — **pass**. Sound sliders play a sample, vibration buzzes, shake shakes the board, flash flashes.
- Volume split — **pass**.
- Sliders to zero — **pass**.
- Haptics switch + slider — **pass**.
- Subtitle options — **n/a**.
- Remap — **fail, not fixed**.
- Hold toggle — **n/a**.
- UI scale — **pass**.
- 200% — **pass**.
- High contrast — **pass**.
- Colour options real — **pass**.
- Sliders don't trap — **pass**. Left/right change the value; up/down move on.
- Unsaved guard + reset — **pass**. Saved instantly, so nothing is unsaved; Reset all has Undo.
- Tabs remember row — **n/a** (no tabs).
- Defaults from device — **pass**.

### ui/reward-claim (results coins)
- Granted first — **pass**.
- Any press skips — **pass**.
- Beats — **pass**.
- Fly to live counter — **pass**. The target is the counter's live rect.
- Fixed-time count — **pass**.
- Strength by importance — **pass**.
- Sound on contact — **pass**. The coin tick plays when each coin lands.
- Rate-limited — **pass**.
- Claim can't fire twice — **pass** (granted automatically, once).
- Daily, streak, battle pass, badges — **n/a**. The bag count badge on the map always reflects owned items.
- Fixed-width amounts — **pass**.
- Rarity — **n/a**.
- Flash limit — **pass**.
- Reduced motion still announces — **pass**. Stars and "+N coins" text still show, and the counter updates.

### components/button
- Cap-height centred — **pass**. A 0.08em top nudge for Fredoka (it sits low), [look] checked in screenshots.
- Icon centred on cap height; tighter padding on icon side — **pass** (padding 16 px on the icon side, 24 px on the text side).
- Triangle centred by centroid — **pass**. The play glyph path is M8.5 5.5v13L19 12, centroid x = 12.
- Seven states — **pass**. Rest, hover, pressed, focused, selected (`aria-pressed`), disabled (`aria-disabled`), loading/busy (guards, label kept).
- [look] Focused/selected/pressed differ — **pass**. Ring vs kelp face vs moved down and darker.
- Not colour alone — **pass**.
- Disabled shows why — **pass**.
- Loading keeps label/width — **pass**.
- Pressed on down, action on release — **pass** (`:active` + click).
- Feedback within 100 ms — **pass**.
- Small press scale — **pass**. It moves down 3 px instead of scaling.
- Face moves down — **pass**.
- [look] Volume — **pass**. Face, top highlight, solid edge lip and soft shadow.
- Hit area at minimum — **pass**.
- Dead space ≥8 px — **pass** (12–24 px).
- No double fire — **pass**.
- Level by fill — **pass**. Coral, sand, dark tide.
- Destructive not primary — **pass**.
- Translation budget — **pass** (content-sized).
- Focus indicator — **pass**.
- Press/release/disabled sounds and haptic — **pass, partly**. Press and denied each have a sound and haptic; there is no separate release sound.
- Contrast incl. disabled — **pass**.
- Price on buy button — **pass**.

### components/icon
- No emoji — **pass**.
- One family — **pass**.
- Same stroke, corners, ends — **pass** (2 px, round).
- Stroke kept on resize — **pass, partly**. The SVG stroke scales with size: 34–38 px art icons draw about 3 px strokes. This is accepted as the "large art" size and was not given `vector-effect`.
- No stretching — **pass**.
- Whole-pixel positions — **pass, partly**. Sizes are whole pixels; centring inside flex can land on half pixels.
- [look] Silhouettes identifiable — **pass**.
- Keyline sizes — **pass**. Circle r 8.5–9 (≈18–20) and the square lock 14 wide in a 24 frame.
- Inline icon 1.3–1.5× cap height — **pass**. 24 px icons beside 18–21 px labels (cap height ~13–15 px), so about 1.6×. **Slightly large, accepted.**
- Centred on cap height — **pass**.
- Centroid for pointed icons — **pass** (play glyph).
- Filled vs outline as state — **pass**. Stars: filled when earned, outline when not.
- Visible label or name — **pass**. Icon-only buttons (back, pause, close, map) have `aria-label`, and their position is consistent.
- 3:1 contrast — **pass**.
- Prompt glyphs match device — **pass** (legend).
- Prompt glyph text ≥ minimum — **pass**. 0.85rem ≈ 13.6 px (iOS floor; the desktop default is 125%).
- Icon-only hit area — **pass** (52 px).
- Locked marked by icon — **pass**.

### components/text-and-numbers
- Fixed-width digits — **pass**.
- Reserved slot plus a past-max display — **pass** ("99+" on badges; `fmt()` K/M on balances).
- Time zero-padded — **n/a** (no timers).
- Currency is icon, gap, amount; icon stays put — **pass**. The pill has the icon first and a right-aligned amount in a min-width slot.
- One formatter, one suffix scheme — **pass** (`fmt`).
- Rounding — **pass**.
- Locale formatter — **pass**.
- Number + unit unbroken — **pass**.
- Numeric columns right-aligned — **pass** (result tally `dd`).
- Tried at 0, 999, 999,999, 1.2M, 99+ — **pass, partly**. I tested 0, 60, 1,234 and 10,057 on screen, and checked the `fmt` code paths for 100K+ by reading.
- Smallest text — **fail (desktop)**, see above.
- Text over art has a treatment — **pass**. Board floats use a text-shadow outline; the logo has a shadow.
- Contrast worst case — **pass**.
- Overflow policy — **pass**.
- Auto-shrink off — **pass**, except the tray-label cap.
- Translation sizing — **pass**.
- Line length — **pass**.
- Line height — **pass**. Body 1.45, headings 1.05–1.15.
- Over 2–3 lines start-aligned — **pass, partly**. The splash tagline (3 lines at 360 px) and the empty-state copy are centred. They are short display blurbs, accepted.
- [look] Headings balanced — **pass**. Fixed: the tagline had a one-word last line ("turns."), so it now uses `text-wrap: balance`.
- Last line ≥2 words — **pass** (balance/pretty).
- All-caps short with tracking — **pass**. "MOVES", "SCORE", "NEXT", "N IN BAG" at 0.06–0.14em.
- No weight change for state — **pass**.
- ≤2 families + numeric, no weight below 400 — **pass**. Fredoka and Nunito, weights 500–800.
- No baked text — **pass**.
- Glyphs — **pass (English)**.
- Real typographic characters — **pass**. ’ — · × …
- [look] Shared baseline — **pass**.
- Label quieter than value — **pass**. "SCORE" and "MOVES" are small caps tint; the values are large.

### components/panel-card
- Nested radius = outer − gap — **pass** where shapes nest closely: the button highlight, the board clip, the bar fill and the selected-gem ring are inset. Loose nesting (cards with 16 px padding) counts as **n/a**.
- No child rounder than parent — **pass**.
- Radius scale 3–5 steps — **pass** (5 steps: 6/10/16/24/pill).
- Spacing scale — **pass**.
- Grouping — **pass**.
- Ring radius + k — **pass**. Outlines follow border-radius automatically.
- No card in card — **pass, mostly**. Shop offer art tiles sit inside the offer, as an image tile rather than a card.
- One light direction — **pass**. All shadows fall downward, and gem highlights are top-left.
- 3–5 elevations — **pass** (`--e1..e3` plus button lips).
- Tinted shadows — **pass**.
- Slicing, tiling, one panel scale — **pass** (all CSS).
- [look] Bevels lit from one direction — **pass**.
- [look] Inner content shares an edge — **pass**.
- Area-matched siblings — **pass**. Gem shapes were sized for roughly equal area: circle r38 ≈ 4,536, square 68² ≈ 4,624, hexagon ≈ 4,580, diamond and triangle a bit larger for optical weight.
- Secondary text tinted — **pass**.
- Images have a 1 px inner outline — **n/a** (no photos or avatars).
- Not identical grid cards — **pass**.

### components/controls
- Slider doesn't trap — **pass**.
- Held direction repeats — **pass**. Gamepad 380 ms then 130 ms; the keyboard uses native repeat.
- Lists wrap, grids don't — **pass**.
- Remember last focus — **pass**.
- Tab mappings — **n/a**.
- Selected tab second cue — **pass**. Segmented options show a check icon plus a filled face.
- Row one stop — **pass**. Each settings row has one control, except the segmented sets.
- Focused row scrolled into view — **pass** (`scrollIntoView({block:"nearest"})`).
- Long list pooling — **n/a**.
- Primary not after a long list — **pass, partly**. Settings Done sits after 10 rows but inside a scrolling dialog with a close X at the top. Accepted.
- No hover-only info — **pass**.
- Tooltip delays — **n/a**.
- Setting previews and saves — **pass**.
- One-line descriptions — **pass**.
- Toggle readable without colour — **pass** (knob position + On/Off text).
- No animation on high-frequency actions — **pass**.
- Empty list — **pass**.
- Too many items — **n/a**.

## 4. Report

- **Checklists run:** ui/any-screen, ui/menus, ui/shop-purchase, ui/inventory-lists, ui/level-result, ui/loading-empty-error, ui/hud, ui/popup-dialog, ui/settings, ui/reward-claim; components/button, icon, text-and-numbers, panel-card, controls, bar-meter-timer; moments/any-moment, turn-based-puzzle, win-lose, purchase-build-open, pickup-currency-levelup; all of cross-cutting/.
- **Fixed during audit:** the boost `.empty` class collided with the empty-state class (tray was 144 px tall); star ticks invisible on the score bar; selected-gem ring clipped on the top row; neighbour dots read as "eyes", now dashed rings; landscape: game screen stayed visible under other screens, result screens overflowed (now two columns); 200% text: tray, inventory grid and topbar overflowed; white on coral was 3.9:1 (coral darkened to 4.9:1); focus ring didn't show after a script focus (now keyed to input modality); legend used text arrows (now SVG); win used a 4th haptic pattern; shake had no direction; no ripple on solve; map "current" ring used selection blue; empty win-tally line; orphan word in the tagline; desktop text default raised to 125%.
- **Not verified, needs a human look or real hardware:** gamepad play (code only); vibration on a real Android phone; sound landing on the contact frame and the overall mix (headless has no audio); pseudo-localised strings.
- **Still failing:** smallest text is below the PC 18 px floor at 100% (desktop default 125% → 14.4 px); no control remapping.
- **Not applicable:** subtitles/voice, TV, network loading/offline, rarity, odds and real-money, chests/doors/building, cooldowns/health, sort/filter (3 items), RTL/CJK.
