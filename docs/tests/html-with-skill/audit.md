# Tin Knight: declare brief and audit

Game file: `index.html` (one file, 87 KB, no network requests; verified by request log).
Skill: `game-polish/SKILL.md`.

## 1. Declare brief (written before building)

```
Cases: ui/any-screen, ui/hud, ui/menus (start card, pause), ui/settings (options), ui/popup-dialog,
       ui/shop-purchase, ui/level-result; components/bar-meter-timer, button, text-and-numbers,
       icon, panel-card, controls; moments/any-moment, attack-melee, hit-landed, take-damage,
       death-respawn, pickup-currency-levelup, purchase-build-open, win-lose; every cross-cutting file.
       No checklist names "enemy raises a shield"; attack-melee + hit-landed were used for it.
Direction: painted tin toys skirmishing on a workbench. Materials: enamelled tin, kraft paper,
       a cutting mat, a wooden ruler for the ground. Palette roles below. Type roles: a condensed
       bold face (stamped-label feel) for titles, buttons and all numbers; a humanist sans for
       sentences. Feel: "a wind-up toy fight: chunky, snappy, readable at arm's length".
Targets: portrait phones, 9:16 to 9:21, 320x568 up to 430x932; survives 667x375 landscape and
       desktop (column capped at 560 px). Input: touch first; keyboard and gamepad fully supported.
       Language: English only; layouts budgeted for 2x short strings.
Per screen:
  Start    primary Start fight · one state (nothing loads, nothing can be empty) · focus Start · no back (root)
  Play     primary Strike · states: fighting, low health, low time, ending · focus Strike · back = pause
  Pause    primary Resume fight · focus Resume · back = resume
  Options  primary Done · focus Done · back = one layer up; changes save at once
  Shop     primary Buy (when affordable) · states: affordable, cannot afford, maxed, just bought (undo)
           · focus Buy if affordable, else Back · back = one layer up
  Result   primary Next level (win) / Try again (lose) · focus the primary · no back (root)
Per element: buttons rest, hover, pressed, focused, disabled-with-reason (selected and loading are
       defined in CSS but nothing in this game needs them); option rows rest, focused, at-limit;
       health bar normal, low, ghost chunk; timer normal, low.
Per moment (tier · layers):
  UI press, coin arrival   tick      sound, small pop
  Swing / whiff            tick      pose, whoosh, arc, lunge
  Hit landed               normal    pose, flinch + push, white flash, sparks, sound, 50 ms freeze, trauma .15, number
  Blocked                  normal    recoil, clang, sparks, label, the raider answers
  Stagger                  heavy     + bigger push, second sound, brass sparks, label, 90 ms freeze, trauma .3
  Raider breaks            heavy     + 130 ms freeze, white hold, burst into parts, low boom, coins, camera punch, haptic
  Knight hit               heavy     hurt pose, knockback, flash, red edge, hurt sound, 100 ms freeze, trauma .5, haptic, bar jolt + ghost
  Level clear              climactic + slow-motion, confetti, fanfare, result banner with count-up
  Level lost               soft      short low tone, no shake, straight to Try again
Colour: paper/ink neutrals = surfaces and text · orange = the knight and the one primary action ·
       blue = raiders · red = danger (damage, low health, low time, cannot afford) ·
       brass = coins and prices only · green = the knight's health.
```

## 2. How the audit was done

- `[value]` items: read from the code, or measured in headless Chrome driven by scripts
  (bounding-box overlap test, touch-target sizes, off-screen test, contrast script, focus and
  input script, two bot playthroughs).
- `[look]` items: judged from screenshots at 390x844, 320x568 at 130% text, 320x568 with every
  string doubled (`?pseudo`), 430x932, 667x375, 360x640 high contrast, plus greyscale and blurred
  copies. Motion and sound cannot be judged from stills: those are marked **not verified**.
- Nothing was tried on a real phone, with a real gamepad, or with sound on.

Status words: **pass**, **fail** (left open, see the report), **n/a**, **not verified**.

## 3. Fixed during the audit

| Found | Change |
|---|---|
| `hidden` buttons still showed (Undo visible before any purchase) | `[hidden]{display:none!important}` |
| "+40" on the result: the plus overlapped the 4 | `+` gets a full digit cell; slot sized to the final value |
| HUD overflowed at 320 px with 130% text | HUD wraps to a second row instead of squeezing the bar |
| Result card ran off screen with doubled strings at 320 px | result content scrolls inside the card |
| "STRIKE STRIKE" spilled out of the round button | button grows in height with its label |
| Options rows wrapped at 390 px | text column basis lowered; controls never shrink |
| Second press on Buy landed on "Back" (focus jumped when Buy locked) | Buy keeps focus when it becomes unaffordable |
| Pressed primary label 3.9:1; ghost chunk vs green fill 2.7:1 | two palette tokens changed; now 4.9:1 and 3.4:1 |
| Mashing never cost health | a blocked swing is answered (400 ms warning); raider health raised |
| White hit flash lasted 6 frames inside hit-stop | flash timers run in real time: 3 frames |
| Killed raider vanished with no white frame | white hold for the length of the hit-stop |
| Swing arc faded over 9 frames | 4 frames |
| Sprite shake in hit-stop did not shrink | amplitude follows the remaining freeze |
| Button transitions animated shadow and colour | transform only |
| Win took control for 1.45 s | 0.75 s + 0.4 s guard |
| Off-scale spacing (6 px, -10 px), inline icon 1.6x cap height | moved onto the scale; icons 1.43x |
| Favicon request | `data:,` icon, so zero requests |
| UI haptics had no fixed patterns; release sound never played | three named patterns (tick, thump, double pulse); release sound on confirm |
| 1,200,000 coins showed as "1M" | one decimal below 10M: "1.2M" |

