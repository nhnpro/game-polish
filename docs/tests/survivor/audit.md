# Scrap Bastion — `game-polish` v2.1 Pressure Test Audit

Fresh mobile Survivor.io-style shooter survival game ([`index.html`](index.html)) built from scratch to pressure-test `game-polish` v2.1's **auto-responsive multi-screen compaction** (`adaptive-responsive.md`), **real-feel tactile UI craft** (`tactile-ui-feel.md`), and expanded **Playwright behavioral evaluation suite** (`scripts/check_web_runtime.py` + `evals/behavioral/run_survivor_eval.py`).

---

## Step 1 — Declare Brief

- **Profile:** `ship`
- **Cases:** `ui/any-screen`, `ui/hud`, `ui/menus`, `ui/settings`, `ui/popup-dialog`, `ui/shop-purchase`, `ui/inventory-lists`, `ui/reward-claim`, `ui/level-result`, `components/button`, `components/bar-meter-timer`, `components/text-and-numbers`, `components/icon`, `components/panel-card`, `components/controls`, `moments/any-moment`, `moments/attack-ranged`, `moments/hit-landed`, `moments/take-damage`, `moments/death-respawn`, `moments/block-parry-charge-ability`, `moments/jump-land-dash`, `moments/pickup-currency-levelup`, `moments/purchase-build-open`, `moments/win-lose`, plus all `ship` cross-cutting checklists (`adaptive-layout`, `tactile-feel`, `no-overlap`, `colour`, `never-stuck`, `anti-slop`, `input-and-focus`, `responsive`, `motion-timing`, `accessibility`, `audio`).
- **Direction:** Sun-baked industrial scrapyard & riveted brass — machined dark steel plates (`#151c23` / `#24313d`) lit from a single top-left directional light, warm riveted brass primary CTA (`#f2b632`), emerald plasma XP/upgrade mint (`#4ee09c`), cobalt arc tech (`#4fa8ff`), crimson enemy telegraph/danger (`#f05a5a`). *Feel sentence:* Every tap feels like throwing a weighted toggle switch on a scavenged mech console, and every shot snaps with crunchy knockback while staying clear in dense swarms.
- **Targets:** Narrow phone (`320×568`), standard portrait phone (`390×844` + short browser chrome `390×664`), phone landscape (`844×390`), tablet portrait (`768×1024`), desktop (`1440×900`); touch + mouse + keyboard (`WASD`/Arrows, `Space` Dash, `Tab` focus, `Esc` pause/close).
- **Responsive plan:**
  - *Tier 1 (always visible):* Level, Energy, Gold, Chapter Hero, primary `Deploy` CTA; in combat: XP bar, wave timer, Pause, under-character HP, Dash button.
  - *Tier 2 (compacts at `<=360px` & short height):* Secondary nav labels (`Gear`, `Shop`, `Bounties`) collapse to icon-only at `<=360px` while primary `Deploy` keeps its label; secondary stat pills tighten.
  - *Tier 3 (morphs by posture/width):* Portrait bottom dock (`390×844`) morphs into a slim left vertical thumb rail (`56–64px` wide) at phone landscape (`844×390`) keeping hero/play height `>=75%`; Gear/Shop inspect opens as swipe-to-dismiss bottom sheets on portrait phones and 2-pane master-detail panels on tablet (`768px+`) & desktop (`1440px`).
- **Tactile feel:**
  - Layered top-left specular bevel + grounded elevation shadow on buttons and cards.
  - Physical button depress (`translateY` + bottom lip collapse) and spring rebound; subtle 3D magnetic card tilt + specular glint on pointer devices.
  - Continuous gliding spring pill across nav tabs (horizontal in portrait dock, vertical in landscape rail).
  - Rolling/popping gold wallet counter + localized spark bursts on buys/claims; physical horizontal micro-shake + clear shortfall/unlock reason on locked items and chapters.
  - Subtle ambient arena dust motes & character bob (honours `prefers-reduced-motion` and Settings toggles).
- **Per-screen primary actions & default focus:**
  - Hub Deploy: primary `Deploy`, back N/A; Gear: primary `Upgrade`; Shop: primary `Buy`; Bounties: primary `Claim`.
  - Combat Pause (`Esc`): primary & default focus `Resume`; Retreat confirm: destructive action requires confirm with safe default focus on `Keep fighting`.
  - Level-up 3-card draft: 360 ms carried-over input guard prevents accidental selection while steering/dashing.
