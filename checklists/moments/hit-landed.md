# Hit landed

Use when: an attack connects with a target. This is the core stack; an attack that only subtracts health fails every line.

Also run: any-moment. Items are in time order from the contact frame.

- [ ] [value] Attacker and victim freeze for the same duration on contact: light 2–4 frames, medium 5–8, heavy 9–15, capped at about 20–30 (tuning starts). (moments-combat §6)
- [ ] [value] Hit-stop pauses only the affected simulation; rendering, audio and input buffering keep running. (game-feel §4)
- [ ] [value] When several hits land together the longest freeze is used, not the sum. (game-feel §4)
- [ ] [value] During the freeze only the victim's drawn sprite shakes, with shrinking amplitude; its collision stays put. (moments-combat §7)
- [ ] [value] The victim flashes solid white for 1–3 frames on the contact frame and switches to a flinch pose (tuning start). (moments-combat §8)
- [ ] [value] The victim is pushed away from the attacker, scaled by damage and eased out. (moments-combat §9)
- [ ] [value] An impact marker with directional particles spawns at the contact point (about 5–20 particles, 150–400 ms) (tuning start). (moments-combat §10)
- [ ] [value] An impact sound with a transient and a body plays on the contact frame, pitch-varied, louder and lower for stronger hits. (moments-combat §11)
- [ ] [value] Trauma is added by tier (light 0.1–0.2, medium 0.3–0.4, heavy 0.5–0.7), keeping the offset around 0.5–3% of the screen, along the hit direction (tuning start). (moments-combat §12)
- [ ] [value] Only heavy hits punch the camera in (1–3%) and send a rumble pulse (50–150 ms) (tuning start). (moments-combat §13)
- [ ] [value] A damage number, if shown, pops at the hit point with overshoot, drifts up and fades over 0.5–1.0 s (tuning start). (moments-combat §14)
- [ ] [value] Consecutive damage numbers are offset so they do not pile on one spot. (layout-overlap §13)
- [ ] [value] In a multi-hit attack the first hits get the strongest reaction. (moments-combat §15)
- [ ] [value] A critical hit adds at least one new layer (distinct sound, extra particle type, different number style), not only a bigger number. (moments-combat §16)
- [ ] [value] If critical chance can exceed about 30%, critical feedback is demoted toward normal (tuning start). (moments-combat §17)
- [ ] [value] The target's health bar drops at once with a delayed ghost chunk. (hud §12)
- [ ] [value] The hit leaves a trace (mark, debris) and nearby objects react. (game-feel §23)
- [ ] [value] Hit effects do not cover the enemy's next telegraph. (game-feel §7)

## Hold back when
- Hits are frequent (crowds, automatic fire, projectiles): shorten or skip hit-stop and shake, keep flash and sound.
- Hit-stop on every hit of a fast combo: fighting games use long freezes because hits are rare and deliberate; in a high-hit-rate action game start from the light tier and keep heavy freezes for heavy hits.
- The hit is a tick of damage over time: flash and number only.

## Player toggles
- Screen shake intensity.
- Hit flash intensity (white flash is a flash: keep under 3 per second for large sprites).
- Haptics.
- Damage numbers on/off.