## 4. Checklists

### ui/any-screen
- One primary action per screen — pass. One orange button per layer (Strike, Start, Resume, Buy, Next/Try again); Options' Done is secondary because nothing there is a commit.
- Every screen state designed — n/a for loading, empty, partial, error, offline: one file, no assets, no network, no lists. Ideal state pass.
- Every interactive element has its states — pass for rest, hover, pressed, focused, disabled. Selected and loading are styled but unused (n/a).
- One element focused on open — pass. Test: Start, Done, Resume, Buy/Back, Next.
- Back closes one layer, shown in the same place — pass. Esc / B / close button; test "esc_returns".
- Screen says where the player is — pass. Every layer has a title.
- Inside the safe area and anchored — pass by code (`env(safe-area-inset-*)` on HUD, controls, modals; flex layout). Not verified on a notched phone.
- Checked at narrowest and widest ratio — pass. 320x568, 390x844, 430x932, 667x375.
- Text minimum — pass. Smallest computed size 13 px (iOS floor 11 pt).
- Contrast — pass. Script: lowest text pair 4.9:1 (pressed primary), disabled 3.8:1.
- No meaning by colour alone — pass. Low health: cracked heart; low time: alert icon + plate; cannot afford: lock + dashed edge + sentence; raider states: shield / alert shapes + poses.
- One meaning per colour — pass. Table in the brief.
- Fixed-width digits in a reserved slot — pass. `setNum` puts each digit in a .62 em cell; slots sized by `--cells`.
- Labels fit at translation growth — pass. `?pseudo` run at 320 px, 130%: no clipping, no off-screen.
- Radii and spacing from scales, concentric — pass. Radii 4 / 8 / 20 / round; card 20 with 12 padding holds radius-8 buttons.
- Spacing shows grouping — pass. 4 inside HUD items, 12 between; 12 between buttons, 24 around Undo.
- [look] Intentional alignment, few left edges — pass. Cards have one left edge; screenshots.
- Icons one family, no emoji — pass. 20 SVG symbols, 24 grid, 2 px round stroke.
- Every action that can fail ends in a visible result — pass. Unaffordable buy: note + sound.
- Destructive actions have confirm or undo — pass. Purchase has Undo while the shop is open; nothing else is destructive.
- Feedback within 100 ms, nothing blocks input — pass. Pressed state is CSS `:active`; modals take input while animating.
- UI derived from the world — pass by brief. [look] part judged from screenshots.
- [look] Squint test — pass. Blurred copies: the orange button reads first on every screen.
- Zero, maximum and overflow values — pass. 0 coins, 9999 coins checked; 10000+ abbreviates to K/M.
- No overlap or clipping at the extremes — pass. Overlap script clean on all six runs.

### cross-cutting/input-and-focus
- Opens with one element focused — pass (test).
- Indicator visible when keys or pad are active — pass. `data-input` switches; screenshots.
- Indicator 2 px+, 3:1 — pass. 3 px ink ring, 15.7:1 on paper, plus brass halo.
- Fully operable with digital input — pass for keyboard (whole flow played by keys in the test). Gamepad path coded the same way: not verified on hardware.
- Explicit links, everything reachable — pass. Linear order per layer.
- Focus order follows visual order — pass.
- Focused element disappears → defined neighbour — pass. Undo disappearing sends focus to Buy (test "undo").
- Modal takes and keeps focus, blocks behind — pass. `focusin` trap, scrim; test "tab_trap".
- Closing returns focus to the opener — pass. Test: Shop button, Options button, Visit shop.
- Destructive dialog focus on safe option — n/a. No destructive dialog.
- Linear lists wrap; grids do not — pass (test "wrap"); no grids.
- Confirm/back mappings identical everywhere — pass. One handler.
- Back closes exactly one layer — pass (test).
- Legend in the same place — pass. Bottom line of every card.
- Prompts switch live with the device — pass for keyboard vs touch (screenshots). Pad glyphs: not verified.
- No stick-moved cursor — pass.
- Mouse and controller together — not verified. Code switches on the last device used.
- Controller works with no configuration — not verified on hardware. Standard mapping polled.
- Text entry with controller — n/a.
- Navigation rebuilt on layout change — pass. List is recomputed on every move.
- Opening press cannot activate — pass. Pointer fires on release; keys ignore repeat; result has a 400 ms guard (test "guard_holds").
- Input during a transition is kept — pass. No transition disables input.
- Crossing the screen in about six presses — pass. Longest layer has 10 stops and wraps: 5.