- **Palette roles & contrast:**
  - `#f2f6fa` (`--ink`) on `#151c23` (`--bg`) and `#24313d` (`--panel`) — primary text
  - `#b7c6d5` (`--muted`) on `#24313d` (`--panel`) — secondary copy
  - `#1f1400` on `#f2b632` (`--brass`) — primary action & gold
  - `#072316` on `#4ee09c` (`--mint`) — upgrades, XP & ready bounties
  - `#121920` on `#f2f6fa` — notification count badge

---

## Step 3 — Audit Results

### Pre-Audit & Automated Verification

| Check | Command | Result |
|---|---|---|
| Static craft & slop scanner | `python3 scripts/check_static.py docs/tests/survivor/index.html --profile ship` | **10/10 PASS** (zero warnings) |
| WCAG 2.1 + APCA Lc contrast | `python3 scripts/check_contrast.py ...` (6 semantic pairs) | **6/6 PASS** (`WCAG >= 4.5:1`, `APCA |Lc| >= 60`) |
| 6-point adaptive & screen-budget matrix | `python3 scripts/check_web_runtime.py docs/tests/survivor/index.html --hero "#hero-stage"` | **6/6 PASS** (`320×568`, `390×844`, `844×390`, `768×1024`, `1440×900`, `1920×820` — `overflowX=False`, `overlaps=0`, `minFont=12px`, `tabShift=0px`, `errors=0`, wide `maxBtn=322px`) |
| End-to-end Playwright behavioral suite | `python3 evals/behavioral/run_survivor_eval.py` | **26/26 PASS** (adaptive compaction, landscape `83.8%` rail, 2-pane tablet/desktop, 62/38 wide landscape & 21:9 split `67.6%` Hero / `322px` CTA, 3-up Level-Up Skill Choice `<= 0.1px` rail drift with multi-color icons & zero pill soup, bottom sheet, gliding tab pill, 5-click double-tap buy guard, locked shake, stale-toast dismissal, live combat + Dash, safe Pause/Retreat focus) |

### Visual `[look]` Inspection (Captured WebP)

Inspected rendered WebP captures under [`shots/`](shots/):
- [`hub-320x568_narrow.webp`](shots/hub-320x568_narrow.webp) & [`hub-390x844_phone.webp`](shots/hub-390x844_phone.webp) — Stage-2 icon-only compaction preserves `Deploy` label, zero clipping of topbar focus ring, balanced portrait area budget.
- [`hub-844x390_landscape.webp`](shots/hub-844x390_landscape.webp) — Left vertical thumb rail, `83.8%` hero stage height, right-thumb `DEPLOY` CTA.
- [`hub-1440x900_desktop.webp`](shots/hub-1440x900_desktop.webp) & [`hub-1920x820_ultrawide.webp`](shots/hub-1920x820_ultrawide.webp) — 62/38 horizontal asymmetric split (`67.6%` Hero left, tight centered right command panel with `322 px` capped CTA, centered ergonomic ultrawide frame).
- [`hub-768x1024_tablet.webp`](shots/hub-768x1024_tablet.webp) & [`shop-desktop-2pane.webp`](shots/shop-desktop-2pane.webp) — 2-pane master-detail shop, equal-height stretched sibling cards, honest crate drop odds + real-currency equivalent, single primary CTA.
- [`skill-choice-390x844_phone.webp`](shots/skill-choice-390x844_phone.webp) & [`skill-choice-560x700_mid.webp`](shots/skill-choice-560x700_mid.webp) — Open-overlay golden `SKILL CHOICE` ribbon, live weapon/passive loadout slot bar, 3 equal side-by-side colour-coded game cards (green passive vs gold weapon), chunky multi-colour icons, pixel-locked recessed grey description wells (`0.1 px` drift), and aligned 5-star rank strips (`0 px` drift).
- [`gear-bottomsheet-390x844.webp`](shots/gear-bottomsheet-390x844.webp) — Clean portrait bottom sheet, single heading, zero stale toast covering CTA.
- [`combat-390x844.webp`](shots/combat-390x844.webp) & [`combat-844x390-landscape.webp`](shots/combat-844x390-landscape.webp) — Uncluttered top HUD, under-character HP bar, crisp radial Dash cooldown wipe, zero stale hub toast.

---

## Step 4 — Report

