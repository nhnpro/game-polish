# Game UI System Architecture & Multi-Screen Information Architecture

From-scratch Stage 0 rules for mapping a game's core loop into a minimal multi-screen system, strict Z-layer modal stack, clean navigation graph, reactive data binding, UI performance pooling, and red-dot / economy guidance before drawing a single wireframe.

## Contents

- §1 Derive every screen from the core play, session and meta loops
- §2 Enforce a 2-tap launch-to-play and lobby-to-meta click-depth budget
- §3 Enforce a strict 7-tier Z-layer stack and single-blocking modal priority queue
- §4 Guarantee zero unreachable screens, zero dead ends and unified Back-stack ownership
- §5 Unlock complex meta systems progressively (Hour-1 hub cap <= 5 tabs)
- §6 Separate UI views from gameplay and economy logic via unidirectional data binding
- §7 Pool burst UI elements, virtualize long lists (> 40 items) and avoid per-frame layout thrash
- §8 Govern red-dot notifications strictly and make every currency loop tap-to-source

## §1 Derive every screen from the core play, session and meta loops

**Rule:** Before designing Screen #1, map the game's core 30-second play loop (Play → Outcome → Reward → Upgrade → Play), session loop (Missions / Pass), and social/economy loop into the **smallest viable screen inventory**, cutting any screen whose job can live as a lightweight sheet, overlay or tab on an existing screen.

**Why:** Designing screens one by one without a loop map breeds bloated nested menus, duplicated settings/inventory views, and orphaned screens that players never visit.

**Check:** Review `ui_architecture.md` or `screen_flow.json`: every declared screen maps explicitly to one step of the core, session, or meta loop (`[value]`).

**Wrong → Right:** Building 14 separate full-screen menus for stats, talents, skills, gear, runes and codex before testing the core loop → mapping the core loop into 5 essential screens (Lobby, Play HUD, Post-Match, Loadout/Upgrade, Shop) and folding sub-views into clean tabs.

**Source:** https://www.gamedeveloper.com/design/user-interface-design-in-video-games ; https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction

## §2 Enforce a 2-tap launch-to-play and lobby-to-meta click-depth budget

**Rule:** Keep the shortest path from Launch / Title screen to active Core Gameplay within **2 taps or fewer** (`launch -> play <= 2`), and keep every high-frequency meta action (Equip, Upgrade, Claim Mission, Start Match) within **2 taps** from the main hub.

**Why:** Every extra screen transition between launching a game and playing multiplies first-session drop-off and turns routine between-match chores into friction.

**Check:** Run `scripts/check_flow_graph.py` over `screen_flow.json` and confirm `launchToPlayDepth <= 2` (`[value]`).

**Wrong → Right:** Title → Mode Select → Region Select → Difficulty Select → Loadout Check → Confirm → Play (6 clicks) → Title/Lobby with remembered mode & loadout + one prominent Play CTA (1–2 clicks).

**Source:** https://www.nngroup.com/articles/visual-hierarchy-ux-definition/ ; https://www.tiffanysmart.com/work/marvel-snap

## §3 Enforce a strict 7-tier Z-layer stack and single-blocking modal priority queue

**Rule:** Organize every visual layer into one explicit Z-order contract — `L0` Gameplay World, `L1` Live HUD, `L2` Fullscreen Hub/Menu, `L3` Sub-Sheet/Inspector, `L4` Blocking Modal/Confirm, `L5` Transient Toast/Banner, `L6` Critical System Alert (Disconnect/Maintenance) — and allow **at most one `L4` blocking modal on screen at a time**, queuing sequential rewards or prompts cleanly instead of piling popups over popups.

**Why:** Unmanaged Z-indices produce infamous game bugs: reward popups colliding with level-up modals, tooltips hidden behind dialog backdrops, or gameplay clicks leaking through active overlays.

**Check:** Inspect `screen_flow.json` (`modalQueuePolicy.maxSimultaneousBlocking == 1`, valid `L0–L6` layer on every screen) and trigger two simultaneous rewards/alerts in runtime (`[value]`).

**Wrong → Right:** Firing Daily Login, Season Unlock, Offer Popup and Tutorial simultaneously on top of each other → routing all `L4` dialogs through one priority modal queue with strict input lock on lower layers.

**Source:** https://m3.material.io/components/dialogs/guidelines ; https://www.gamedeveloper.com/design/user-interface-design-in-video-games

## §4 Guarantee zero unreachable screens, zero dead ends and unified Back-stack ownership

**Rule:** Route every screen push, overlay dismiss, and hardware/keyboard `Back` / `Escape` input through one central **Screen Stack controller**; require every screen to be reachable from Launch, require every non-launch screen to declare an explicit exit or `backTarget`, and guard every destructive transition (Delete, Retreat, Spend Premium) behind a `confirm` modal or undo path.

**Why:** Scattered screen toggles leave players trapped in sub-menus, break controller B / Android Back expectations, and allow accidental irreversible losses.

