# Purchase, upgrade, build, chest, door and checkpoint

Use when: the player spends, places, opens or saves.

Also run: any-moment, and shop-purchase for the screen. Skip the sections the game does not have and mark them not applicable.

- [ ] [value] Affordability is shown before the press, and the price updates after it. (moments-reward §23)
- [ ] [value] The buy press has its own sound, and the currency visibly drains from the counter. (moments-reward §24)
- [ ] [value] The bought or upgraded item reacts, and the reaction scales with rarity. (moments-reward §25)
- [ ] [value] Building shows a ghost preview that signals valid and invalid placement by more than colour. (moments-reward §26)
- [ ] [value] Placement lands with a thunk, and neighbouring pieces react. (moments-reward §27)
- [ ] [value] Rapid placement uses lighter feedback per piece, with a stronger beat on completion. (moments-reward §28)
- [ ] [value] A chest shows a prompt and a moment of anticipation before opening. (moments-reward §29)
- [ ] [value] The lid snaps open and the contents appear in a staggered sequence. (moments-reward §30)
- [ ] [value] The chest sequence is shorter on repeat. (moments-reward §31)
- [ ] [value] A door opens with a sound sequence, and a remote door gets a camera cue. (moments-reward §32)
- [ ] [value] A checkpoint has an activation effect and a persistent "active" state. (moments-reward §33)
- [ ] [value] The save notice does not block play. (moments-reward §34)
- [ ] [value] A failed purchase says what is missing. (mobile-patterns §19)
- [ ] [value] The item is granted before its animation plays. (mobile-patterns §21)
- [ ] [value] Any press skips the reveal. (motion-feedback §22)

## Hold back when
- The action is repeated in bulk (buying ten upgrades, placing a wall): per-item feedback shrinks to a tick.
- The chest or reveal has been seen before: shorten it.

## Player toggles
- Flash intensity (reveals).
- Haptics.
- Reduced motion.