### cross-cutting/responsive
- Inside the safe area — pass by code; not verified on device.
- Out of system gesture zones — pass by code. Controls sit 24 px + inset from edges.
- Holds across the aspect range — pass (four portrait sizes).
- Ultrawide HUD capped — pass. Column max 560 px.
- TV title-safe; TV sizing; handheld PC — n/a. Not targets.
- Anchored, not absolute — pass.
- Touch targets — pass. Script: no target under 44 px; menu buttons 48+, Strike 112 px (about 17 mm). In 375 px-high landscape Strike is 88 px (about 14 mm): **fail** there, landscape is not a target.
- Frequent low, rare high — pass. Strike and Shop low; pause and status high.
- Nothing critical under the thumbs — pass. Controls have their own band below the arena.
- UI scale option, survives largest — pass. Text size 100/115/130%, tested at 320 px.
- Rotation, resize, split-screen — pass for rotation and resize (ResizeObserver; 667x375 run). Split-screen not verified.
- Defaults from the device — pass for reduced motion and contrast. Language: English only.
- Smallest text meets minimum — pass.
- Stretchable panels sliced — n/a. Panels are CSS borders.
- Nothing depends on hover — pass.
- Every gesture has a tap alternative — pass. Taps only.

### cross-cutting/no-overlap
- Sibling rectangles do not intersect — pass (script).
- Repeated at narrowest and widest — pass.
- Repeated at 200% text and largest UI scale — **fail**. Largest scale is 130% (tested, clean). 200% is not offered or tested.
- Repeated with short strings doubled — pass.
- Containers sized from content — pass.
- Hit areas do not intersect — pass (script covers every focusable and stepper).
- No text outside its container — pass.
- Stacked marks and descenders — pass for English; other scripts n/a.
- Changing numbers have reserved width — pass.
- Layers declared — pass. CSS comments: 0 world, 1 HUD and controls, 2 effects, 3 scrim, 4 dialog.
- Tooltips and popovers — n/a.
- Nothing covers the focused element — pass. Focused option row scrolls into view.
- One modal at a time — pass. Stack shows only the top (test: 1 open).
- Toasts — n/a.
- World labels offset, markers clamp — pass. Damage numbers cycle three slots and clamp to the arena.
- Effects do not cover text or controls — pass. Sparks stay in the arena; flying coins are 12 px and end on the counter icon; confetti is under the card.
- Nothing under a notch — pass by code; not verified.
- Nothing critical under thumbs; HUD does not cover the fighters — pass.

### cross-cutting/colour
- Palette defined first — pass. 10 neutrals, 5 steps of six hues, all as tokens; two raw rgba values are n0 and n9 with alpha.
- Colour-meaning table — pass.
- Per-screen budget — pass. Paper neutral, orange, plus the fixed meanings.
- Highest saturation for interactive and reward — pass.
- Text contrast — pass (script).
- Measured on the worst real background — pass. HUD text sits on solid tin; arena numbers carry a 5 px ink outline.
- Icons and control edges 3:1 — pass. Lowest: coin icon on the Buy button 3.2:1.
- No colour alone — pass.
- Two-sided coding orange vs blue — pass.
- Rarity order — n/a.
- Disabled text 3:1 with second cue — pass. 3.8:1, lock, dashed edge.
- State contrast rises — pass. Rest, lighter hover, darker and sunk pressed.
- Neutrals tinted, no pure black or white — pass in the normal theme. High contrast uses pure values on purpose.
- Secondary text on a coloured surface — n/a. None.
- Glow, gradient, blur tied to meaning — pass. One gradient: the red damage edge. No glow, no blur.
- Ramps shift hue — pass.
- [look] Greyscale keeps hierarchy — pass. Greyscale sheet viewed: primary, disabled, low health all distinct.
- Shadows and borders tinted — pass. Edge and shadow are n7.
- Not default indigo — pass.
- [look] Palette from the world — pass by my read of the screenshots; taste call for the owner.
- High-contrast mode and real colour options — pass for high contrast (changes tokens, not a filter). No colour-blind palettes: **fail**.

### cross-cutting/accessibility
- No colour alone; contrast; orange vs blue — pass.
- Under 3 flashes per second — pass. Low-health pulse 1 Hz; white hit frames are sprite-sized.
- Reduced-motion option that replaces — pass by code. Fades and highlights replace travel; coins become a counter highlight. Not looked at in motion.
- Shake, flash sliders to zero — pass. Bob and blur n/a.
- Haptics switch and slider — pass. One stepper, 0% is off.
- Critical cues through more than one sense — pass. Telegraph: pose, strip, icon, sound.
- Settings reachable before play — pass. Options on the start card.
- Subtitles (three items) — n/a. No speech.
- Remapping — **fail**. Not built.
- Hold alternatives; hold-to-confirm — n/a. No holds.
- Single separate presses — pass.
- Text to 200% — **fail**. 130% maximum.
- High contrast — pass.
- Colour options change colours — pass.
- Volume by category — n/a. Only effects exist; one slider.
- Timers outside gameplay — n/a. The only timer is the level clock and it stops in every menu.
- Settings persist — pass. localStorage, test "opt_left".