**Check:** Run `scripts/check_flow_graph.py` on `screen_flow.json` and verify `0` unreachable screens, `0` dead ends, and `100%` guarded destructive edges (`[value]`).

**Wrong → Right:** Each popup toggling its own visibility boolean independently so `Escape` closes the wrong layer or leaves a dim backdrop stuck → one central Screen Stack + Back router verified by flow-graph checks.

**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/108 ; https://developer.apple.com/design/human-interface-guidelines/navigation-and-search

## §5 Unlock complex meta systems progressively (Hour-1 hub cap <= 5 tabs)

**Rule:** Cap the Hour-1 / Day-1 hub navigation to **at most 5 primary tabs or entry points** (`unlockStage == 0`), revealing advanced meta systems (Guilds, Ranked Leagues, Crafting, Events, Cosmetics) progressively as the player completes early milestones rather than dumping 12 locked padlock icons on the first lobby.

**Why:** Cognitive overload in the first 10 minutes causes players to bounce before mastering the core loop; progressive disclosure keeps the first session clean and turns each unlocked feature into an exciting milestone.

**Check:** Audit `screen_flow.json` via `scripts/check_flow_graph.py` (`day1HubTabs <= 5`) and inspect the Hour-1 lobby state (`[value]`).

**Wrong → Right:** Showing 11 red-dotted locked tabs on Minute 1 (`Guilds Lv15`, `Arena Lv20`, `Pets Lv25`) → starting with 3–4 clean core destinations and unlocking meta tabs on milestone beats.

**Source:** https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction ; https://www.nngroup.com/articles/progressive-disclosure/

## §6 Separate UI views from gameplay and economy logic via unidirectional data binding

**Rule:** Keep gameplay rules, inventory mutations and currency balances inside an engine/domain state store that emits discrete change events (`onCurrencyChanged`, `onHpChanged`, `onLoadoutUpdated`); UI widgets subscribe to immutable snapshots and dispatch user intents back to the store — never mutate game rules directly inside button handlers or poll every entity every frame.

**Why:** Tightly coupled UI scripts cause desynced counters, duplicated purchase bugs, broken state after reconnects, and brittle code that breaks whenever layouts change.

**Check:** Inspect UI screen scripts: state mutations flow through one store/controller layer, and widgets update reactively from state snapshots (`[value]`).

**Wrong → Right:** Buy button directly subtracting `player.gold -= 200` and manually updating three different HUD text elements → button dispatches `purchaseItem(id)` to the store, which validates, deducts once, and emits one state update that refreshes all bound views.

**Source:** https://uipeeps.com/resources/game-ui-style-guide-template ; https://gameprogrammingpatterns.com/observer.html

## §7 Pool burst UI elements, virtualize long lists (> 40 items) and avoid per-frame layout thrash

**Rule:** Pre-allocate and recycle object pools for high-frequency transient UI (floating damage numbers, hit markers, reward sparks, flying currency tokens); virtualize or paginate scrolling inventories, leaderboards and card grids exceeding **40 items** (tuning start); and drive continuous HUD/card motion exclusively via transform/opacity properties rather than triggering per-frame layout reflows.

**Why:** Instantiating and destroying dozens of UI nodes per second during combat causes garbage-collection frame spikes, and mounting 500 inventory cards at once stalls mobile opening transitions.

**Check:** Inspect burst-UI spawners for pooling, check large grids for virtualization/recycling, and run runtime motion telemetry verifying smooth frame budgets (`[value]`).

**Wrong → Right:** Spawning and destroying 40 new damage labels every second while mounting all 300 collection cards in one scroll view → pooled 24-label ring buffer + virtualized 4-column viewport window.

**Source:** https://gameprogrammingpatterns.com/object-pool.html ; https://web.dev/articles/cls

## §8 Govern red-dot notifications strictly and make every currency loop tap-to-source

**Rule:** Reserve high-urgency **red/gold notification dots with counts** strictly for immediately actionable free rewards, ready upgrades or completed missions, bubbling counts cleanly to the parent nav tab and clearing them the instant the action completes; use softer `NEW` flags (cleared on first view) for optional shop promos, never phantom un-clearable dots; and let players tap any currency pill or shortfall badge to see where that resource is earned or acquired honestly.

**Why:** Phantom red dots that only exist to nag players into paid offers destroy trust and train players to ignore every notification; tap-to-source removes confusion about how progression currencies connect.

**Check:** Trigger claimable rewards, viewed promos, and an unaffordable upgrade: actionable dots clear immediately on claim, promo flags clear on view, and currency shortfalls explain the earn path (`[value]`).

**Wrong → Right:** Permanent red dot on the Shop tab that never clears until the player buys a paid bundle → red count dots only for free claims/ready upgrades, cleared instantly, plus tap-to-source tooltips on every currency pill.

**Source:** https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction ; https://www.nngroup.com/articles/indicators-validations-notifications/
