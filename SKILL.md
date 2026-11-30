---
name: game-polish
description: Enforces game UI and gameplay-feedback craft rules across any engine or framework using per-case pass/fail checklists, deterministic pre-audit scripts, and a declare-build-audit-report workflow. Use when building, restyling, or reviewing any game UI (HUD, menu, shop, popup, inventory, settings, result screen, lobby) or gameplay feedback (attack, hit, damage, jump, pickup, level-up, purchase, audio).
license: MIT
metadata:
  author: nhnpro
  version: "2.0"
---

# game-polish

The craft rules a skilled game UI/UX designer applies without thinking,
written as measurements, ratios, timings and behaviours valid in any
engine or language. `examples/` are web pages only because anyone can
open them.

## The workflow

Do all four steps. Skipping Declare or Audit ships sloppy work.

### 1. Declare (before writing anything)

Choose an audit profile (`prototype` for jam/MVP/single-screen work, or
`ship` for release builds), name the matching checklists, and write this
short brief:

```
Profile: prototype | ship
Cases: <screens, components and moments, by checklist name>
Direction: <world, materials, palette roles, type roles; one feel sentence>
Targets: <devices, aspect ratios, input devices, languages>
Per screen: primary action · states (loading, empty, partial, error, offline, ideal) · default focus · back
Per element: applicable states (rest, hover, pressed, focused, selected, disabled, loading), and why any is omitted
Per moment: intensity tier · layers planned (pose, reaction, effect, sound, haptic, camera, time, interface)
Per transition: duration ms · easing · property · what an interrupt does
Colour: the palette and what each colour means
```

Use the project's style, or choose one that fits the game and say so;
never a generic app look. A declared direction (fixed pixel-art palette,
noir) overrides conflicting colour and anti-slop items; report each.

### 2. Build

Keep the non-negotiables below in view. Open a section in `references/`
(every file has a `## Contents` table) whenever you need the reason,
numbers or wrong-to-right example behind a rule.

### 3. Audit (after building, before saying done)

First run the bundled deterministic pre-audit scripts where available:

- `python3 scripts/check_static.py <path> --profile <prototype|ship>`
- `python3 scripts/check_contrast.py "#fg:#bg" ...` (checks WCAG 2.1 + APCA Lc)
- Web builds (optional): `node scripts/check_web_runtime.mjs <url-or-html>`

Then open each matching checklist and go line by line. Mark **pass**,
**fail**, or **not applicable** with brief evidence. Fix every fail and
re-check it.

- **Profiles:** `prototype` runs `ui/any-screen`, `cross-cutting/`
  (`no-overlap`, `colour`, `never-stuck`, `anti-slop`), plus your matched
  case/component/moment lists, and records heavy release items (200% text
  scaling, full remapping, localisation, certification) as open questions.
  `ship` runs all applicable `cross-cutting/` lists too (`input-and-focus`,
  `responsive`, `motion-timing`, `accessibility`, `localisation`, plus
  `audio` when the game has sound and `platform-cert` for handheld/console).
- **Moments:** read `Hold back when` first; items it suppresses are not
  applicable. `Player toggles` are required settings.
- A `(tuning start)` or `(convention)` number fails only when the layer
  is missing, not when your tuned value differs.
- Focus items apply when keyboard, controller or remote is a target.

Items carry one of two tags:

- `[value]` — verifiable objectively from code, tokens, data or script
  output. Check it there and cite what you read or ran.
- `[look]` — requires viewing rendered pixels, playing in motion, or
  hearing/feeling on target hardware. Capture and inspect if possible;
  otherwise NEVER mark pass — report `"not verified — needs a human look"`.

A pointer such as `(states §4)` means `references/states.md` section 4.

### 4. Report

```
Profile & checklists run: <profile · names>
Pre-audit scripts run: <commands + summary>
Fixed during audit: <what failed and what changed>
Not verified — needs a human look: <[look] items not inspected live>
Not applicable: <sections skipped and why>
Open questions: <choices deferred to the owner>
```

Never report a check you did not perform.

## Which checklists to open

All paths live under `checklists/` and end in `.md`. Always open
`ui/any-screen` for any UI (plus the `cross-cutting/` lists for your
profile) and `moments/any-moment` for any gameplay event.

