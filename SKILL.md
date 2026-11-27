---
name: game-polish
description: Use when building, restyling or reviewing any game UI (HUD, menu, shop, popup, inventory, settings, result screen) or any gameplay feedback (attack, hit, damage, jump, pickup, level-up, purchase), in any engine or framework. Supplies per-case pass/fail checklists and a declare-build-audit-report workflow so the result is not sloppy - off-centre icons, jittering counters, overlapping or clipped elements, missing states, no focus, no feedback, broken on other screens.
---

# game-polish

The craft rules a skilled game UI/UX designer applies without
thinking, written so you can check them one by one. They are
measurements, ratios, timings and behaviours, valid in any engine or
language; `examples/` are web pages only because anyone can open them.

## The workflow

Do all four steps. Skipping the first or the third ships sloppy work.

### 1. Declare (before writing anything)

Name the cases you are building and write this short brief.

```
Cases: <screens, components and moments, by checklist name>
Direction: <the game's world, materials, palette roles, type roles; one feel sentence>
Targets: <devices, aspect ratios, input devices, languages>
Per screen: primary action · states (loading, empty, partial, error, offline, ideal) · default focus · back
Per element: states that apply on these devices (rest, hover, pressed, focused, selected,
  disabled, loading), and why any is left out
Per moment: intensity tier · layers planned (pose, reaction, effect, sound, haptic, camera, time, interface)
Per transition: duration ms · easing · property · what an interrupt does
Colour: the palette and what each colour means
```

Use the project's style, or choose one that fits the game and say so;
never a generic app look. A declared direction (fixed pixel-art palette,
noir) overrides conflicting colour and anti-slop items; report each.

### 2. Build

Keep the non-negotiables below in view. Open a reference file when you
need the reason or the numbers behind a rule.

### 3. Audit (after building, before saying it is done)

Open every checklist that matches a case you declared, plus the
always-on ones. Go line by line. For each item write pass, fail or not
applicable, with a few words of evidence. Fix every fail, then check
that item again.

- Moments: read `Hold back when` first; items it suppresses are not
  applicable. `Player toggles` are required settings.
- A `(tuning start)` or `(convention)` number fails only when the layer
  is missing, not when your value differs.
- Focus items need keyboard, controller or remote targets; otherwise
  not applicable. For a single screen, report `accessibility` gaps
  (remapping, 200% text, subtitles) as open questions.

Items carry one of two tags:

- `[value]` can be checked by reading code, data or configuration.
  Check it there and cite what you read.
- `[look]` can only be judged on screen or in motion. If you can run
  the game or take a screenshot, do it and look. If you cannot, do not
  mark it pass. Report it as "not verified — needs a human look".

A pointer such as `(states §4)` means `reference/states.md` section 4:
the reason, the check and a wrong-and-right example.

### 4. Report

Tell the person, briefly:

```
Checklists run: <names>
Fixed during audit: <what failed and what you changed>
Not verified — needs a human look: <the [look] items you could not see>
Not applicable: <sections skipped and why>
Open questions: <choices that are theirs to make>
```

Never report a check you did not do.
## Which checklists to open

Always, for any UI: `checklists/ui/any-screen.md` and every file in
`checklists/cross-cutting/` (input-and-focus, responsive, no-overlap,
colour, never-stuck, localisation, motion-timing, anti-slop), plus
`accessibility` for a whole game or its settings.

Always, for any gameplay event: `checklists/moments/any-moment.md`.

