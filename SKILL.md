---
name: game-polish
description: Use when building, restyling or reviewing any game UI (HUD, menu, shop, popup, inventory, settings, result screen) or any gameplay feedback (attack, hit, damage, jump, pickup, level-up, purchase), in any engine or framework. Supplies per-case pass/fail checklists and a declare-build-audit-report workflow so the result is not sloppy - off-centre icons, jittering counters, overlapping or clipped elements, missing states, no focus, no feedback, broken on other screens.
---

# game-polish

Players can tell when a game was built without care, and they blame
the tool that built it. This skill is the care: the craft rules a
skilled game UI/UX designer applies without thinking, written so you
can check them one by one.

The rules are measurements, ratios, timings and behaviours. They apply
in any engine, framework or language. Examples in `examples/` are web
pages only because anyone can open them.

## The workflow

Do all four steps. Skipping the first or the third is how sloppy work
gets shipped.

### 1. Declare (before writing anything)

Name the cases you are building and write this brief. Keep it short;
it is for you and the person you work for.

```
Cases: <screens, components and moments, by checklist name>
Direction: <the game's world, materials, palette roles, type roles; one feel sentence>
Targets: <devices, aspect ratios, input devices, languages>
Per screen: primary action · states (loading, empty, error, ideal) · default focus · back
Per element: states it has (rest, hover, pressed, focused, selected, disabled, loading)
Per moment: intensity tier · layers planned (pose, reaction, effect, sound, haptic, camera, time, interface)
Colour: the palette and what each colour means
```

If the project already has a visual style, use it. If it has none,
choose one that fits the game and say so; do not fall back on a
generic app look.

### 2. Build

Keep the non-negotiables below in view. Open a reference file when you
need the reason or the numbers behind a rule.

### 3. Audit (after building, before saying it is done)

Open every checklist that matches a case you declared, plus the
always-on ones. Go line by line. For each item write pass, fail or not
applicable, with a few words of evidence. Fix every fail, then check
that item again.

Items carry one of two tags:

- `[value]` can be checked by reading code, data or configuration.
  Check it there and cite what you read.
- `[look]` can only be judged on screen or in motion. If you can run
  the game or take a screenshot, do it and look. If you cannot, do not
  mark it pass. Report it as "not verified — needs a human look".

Each item ends with a pointer such as `(states §4)`: file
`reference/states.md`, section 4, which has the reason, the check and
a wrong-and-right example.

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
colour, accessibility, localisation, motion-timing, anti-slop).

Always, for any gameplay event: `checklists/moments/any-moment.md`.

| You are building | Open |
|---|---|
| HUD, health, ammo, minimap, timers | `ui/hud` `components/bar-meter-timer` |
| Title screen, main menu, pause | `ui/menus` |
| Options, settings | `ui/settings` `components/controls` |
| Confirm, alert, offer, any modal | `ui/popup-dialog` `components/panel-card` |
| Store, offers, spending currency | `ui/shop-purchase` `moments/purchase-build-open` |
| Inventory, skill tree, map, leaderboard | `ui/inventory-lists` `components/controls` |
| Reward, daily reward, battle pass | `ui/reward-claim` `moments/pickup-currency-levelup` |
| Win, lose, level complete | `ui/level-result` `moments/win-lose` |
| Tutorial, onboarding, hints | `ui/tutorial-ftue` |
| Anything that loads or can be empty | `ui/loading-empty-error` |
| Any button | `components/button` |
| Any text, number, timer, price | `components/text-and-numbers` |
| Any icon or button prompt | `components/icon` |
| Melee swing | `moments/attack-melee` `moments/hit-landed` |
| Shooting | `moments/attack-ranged` `moments/hit-landed` |
| Player gets hit, enemy attacks | `moments/take-damage` |
| Death, respawn, enemy death | `moments/death-respawn` |
| Block, parry, charge, ability, cooldown | `moments/block-parry-charge-ability` |
| Jump, land, dash, dodge | `moments/jump-land-dash` |
| Card play, tile match, puzzle | `moments/turn-based-puzzle` |

All paths are under `checklists/` and end in `.md`. If no checklist
names your case, use the closest one plus the always-on ones, and say
which you used.

## Non-negotiables

These are the failures people notice first. Hold them while building;
the checklists catch the rest.

1. **Centre by eye, not by box.** Centre label text on its capital
   height. Centre a triangle or arrow by its centroid, shifted toward
   its point. (optical-alignment §1, §6)
2. **Numbers that change do not move.** Fixed-width digits, a reserved
   slot for the largest value, zero-padded time. (typography-numbers
   §1–§3)
3. **Nothing overlaps, clips or runs off screen**, at the narrowest and
   widest screen, the largest text size and the longest language.
   Containers grow with content and neighbours move. (layout-overlap
   §1–§5)
4. **Nested corners are concentric.** Inner radius = outer radius −
   gap. Radii and spacing come from a short scale. (radius-spacing §1,
   §4, §5)
5. **Colour is chosen, limited and never alone.** A palette with one
   meaning per colour, a budget per screen, contrast of 4.5:1 for
   text, and a second cue beside every colour-coded meaning.
   (colour-contrast §1, §3, §6, §7)
6. **Every element has every state.** Rest, hover, pressed, focused,
   selected, disabled with a reason, loading. Every screen has
   loading, empty, error and offline designed. (states §1, §9)
7. **Focus is always visible and always somewhere.** A default-focused
   element on every screen, a thick high-contrast indicator, full
   operation by d-pad or arrow keys alone. (focus-navigation §1–§3,
   §8)
8. **One primary action per screen**, and destructive actions need a
   confirm or an undo. (hierarchy-actions §1, §5)
9. **Every press answers within 100 ms**, and no animation blocks
   input. (motion-feedback §2, §3)
10. **Every gameplay event has layered feedback sized to its
    importance.** A hit is a freeze, a flash, a push, particles, a
    sound and a small shake, not a number going down. Big moments stay
    big because small ones stay small. (game-feel §2, §6)
11. **Icons are drawn, one family, one stroke weight. No emoji.**
    (icons §1–§3)
12. **Text fits its place.** Platform minimum size, budget for
    translation growth, an overflow policy for every label, headings
    broken into even lines. (typography-numbers §15, §16, §22, §27)
13. **It fits the device.** Safe areas, aspect-ratio range, touch
    targets at the platform minimum. (touch-responsive §1, §4, §9)
14. **It looks like this game.** State a direction first; a list of
    things to avoid is not a design. (slop-tells §1, visual-language
    §1)

## About the numbers

Every number in `reference/` comes from a cited source. Some are
labelled "(convention, unverified)" or "(tuning start, unverified)":
those are sensible places to begin, especially for game feel, where
published sources are mostly qualitative. Treat them as starting
values to tune by playing, and keep the label when you quote them.

## Files

- `checklists/` — pass/fail lists: `ui/`, `components/`, `moments/`,
  `cross-cutting/`.
- `reference/` — the rules behind the items: why, how to check, wrong
  and right, source.
- `examples/` — wrong and right side by side, to open in a browser.
- `sources.md` — every source cited.
