# Cinder Keep — declare brief and audit (game-polish skill)

Godot was not available, so nothing here was run or seen. Every `[look]`
item is "not verified". `[value]` items were checked by reading the code;
where a value item would really need a running build (layout at an extreme,
a measured glyph), that is said in the evidence. The only tools run were a
GDScript syntax parser (gdtoolkit `gdparse`, all 19 scripts parse) and a
contrast calculator over the palette. A parse is not a compile: type errors
and wrong engine API names would only show in Godot.

Status words: **pass**, **fail** (not fixed, see why), **n/a**, **not verified**.

---

## 1. Declare brief (written before building)

**Cases:** ui/hud, ui/popup-dialog, ui/shop-purchase, ui/level-result,
ui/settings (the Options popup, added so feedback settings exist),
components/button, bar-meter-timer, text-and-numbers, icon, panel-card,
controls; moments/attack-melee, hit-landed, take-damage, death-respawn,
pickup-currency-levelup, purchase-build-open, win-lose; plus the always-on
ones: ui/any-screen, moments/any-moment and all eight cross-cutting files.

**Direction:** Cinder Keep, a foundry hall. An ember-armoured smith-knight
breaks rime golems with a hammer. Materials: forged iron plate, stamped
lettering, ember light, ice. UI pieces are iron blocks with a base edge and
a top highlight, not app cards. Palette roles: iron neutrals (tinted warm),
ember = the player and the thing to press, brass = coins, blood = the
player's health and danger, rime = the enemy. Type roles: a heavy condensed
grotesque for titles, buttons and all numbers; a plain humanist sans for
prose. Feel: heavy and crunchy, a hammer on ice.

**Targets:** portrait phones first, 9:16 to 9:21; also holds on 3:4 tablets
and landscape by capping content to a central column. Touch first; keyboard
and controller fully supported. English only, laid out for growth.
Canvas 720x1280 design px, `canvas_items` stretch, `expand` aspect
(about 2 design px per dp).

**Per screen:**
| Screen | Primary action | States | Default focus | Back |
|---|---|---|---|---|
| HUD (play) | Strike | ready (hint shown), fighting, low health, low time | Strike | opens Options (pause) |
| The Forge (shop) | Upgrade | affordable, unaffordable (reason shown), just bought, maxed | Upgrade, or Back to the fight when maxed | closes the shop |
| Options | Back to the fight | one state; saved on change | Back to the fight | closes Options |
| Result | Next level / Try again | win, lost on health, lost on time | the primary | none: no layer beneath |
No screen loads, fetches or can be offline, so those states do not exist.

**Per element:** ForgeButton: rest, hover, pressed, focused, selected
(toggle), locked (disabled with a reason); no loading. StepperRow: rest,
focused, at-minimum, at-maximum. MeterBar: full, dropping (ghost), low.
Timer: normal, low. Coin counter: idle, counting.

**Per moment (tier · layers):**
| Moment | Tier | Layers |
|---|---|---|
| Swing | light | pose on tick 1, whoosh, smear, lunge |
| Light hit | light | 3 f freeze, white flash, flinch, push, sparks, chips, number, sound, haptic, trauma 0.12, bar ghost |
| Finisher (3rd hit) | heavy | adds shockwave ring, 6 f freeze, trauma 0.35, lantern swing, longer haptic, heavier sound, bigger number |
| Stagger | heavy | pose, sound, floating word |
| Golem telegraph | light | arm-raise pose, eye colour, ground zone, filling ring + warning icon, rising tone |
| Player hurt | heavy | 6 f freeze, flash, hurt pose, knockback, invulnerability, edge vignette, trauma 0.45, haptic, sound, bar ghost + jolt |
| Golem kill | heavy | 4 f+ freeze, flash, shard burst, debris stays, low heavy sound, coins |
| Coin arrival | tick | pop, rising tick, tiny haptic |
| Purchase | light | button press, buy sound, haptic, counter drains, item pop, status line |
| Last golem / win | climactic | adds slow motion 0.4 s, one full-screen flash, trauma 0.6, fanfare, banner |
| Player death / lose | climactic (short) | 0.2 s freeze, collapse, death sound, shake; then a short, quiet result |

**Transitions (duration · easing · property · if interrupted):**
| Transition | Spec |
|---|---|
| Dialog in | 220 ms · cubic ease-out · scale 0.93→1 and opacity 0→1 · tween killed, close starts from the current opacity |
| Dialog out | 140 ms · cubic ease-in · opacity →0 · reopening kills it and restarts the entrance |
| Button press | 0 ms (drawn state) · none · face drop 6 px, scale 0.97 · release redraws at rest |
| Icon pop | 220 ms · back ease-out · draw scale 1.2-1.4→1 · restarted from the peak |
| Counter drain / result count | 400 / 500 ms · cubic ease-out · the number · killed and set to the exact value |
| Deny shake | 250 ms · linear decay · x offset ±6 px · restarted |
| Bar ghost | hold 400 ms, drain 400 ms · linear · ghost fill width · a new hit extends from the current ghost |
All run on real time: the project never pauses the scene tree or changes
`Engine.time_scale`; pause, hit-stop and slow motion are variables inside
`arena.gd` only.

**Colour:** see the table under "Colour choices" below. Five ramps
(iron 10, ember 6, brass 5, blood 5, rime 6) plus one flash white, all in
`scripts/palette.gd`; no other file holds a colour literal.

---

## 2. Fixed during the audit

1. Secondary and tertiary button edges were 1.64:1 and 2.43:1 against the
   panel. Added a 2 px IRON_400 border (3.98:1 on the panel, 4.59:1 on the
   scene). Re-checked: pass.
