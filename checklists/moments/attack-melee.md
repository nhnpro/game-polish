# Melee attack (the swing)

Use when: the player or an enemy swings a weapon, punches or bites. For what happens on contact, run hit-landed.

Also run: any-moment. Items are in time order.

- [ ] [value] The attacker's pose changes or a sound plays on tick 1 of the press, even if the hitbox comes later (tuning start). (moments-combat §1)
- [ ] [value] Player startup is short: light attacks 2–6 frames, heavy 10–25 frames (tuning starts). (moments-combat §1)
- [ ] [value] A pitch-varied whoosh plays at swing start. (moments-combat §2)
- [ ] [value] A smear or arc is drawn along the weapon path for the active frames, with a 2–4 frame fade (tuning start). (moments-combat §2)
- [ ] [value] Each swing adds a small forward impulse, about 0.25–1 body width (tuning start). (moments-combat §3)
- [ ] [value] The player's hitbox is larger than the drawn weapon. (moments-combat §4)
- [ ] [value] Recovery is longer than startup. (moments-combat §5)
- [ ] [value] The next attack or dodge pressed during recovery is buffered for about 100–200 ms (tuning start). (moments-combat §5)
- [ ] [value] Late recovery can be cancelled into a dodge or the next combo step. (moments-combat §5)
- [ ] [value] A whiff plays the full swing and whoosh, with no hit-stop, no shake and no impact sound. (moments-combat §18)
- [ ] [value] A miss by dice roll shows "Miss" text, a sidestep on the target and a soft swish. (moments-combat §19)
- [ ] [look] An enemy's swing has an anticipation pose that reads in silhouette, plus one other cue. (game-feel §14)
- [ ] [value] An enemy's signal plus active time is at least 340 ms, with a punish window of at least 170 ms after (tuning start). (game-feel §13)
- [ ] [value] The swing arc and effects do not hide the target or other threats. (game-feel §7)

## Hold back when
- The attack is very fast and repeated: keep the trail and whoosh, drop the lunge.
- The game is turn-based: the swing is an animation to watch, so clarity of who hit whom matters more than responsiveness.

## Player toggles
- None specific to the swing; contact layers are covered in hit-landed.
