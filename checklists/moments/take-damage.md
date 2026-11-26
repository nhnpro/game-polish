# Player takes damage (and the telegraph before it)

Use when: an enemy attack can hit the player. Starts before the hit: an untelegraphed hit feels unfair however good the feedback is.

Also run: any-moment. Items are in time order.

- [ ] [look] The enemy attack has an anticipation pose readable in silhouette plus at least one other cue. (game-feel §14)
- [ ] [value] Signal plus active time is at least 340 ms unless damage is trivial, with a punish window of at least 170 ms (tuning start). (game-feel §13)
- [ ] [value] The danger indicator is drawn at exactly the area that deals damage. (game-feel §12)
- [ ] [value] The player's hurtbox is smaller than the sprite (about 60–80%) (tuning start). (game-feel §11)
- [ ] [value] On the hit the game freezes for 4–10 frames, longer than the player's own hit of the same tier (tuning start). (moments-combat §25)
- [ ] [value] The player sprite flashes, switches to a hurt pose and is knocked away from the source. (moments-combat §25)
- [ ] [value] Invulnerability follows for about 0.5–1.5 s, shown by a blink of at most 3 flashes per second or a steady translucency (tuning start). (moments-combat §26)
- [ ] [value] A red-tinted vignette pulses at the screen edges for 150–300 ms; there is no full-screen saturated red flash (tuning start). (moments-combat §27)
- [ ] [value] When the source can be off-screen, an arc or arrow at the screen edge points to it and fades over 1–2 s (tuning start). (moments-combat §27)
- [ ] [value] Trauma is higher than for dealing damage (about 0.3–0.6), with a stronger, longer rumble and a distinct hurt sound (tuning start). (moments-combat §28)
- [ ] [value] The health bar drops at once, leaves a ghost segment that holds 0.3–0.6 s then drains, and jolts on the hit (tuning start). (moments-combat §29)
- [ ] [value] At low health there is a calm persistent cue: a vignette pulsing at 1–2 Hz or slower, an audio state, and a bar that changes colour together with an icon (tuning start). (moments-combat §30)
- [ ] [value] Leaving low health plays a relief sound and removes the cues at once. (moments-combat §31)
- [ ] [value] Damage feedback does not hide the next threat. (game-feel §7)
- [ ] [value] Damage is never signalled by colour or shake alone. (game-feel §25)

## Hold back when
- Damage arrives as many small ticks: use the bar, a soft sound and a light vignette, and skip freeze and knockback.
- The low-health cue is persistent: it must be calm enough to play under for minutes.

## Player toggles
- Screen shake intensity.
- Flash and vignette intensity.
- Haptics.
- Directional damage indicator size or opacity.
