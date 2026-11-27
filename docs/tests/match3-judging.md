# Match-3 independent build — judged by hand

A fresh agent built "Sea-Glass Cove" using only the installed skill
(splash, 12-level map, 8x8 board, booster bag, shop, win/fail, pause,
confirm, settings). I then played it in a browser at 390x844 and
1366x768 with real taps, clicks and keys.

## What the skill got right (checked on screen)

- Locked level explains itself: "Clear level 4 to open" plus a Locked button.
- Shop: can't-afford shows a lock and "Need N more coins"; focus starts
  on the one affordable item; five rapid Buy presses bought exactly one;
  the coin counter drains from 60 to 20.
- Taps during a cascade do not cost a move or start a second swap.
- Win screen: stars, fixed-width score, coins with the first-clear bonus named.
- Pause opens on Esc with focus on Resume; Quit asks to confirm, with
  focus on "Keep playing" and the destructive button apart from it.
- No emoji, drawn icons, no console errors, works with storage blocked.

## Bugs the skill let through

| Bug | Severity | Skill gap |
|---|---|---|
| The key legend appears on the first key press and pushes the board up 39 px. The next mouse click flips back to pointer mode, the legend hides, the board drops, and the click selects the gem one row above. | High: wrong move on the first click after any key | No rule that pressable elements never move on their own |
| The purchase toast slides over the first shop card's heading, and the heading shows through it. | Medium | Toast rule only kept toasts off controls |
| "Out of moves" always says "Your boosters are still in the bag", even when the bag is empty. | Medium: false statement | No rule that sentences about the player's state come from the state |

The agent's own audit reported two open fails (11.5 px smallest text
on desktop; no key remapping), both honest.

## Skill changes

- layout-overlap §15 "Nothing pressable moves on its own"; items in
  no-overlap and input-and-focus; added to non-negotiable 3.
- layout-overlap §12: toasts cover no text and are opaque.
- states §21 "Sentences about the player's state are built from the
  state"; items in any-screen and level-result.

Then a second fresh agent audited the same game with the updated skill
(it was not told which bugs I found); see below.

## Second pass (fresh agent, updated skill)

It found and fixed all three bugs above without being told about them
(its brief did ask it to switch input mid-game, which points at the
first). It also found ones I missed: one Enter on the win summary both
skipped it and started the next level; Settings' focused Done button
sat off screen; text under the desktop minimum; clipping at 200% text
and 320 px; 13 off-palette colours; icon strokes from 1.5 to 4.2 px;
no loading state; no key remapping (now built).

Re-checked by hand: board top stays at 248 px across touch → keys →
mouse; the first click after keys hits the gem under it; empty-bag fail
text reads "Boosters from the Shop can help next time"; five rapid Buy
presses buy one; one Enter completes the win summary to its final
values and stays on the screen.

Open questions it left (theirs to decide): 36 px pebbles at 320 px
width, the 16 px edge margin inside Android back-swipe zones, no
controller remapping, music.

Files: `match3/index.v1.html` + `audit.v1.md` (first build),
`match3/index.html` + `audit.md` (after the second pass).

## Third build: after the Behance lessons (2026-11-27)

The skill gained 10 rules and 2 amendments from a study of seven
casual-mobile UI case studies. A fresh agent reworked the game with
only the skill and a screen list (adding a level-start popup, an
out-of-moves continue offer, star results, daily tasks and settings
toggles). It was not told the new rules.

Judged by hand at 390 × 844, playing real moves:

- Followed without prompting: level-start popup puts goals before
  boosters and ends in Play; the continue offer names "+5 moves",
  shows the price and wallet, states what giving up loses, runs no
  timer and has a full-width "Give up" in the lower half; tasks show
  Claim / Go / a dimmed tick and sort the claimable row first; empty
  stars are recesses of the same silhouette; the win recap matches
  the HUD (score 4,920, goal ticked on both); one count position with
  a gold "+" at zero; dim layer reaches every edge; toggles say On/Off.
- Missed, and not covered by the skill: repeating Enter (the swap key)
  through the last move bought the continue with all 60 coins. The
  offer opened with focus on the paid button and only pointer presses
  were guarded. New rule hierarchy-actions §19 (a popup that opens on
  its own ignores input for 300–500 ms and key repeats, and its default
  focus is on no spend or give-up choice). Fixed in the game: 73 Enter
  presses through the moment it opens now leave coins at 60 and the
  offer open; Down reaches "+5 moves", Tab reaches "Give up".
- Missed, covered by the skill (typography-numbers §27): the
  first-clear line left "gift" alone on its last line. Fixed with a
  balanced wrap and a non-breaking space.

Skill ambiguities the agent raised, for a later pass: several Claim
buttons on one list versus one primary per screen; a score bar whose
fill runs to star thresholds versus "fill equals the printed value";
gold meaning both "earned" and "get more"; Back on a dialog whose
closing loses the run.

Files: `match3/index.v2.html` + `audit.v2.md` (second build),
`match3/index.html` + `audit.md` (third build, with my two fixes).

## Fourth build: phone layout (2026-11-27)

The owner tested build three on an iPhone and found a dead band under
the board and level card, hub buttons far from the thumb, no dividing
lines, and bars on the same surface as the content. Cause: an invisible
key-legend strip reserved on touch, plus a board sized without filling
the leftover height; the bottom-tab-bar rule (mobile-patterns §2) had
no checklist item, so no audit ever met it. Added touch-responsive §21,
§22, visual-language §17 and checklist items for §2.

A fresh agent reworked the layout, testing with touch emulation. Judged
by hand at 390 × 744 with touch: top bar at the top edge, tray at 732
of 744 (safe padding), board 358 px (was 324) with no blank band; map
has a dark top bar with a hairline, lighter main view, and a bottom tab
bar Shop · Bag · Map (raised centre) · Tasks · Settings; tasks tab marks
the current tab by shape and edge, not colour alone. Open: the game top
bar is 236 px with slack under the tip line; goals beside Moves would
give the board about 40 px on short phones.

## Fifth build: violet villain-lair restyle, compact HUD (2026-11-27)

Restyled to the style family of the Match Villains case studies with an
original theme ("Grumble Keep"); style values written as custom properties
(visual-language §19). Owner asked mid-pass for a compact top bar; added
hud §22. Judged by hand at 390 × 744 touch: top bar 122 px (was 236),
board 374 px; one green act-now element on map, start popup and game;
red only on close; pieces differ by shape. Open: goal shown twice on the
game screen (goal chip and "0 / 2,500"); Tasks tab badge still gold while
counts are meant to be white; green button label 2.1:1 without its outline.