### cross-cutting/localisation
- Sized for growth — pass (pseudo run).
- No text in images — pass.
- Glyphs for shipped languages — pass for English. Fallback fonts are not matched in weight: not verified off macOS.
- Stacked marks, line height 1.4–1.5 — n/a now. Headings are 1.1 and would need raising for Vietnamese or Thai.
- CJK line breaks — n/a.
- 80 glyphs per line — pass. Card is 400 px at most.
- Locale-aware number formatting — **fail**. Plain digits; values stay under five digits before abbreviating.
- Number and unit on one line — pass. Price is `nowrap`.
- Overflow policy — pass. Labels wrap; numbers never truncate.
- No auto-shrink — pass.
- Right-to-left — **fail**. Not built.
- Optical centring per font — not verified beyond Avenir Next Condensed.
- Subtitles — n/a.
- 200% in the longest language — **fail** (see above).
- Confirm copy — n/a. No confirm dialogs.

### cross-cutting/motion-timing
- Durations — pass. Press 90 ms, dialog 220 in / 130 out, pulses 140–320, count-ups 350 and 600 (celebration).
- Interruptible, non-blocking — pass.
- Feedback within 100 ms — pass.
- Nothing from zero scale — pass. Dialog from .94.
- Ease-out — pass.
- Exits faster — pass.
- High-frequency actions not animated — pass. Stepper and focus moves are instant.
- Grow from the opener — pass. `transform-origin` set from the opener's centre.
- Stagger brief, once — pass. Result rows only; not replayed when returning from the shop.
- Only transform and opacity — pass after fix.
- Overshoot small, one thing moves — pass by values. Not looked at in motion.
- Each class of event has its own sound and haptic — pass after fix. Sounds: down, up, deny, open, close, step, buy, refund. Haptics: tick, thump, double pulse.
- Rate-limited and varied — pass. `gate()` and `pv()`.
- Sound on the contact frame — pass by code. Not verified by ear.
- Strength follows importance — pass (tier table).
- Motion never moves a target — pass. Only icons pop; digits stay put.
- One idle loop per screen — pass. None in the UI.
- Screen does not change while reading — pass. Every menu stops the fight.
- Loading indicator — n/a.
- Reduced-motion replacements — pass by code.

### cross-cutting/anti-slop
- Direction written first — pass.
- [look] Could not pass as a dashboard — pass by my read.
- No emoji or text symbols as icons — pass. Key caps show key names.
- Not indigo — pass.
- Fonts chosen — pass. System condensed stack; no web font because the file may not make requests. Off Apple devices it falls back to Roboto Condensed or Arial Narrow: not verified.
- No placeholder defaults — pass.
- Not everything in a card — pass. HUD is a strip, objective and controls sit on the bench.
- No grid of identical cards — pass.
- Under 70% centred — pass. Card text is left-aligned; only button labels are centred.
- More than two spacing values — pass.
- Not rounded-rect-plus-shadow on everything — pass. Hard under-edges, a round Strike button, square pips.
- Not dark mode with neon — pass.
- No gradient text; glass under three — pass. None.
- No stretched sprites; no generated images — pass.
- No one-sided stripe; no big-number stat cards — pass. Result is a ruled list.
- Not pure black or white — pass (normal theme).
- [look] Not the ivory-and-serif default — pass by my read; cream paper is used, but with heavy ink outlines and a condensed sans.
- Copy specific to the game — pass.
- [look] Squint — pass.

### moments/any-moment
- Feel statement — pass (brief).
- Tiers, each adds a layer — pass (brief table; constants in `T`).
- Change on the next tick — pass. Test: pose is `startup` in the same call as the press.
- Layers filled in order — pass. No haptic below heavy by design.
- Impact layers on the contact frame — pass by code (`playerStrike`, `enemyStrike`).
- Every verb has a sound — pass.
- Repeating sounds varied — pass. Whoosh and hit pick from three and vary pitch.
- Nothing linear or instant — pass. Trauma decay and ghost drain are linear as the references prescribe.
- Effects stay around the fighters — pass.
- Control never taken too long; freezes buffer — pass. Longest freeze 220 ms; buffer counts down before the freeze check.
- Named input buffer — pass. `ATTACK_BUFFER` 160 ms.
- Named grace window — pass. `STAGGER_GRACE` 60 ms.
- Collision favours the player — pass. Reach 1.3x the gap, hurtbox about 67% of the toy.
- One decaying trauma value, squared — pass.
- Offset on a base camera, along the event, no roll — pass.
- Full-screen effects only in the top tier — pass. Slow-motion and confetti only on level clear.
- Actions leave a trace, neighbours react — pass. Chips stay on the bench and jump when a raider breaks.
- Each multiplied by a setting — pass.

