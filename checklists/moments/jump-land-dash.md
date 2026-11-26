# Jump, land, dash and dodge

Use when: the player character moves under direct control. Forgiveness is half of feel here.

Also run: any-moment. Items are in time order.

- [ ] [value] A jump is allowed for a short grace time after leaving the ground (start at 0.1 s). (moments-movement §1)
- [ ] [value] A jump pressed just before landing is stored and fires on the first grounded tick. (moments-movement §2)
- [ ] [value] On take-off the character stretches tall and thin, a dust puff appears at the feet and a jump sound plays, all on the same tick. (moments-movement §3)
- [ ] [value] Jump height is variable: upward speed is sustained only while jump is held. (moments-movement §4)
- [ ] [value] Gravity is halved near the apex while jump is held. (moments-movement §5)
- [ ] [value] Clipping a ceiling corner by a few pixels nudges the character past it. (moments-movement §6)
- [ ] [value] Fall speed is capped and falling is faster than rising (gravity multiplier about 1.5–2.5) (tuning start). (moments-movement §7)
- [ ] [value] The camera holds its vertical position during a jump and moves only on landing. (moments-movement §8)
- [ ] [value] Landing squashes the character wide and flat in proportion to fall speed, recovering in about 100–150 ms (tuning start). (moments-movement §9)
- [ ] [value] A hard landing emits dust, a landing sound and a light short rumble. (moments-movement §10)
- [ ] [value] Squash and stretch use opposite scaling on two axes, never a uniform scale pop. (game-feel §22)
- [ ] [value] The dash starts on the tick of the press with a freeze of about 3 frames. (moments-movement §11)
- [ ] [value] The dash is a short fixed burst well above run speed, with a short cooldown. (moments-movement §12)
- [ ] [value] Dodge invulnerability starts on frame 1 (tuning start). (moments-movement §13)
- [ ] [value] Dash start sends a strong short rumble, a brief shake along the dash vector, a ring at the origin and a whoosh. (moments-movement §14)
- [ ] [value] During the dash the character stretches along the travel direction and leaves 3–5 afterimages (tuning start). (moments-movement §15)
- [ ] [value] Speed higher than the dash's exit speed is kept after the dash. (moments-movement §16)
- [ ] [value] Dash availability shows on the character itself, with a small flash when restored. (moments-movement §17)
- [ ] [value] A perfect dodge, if rewarded, gets a brief slow-motion and a chime a normal dodge does not. (moments-movement §18)
- [ ] [value] The camera follows with a dead-zone window and looks ahead in the direction of travel. (game-feel §20)

## Hold back when
- The game is top-down or grid-based: jump rules do not apply; keep the input buffer and the first-tick response.
- Squash and stretch on a realistic character: reduce the amount, keep dust and sound.

## Player toggles
- Screen shake intensity (dash shake).
- Haptics.
- Assist options where the genre expects them: longer grace time, slower game speed.
