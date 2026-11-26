# Death, respawn and enemy death

Use when: the player or an enemy dies.

Also run: any-moment. Items are in time order.

- [ ] [value] The blow that kills the player holds a freeze or slow-motion of 150–500 ms (tuning start). (moments-combat §32)
- [ ] [value] The character then breaks apart or ragdolls with shake and rumble; music ducks or cuts and a distinct death sound plays. (moments-combat §32)
- [ ] [value] Where death is frequent, the player is back in play in about 1 s, with no long unskippable screen (tuning start). (moments-combat §33)
- [ ] [value] Respawn plays a spawn-in effect and grants invulnerability for about 1–2 s (tuning start). (moments-combat §34)
- [ ] [value] On respawn the camera is already in position and input is accepted and buffered at once. (moments-combat §34)
- [ ] [value] An enemy's killing blow gets the longest hit-stop of its tier and a white flash. (moments-combat §35)
- [ ] [value] The enemy bursts, dissolves or ragdolls along the hit direction. (moments-combat §35)
- [ ] [value] The death sound is distinct from the hit sound: lower and heavier. (moments-combat §35)
- [ ] [value] A corpse or debris remains. (moments-combat §36)
- [ ] [value] Drops burst outward in an arc with a bounce, and wait 150–300 ms before any magnet engages (tuning start). (moments-combat §36)
- [ ] [value] Death effects scale with enemy size; ordinary kills get only a small confirm marker or counter tick. (moments-combat §37)
- [ ] [value] Slow-motion and music changes are reserved for boss kills. (moments-combat §37)
- [ ] [value] Death effects do not hide surviving enemies or their telegraphs. (game-feel §7)
- [ ] [value] The retry path never takes control away longer than about 1 s without a skip (tuning start). (game-feel §8)

## Hold back when
- Enemies die in crowds: a pop, a sound and a drop are enough; freezes would stall the game.
- Death is rare and meaningful (story games): a longer beat is fine, but it still needs a skip on repeat.

## Player toggles
- Screen shake intensity.
- Flash intensity.
- Haptics.
- Gore or dismemberment, where the game has it.