2. The arena's danger marker was drawn with a stale transform left by the
   debris loop (it would have been drawn rotated at a shard's position).
   Reset the transform before it. Re-checked: pass.
3. No sound for a focus move, so the six UI event classes were not all
   distinct. Added `ui_focus` for keyboard and controller focus changes.
4. Result and dialog titles could not wrap, so a longer translation would
   have pushed the frame off screen. Titles now wrap with heading leading.
5. The scrim colour was duplicated as a literal in three scene files.
   Removed; the script sets it from the palette.

6. Interface haptics were ad-hoc lengths, and "denied" used the same single
   pulse as "confirmed". Now three patterns in `settings.gd`: tick (8 ms:
   press down, step, coin lands), thump (30 ms: purchase), double pulse
   (2 × 20 ms: locked or denied). Gameplay impacts keep tier-scaled pulses.

## 3. Fails left unfixed (all repeated in the report)

- No text-scale or UI-scale option; 200% text is not supported.
- No high-contrast mode, colour options, HUD preset or text-background option.
- Sound synthesis runs on the main thread at start-up; its length was not measured.
- No control remapping; no on-screen button legend or device-switching prompt glyphs.
- Volume is one slider (only sound effects exist; there is no music or voice).
- Haptics intensity scales pulse length, not amplitude, and there is no separate on/off switch (0% is off).
- Smallest text is 28 design px (about 14 pt): above the iOS 11 pt floor, below the stricter "18 px at 100 DPI" mobile figure.
- "Strike" sits in a fixed 192 px circle and will not take a label 2-3 times longer.
- Icon-only buttons (options, close, minus, plus) have a name only as a hover tooltip, which touch cannot reach.
- The 300-400 ms open guard drops a fresh press made inside it instead of buffering it.
- Controller d-pad held on a stepper does not repeat (keyboard does).
- Reduced motion does not default from the device (Godot exposes no such setting here).

---

## 4. Audit, line by line

### ui/any-screen
- One primary action per screen — **pass**. Strike (`hud.gd` PRIMARY), Upgrade (`shop.gd`), Back to the fight (`options.gd`), Next level / Try again (`result.gd`); every other button is SECONDARY or TERTIARY.
- Every screen state designed — **n/a** for loading, error, offline (nothing is fetched). Shop has affordable, unaffordable, bought, maxed (`shop.gd refresh`). No debug switch to force states: **fail** on that part, not built.
- Every interactive element has its states — **pass**. `forge_button.gd _draw`: rest, hover, pressed, focused ring, selected tick, locked. Loading deliberately undefined: nothing waits.
- One element focused on open — **pass**. `main.gd _ready` → `hud.focus_default`; `modal.gd open` → `focus_default`.
- Back closes one layer, shown in the same place — **pass**. `main.gd _back`; close button top-right via `Modal.add_header` in both closable dialogs.
- Screen says where the player is — **pass**. Titles "The Forge", "Options", "Hall cleared / You fell / Out of time".
- Inside safe area, anchored — **pass**. `safe_area.gd` reads `DisplayServer.get_display_safe_area()`; all UI is in containers under it.
- Checked at narrowest and widest ratios — **not verified**. Computed only: `expand` keeps the canvas at least 720 wide and 1280 tall; HUD rows sum to about 580-620 of 672 px; content caps at 880. Never rendered.
- Text meets platform minimum — **fail** (partial). Smallest is `T_CAPTION` 28 px ≈ 14 pt, above iOS 11 pt; the stricter mobile figure (18 px at 100 DPI ≈ 48 design px) is not met. Left as is: see open questions.
- Text contrast 4.5:1 / 3:1 — **pass**. Computed: lowest text pair is IRON_950 on pressed primary EMBER_600 at 3.99:1, which is 36 px bold (large text, 3:1). All others 5.0:1 or more.
- No meaning by colour alone — **pass**. Lock icon, cracked heart, stripes, warning icon, hatching, pips by shape, "Off/On" words.
- One meaning per colour — **pass**. See colour table.
- Fixed-width digits in a reserved slot — **pass**. `fixed_number.gd` draws each digit in a cell as wide as the widest digit; `slot` reserves the width.
- Labels fit at translation growth — **fail** (partial). Buttons size from content, prose and titles wrap; but "Strike" is in a fixed circle and long button labels were not tested at 200-300%.
- Radii and spacing from scales, concentric — **pass**. Radii `R_S 4, R_M 8, R_L 16, R_XL 32` + round; panel 32 − 16 padding = 16 = button radius; plate 16 − 8 = bar track 8; track 8 − 4 = fill 4.
- Spacing shows grouping — **pass**. S4 inside a row's text, S8-S12 inside plates, S16-S24 between groups, S32 between Upgrade and the way out.
- [look] Alignment to intentional edges — **not verified**.
- Icons one family, no emoji — **pass**. `icons.gd`, all strokes.
- Every action that can fail ends in a visible result — **pass**. Purchase: status line + sound for success and for denial.
- Destructive actions have confirm or undo — **pass** with a note. Nothing destructive exists; spending earned coins is cheap and deliberate (price on the button), so no dialog (hierarchy-actions §6). "Restore defaults" resets five visible values. Flagged as an open question.
- Feedback within 100 ms, no animation blocks input — **pass**. Pressed look is drawn on `button_down`; tweens never disable input.
- UI derived from the world — **pass** as a value (direction written, forged-block buttons, iron plates). How it reads: not verified.
- [look] Squint test — **not verified**.
- Zero, maximum and overflow values checked — **pass** in code. Coins cap display "99999+"; time holds at 99:59; health clamps 0-999; zero coins shows "0" and the shortfall. Not seen on screen.
- No overlap or clipping at extremes — **not verified** (computed only, see above).

### cross-cutting/input-and-focus
- Opens with one element focused — **pass** (as above).
- Focus indicator visible whenever a non-pointer device is active — **pass**. `Settings.keyboard_mode` flips on key/pad input; ring drawn in `forge_button.gd` and `stepper_row.gd`.
- Indicator ≥ 2 px, ≥ 3:1 — **pass**. 6 px IRON_100: 12.2:1 on panel, 14.1:1 on scene, 8.8:1 on the scrim over the brightest sprite.
- Fully operable with digital input — **pass** in code. Arrows/d-pad + accept + cancel reach everything; J/X/pad-X also strike. Not played.
- Explicit links where not a grid, all reachable — **pass**. `hud.gd _build_bottom`, `modal.gd set_focus_list`.
- Focus order follows visual order — **pass**. Lists are passed top to bottom.
- Focused element disappears → defined neighbour — **pass**. `shop.gd refresh`: when Upgrade hides at max level, focus goes to "Back to the fight".
- Modal takes focus, keeps it, blocks input behind — **pass**. Scrim STOP; HUD buttons set to FOCUS_NONE (`hud.set_interactive`); links wrap inside.
- Closing returns focus to the opener — **pass**. `modal.gd _finish_close`.
- Destructive dialog focuses the safe option — **n/a**. No destructive dialog.
- Linear lists wrap; grids do not — **pass**. Modal lists wrap; no grids.
- Same confirm/back mapping everywhere — **pass**. Engine defaults `ui_accept` / `ui_cancel` throughout.
- Back closes exactly one layer — **pass**.
- Button legend in one place — **fail**. No legend. Not built: touch is the main target.
- Prompts switch live with the device — **fail** / mostly n/a. No prompt glyphs exist; only the focus ring switches live.
- Menus not driven by a stick cursor — **pass**.
- Mouse + controller together do not break focus — **pass** in code. Focus is kept in pointer mode; only the ring hides.
- Controller works with no configuration — **pass**. Defaults plus pad-X added in `main.gd _setup_input`.
- Text entry with a controller — **n/a**. No text entry.
- Navigation rebuilt on layout change — **pass**. `set_focus_list` is called on every shop refresh.
- Opening press cannot activate — **pass** with a note. `ForgeButton.guard_until_ms` (300 ms; 400 ms for the result). Time-based, not release-based.
- Input during a transition kept — **fail** (partial). Animations never lock input, but a press inside the guard window is dropped, not buffered.
- Crossing the screen in ≤ 6 presses — **pass**. Longest list is Options, 8 stops, wrapping: 4 presses at most.

### cross-cutting/responsive
- Inside the platform safe area — **pass** (`safe_area.gd`); on-device behaviour not verified.
- Out of system gesture zones — **pass**. Bottom margin is the reported inset + 16, never under 48 px; sides at least 24 px.
- Holds across the aspect range — **not verified** (computed: 720 min width, 880 cap).
- Ultrawide HUD capped — **pass**. `MAX_CONTENT_WIDTH 880`.
- TV title-safe / 10-foot sizing — **n/a**. Not a target.
- Handheld PC at 1280x800 — **n/a**. Not a target.
- Anchored, not absolute — **pass**. Only the world (arena) uses computed positions, from its own size.
- Touch targets meet the minimum — **pass**. 96 px = 48 dp on a 360 dp phone; Strike 192 px ≈ 17 mm. Note: on a 320 pt-wide device 96 px is about 43 pt.
- Frequent actions low, rare high — **pass**. Strike and Forge bottom; Options top-right.
- Nothing critical under the thumbs — **pass**. Status is all in the top rows.
- UI scale option — **fail**. Not built.
- Survives rotation / resize — **not verified**. Containers re-flow and `SafeArea` listens to `size_changed`; never run. Orientation is locked to portrait.
- Defaults from the device — **fail** (partial). Safe area and input type yes; language and reduced motion no.
- Smallest text per platform — **fail** (partial), as in any-screen.
- Stretchable panels sliced — **pass**. All frames are `StyleBoxFlat`, no textures.
- Nothing depends on hover — **fail** (partial). Hover only lightens buttons, but the names of icon-only buttons are hover tooltips.
- Every gesture has a single-tap alternative — **pass**. Taps only.

### cross-cutting/no-overlap
- No sibling rectangles intersect — **not verified**. All UI is container-laid, which prevents it by construction; the world sits clear of the HUD by arithmetic (HUD ends near y 200, highest world mark near y 460 at 720x1280).
- Repeated at narrowest and widest — **not verified**.
- Repeated at 200% text / largest scale — **fail**. No scale option.
- Repeated with strings doubled — **not verified**.
- Containers sized from content — **pass**.
- Hit areas do not intersect — **pass**. Hit area = control rect; gaps 16 px or more.
- No text outside its container — **not verified** on screen; prose wraps, buttons grow.
- Stacked marks and descenders not clipped — **not verified**. Line box is 1.2 × size for numbers, +28% leading on wrapped text.
- Changing numbers have reserved width — **pass**.
- Declared layer order — **pass**. World (default canvas) < `HudLayer` 10 < `ModalLayer` 20 in `main.tscn`; stated in `hud.gd`.
- Tooltips stay on screen — **n/a**. Engine tooltips only.
- Nothing covers the focused element — **pass**. Ring is drawn outside the shape; neighbours are ≥ 16 px away, ring reaches 10 px.
- One modal at a time, rest queue — **pass**. `main.gd _open` / `_queue`.
- Toasts in a reserved region — **n/a**. No toasts.
- World labels and damage numbers offset; off-screen markers clamp — **pass** for numbers (`_spawn_number` steps ±30 px and 16 px up); markers n/a.
- Effects do not cover text or controls — **pass**. Vignette, flash and particles are drawn in the arena, under the HUD layer. Flying coins are drawn over the HUD but end on the coin icon, not the digits.
- Nothing under a notch or home indicator — **pass** in code.
- Nothing critical under the thumbs — **pass**.
- HUD does not cover the character or threats — **pass** by arithmetic; not seen.

### cross-cutting/colour
Meaning table (no exceptions in the code):
| Ramp | Meaning | Second cue |
|---|---|---|
| Iron | surfaces, frames, text | — |
| Ember | the player; the primary action | size, position, label |
| Brass | coins and prices | coin icon |
| Blood | player health; incoming danger; "cannot afford" | heart, warning icon, hatching, lock |
| Rime | the enemy and its health | shape, segmented bar |
- Palette defined first, everything from it — **pass**. 10 greys, 5-6 shades per hue; `grep` finds no colour literal outside `palette.gd` (the engine clear colour in `project.godot` repeats IRON_950).
- Colour-meaning table, no exceptions — **pass** with one note: blood is used both for danger and for the unaffordable price; both mean "this will hurt / stop".
- Per-screen budget — **pass**. Iron dominant; ember accent; brass/blood/rime only where their meaning is present.
- Highest saturation for interactive and reward — **pass** as designed: ember and brass. The furnace glow uses EMBER_700 at 55% so it does not read as a control. Not seen.
- Body 4.5:1, large 3:1 — **pass** (computed).
- Measured on the worst background after opacity — **pass**. HUD plate computed over full flash white: text 10.7:1, low-time digits 6.6:1.
- Icons and control edges ≥ 3:1 — **pass** after fix 1. Heart 4.3:1, coin 7.9:1, button borders 3.98:1 or more. HUD plate border (decorative) is 2.0:1.
- No meaning by colour alone — **pass**.
- Two-sided coding orange vs blue — **pass**. Ember knight vs rime golem.
- Rarity order — **n/a**.
- Disabled text ≥ 3:1 with a second cue — **pass**. Locked label 5.3:1, plus lock icon and reason line.
- State contrast rises rest → hover → pressed — **fail** (partial). Hover lightens and pressed darkens; pressed primary has lower text contrast (3.99) than rest (6.15), though the face also sinks.
- Neutrals tinted, no pure black or white — **pass**. Darkest #131018, lightest #efe6d6, flash #fff6e6.
- Secondary text on a coloured surface is a tint of it — **pass**. Muted text is IRON_300 on iron surfaces; no muted text sits on ember.
- Glow, gradient, blur tied to meanings — **pass**. One gradient (edge vignette = damage / low health). No blur.
- Ramps shift hue with lightness — **pass**. Iron runs violet-dark to cream; ember red-dark to yellow-light; rime deep blue to cyan-white.
- [look] Greyscale keeps hierarchy — **not verified**.
- Shadows and borders tinted — **pass**. `SHADOW` is IRON_950 at 60%.
- Accent is not default indigo — **pass**. Ember orange.
- [look] Palette comes from the world — **not verified**.
- High-contrast mode and colour options — **fail**. Not built.

### cross-cutting/accessibility
- No information by colour alone — **pass**.
- Text contrast — **pass** (computed).
- Orange vs blue default — **pass**.
- Nothing flashes > 3 /s over a large area — **pass**. One full-screen flash per level; hit flashes are on one sprite for 3 frames; invulnerability is steady translucency; low-health edge breathes at 1 Hz.
- Reduced-motion option that swaps cues — **pass** in code. `Settings.reduced_motion`: dialogs fade only, coins update the counter and tint the icon, numbers fade in place, bars do not jolt, idle bob stops.
- Shake, bob, blur, flash sliders to zero — **pass** for shake and flash (5 steps, 0-100%); bob follows reduced motion; no blur.
- Haptics switch and intensity — **fail** (partial). One stepper, 0% = off; intensity changes pulse length.
- Critical cues through more than one sense — **pass**. Telegraph: pose + zone + icon + tone. Damage: flash + vignette + shake + sound + haptic + bar.
- Settings reachable before play — **pass**. The fight does not start until the first strike; Options is open to the player before that.
- Subtitles (3 items: on before speech, line length, size/background) — **n/a**. No speech.
- Controls fully remappable — **fail**. Not built.
- Every hold has a toggle — **n/a**. No holds.
- Hold-to-confirm has a press alternative — **n/a**.
- Single, separate presses only — **pass**.
- Text scales to 200% — **fail**. Not built.
- High-contrast mode — **fail**. Not built.
- Colour options change real colours — **fail**. No colour options.
- Volume split by category — **fail** / n/a. One slider; only effects exist.
- Non-gameplay timers extendable — **n/a**. The only timer is the level clock, which stops while any dialog is open.
- Settings persist — **pass**. `settings.gd` writes `user://settings.cfg` on every change.

### cross-cutting/localisation
- Containers sized for growth — **fail** (partial). As in any-screen: content-sized and wrapping, except the Strike circle; not tested with padded strings.
- No text in images — **pass**. There are no images.
- Glyphs for every shipped language, matched fallbacks — **not verified**. English only; fonts are system faces with system fallback on, so the actual face depends on the device.
- Stacked marks not clipped, 1.4-1.5 line height — **not verified**. Wrapped text gets +28% leading.
- CJK / Korean line-break rules — **n/a**. Not shipped.
- ≤ 80 glyphs per line — **pass**. Widest prose column is about 560 px at 28 px, roughly 40 characters.
- Locale-aware number formatting — **fail** (partial). Values stay under 100,000 and are shown without grouping, so no separator is ever needed; there is no locale formatter if that changes.
- Number and unit on one line — **pass**. Price is drawn as one run on the button; counters are single controls.
- Overflow policy per text element — **pass**. Prose and titles wrap; button labels grow the button; numbers have slots and never truncate.
- No auto-shrink across siblings — **pass**. No auto-shrink anywhere.
- RTL mirroring — **n/a**. Not shipped.
- Optical centring re-checked per font — **not verified**. Cap height is measured per font at run time with a 0.70 fallback; the result was never looked at.
- Subtitles — **n/a**.
- 200% text in the longest language — **fail**.
- Confirm copy names object and consequence — **pass** for what exists: "Upgrade [coin] 45" with "Each swing will deal 15 instead of 10."; there are no "Are you sure?" dialogs.

### cross-cutting/motion-timing
- Durations follow the table — **pass**. Press feedback instant; dialogs 220 ms in, 140 ms out; pops 220-250 ms; count 400-500 ms.
- Every animation interruptible, none blocks input — **pass**. Tweens are killed and replaced; buttons stay live.
- Feedback within 100 ms — **pass**.
- Nothing from zero scale — **pass**. Dialogs from 0.93 with opacity; golem spawns from 0.93.
- Entrances use ease-out — **pass**. `EASE_OUT` cubic.
- Exits faster than entrances — **pass**. 140 vs 220 ms.
- High-frequency actions not animated — **pass**. Stepper changes and focus moves are instant.
- Popovers grow from their opener — **fail** (minor). Dialogs scale from screen centre, not from the button that opened them.
- Stagger brief, plays once — **pass**. Result beats run once; reopening after the shop shows the finished state.
- Only position, scale, rotation, opacity animated — **pass**. Plus number values.
- Overshoot small, one thing moves at a time — **pass** in code. Icon pops 1.2-1.4 with a back ease; no squash.
- Each UI event class has a sound and haptic — **pass** after fix 3. Focus `ui_focus`, press `ui_down` (+8 ms), confirm `ui_up`, back `close`, denied `ui_deny` (+30 ms), step `step`, success `buy` (+30 ms).
- Repeated sounds rate-limited and varied — **pass**. `sfx.gd`: 45 ms minimum repeat, random pitch spread, several takes for swing and hits.
- Sound on the frame of contact — **pass**. Played in the same call that applies the hit.
- Strength follows importance — **pass**. See tiers.
- Motion never hides state or moves a target — **pass**. Press scale is drawn inside the control; the rect does not move. The shop reserves two lines for its status text so buttons do not jump.
- At most one idle loop per screen — **pass** for UI (none). The world has two small idle bobs and the low-health edge.
- Screen does not change by itself while read — **pass**. Dialogs are static; the fight is paused behind them.
- Loading indicator timing — **n/a**.
- Reduced motion has replacements — **pass** in code.

### cross-cutting/anti-slop
- Direction written first — **pass**. Brief above.
- [look] Could not pass as a dashboard — **not verified**.
- No emoji or text symbols as icons — **pass**. "+" in "99999+" and "/" in "3/5" are number formatting, not icons.
- Accent not default indigo — **pass**.
- Fonts chosen, not default — **fail** (partial). Faces are requested by name (condensed heavy grotesque; humanist sans) through `SystemFont`, but with no binary assets a device without them falls back to its default sans. A bundled font would fix it.
- No placeholder defaults — **pass**. No default theme widgets are visible: buttons, bars, numbers and icons are all drawn by the project.
- Not everything in a card — **pass**. Shop item and settings rows are grouped by spacing.
- No uniform grid of identical cards — **pass**.
- Less than 70% of text centred — **pass**. Only the result heading and button labels are centred.
- More than two spacing values in use — **pass**. 4, 8, 12, 16, 24, 32, 48.
- Rounded rect + shadow not on everything — **pass**. Only the dialog frame has a shadow.
- Not dark mode with neon glow — **pass** as designed (warm iron, no glows); look not verified.
- No gradient-filled headings or numbers — **pass**.
- Blurred glass on fewer than three surfaces — **pass**. None.
- No stretched sprites or unsliced panels — **pass**.
- No generated image as final art — **pass**. No images.
- No one-sided accent stripe — **pass**.
- Stats not a row of big-number cards — **pass**. Result stats are label-left, value-right lines.
- Backgrounds not pure black or white — **pass**.
- [look] Not the replacement default — **not verified**.
- Copy specific to the game — **pass**. "The Forge", "Heavier hammer head", "Fell golems to earn them", "Hall cleared".
- [look] Squint test — **not verified**.

### moments/any-moment
- Feel statement, profile fits the genre — **pass**. "Heavy and crunchy" (`arena.gd` header); impact-first.
- Every event has a tier; higher tier adds a layer — **pass**. Tier table in `arena.gd` and the brief.
- Change on the next tick after the press — **pass**. `press_attack` sets the wind-up pose and plays the whoosh in the same call.
- Layers filled in order — **pass**. Pose, reaction, effect, audio, haptic, camera, time, interface all present for hits.
- Impact layers start on the contact frame — **pass**. All in `_hit_enemy` / `_enemy_strike`; only the bar's ghost and the coin flight trail.
- Every verb and event has a sound — **pass**. 25 synthesised sounds in `sfx.gd`. Never heard.
- Frequent sounds pitch-varied, several samples — **pass** (partial). Swing 3 takes, hit 3, heavy 2, ±8%; UI press is one take with ±4%.
- No linear or instant state change — **pass**. Knockback and recovery ease out, wind-up eases in, numbers and icons overshoot.
- Effects stay behind or around silhouettes and telegraphs — **pass**. Draw order: debris, danger marker, golem, knight, then small sparks; the smear is a thin translucent arc.
- Control never taken longer than committed — **pass**. Longest freeze 0.2 s; presses during freezes are buffered.
- Named input buffer — **pass**. `ATTACK_BUFFER 0.15`.
- Named grace window — **pass**. `SPAWN_GRACE 0.12`; the golem's damage lands at the end of its active frames, so a late finisher still cancels it.
- Collision favours the player — **pass**. `HIT_REACH 300` vs about 180 drawn; `HURT_HALF 28` (70% of the body).
- All shake through one decaying trauma value, squared — **pass**. `add_trauma`, `_shake_offset` uses trauma².
- Shake is an offset on a base view, directed, little roll — **pass**. Offset only, along `shake_dir`, no roll, exactly zero at zero trauma.
- Full-screen effects, slow motion, long freezes only at the top tier — **pass**. `white`, `slow_t` set only in `_kill_enemy(last)`; the hurt vignette is edge-only.
- Actions leave a trace, nearby objects react — **pass**. Chips and shards stay as debris; the lantern swings on hits.
- Shake, full-screen effects, haptics multiplied by settings — **pass**. `Settings.shake`, `.flash`, `.haptics`.

### ui/hud
- Readable over brightest, darkest, busiest gameplay — **pass** (computed, 10.7:1 worst case behind a 90% plate); not seen.
- Glance values are bars or fills — **pass**. Health bar, golem bar, progress pips. The clock is digits only (a countdown).
- Persistent status at edges; critical near the character — **pass**. Telegraph and golem health are in the world.
- Only decision-changing information — **pass**. Health, coins, time, progress.
- Elements with no information fade — **pass** (partial). The start hint fades on the first strike; the four status elements stay.
- Each element classified — **pass**. Overlay, non-fiction: health, coins, time, pips. World: golem bar, danger zone, damage numbers.
- Spatial in world, abstract on overlay — **pass**.
- Overlay wins where in-world is hard to read — **pass**. Player health is on the overlay.
- Density matches the game — **pass**. Four status items.
- Inside safe zone, anchored — **pass**.
- Ultrawide cap — **pass**.
- Nothing critical under thumbs — **pass**.
- Neighbours differ in shape and spacing — **pass**. Bar, digits, pips, digits; 16 px apart.
- State changes signalled once — **pass**. `_was_low_health`, `_was_low_time` gate the pop; low-health sound plays on entry only.
- Health drops at once with a ghost — **pass**. `meter_bar.gd`.
- Cooldowns: wipe and number — **n/a**. No cooldowns.
- HUD does not shake — **pass**. Separate CanvasLayer; shake is a draw offset inside the arena.
- Fixed-width digits in reserved slots — **pass**.
- Effects never cover or move HUD elements — **pass**.
- Optional text background — **fail**. Plates are always on; no setting.
- HUD preset or scale — **fail**. Not built.
- Low-health flashing < 3 /s — **pass**. 1 Hz breathing, steady with reduced motion.

### components/bar-meter-timer
- Glance value is a bar — **pass**.
- [look] Bar is large and stark — **not verified**. 32 px tall, about 400 px wide.
- Drops at once with a ghost — **pass**. HOLD 0.4 s, DRAIN 0.4 s (tuning start, unverified).
- State not by colour alone — **pass**. Low adds stripes and a cracked heart.
- Readable over gameplay — **pass** (computed). Fill vs track 4.0:1 player, 9.3:1 golem.
- Cooldown wipe and number — **n/a**.
- Countdown digits fixed-width, zero-padded — **pass**. `Pal.fmt_time` "%02d:%02d".
- Number beside the bar has a slot — **pass**. Slot "100".
- Energy current/max/next — **n/a**.
- Count-up in a fixed short time — **pass**. 0.4 s drain, 0.5 s result counts, exact value set at the end.
- State change signalled once — **pass**.
- Low-health flashing < 3 /s — **pass**.
- Bar does not shake with the camera — **pass**. It jolts 4 px once on a hit, by design.
- Neighbouring meters differ in shape — **pass**. Player bar plain; golem bar segmented and in the world.
- Idle meter fades — **pass** for the golem bar (hidden with no golem); player bar is always on.
- Anchored inside the safe zone — **pass**.
- Fill ends and frame corners concentric — **pass**. Track 8, inset 4, fill 4.
- Non-gameplay timer extendable — **n/a**.

### ui/popup-dialog
- Takes focus, keeps it, blocks input behind — **pass**.
- Returns focus to the opener — **pass**.
- Destructive dialog focuses the safe option — **n/a**.
- One primary; destructive not primary — **pass**.
- Destructive and safe separated — **n/a**.
- Same confirm/cancel order in every dialog — **pass**. Close top-right; "Back to the fight" is the resume in both.
- Copy names object and consequence; verbs, not "OK" — **pass**. "Upgrade", "Back to the fight", "Restore defaults", "Try again".
- Cheap actions use undo, not a dialog — **pass** (partial). No dialogs on cheap actions; there is also no undo for a purchase.
- One popup at a time, others queue — **pass**.
- Close control visible at once, neutral decline — **pass**.
- Scales in from 0.93, ease-out, 200-300 ms, faster exit — **pass**.
- Opening press cannot activate — **pass** (time guard).
- Cannot be submitted twice — **pass**. `repeat_guard_ms 250`; the shop re-checks the balance on every press.
- Back closes the dialog only — **pass**.
- Inner corners concentric — **pass**.
- 2-3 line message breaks evenly — **not verified**. Wrapping is the engine's; no balancing.
- Scrim keeps text at full contrast — **pass**. The panel is opaque; the scrim is behind it.
- Error dialog says what, why, how — **n/a**. The only error is "cannot afford", shown inline with the amount and the source.

### components/panel-card
- Nested radius = container − gap — **pass**.
- No child rounder than its parent — **pass** inside frames. The round Strike button sits on no panel.
- Radii from a 3-5 step scale — **pass**. Four steps.
- Spacing from one scale — **pass** for layout gaps. Component internals use 6 px (press drop, highlight inset) and a 10 px ring reach, which are not on the scale.
- Inside-group < between-group — **pass**.
- Ring k px outside has radius + k — **pass**. `radius + RING_GAP + RING_W`.
- No card in a card — **pass** in the Options and result dialogs. The shop's coin plate sits inside the dialog frame as a counter: one nested plate, kept so the counter matches the HUD.
- Shadows share one light direction — **pass**. One shadow, offset down.
- 3-5 elevation levels — **pass**. One level.
- Shadows tinted — **pass**.
- Sliced art / patterned edges / one scale — **n/a**. No textures.
- [look] Bevels lit from one direction — **not verified**. Highlights are all on top edges in code.
- [look] Text and icons share one visual edge — **not verified**.
- Sibling shapes matched by area — **n/a**.
- [look] Material from the game's world — **not verified**.
- Secondary text tinted to the panel — **pass**.
- Image inner outline — **n/a**.
- Not one of three identical cards — **pass**.

### ui/shop-purchase
- Price on the buy button with the currency icon — **pass**. `forge_button.gd` `price`.
- Odds disclosed — **n/a**. Nothing random.
- No accidental purchase — **pass**. Upgrade is 56 px from "Back to the fight" and far from the close button; not seen.
- Purchase fires once — **pass**.
- No fake urgency — **pass**. No offers or timers in the shop; the level clock is paused.
- Close visible at once, neutral decline — **pass**.
- Currency never expires; no pushes — **pass**.
- Unaffordable marked by colour and icon — **pass**. Lock icon + blood price + iron face.
- Says what is missing and where to get it — **pass** (partial). "N more coins needed. Fell golems to earn them."; the route to the source is the "Back to the fight" button, not a dedicated one.
- Currency bar same as elsewhere — **pass**. Same icon, order and slot as the HUD.
- Balances round down, costs up — **pass**. Nothing is abbreviated; the cap text "99999+" rounds down.
- Prices never truncated — **pass**.
- Owned / locked / new tagged — **pass**. "Level 2 of 4" text; "Fully forged" with a tick at max.
- Rarity — **n/a**.
- Purchase result visible — **pass**. Success and denial each have a state; there is no pending state because the purchase is local and instant.
- Granted before the celebration — **pass**. `main.gd _on_buy` changes coins, level and damage, then calls feedback.
- Any press skips the reward sequence — **n/a**. Feedback is 0.4 s and blocks nothing.
- Real-money confirm — **n/a**. No real money.
- No offer during onboarding — **pass**. The shop only opens when the player opens it.

### moments/purchase-build-open
- Affordability before the press; price updates after — **pass**.
- Buy press has its own sound; currency drains — **pass**. `buy` sound; both counters count down over 0.4 s. No coin-to-item transfer effect is drawn.
- Bought item reacts — **pass**. Hammer icon pops; one rarity only.
- Building, placement, chest, door, checkpoint, save notice (8 items) — **n/a**. The game has none.
- Failed purchase says what is missing — **pass**.
- Granted before its animation — **pass**.
- Any press skips the reveal — **n/a**.

### ui/level-result
- One dominant next step, focused — **pass**.
- Fail screen offers Retry before selling — **pass**. "Try again" is the primary and first; the forge is secondary and spends only earned coins.
- Secondary actions a lower level — **pass**.
- Totals count up in a fixed short time, skippable — **pass**. 0.5 s each; `_input` finishes on any press.
- Sequenced in beats; any press completes — **pass**.
- Input not blocked while it animates — **pass**.
- Level-ending press cannot activate a button — **pass**. 400 ms guard.
- Fixed-width digits, reserved width — **pass**.
- Win and lose differ by more than colour — **pass**. Title, icon (flag / cracked heart / clock), sound (fanfare / falling notes), button label and icon.
- New record or stars announced once — **n/a**.
- Heading breaks into near-equal lines — **n/a** in English (one line); wrapping in other languages is unbalanced and not verified.
- Rewards granted before the animation — **pass**. Coins are added on the kill.
- Save failure shown — **n/a**. Nothing is saved or submitted.
- No ratings or permission prompt — **pass**.

### moments/win-lose
- Decisive moment marked; music changes — **pass** (partial). 0.4 s slow motion on the last blow, flash, fanfare. No camera push-in and no music to change. Slow motion is shorter than the reference's 0.5-1.5 s start so control returns in 0.7 s.
- Banner with an input guard — **pass**.
- Banner flash < 3 /s — **pass**. One flash.
- Results in sequence, skippable — **pass**.
- Losing shorter and softer — **pass**. 0.3-0.6 s to the screen, no count-up, quieter sound.
- Differ by title, sound, icon — **pass**.
- Top tier used only here — **pass**.
- Totals count in fixed time — **pass**.
- Celebration in beats — **pass**.
- Any press completes — **pass**.
- Rewards before animation — **pass**.
- Never takes control > 1 s without a skip — **pass**. 0.7 s win, 0.6 s loss.

### components/button
- Cap height centred within 1 px — **not verified**. `Pal.draw_text_left` puts the baseline at centre + capHeight/2, with cap height measured from the font's "H" and a 0.70 fallback. The pixel result was never measured.
- Icon on the label's cap-height centre; less padding on the icon side — **pass** in code. `PAD_ICON 24` vs `PAD_TEXT 32`.
- Triangle or chevron centred by centroid — **fail** (minor). The "next" chevron and the hammer are centred by their 24-unit box; no centroid shift was applied.
- All seven states — **pass** except loading, which is deliberately absent.
- [look] Focused, selected, pressed look different — **not verified**.
- No state by colour alone — **pass**. Selected has a tick; locked has a lock and a reason.
- Disabled shows why and what unlocks it — **pass** in the shop (status line + lock). The stepper's end buttons show only the value beside them ("Off", "100%").
- Loading keeps label and width — **n/a**.
- Pressed look on touch-down; action on release — **pass**. Menu buttons use the default release mode. Strike fires on touch-down on purpose: it is a gameplay control.
- Feedback within 100 ms — **pass**.
- Press scale about 0.97, interruptible — **pass**. Applied in `_draw`, not as a tween.
- Face moves down or darkens — **pass**. Both.
- [look] Volume in the game's style — **not verified**.
- Hit area meets the minimum — **pass**.
- Dead space between neighbours — **pass**.
- Cannot fire twice — **pass**.
- Level shown by fill; one primary per view — **pass**.
- Destructive not primary, apart from the safe one — **n/a**.
- Label width budgeted for growth — **fail** (partial), as in localisation.
- Focus indicator thick and high-contrast — **pass**.
- Press, release, disabled-press have sound and haptic — **pass**.
- Contrast on every state, disabled 3:1 — **pass** (computed).
- Price on the button with the currency icon — **pass**.

### components/text-and-numbers
- Changing numbers use fixed-width digits — **pass**.
- Reserved slot and a display past the maximum — **pass**. "99999+", 99:59.
- Time zero-padded, fixed separators — **pass**.
- Currency: icon, fixed gap, amount; icon does not move — **pass**. Icon first, S8 gap, right-aligned amount.
- One shared formatter — **pass**. `Pal.fmt_coins`, `Pal.fmt_time`. No suffix scheme (values stay small).
- Balances round down, costs up — **pass** (nothing abbreviated).
- Locale-aware grouping — **fail** (partial), as in localisation.
- Number and unit not split — **pass**.
- Numeric columns right-aligned — **pass**. Result values.
- Smallest text meets the minimum — **fail** (partial), as in any-screen.
- Text over gameplay has an outline or plate — **pass**. HUD text on plates; damage numbers have an 8 px outline.
- Contrast on the worst background — **pass** (computed).
- Explicit overflow policy — **pass**.
- Auto-shrink off — **pass**.
- Containers sized for growth — **fail** (partial).
- Body lines 45-90 characters, ≤ 80 in game text — **pass** on the upper bound; lines are about 40 characters, under the 45 lower bound because the column is a phone-width dialog.
- Line height about 1.5 / 1.0-1.2 for headings — **not verified**. +28% leading on wrapped text, 0 extra on headings; the real ratio depends on the device font.
- Long text start-aligned — **pass**.
- [look] Heading breaks evenly — **not verified**.
- Last line holds ≥ 2 words — **not verified**. No widow control.
- All-caps labels with letter-spacing — **n/a**. No all-caps text.
- State not shown by font weight — **pass**.
- At most two families plus a numeric face — **pass**. Display (also the numeric face) and body; weights 700 and 500.
- No text in images — **pass**.
- Glyphs for every language — **not verified**.
- Real typographic characters — **pass**. No straight quotes or "..." in any string.
- [look] Labels in a row share a baseline — **not verified**.
- Label quieter than its value — **pass**. Result labels IRON_300 at 34 px; values IRON_100 at 44 px.

### components/icon
- No emoji or text symbol — **pass**.
- One family, one style — **pass**. 17 line icons in `icons.gd`.
- One stroke width, corner and line-end style — **pass**. 4 px, round joins and ends drawn at every vertex.
- Resized icon keeps its stroke — **pass**. Stroke is a constant, not scaled.
- Not stretched, not above native resolution — **pass**. Vector, drawn at size.
- Whole-pixel positions — **pass** (partial). Centres are rounded; inner points are not snapped.
- [look] Identifiable by silhouette at smallest size — **not verified**. Smallest is 24 px (the toggle tick, unused) and 36 px in use.
- Keyline sizes — **pass**. Circles 18-20 units, squares 12-14 by 16-18 on the 24 grid.
- [look] Stroke as heavy as the label's stems — **not verified**.
- Inline icon 1.3-1.5 × cap height — **pass**. `_icon_px` = 1.4 × cap height.
- Icon centre on the cap-height centre — **pass** in code.
- Icons with a point centred by body — **fail** (minor), as in button.
- Filled vs outline as a state convention — **pass**. All outline; pips use filled = done.
- Every meaningful icon has a label or a name on demand — **fail** (partial). Strike and Forge have labels; HUD status icons sit beside their values; options, close, minus and plus have tooltips only.
- Icons ≥ 3:1 — **pass** (computed).
- Prompt glyphs match the device — **n/a**. No prompt glyphs.
- Character inside a prompt glyph — **n/a**.
- Icon-only control has a minimum hit area — **pass**. 96 x 96.
- Locked, new, equipped marked by icon or tag — **pass**.

### ui/settings (Options popup)
- Baseline set covered — **fail**. Has shake, flashes, vibration, sound, reduced motion. Missing: subtitles (n/a), controls, sensitivity (n/a), UI scale, colour options.
- Saved, survive a restart — **pass**.
- Reachable before play — **pass**.
- One-line description each — **pass**.
- Previews its effect — **pass** in code. `main.gd _on_preview`: shake, edge glow, buzz, sound. The view is behind a 78% scrim, so the shake and glow previews will be faint. Not seen.
- Volume by category — **fail** / n/a.
- Shake, bob, blur, flash sliders — **pass** for shake and flash.
- Haptics switch and slider — **fail** (partial).
- Subtitle size and background — **n/a**.
- Remapping — **fail**.
- Hold toggles — **n/a**.
- UI scale — **fail**.
- Text to 200% — **fail**.
- High-contrast mode — **fail**.
- Colour options — **fail**.
- Sliders do not trap navigation — **pass**. `stepper_row.gd _gui_input` takes only left and right.
- Unsaved changes guarded; reset exists — **pass**. Every change saves at once; "Restore defaults" exists.
- Tabs remember focus — **n/a**. No tabs.
- Defaults from the device — **fail** (partial).

### components/controls
- Slider does not trap navigation — **pass**.
- Held direction repeats — **pass** for keyboard (`is_action_pressed(…, true)` accepts echo); **fail** for a held d-pad, which sends no echo.
- Lists wrap, grids do not — **pass**.
- Tabs remember focus / tab inputs / selected tab cue — **n/a**. No tabs.
- A row is one focus stop — **pass**. Minus and plus are FOCUS_NONE; the row holds focus.
- Focused row scrolled into view — **n/a**. No scrolling; the Options dialog is about 1170 px tall in a 1208 px safe height, which is tight and not verified on a short screen with a large inset.
- Long list pooling — **n/a**.
- Primary not after a long list — **pass** (partial). "Back to the fight" follows five rows, but it holds default focus and the list wraps.
- Nothing only on hover — **fail** (partial), tooltips as above.
- Tooltip delay — **n/a**. Engine default.
- Previews and saves — **pass**.
- One-line description — **pass**.
- Toggle state readable without colour — **pass**. "Off" / "On".
- High-frequency actions not animated — **pass**.
- Empty list / too many items — **n/a**.

### moments/attack-melee
- Pose or sound on tick 1 — **pass**.
- Startup short — **pass**. Light 0.05 s (3 f); finisher 0.10 s (6 f), under the heavy range on purpose (tuning start).
- Pitch-varied whoosh at swing start — **pass**.
- Smear along the path, 2-4 frame fade — **pass**. `SMEAR_FADE 0.05`.
- Forward impulse 0.25-1 body width — **pass**. `LUNGE 28` on an 80 px body.
- Hitbox larger than the drawn weapon — **pass**.
- Recovery longer than startup — **pass**. 0.22 vs 0.05.
- Next attack buffered 100-200 ms — **pass**. 0.15.
- Late recovery cancellable — **pass**. `P_CANCEL 0.10`.
- Whiff: full swing and whoosh, no hit-stop, shake or impact sound — **pass**. `_resolve_swing` returns before any impact layer.
- Dice-roll miss — **n/a**.
- Enemy swing has a readable anticipation pose plus another cue — **pass** in code (arm raise + lean, eye, zone, ring, tone); silhouette not seen.
- Enemy signal + active ≥ 340 ms, punish ≥ 170 ms — **pass**. 0.92 s and 0.6 s.
- Arc and effects do not hide the target — **pass** in code.

### moments/hit-landed
- Attacker and victim freeze together, scaled — **pass**. One shared `freeze`: 3 f light, 6 f finisher.
- Hit-stop pauses only the simulation — **pass**. `_process`: effects, sound, drawing and the buffer run; `_sim` waits.
- Longest freeze, not the sum — **pass**. `_freeze`.
- Only the victim's drawn sprite shakes, shrinking — **pass**. `_jitter`.
- White flash 1-3 frames and a flinch pose — **pass**. `FLASH_TIME 0.05`; lean when `e_knock > 3`.
- Pushed away, scaled, eased — **pass**. 10 / 24 px, exponential return.
- Impact marker with directional particles — **pass**. 8 / 14 sparks, 150-400 ms.
- Impact sound with transient and body, varied, heavier for stronger — **pass** in code; not heard.
- Trauma by tier, along the hit — **pass**. 0.12 / 0.35; maximum offset 3% of width at trauma 1.
- Only heavy hits punch the camera and rumble — **fail** (partial). Finisher gets a longer haptic (40 ms vs 15 ms); there is no camera push-in, and light hits also buzz briefly.
- Damage number pops, drifts, fades 0.5-1.0 s — **pass**. 0.7 s.
- Consecutive numbers offset — **pass**.
- First hits strongest in a multi-hit — **n/a**. The combo is three separate presses; the last is the strongest by design.
- Critical adds a new layer — **pass**, read as the finisher: ring, larger ember number, heavier sound.
- Critical chance > 30% demoted — **fail** (noted). The finisher is every third hit (33%); kept because it is earned by sequence, not rolled. Worth a play-test.
- Target's bar drops at once with a ghost — **pass**.
- Leaves a trace, nearby objects react — **pass**.
- Effects do not cover the next telegraph — **pass** in code.

### moments/take-damage
- Anticipation pose plus another cue — **pass** in code.
- Signal + active ≥ 340 ms, punish ≥ 170 ms — **pass**.
- Danger indicator at exactly the damage area — **pass**. Both use `DANGER_HALF` around the player's spot.
- Hurtbox 60-80% of the sprite — **pass**. 70%. Note: the knight cannot move, so the only way to avoid the slam is to stagger the golem with a finisher during the wind-up.
- Freeze 4-10 frames, longer than dealing it — **pass**. 6 f vs 3 f.
- Flash, hurt pose, knockback — **pass**.
- Invulnerability 0.5-1.5 s, steady or slow blink — **pass**. 0.8 s at 55% opacity.
- Red-tinted edge vignette 150-300 ms, no full-screen red — **pass**. 250 ms.
- Off-screen source indicator — **n/a**.
- Trauma higher than dealing, stronger rumble, distinct sound — **pass**. 0.45, 80 ms, `hurt`.
- Bar drops, ghost holds 0.3-0.6 s, jolts — **pass**.
- Calm persistent low-health cue — **pass**. 1 Hz edge glow, cracked-heart icon, striped bar, one entry sound. No ongoing audio state.
- Leaving low health plays relief and clears cues — **n/a** for the sound (health never rises mid-level); cues clear at once on restart.
- Damage feedback does not hide the next threat — **pass** in code.
- Never by colour or shake alone — **pass**.

### moments/death-respawn
- Player's killing blow holds 150-500 ms — **pass**. 0.2 s freeze.
- Breaks apart or ragdolls, shake, rumble, music ducks, distinct sound — **pass** (partial). Collapse + sparks + trauma 0.6 + 150 ms haptic + `player_die`; no music to duck.
- Back in play in about 1 s where death is frequent — **pass**. 0.6 s to the screen, one press to retry.
- Respawn effect and invulnerability — **n/a**. A retry restarts the level in the ready state.
- Camera in position, input accepted at once — **pass**.
- Enemy killing blow: longest freeze of its tier, white flash — **pass**.
- Bursts along the hit direction — **pass**.
- Death sound distinct, lower and heavier — **pass** in code.
- Corpse or debris remains — **pass**. Up to 30 shards stay.
- Drops burst in an arc with a bounce, wait before the magnet — **pass**. `coin_fx.gd`: 0.28 s then staggered homing.
- Effects scale with enemy size; ordinary kills small — **pass** (partial). One enemy size; an ordinary kill has no slow motion or full-screen effect, but it does have a shard burst and 4-6 frames of freeze.
- Slow motion and music reserved for bosses — **pass**. Only the last golem.
- Death effects do not hide survivors — **n/a**. One enemy at a time.
- Retry path never > 1 s without a skip — **pass**.

### moments/pickup-currency-levelup
- Pickups idle and are pulled within a radius — **n/a**. Coins are collected automatically.
- Collecting plays a pop — **pass**. Coin icon pops on each arrival.
- Each pickup one semitone higher, capped — **pass**. `pow(1.06, min(i, 8))`.
- Counter reacts on arrival — **pass**.
- Burst outward, then home — **pass**.
- Arrivals staggered, rising tick — **pass**. 50 ms apart.
- XP, level-up, combo items (7) — **n/a**. No XP, level-up screen or visible combo counter.
- Fixed-width digits in a slot — **pass**.
- Repeated pickup sounds rate-limited and varied — **pass**. Rate limit plus stepped pitch.
- Pickup effects do not hide threats — **pass**. Six small coins.

---

## 5. Items added to the skill while this was being built

The skill gained `cross-cutting/never-stuck.md` and motion-feedback
§25-§29 part-way through. SKILL.md's index was re-read and these were run
afterwards.

### cross-cutting/never-stuck
- Every press acknowledged within 100 ms — **pass**. Pressed look, sound and tick haptic on `button_down`; nothing in the game has a slow result.
- Indicator matches the wait — **n/a**. No wait exists: no loading, network, save-on-demand or scene change.
- Indicator delayed then held — **n/a**.
- A control in flight ignores further presses — **n/a** (nothing is in flight); double presses are covered by `repeat_guard_ms`.
- Busy control keeps label and width — **n/a**. No busy state.
- Purchases cannot fire twice — **pass**. 250 ms repeat guard, and `main.gd _on_buy` re-checks balance and level each time.
- Heavy work off the main loop — **fail** (minor, unmeasured). `sfx.gd _build` synthesises about 4 s of 16 kHz audio in GDScript inside an autoload `_ready`, before the first frame. It is a start-up cost with no indicator; its length was not measured. Settings are written to disk synchronously on each change (a few bytes).
- [look] Loading animation keeps moving — **n/a**. No loading screen.
- Full-screen load has motion, progress, a line of text — **n/a**.
- Waits over 10 s can be cancelled — **n/a**.
- Network waits time out — **n/a**. No network.
- Screen change starts its transition on the press — **pass**. Dialogs open in the same call as the press; a level restart is an in-place reset, not a scene change.
- Input during each wait is handled on purpose — **pass**. Attack presses during hit-stop are buffered once (`buffer_t` is a single timer, so presses cannot replay in a burst); presses inside a dialog's open guard are ignored.
- Opening press cannot activate — **pass** (time guard, as noted).
- Saving shows a non-blocking mark — **n/a** / minor. Only settings are saved, at once, with no mark; play is already paused behind Options.
- Late content does not move a control — **pass**. Nothing arrives late; the shop reserves its status lines.
- Failed wait shows what happened — **n/a**.
- Empty message never shows while loading — **n/a**.
- Skeletons mirror the layout — **n/a**.
- No animation blocks input; input in a transition kept — **pass** for the first half; the guard-window drop is the known **fail** listed above.
- Gameplay change on the next tick after a press — **pass**.

### cross-cutting/motion-timing (new items)
- Every transition has a stated duration, easing, property and interrupt behaviour — **pass**. Table in the brief; constants `OPEN_TIME`, `CLOSE_TIME`, `DRAIN_TIME`, `COUNT_TIME`, `HOLD`, `DRAIN` in code.
- UI animation and timers run on real time — **pass**. No tree pause, no `Engine.time_scale`; pause, hit-stop and slow motion are fields of `arena.gd`, so tweens in dialogs and the HUD are unaffected. The HUD bar's ghost and the coin flight also keep running during hit-stop.
- Game state changes on the action frame — **pass**. Coins are added in `_on_coins_dropped`, deducted in `_on_buy`, damage set by `set_damage`; counters and flying coins read from those. Closing a screen mid-animation leaves the true value (`hud.set_coins` snaps).
- Haptics use three consistent patterns — **pass** after fix 6 for the interface. Gameplay hits use their own tier-scaled lengths (15, 40, 80, 120, 150 ms), which sit outside the three patterns by design.

### ui/shop-purchase (new item)
- Currency deducted on the press, before any animation — **pass**. `main.gd _on_buy`.

### components/text-and-numbers (new item)
- Every number display tried at 0, 999, 999,999, an abbreviated value and a capped badge — **not verified**. Not run. In code: 0 shows "0"; 999 fits every slot; coins past 99,999 show the cap "99999+"; there is no abbreviation scheme, so 999,999 would show as the cap.