### ui/hud
- Readable over any gameplay — pass. The HUD never sits over the arena.
- Glance values are bars — pass. Health bar with quarter notches; raider pips.
- Status at edges, critical near the character — pass. Raider health and telegraph are in the world.
- Only decision-changing information — pass.
- Empty elements fade — pass. Shop badge shows only when a purchase is possible.
- Classified in or out of the fiction — pass. Overlay HUD; raider bar and waiting raiders on the shelf are in the world.
- Spatial in the world, abstract on overlay — pass.
- Overlay wins where the world is hard to read — pass. Raider count is on both.
- Density fits — pass.
- Safe zone, anchored — pass by code.
- Ultrawide cap — pass.
- Thumbs — pass.
- Neighbours differ in shape — pass.
- State changes signalled once — pass. One pulse on entering low health or low time.
- Health drops at once with ghost — pass. 400 ms hold, 400 ms drain.
- Cooldown wipe and number — n/a. No cooldowns.
- HUD does not shake — pass. Shake is inside the canvas transform.
- Fixed-width digits — pass.
- Effects never cover or move HUD text — pass.
- Optional background behind text — n/a. All HUD text is on a solid plate.
- HUD preset or scale — pass. Text size.
- Low-health flashing — pass. 1 Hz.

### components/bar-meter-timer
- Bar, not text alone — pass.
- [look] Large and stark — pass at 390 px (117 px wide). At 320 px it gets its own row (218 px).
- Drop at once, ghost after — pass.
- State not by colour alone — pass.
- Readable over gameplay — pass.
- Cooldown — n/a.
- Zero-padded fixed-width countdown — pass. `00:45`.
- Reserved slot — pass.
- Energy — n/a.
- Count-up fixed time — pass.
- State change signalled once — pass.
- Flashing — pass.
- Does not shake — pass (jolts once on a hit, as take-damage asks).
- Neighbours differ — pass.
- Fades when idle — n/a.
- Anchored — pass.
- Fill and frame concentric — pass. Fill is clipped by the frame.
- Non-gameplay timer — n/a.

### ui/menus (start card, pause)
- Play first, focused, one input away — pass.
- Pause: Resume first, Quit last — pass for Resume. No Quit (nowhere to quit to).
- Destructive items confirm — n/a.
- Settings reachable before play — pass.
- Back closes one layer; way back shown in the same place — pass.
- Says where the player is — pass.
- Wraps — pass.
- Restores last focused item — pass (test: back on Options button).
- Legend constant, matches device — pass.
- Gap about 2x text height — n/a as written. Items are 52 px touch buttons with a 12 px gap.
- Display face and materials — pass.
- Text over background art — pass. Text is on the card.
- Moving background can be stopped — n/a. The fight is stopped behind menus.
- Opening press does not activate Resume — pass.
- Under 300 ms, interruptible — pass.
- Accessibility on the title screen — pass.
- Not a web page — [look] pass by my read.

### ui/settings (options)
- Baseline set — **fail**, partly. Present: volume, UI text scale, contrast, shake, flash, motion, haptics. Missing: remapping, colour-blind palettes. Subtitles and sensitivity n/a.
- Saved, survive restart — pass.
- Reachable before play — pass.
- One-line descriptions — pass.
- Previews while changing — pass. Each change plays or shows its effect at once.
- Volume by category — n/a.
- Shake and flash sliders to zero — pass.
- Haptics — pass.
- Subtitles — n/a.
- Remapping — **fail**.
- Hold alternatives — n/a.
- UI scale survives — pass at 130%.
- 200% — **fail**.
- High contrast; colours not filtered — pass.
- Sliders do not trap — pass (test).
- Unsaved guard and reset — pass. Saves instantly; Reset to defaults exists.
- Tabs — n/a.
- Defaults from device — pass.

### components/controls
- Slider: up/down leave, left/right change — pass.
- Held direction repeats, one flick one step — pass by code (450 ms, then 9 per second, .55 dead zone). Pad not verified.
- Lists wrap — pass.
- Remembers last focus — pass.
- Tab switching; selected tab — n/a.
- Row is one focus stop — pass.
- Focused row scrolled into view — pass.
- Row pool; sort and filter; empty list — n/a. Seven rows.
- Primary not after a long list — pass. Done is pinned under the scroll area.
- Nothing only on hover — pass.
- Tooltips — n/a.
- Previews and saves — pass.
- One-line description — pass.
- Toggle readable without colour — pass. "On" / "Off".
- High-frequency actions not animated — pass.