| You are building | Open |
|---|---|
| HUD, health, ammo, minimap, timers | `ui/hud` `components/bar-meter-timer` `components/text-and-numbers` `components/icon` |
| Title screen, main menu, pause | `ui/menus` `components/button` |
| Options, settings | `ui/settings` `components/controls` |
| Confirm, alert, offer, modal, dialogue, toast | `ui/popup-dialog` `components/panel-card` `components/button` |
| Store, offers, virtual currency, spending | `ui/shop-purchase` `moments/purchase-build-open` `components/button` |
| Inventory, skill tree, map, leaderboard, lobby | `ui/inventory-lists` `components/controls` (add `ui/multiplayer-lobby` if online) |
| Online matchmaking, multiplayer lobby, net HUD | `ui/multiplayer-lobby` `ui/loading-empty-error` |
| Reward, daily tasks, battle pass | `ui/reward-claim` `moments/pickup-currency-levelup` |
| Level start, revive, win, lose, boss intro | `ui/level-result` `ui/popup-dialog` `moments/win-lose` |
| Tutorial, onboarding, hints | `ui/tutorial-ftue` |
| Anything that loads, saves or can be empty | `ui/loading-empty-error` |
| Any button, text, number, icon, interact prompt | `components/button` `components/text-and-numbers` `components/icon` |
| Any panel, card, tooltip, tab bar, slider | `components/panel-card` `components/controls` |
| Melee swing, shooting | `moments/attack-melee` or `moments/attack-ranged`, + `moments/hit-landed` |
| Player gets hit, enemy attacks | `moments/take-damage` |
| Death, respawn, enemy death | `moments/death-respawn` |
| Block, parry, charge, ability, cooldown | `moments/block-parry-charge-ability` |
| Jump, land, dash, dodge | `moments/jump-land-dash` |
| Card play, tile match, puzzle | `moments/turn-based-puzzle` |
| Pickup, coin, XP, level-up, combo | `moments/pickup-currency-levelup` |
| Chest, door, checkpoint, build, place | `moments/purchase-build-open` |
| UI or gameplay sound | `cross-cutting/audio` |
| Handheld PC (Steam Deck) or console release | `cross-cutting/platform-cert` |

If nothing fits, open the closest match plus the always-on lists and say which.

## Non-negotiables

The failures players notice first. The checklists catch the rest.

1. **Centre by eye, not by box.** Centre label text on its cap height;
   shift triangles and arrows toward their point by centroid. (optical-alignment §1, §6)
2. **Numbers that change do not move.** Fixed-width digits, reserved slot
   for the largest value, zero-padded time. (typography-numbers §1–§3)
3. **Nothing overlaps, clips or runs off screen**, at extreme aspect
   ratios, 200% text and longest language; nothing pressable moves on
   its own. (layout-overlap §1–§5, §15)
4. **Nested corners are concentric.** Inner radius = outer radius − gap.
   Radii and spacing come from a short scale. (radius-spacing §1, §4, §5)
5. **Colour is chosen, limited and never alone.** One meaning per colour,
   a screen budget, 4.5:1 WCAG + APCA contrast, and a second cue beside
   every colour-coded meaning. (colour-contrast §1, §3, §6, §7, §17)
6. **Every element and screen has every applicable state.** Rest, hover,
   pressed, focused, selected, disabled with reason, loading; plus
   loading, empty, partial, error and offline screens. (states §1, §9)
7. **Focus is always visible and always somewhere** on keyboard,
   controller or remote targets: default focus per screen, thick ring,
   full d-pad operation. (focus-navigation §1–§3, §8)
8. **One primary action per screen**, and destructive actions require a
   confirm or undo. (hierarchy-actions §1, §5)
9. **The player never feels stuck.** Presses answer within 100 ms; waits
   show progress; heavy work never freezes frames; busy buttons ignore
   repeat presses; bursts pool objects. (responsiveness §1–§5, §13)
10. **Every gameplay event has layered feedback sized to importance.**
    Big moments stay big because small ones stay small. (game-feel §2, §6)
11. **Icons are drawn, one family, one stroke weight. No emoji.** (icons §1–§3)
12. **Text fits its place.** Platform minimum size, translation growth
    budget, overflow policy, balanced headings, parameterized templates.
    (typography-numbers §15, §16, §22, §27, §35)
13. **It fits the device.** Bars pinned to edges, play view fills the
    rest, safe areas, platform touch size. (touch-responsive §1, §4, §21)
14. **It looks like this game.** State a direction first; a list of
    things to avoid is not a design. (slop-tells §1, visual-language §1)

## About the numbers

Every rule in `references/` cites its provenance: platform standards
(WCAG, XAG, Apple HIG, Steamworks, EU CPC), peer-reviewed empirical
studies, practitioner consensus, or `(tuning start)` / `(unverified)`
starting ranges to tune by playing. All URLs live in `sources.md`.