- **Profile & checklists run:** `ship` — `ui/any-screen`, `ui/hud`, `ui/menus`, `ui/settings`, `ui/popup-dialog`, `ui/shop-purchase`, `ui/inventory-lists`, `ui/reward-claim`, `ui/level-result`, all `components/*`, matched `moments/*`, and all applicable `cross-cutting/*` checklists (including v2.2 `screen-budget`).
- **Pre-audit scripts run:** `check_static.py` (`10/10 PASS`), `check_contrast.py` (`6/6 PASS`), `check_web_runtime.py` (`6/6 PASS`), `evals/behavioral/run_survivor_eval.py` (`26/26 PASS`).
- **Fixed during audit (10 concrete defects caught & eliminated):**
  1. **Input-switch layout shift (`tabShift = 1.3–4.1 px`):** Scoped `.anim` entrance to tab switches only (`tabShift = 0px` across all 6 viewports).
  2. **Sub-minimum typography (`10.2 px` / `11.7 px`):** Raised `.badge-dot` and landscape `.stat-pill` to `12 px` minimum everywhere.
  3. **Static craft regressions (`check_static.py` 8/10 → 10/10):** Replaced Unicode `✓` with drawn SVG and pure `#ffffff` badge background with `--ink` (`#f2f6fa`).
  4. **Stale toast bleeding over bottom sheet & into combat (`[look]`):** Added `clearToast()` on `setTab()`, `openModal()`, and `startCombat()`, anchored `#toast` to a dedicated top-centre lane, and added 2 permanent Playwright assertions.
  5. **Duplicate heading in mobile bottom sheet (`[look]`):** Omitted redundant `h3` when rendered inside `.dialog`.
  6. **Badge obscuring checkmark stroke & clipped Settings focus ring at `320 px` (`[look]`):** Repositioned `.badge-dot` and widened narrow `.topbar` padding to `12 px`.
  7. **Desktop/ultrawide Deploy vertical stack under-using horizontal ratio (`hero = 25.6–35.8%`, `maxBtn = 520 px`):** Redistributed `W/H > 1.25` into a 62/38 horizontal asymmetric split (`67.6%` Hero / `322 px` capped CTA) and tightened the right command card with `align-self: center` to remove hollow vertical void.
  8. **Level-Up Draft collapsing to ragged horizontal-flex SaaS pill soup at `<= 600 px` (`[look]` user review):** Replaced the SaaS dialog box + rarity-pill flex rows with an authentic open-overlay Survivor.io `SKILL CHOICE` screen (gold ribbon, live loadout slot bar, 3 side-by-side colour-coded cards down to `350 px` portrait phones, chunky multi-colour SVG icons, identical-height recessed grey description wells with watermarks, and 5-star rank strips), plus equal-height stretched Shop/Gear sibling cards.
- **Not verified — needs a human look:**
  - Real-speaker balance & pitch-variation pleasantness of the Web Audio synthesized foley (`cross-cutting/audio`).
  - Physical one-handed thumb ergonomics, swipe-to-dismiss rubber-band feel, and haptic vibration pacing on an actual phone touchscreen (`cross-cutting/tactile-feel`, `cross-cutting/adaptive-layout`).
  - Full 60-second late-wave dense-swarm hit-stop suppression & Elite telegraph readability during real thumb play (`moments/hit-landed`, `moments/take-damage`).
- **Not applicable:** `cross-cutting/platform-cert` (web build, not Steam Deck / console), `ui/multiplayer-lobby` (offline single-player), `cross-cutting/localisation` full multi-language string tables (single-language pressure test; parameterised copy slots used where practical).
- **Skill feedback shipped back into `game-polish` (v2.2):**
  - Added [`references/screen-budget-proportion.md`](../../../references/screen-budget-proportion.md) (15 rules) and [`checklists/cross-cutting/screen-budget.md`](../../../checklists/cross-cutting/screen-budget.md) covering 100% screen-area budgets by archetype, 3-tier visual weight sizing, Fitts's Law CTA weighting, 4-band `W/H` aspect-ratio redistribution, wide-screen ceilings, 3-up game comparison topology down to `~350 px` phones, pixel-locked sibling card zones (`<= 2 px` X/Y rail drift), and authentic colour-coded game card craft (zero SaaS pill soup).
  - Updated [`references/layout-overlap.md`](../../../references/layout-overlap.md) (§12) to require dismissing active toasts on screen/tab/modal transitions.
  - Upgraded [`scripts/check_web_runtime.py`](../../../scripts/check_web_runtime.py) to sweep all 4 aspect-ratio bands (including `1920×820` `21:9` ultrawide) and report live `chromePct`, `heroPct`, and `maxBtnW`.
