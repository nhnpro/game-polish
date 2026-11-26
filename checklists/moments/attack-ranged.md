# Ranged shot

Use when: the player or an enemy fires a projectile or hitscan weapon.

Also run: any-moment, and hit-landed for the impact on a character. Items are in time order.

- [ ] [value] A muzzle flash shows for 1–3 frames with slightly randomised shape or rotation (tuning start). (moments-combat §20)
- [ ] [value] The weapon or shooter is pushed back a few pixels and returns with ease-out. (moments-combat §20)
- [ ] [value] The camera kicks slightly opposite to the fire direction. (moments-combat §21)
- [ ] [value] Automatic fire adds only small trauma per shot (0.05–0.15) (tuning start). (moments-combat §21)
- [ ] [value] Each shot has a bass-heavy transient plus tail, pitch-varied. (moments-combat §23)
- [ ] [value] An empty weapon gives a dry click; reload has its own sequence of 2–3 beats (tuning start). (moments-combat §23)
- [ ] [value] Projectiles are drawn bigger and brighter than realistic, with direction readable in a still frame. (moments-combat §22)
- [ ] [value] Fast or instant shots draw a tracer that fades in 2–6 frames (tuning start). (moments-combat §22)
- [ ] [value] Impact on a character runs the hit-landed layers with shorter hit-stop than melee. (moments-combat §24)
- [ ] [value] Impact on a wall shows a spark, a mark and a ricochet sound. (moments-combat §24)
- [ ] [value] Casings or smoke are left behind. (moments-combat §24)
- [ ] [value] Enemy projectiles are drawn at exactly the size of the area that deals damage. (game-feel §12)
- [ ] [look] An enemy shot is telegraphed by a pose plus one other cue, and off-screen shooters have an indicator or sound. (game-feel §14)
- [ ] [value] Muzzle flash and tracers do not hide the target or incoming fire. (game-feel §7)

## Hold back when
- Fire rate is high: per-shot shake accumulates, so keep per-shot trauma small and let the trauma cap do the limiting.
- Many shooters are on screen: enemy shots get quieter feedback than the player's.

## Player toggles
- Screen shake and camera kick intensity.
- Muzzle flash intensity (repeated flashes: keep under 3 per second over a large area).
- Haptics.
