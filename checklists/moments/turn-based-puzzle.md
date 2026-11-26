# Turn-based action, tile match and puzzle

Use when: the player plays a card, moves a piece, matches tiles or solves a puzzle.

Also run: any-moment. Items are in time order.

- [ ] [value] Picking up a card or piece lifts it and highlights the valid targets. (moments-reward §14)
- [ ] [value] Committing the move lands with a small overshoot and settle, plus a sound. (moments-reward §15)
- [ ] [value] Effects resolve one at a time, in an order the player can follow. (moments-reward §16)
- [ ] [value] A tile match clears in a staggered sequence and the fall settles with a small bounce. (moments-reward §17)
- [ ] [value] Each cascade step escalates: higher pitch, bigger pop, a new layer at milestones. (moments-reward §18)
- [ ] [value] Input during resolution is buffered or the animation can be sped up; opponent turns can be fast-forwarded. (moments-reward §19)
- [ ] [value] Solving a puzzle locks the pieces, sends a ripple, and makes the world react. (moments-reward §20)
- [ ] [value] An invalid move gets a small shake and a dull sound, and the piece returns; nothing is lost. (moments-reward §21)
- [ ] [value] Losing the level is signalled clearly but softly, with the way back first. (moments-reward §22)
- [ ] [value] The state of the board is readable at every moment; effects never hide pieces. (game-feel §7)
- [ ] [value] The profile is information-first: clarity of what happened outranks impact. (game-feel §24)
- [ ] [value] Pitch rises one step per chain link, with a cap. (game-feel §17)
- [ ] [value] Every move responds on the next tick. (game-feel §1)
- [ ] [value] No resolution sequence longer than about 1 s is unskippable (tuning start). (game-feel §8)

## Hold back when
- The player is thinking: no idle animation or sound that nags.
- Resolution chains are long: speed up automatically after the first few steps.

## Player toggles
- Animation speed, or skip animations.
- Flash intensity (cascades).
- Haptics.