### ui/popup-dialog and components/panel-card
- Takes focus, traps, blocks — pass.
- Returns focus — pass.
- Destructive focus, styling, separation — n/a.
- One primary — pass.
- Same button order in every dialog — pass. Primary first, secondary under it.
- Verbs, not "OK" — pass.
- Undo for cheap actions — pass.
- One popup at a time — pass.
- Close visible at once, neutral decline — pass. "Back to the fight".
- .93 scale-in, 200–300 ms, faster exit — pass (.94, 220, 130).
- Opening press cannot activate — pass.
- Cannot submit twice — pass (test "double_buy": two presses, one purchase).
- Back closes the dialog only — pass.
- Concentric — pass.
- 2–3 line message balanced — pass by code (`text-wrap: balance` on titles, `pretty` on body); depends on browser support.
- Scrim keeps text contrast — pass. Card is opaque.
- Error dialog — n/a.
- Nested radius; no child rounder — pass.
- Radius scale; spacing scale — pass.
- Group spacing — pass.
- Ring radius + offset — pass. Browser outline follows the radius.
- No card in a card — pass. The item art tile is a picture frame, not a card.
- One light direction; fixed elevation levels; tinted shadows — pass. Three levels, light from above.
- Sliced art, tiling, one scale — n/a.
- [look] Bevels lit alike — pass.
- [look] Shared visual edge — pass.
- Area-matched siblings — n/a.
- [look] Material from the world — pass by my read.
- Secondary text on colour — n/a.
- Image inner outline — n/a.
- Not one of three identical cards — pass.

### ui/shop-purchase
- Price on the button with the icon — pass.
- Odds — n/a.
- No accidental purchase — pass. Buy is mid-card; close is top-right; Back is 24 px + a row away.
- Fires once — pass.
- No fake urgency — pass. No offer timers; the clock is stopped.
- Close visible, neutral — pass.
- Currency never expires; no pushes — pass.
- Unaffordable by colour and icon — pass.
- Says what is missing and where to get it — pass.
- Same currencies, same order — pass.
- Balances round down, costs up — pass (`fmtCoins`).
- Prices never truncated — pass.
- Owned / maxed tagged — pass. Level pips, "Level 1 of 3", Maxed tag with a tick.
- Rarity — n/a.
- Result visible — pass for success and failure. Pending n/a.
- Granted before the celebration — pass.
- Any press skips — pass. Nothing blocks.
- Real-money confirm — n/a.
- No offer during onboarding — pass.

### moments/purchase-build-open
- Affordability before, price after — pass.
- Buy sound, currency drains — pass. Purse counts down in 350 ms; four coins travel to the item.
- Item reacts — pass. Rarity n/a.
- Building, chest, door, checkpoint, save notice (8 items) — n/a.
- Failed purchase says what is missing — pass.
- Granted before animation — pass.
- Any press skips — pass.

### ui/level-result and moments/win-lose
- One dominant next step, focused — pass.
- Fail screen offers Try again first — pass. The shop is the secondary and uses in-game coins only.
- Secondary a lower level — pass.
- Totals count up in fixed time, skippable — pass. 600 ms; test shows the exact total after a skip.
- Beats, any press completes — pass.
- Input not blocked — pass after the 400 ms guard.
- Ending press cannot activate — pass (test).
- Fixed-width digits — pass.
- Win and lose differ beyond colour — pass. Title, icon (flag / hourglass / cracked heart), badge shape, sound.
- New record — n/a.
- Heading balanced — pass by code.
- Rewards before animation — pass.
- Save failure — n/a. Nothing is saved between sessions.
- No ratings prompt — pass.
- Decisive moment marked — pass for freeze + slow-motion. Music n/a.
- Banner flash under 3 Hz — pass. No flash.
- Losing shorter and softer — pass. No count-up, no confetti, one low tone.
- Top tier only here — pass.
- Celebration in beats — pass.
- Control not taken over about 1 s — pass after fix (0.75 s + 0.4 s guard).

### components/button
- Cap height centred — pass on Avenir Next Condensed (Shop: 23.7 px above, 24.3 px below). Other fallback fonts not verified.
- Icon on cap centre, less padding on icon side — pass (12 vs 16).
- Triangle by centroid — pass. Play icon centroid at x = 12 of 24.
- Seven states — pass for five; selected and loading n/a.
- [look] Focused, pressed, rest differ — pass (screenshots of focus and pressed Strike).
- No state by colour alone — pass.
- Disabled says why — pass.
- Loading keeps label and width — n/a.
- Pressed on down, fires on release — pass for every menu button. Strike fires on touch-down on purpose: it is the gameplay verb.
- Feedback within 100 ms — pass.
- Press scale about .97 — pass (.975 plus a 3 px sink).
- Face moves down — pass.
- [look] Has volume — pass.
- Hit area — pass.
- Dead space between neighbours — pass.
- Cannot fire twice — pass.
- Level shown by fill, one primary — pass.
- Destructive — n/a.
- Width budgeted — pass.
- Focus indicator — pass.
- Press, release, disabled-press sounds; haptic — pass after fix. Thump on confirm, double pulse on a refused press.
- Contrast in every state — pass.
- Price on the button — pass.

