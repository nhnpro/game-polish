# Any gameplay moment (baseline)

Use when: always, for every player action or game event. Run this before the moment's own checklist.

Items are in priority order. Numbers marked as tuning starts in the reference are places to begin, not targets.

- [ ] [value] A one-line feel statement was written for this game, and the feedback profile fits the genre. (game-feel §24)
- [ ] [value] Every event is assigned one of 3–4 intensity tiers, and a higher tier adds a new layer instead of more of the same. (game-feel §6)
- [ ] [value] A visible or audible change starts on the next tick after the press, under 100 ms from input. (game-feel §1)
- [ ] [value] Layers are filled in order (actor pose, target reaction, local effect, audio, haptics, camera, time, interface) until the tier is satisfied. (game-feel §2)
- [ ] [value] Every impact layer starts on the contact frame; only interface layers may trail. (game-feel §2)
- [ ] [value] Every gameplay verb and event has a sound. (game-feel §15)
- [ ] [value] Any sound that can repeat more than about once a second is pitch-varied and picked from several samples. (game-feel §16)
- [ ] [value] No state change is linear or instant: responses ease out, anticipation eases in, pops overshoot. (game-feel §21)
- [ ] [value] Effects stay behind or around the player, enemy silhouettes, telegraphs and projectiles. (game-feel §7)
- [ ] [value] Control is never taken longer than the player committed to; freezes keep buffering input. (game-feel §8)
- [ ] [value] Each time-critical verb has a named, non-zero input buffer. (game-feel §9)
- [ ] [value] Each time-critical verb has a named, non-zero grace window. (game-feel §10)
- [ ] [value] Collision favours the player: smaller hurtbox, larger attack hitbox, pickup radius. (game-feel §11)
- [ ] [value] All camera shake runs through one decaying trauma value, applied as trauma squared or cubed. (game-feel §18)
- [ ] [value] Shake is an offset on a base camera, directed along the event, with little roll. (game-feel §19)
- [ ] [value] Full-screen effects, slow-motion and long freezes appear only in the top tier. (game-feel §6)
- [ ] [value] Actions leave a trace, and nearby objects react. (game-feel §23)
- [ ] [value] Shake, full-screen effects, camera motion and haptics are each multiplied by a player setting. (game-feel §25)

## Hold back when
- The event happens many times a second (automatic fire, crowds): use the lowest tier, or it turns into noise.
- A study of 3,018 players found that both no feedback and extreme feedback reduce player experience. More is not better.
- The genre is information-first (strategy, turn-based) or cozy: prefer clarity and softness over impact.

## Player toggles
- Screen shake intensity, 0–100%.
- Flash and full-screen effect intensity, 0–100%.
- Haptics on/off and intensity.
- Reduced motion.
