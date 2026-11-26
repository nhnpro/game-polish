# Pickup, currency, XP, level-up and combo

Use when: the player collects something or a counter rises.

Also run: any-moment, and reward-claim for the screen that follows. Items are in time order.

- [ ] [value] Pickups idle with a bob or glint and are pulled to the player inside a radius. (moments-reward §1)
- [ ] [value] Collecting plays a pop: a quick scale-up and vanish with a small burst. (moments-reward §2)
- [ ] [value] Each pickup in a chain plays a blip one pitch step higher (1 semitone is ×1.06), with a cap (tuning start). (moments-reward §3)
- [ ] [value] The counter reacts when the pickup arrives, not when it was collected. (moments-reward §4)
- [ ] [value] Currency bursts outward from the source first, then homes in on the counter. (moments-reward §5)
- [ ] [value] Arrivals are staggered, each with a tick that rises in pitch. (moments-reward §6)
- [ ] [value] XP counts up in a fixed short time and carries overflow into the next level. (moments-reward §7)
- [ ] [value] A level-up is climactic but never blocks control while the player is in danger. (moments-reward §8)
- [ ] [value] The level-up has a burst and a fanfare, with the reward shown on the beat. (moments-reward §9)
- [ ] [value] A level-up choice screen has an input guard, so the press that was fighting cannot pick an option. (moments-reward §10)
- [ ] [value] The combo counter pops on each step with rising pitch. (moments-reward §11)
- [ ] [value] The combo's timeout is visible, and milestones add a new layer. (moments-reward §12)
- [ ] [value] A combo break is mild: a soft sound and fade, not a punishment sting. (moments-reward §13)
- [ ] [value] Counters use fixed-width digits in a reserved slot, so they do not jitter while counting. (typography-numbers §1)
- [ ] [value] Repeated pickup sounds are rate-limited and varied. (game-feel §16)
- [ ] [value] Pickup effects do not hide threats. (game-feel §7)

## Hold back when
- Pickups arrive by the dozen: one blip per group and one counter pop, not one each.
- The pickup is routine (ammo, common coin): lowest tier. Save the fanfare for rare items.

## Player toggles
- Flash intensity (level-up burst).
- Haptics.
- Reduced motion replaces fly-to-counter with a counter highlight.