### components/text-and-numbers
- Fixed-width digits; reserved slot; defined display past the maximum — pass.
- Zero-padded time — pass.
- Icon, fixed gap, amount; icon does not move — pass. Coin digits are left-aligned after the icon.
- One shared formatter — pass.
- Round down / up — pass.
- Locale-aware grouping — **fail** (see localisation).
- Number and unit together — pass.
- Numeric columns right-aligned — pass (result rows).
- Minimum size — pass.
- Text over gameplay has an outline — pass.
- Contrast on the worst background — pass.
- Overflow policy — pass.
- Auto-shrink off — pass.
- Sized for growth — pass.
- Line length — pass.
- Line height — pass. 1.45 body, 1.1–1.2 headings.
- Long text start-aligned — pass.
- [look] Headings break evenly — pass in the English screenshots.
- Last line holds two words — pass by code (`text-wrap: pretty`), browser-dependent.
- All-caps short with 5–12% spacing — pass. 8%.
- No weight change for state — pass.
- Two families, no weight under 400 — pass.
- No baked text — pass.
- Glyphs — pass for English.
- Real typographic characters — pass. ’ → ·
- [look] Shared baseline in rows — pass. HUD row and result rows.
- Label quieter than value — pass.

### components/icon
- No emoji — pass.
- One family, one style — pass.
- One stroke width, corner, line end — pass. 2 px everywhere; the large Strike icon and the two in-world state marks use 2.5 px.
- Resized icons keep stroke — pass. `vector-effect: non-scaling-stroke`.
- Not stretched — pass.
- Whole-pixel sizes — pass at 100%. At 115% and 130% sizes are fractional.
- [look] Silhouette at smallest size — pass at 18 px in screenshots; the sword in the 14 px badge is not used, the coin is.
- Keyline sizes — pass. Circles 16–17 units, squares 12–14.
- [look] Stroke matches letter stems — the icons are lighter than the heavy condensed labels: **not verified**, a designer should look.
- Inline icon 1.3–1.5x cap height — pass after fix (18 px against about 12.6 px).
- Icon on cap centre — pass.
- Tailed icons centred by body — pass.
- Filled vs outline convention — n/a. All outline; no selected items.
- Label or name on demand — pass. Visible labels, or `aria-label` on pause, close and the HUD items.
- 3:1 — pass.
- Prompt glyphs match device — pass for keyboard. Pad shows letter caps, not a controller family: **fail**.
- Character in a prompt glyph meets minimum — pass. 13 px.
- Icon-only hit area — pass. 48 px.
- Locked / new / equipped marked — pass. Lock icon, Maxed tag.

### moments/attack-melee
- Pose or sound on tick 1 — pass.
- Startup short — pass. 60 ms, about 4 frames.
- Pitch-varied whoosh — pass.
- Arc for the active frames, 2–4 frame fade — pass after fix.
- Forward impulse — pass. About 0.4 body widths.
- Hitbox larger than the blade — pass.
- Recovery longer than startup — pass. 230 ms.
- Buffer — pass. 160 ms.
- Late recovery cancels into the next step — pass after a landed hit, from 110 ms. No dodge exists.
- Whiff — pass. Swing, whoosh, arc only.
- Dice miss — n/a.
- Enemy anticipation pose plus a cue — pass. Raised club, lean, tremble, strip, alert mark, sound.
- 340 ms signal, 170 ms punish — pass. 400–540 ms + 60 ms; 420 ms recovery.
- Arc does not hide the target — pass. The arc ends short of the raider.

### moments/hit-landed
- Equal freeze, by weight — pass. 50 / 90 / 130 ms.
- Only the simulation pauses — pass.
- Longest, not sum — pass.
- Only the sprite shakes, shrinking — pass after fix.
- White 1–3 frames and flinch — pass after fix. Scaled by the flash setting.
- Pushed away, scaled, eased — pass.
- Marker and directional particles — pass. 8–18, 180–360 ms.
- Impact sound — pass by code.
- Trauma by tier, along the hit — pass. Maximum offset 3% of the short side.
- Punch-in and rumble only on heavy — pass. Only when a raider breaks.
- Damage number — pass. Overshoot, drift, 700 ms.
- Numbers offset — pass.
- Multi-hit — n/a.
- Critical adds a layer — pass. Stagger plays that role: second sound, brass sparks, label, bigger number.
- Critical chance over 30% — n/a.
- Target bar drops with ghost — pass.
- Trace and neighbours react — pass.
- Effects do not cover the next telegraph — pass.

### moments/take-damage
- Anticipation pose plus cue — pass.
- 340 ms / 170 ms — pass.
- Indicator at exactly the damaging area — pass. The strip and the hit test share one expression.
- Hurtbox smaller — pass.
- Freeze 4–10 frames, longer than dealing — pass. 100 ms.
- Flash, hurt pose, knockback — pass.
- Invulnerability shown without fast blinking — pass. 800 ms, steady translucency.
- Red edge 150–300 ms, no full-screen red — pass. 260 ms, arena only.
- Off-screen source arrow — n/a.
- Higher trauma, longer rumble, own sound — pass.
- Bar drops, ghost, jolt — pass.
- Low-health cue — pass. 1 Hz edge, heartbeat, red bar with cracked heart.
- Leaving low health — n/a. No healing; cues clear at once on restart.
- Does not hide the next threat — pass.
- Never colour or shake alone — pass.

