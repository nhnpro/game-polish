# Stage 0 multi-screen architecture, navigation flow and HUD planes

Use when: always when creating a game UI/UX from scratch or adding new screens and meta flows.

- [ ] [value] Every screen in the inventory maps directly to the core play loop, session loop or meta loop with redundant menus cut before greyboxing. (game-ui-architecture §1)
- [ ] [value] Shortest navigation path from Launch to Core Gameplay is <= 2 taps, and primary meta actions stay within 2 taps of the hub. (game-ui-architecture §2)
- [ ] [value] Every screen declares one explicit Z-layer (L0–L6) with at most one L4 blocking modal active at a time via a priority modal queue. (game-ui-architecture §3)
- [ ] [value] Navigation flow graph (`screen_flow.json`) passes with zero unreachable screens, zero dead ends, unified Back-stack handling and confirm/undo guards on all destructive edges. (game-ui-architecture §4)
- [ ] [value] Hour-1 hub caps initial navigation to <= 5 primary tabs, unlocking advanced meta systems progressively across milestones. (game-ui-architecture §5)
- [ ] [value] UI views subscribe to state snapshots and dispatch intents to a domain store rather than mutating game or economy rules inside button handlers. (game-ui-architecture §6)
- [ ] [value] Burst combat/reward UI is object-pooled, lists exceeding 40 items (tuning start) are virtualized or paginated, and continuous motion avoids per-frame layout rebuilds. (game-ui-architecture §7)
- [ ] [value] Actionable red-dot badges strictly reflect claimable rewards or ready upgrades (clearing immediately), promo flags clear on view, and currency pills explain earn paths. (game-ui-architecture §8)
- [ ] [value] Every gameplay HUD cue is explicitly assigned to its optimal plane (Diegetic, Spatial, Meta or Non-Diegetic) based on task urgency and accessibility. (hud-planes-cognition §1)
- [ ] [look] High-frequency combat checks sit near the foveal action zone while calm strategic metrics sit in peripheral corners. (hud-planes-cognition §2)
- [ ] [look] Off-screen threats and objectives display compact directional edge pointers clamped strictly inside the screen safe area. (hud-planes-cognition §3)
- [ ] [look] Meta screen-edge status effects stay within the outer 10–15% perimeter (tuning start), leaving central sightlines clear and offering a reduced-motion toggle. (hud-planes-cognition §4)
- [ ] [look] Fresh-profile onboarding puts the player into an interactive core action within 10 seconds using spotlight/gesture signifiers instead of upfront text walls. (hud-planes-cognition §5)
- [ ] [value] Active combat HUD limits simultaneous high-urgency clusters to <= 4 (tuning start), moving detailed breakdowns to pause or toggle views. (hud-planes-cognition §6)
- [ ] [look] Mid-game mechanic unlocks teach in two in-board beats: a dimmed (~75% scrim, tuning start) single-line reveal with bold keyword accent followed by a surgical 3–5 cell cutout (tuning start) with animated pointer hand and non-overlapping caution card. (hud-planes-cognition §7)
- [ ] [look] Top-down and arena combat stacks Name, numeric HP, segmented ammo and carrier count directly above characters with a diegetic foot-ring telegraphing ultimate readiness and compact non-verbal emote bubbles. (hud-planes-cognition §8)
- [ ] [look] Ability screens pair glyph lists with live looping preview clips, hero HP bars segment into fixed numeric chunks (25 or 100 HP, convention), and team shooters offer an optional persistent ally-status strip alongside personal-footer scoreboards. (hud-planes-cognition §9)
- [ ] [look] Build-craft overlays and meta altars auto-populate contextual side-rail keyword glossary cards for focused choices, pair diegetic radial loadout budget meters with progressive adjacency grid discovery, and keep relevant spend currency visible inside every shop. (hud-planes-cognition §10)