| You are building | Open |
|---|---|
| HUD, health, ammo, minimap, timers | `ui/hud` `components/bar-meter-timer` |
| Title screen, main menu, pause | `ui/menus` |
| Options, settings | `ui/settings` `components/controls` |
| Confirm, alert, offer, any modal | `ui/popup-dialog` `components/panel-card` |
| Store, offers, spending currency | `ui/shop-purchase` `moments/purchase-build-open` |
| Inventory, skill tree, map, leaderboard | `ui/inventory-lists` `components/controls` |
| Reward, daily tasks, battle pass | `ui/reward-claim` `moments/pickup-currency-levelup` |
| Level start, revive, win, lose, boss intro | `ui/level-result` `ui/popup-dialog` `moments/win-lose` |
| Tutorial, onboarding, hints | `ui/tutorial-ftue` |
| Anything that loads or can be empty | `ui/loading-empty-error` |
| Any button, text, number, icon, interact prompt | `components/button` `text-and-numbers` `icon` |
| Melee swing, shooting | `moments/attack-melee` or `attack-ranged`, + `hit-landed` |
| Player gets hit, enemy attacks | `moments/take-damage` |
| Death, respawn, enemy death | `moments/death-respawn` |
| Block, parry, charge, ability, cooldown | `moments/block-parry-charge-ability` |
| Jump, land, dash, dodge | `moments/jump-land-dash` |
| Card play, tile match, puzzle | `moments/turn-based-puzzle` |
| Pickup, coin, XP, level-up, combo | `moments/pickup-currency-levelup` |
| Chest, door, checkpoint, build, place | `moments/purchase-build-open` |
| Any panel, card, tooltip, tab bar | `components/panel-card` `components/controls` |
| Dialogue box, quest update, toast | `ui/popup-dialog` `cross-cutting/no-overlap` + subtitle items in `accessibility` |
| Character select, lobby, save slots | `ui/inventory-lists` `ui/loading-empty-error` |

All paths are under `checklists/` and end in `.md`. If nothing fits,
use the closest one plus the always-on ones, and say which.

## Non-negotiables

The failures people notice first. The checklists catch the rest.

1. **Centre by eye, not by box.** Centre label text on its capital
   height. Centre a triangle or arrow by its centroid, shifted toward
   its point. (optical-alignment §1, §6)
2. **Numbers that change do not move.** Fixed-width digits, a reserved
   slot for the largest value, zero-padded time. (typography-numbers
   §1–§3)
3. **Nothing overlaps, clips or runs off screen**, at the narrowest and
   widest screen, the largest text size and the longest language.
   Containers grow with content; nothing pressable moves on its own.
   (layout-overlap §1–§5, §15)
4. **Nested corners are concentric.** Inner radius = outer radius −
   gap. Radii and spacing come from a short scale. (radius-spacing §1,
   §4, §5)
5. **Colour is chosen, limited and never alone.** A palette with one
   meaning per colour, a budget per screen, contrast of 4.5:1 for
   text, and a second cue beside every colour-coded meaning.
   (colour-contrast §1, §3, §6, §7)
6. **Every element has every state.** Rest, hover, pressed, focused,
   selected, disabled with a reason, loading, as they apply. Every
   screen has loading, empty, partial, error and offline designed.
   (states §1, §9)
7. **Focus is always visible and always somewhere** (keyboard,
   controller or remote targets): a default-focused element per screen,
   a thick indicator, full d-pad operation. (focus-navigation §1–§3, §8)
8. **One primary action per screen**, and destructive actions need a
   confirm or an undo. (hierarchy-actions §1, §5)
9. **The player never feels stuck.** Every press answers within 100
   ms; waits show a spinner or progress; heavy work never freezes the
   frame; a busy button ignores repeat presses. (responsiveness §1–§5)
10. **Every gameplay event has layered feedback sized to its
    importance.** A hit is a freeze, a flash, a push, particles, a
    sound and a small shake, not a number going down. Big moments stay
    big because small ones stay small. (game-feel §2, §6)
11. **Icons are drawn, one family, one stroke weight. No emoji.**
    (icons §1–§3)
12. **Text fits its place.** Platform minimum size, budget for
    translation growth, an overflow policy for every label, headings
    broken into even lines. (typography-numbers §15, §16, §22, §27)
13. **It fits the device.** Bars pinned to edges, main view fills the
    rest, safe areas, platform touch size. (touch-responsive §1, §4, §21)
14. **It looks like this game.** State a direction first; a list of
    things to avoid is not a design. (slop-tells §1, visual-language
    §1)

## About the numbers

Every number in `reference/` is cited. Those labelled "unverified" are
places to begin: tune by playing and keep the label when you quote
them. All sources are in `sources.md`.