### moments/death-respawn
- Player's killing blow holds 150–500 ms — pass. 200 ms.
- Breaks apart, shake, death sound — pass. Music n/a.
- Back in play in about 1 s — pass, roughly: 0.7 s, 0.4 s guard, one press.
- Respawn effect and invulnerability; camera ready — n/a. The level restarts.
- Enemy killing blow: longest stop, white flash — pass after fix.
- Bursts along the hit — pass.
- Death sound lower and heavier — pass by code.
- Debris remains — pass.
- Drops burst, bounce, wait — pass. 300 ms arc + 250 ms wait.
- Scale with size — pass. All raiders are one size; only the last adds a tier.
- Slow-motion reserved — pass. Final raider only.
- Do not hide survivors — n/a. One raider at a time.
- Retry path under about 1 s — pass.

### moments/pickup-currency-levelup
- Idle bob and magnet; pop on collect — n/a. Coins are collected automatically.
- Rising blip, capped — pass. One semitone per coin, cap 12.
- Counter reacts on arrival — pass.
- Burst out, then home — pass.
- Staggered arrivals — pass. 45 ms apart.
- XP, level-up, combo (7 items) — n/a.
- Fixed-width counter — pass.
- Sounds rate-limited — pass.
- Do not hide threats — pass.

### cross-cutting/never-stuck (added to the skill mid-task; SKILL.md index re-read)
The game is one file with no assets, no network, no saving of progress and no scene loads, so most
waiting items have nothing to apply to.
- Every press acknowledged within 100 ms — pass. CSS pressed state, down sound, Strike pose on the same tick.
- Indicator matches the wait — n/a. Nothing waits longer than a frame.
- Indicator delayed then held — n/a.
- Control in flight ignores further presses — pass. 250 ms lock per control; Buy re-checks state.
- Busy control keeps label and width — n/a. Nothing is ever busy.
- Purchases cannot fire twice — pass (test "double_buy").
- Heavy work off the main loop — pass. No heavy work; bot run: 1 frame over 40 ms in 1,586.
- [look] Loading animation keeps moving — n/a. No loading.
- Full-screen load — n/a.
- Waits over 10 s can be cancelled — n/a.
- Network timeouts — n/a.
- Screen change starts on the press — pass. Dialogs open on the press; nothing loads under them.
- Input during waits is deliberate, no burst replay — pass. Hit-stop: one buffered Strike (160 ms) and no more. Result: 400 ms guard, presses dropped, not replayed.
- Opening press cannot activate — pass.
- Saving shows a non-blocking mark — n/a. Settings save synchronously; a failed save is silent and the game carries on with the values in memory.
- Late content does not move a control — pass. The shop note has a reserved height; nothing arrives late.
- Failed wait shows what happened — n/a.
- Empty message while loading; skeletons — n/a.
- No animation blocks input; input in transitions kept — pass.
- Gameplay change on the next tick — pass.

### Items added to checklists already run (motion-feedback §25–§29 and one number item)
- motion-timing: every transition has a stated duration, easing, property and interrupt behaviour — pass. Dialog in: 220 ms, ease-out, opacity + scale from .94; a new open or close replaces it at once. Dialog out: 130 ms, ease-in, opacity + scale to .97; never blocks, cut short if the dialog reopens. Press: 90 ms, ease-out, translate + scale. Scrim: 180 ms, linear, opacity. Pulses: 140–320 ms, ease-out, scale; restarted if retriggered. Count-up: 350 / 600 ms, ease-out; any press jumps to the exact value.
- motion-timing: UI animation runs on real time — pass. CSS animations and `performance.now()` count-ups; pause and close still work with the fight stopped (test).
- motion-timing: state changes on the action frame — pass. `G.coins` changes in `dropCoins`, `buy`, `showResult`; `coinsShown`, flying coins and count-ups only read it. Opening any dialog mid-flight settles the counter to the true value.
- motion-timing: three haptic patterns — pass after fix. `HAPTIC.tick` focus moves, `HAPTIC.thump` confirm, `HAPTIC.refuse` double pulse on a refused press. Combat uses its own longer pulses by tier. All scaled by the setting. Not verified on a phone.
- shop-purchase: currency deducted on the press — pass.
- text-and-numbers: tried at 0, 999, 999,999, an abbreviated value, capped badge — pass. Coin counter read back at 0, 999, 9999, 10K, 999K, 1.2M, 25M: always 45 px wide, inside the HUD. No capped badges exist.
- inventory drag and drop (§28) — n/a. No dragging.

### moments/block-parry-charge-ability (closest match for the raider's shield; one item applies)
- Blocked hit: shorter hit-stop, metallic clank with sparks, reduced knockback — pass. 40 ms against 50 ms, `sfx.clang`, pale sparks, no push on the raider; the knight recoils.
- Every other item (guard meter, parry, guard break, charge, abilities, cooldowns) — n/a.

## 5. Not verified (needs a human)

Motion and sound as experienced: hit-stop length, shake, the swing, coin flight, result sequence,
every sound. Real devices: safe areas, thumb reach, vibration. A real gamepad. Fonts off Apple
devices. Whether the icon stroke is heavy enough beside the condensed labels.
