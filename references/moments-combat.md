# Combat moments — feedback layers

One rule per feedback layer for each combat moment, in firing order (input → anticipation → action → impact → aftermath). Frame counts assume 60 fps (1 f = 16.7 ms).
Numbers marked "(tuning start, unverified)" have no located source: start there and tune. Principles behind the layers are in game-feel; bar and counter animation is in motion-feedback; option details are in accessibility.

## Contents

- §1 Melee attack — first-frame response and startup
- §2 Melee attack — whoosh and swing trail
- §3 Melee attack — lunge
- §4 Melee attack — generous hitbox
- §5 Melee attack — recovery and input buffer
- §6 Hit landed — hit-stop
- §7 Hit landed — victim shake during the stop
- §8 Hit landed — hit flash and hurt pose
- §9 Hit landed — knockback
- §10 Hit landed — impact particles
- §11 Hit landed — impact sound
- §12 Hit landed — camera shake
- §13 Hit landed — camera punch-in and rumble
- §14 Hit landed — damage number
- §15 Hit landed — front-load multi-hit attacks
- §16 Critical hit — add a layer, not just size
- §17 Critical hit — frequency guard
- §18 Miss — full swing, no impact layers
- §19 Miss — a rolled miss is never silent
- §20 Ranged shot — muzzle flash and recoil
- §21 Ranged shot — camera kick
- §22 Ranged shot — projectile readability
- §23 Ranged shot — fire, empty and reload sounds
- §24 Ranged shot — impact and remains
- §25 Player takes damage — hit-stop, hurt pose and knockback
- §26 Player takes damage — invulnerability and blink
- §27 Player takes damage — edge vignette and direction indicator
- §28 Player takes damage — shake, rumble and sound
- §29 Player takes damage — health-bar ghost segment
- §30 Low health — calm persistent cue
- §31 Low health — exit cue and hidden mercy
- §32 Death — freeze, burst and sting
- §33 Death — fast retry
- §34 Respawn — spawn-in, protection and live input
- §35 Enemy death — killing-blow freeze, flash and pop
- §36 Enemy death — remains and drops
- §37 Enemy death — scale with enemy size
- §38 Block — reduced impact with its own signature
- §39 Parry — learnable window, top-tier payoff
- §40 Guard break — the opposite sting
- §41 Charge — start cue, rising progress and stage marks
- §42 Charge — release scales with charge level
- §43 Ability cast — anticipation and release
- §44 Ability cast — exact area, quiet aftermath
- §45 Cooldown ready — progress, ready cue and denied press

## §1 Melee attack — first-frame response and startup
**Rule:** Change the attacker's pose or play a sound on tick 1 of a player attack even if the hitbox comes later, and keep player startup short: light 2–6 f (tuning start, unverified), heavy 10–25 f (tuning start, unverified).
**Why:** Tells the player the press was received. A swing that begins with idle-like frames feels like input lag even when the hit timing is correct.
**Check:** The attack state sets a new pose or fires a sound in the same tick it is entered; startup frame counts are named constants. On screen: record at a high frame rate and confirm the first change is on the frame after the press.
**Wrong → Right:** The swing sound and first pose change arrive at the end of the wind-up → pose change and whoosh on tick 1; Dark Souls 3 measured 60–100 ms from press to response.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; https://www.gamedeveloper.com/programming/programming-responsiveness ; startup frame counts (unverified)

## §2 Melee attack — whoosh and swing trail
**Rule:** Play a pitch-varied whoosh at swing start and draw a smear or arc along the weapon path for the active frames plus a 2–4 f fade (tuning start, unverified).
**Why:** Shows where and when the attack is dangerous. Active frames last only 2–4 f, too short to see without a trail, and the whoosh confirms the input even when nothing is hit.
**Check:** The swing triggers a varied-sound call at start, and a trail effect is tied to the active-frame window with a fade after it. On screen: pause mid-swing and the arc shows the reach of the attack.
**Wrong → Right:** A silent 2–4 f weapon motion with no trail, invisible at normal speed → whoosh on the first frame and an arc that covers the active frames and fades over 2–4 f (tuning start, unverified); Dark Souls 3 treats the weapon arc as the attack signal.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; fade length (unverified)

## §3 Melee attack — lunge
**Rule:** Add a small forward impulse toward the target or aim direction on each swing, about 0.25–1 body width (tuning start, unverified).
**Why:** Shows commitment and weight, and closes the small gap that would otherwise make a swing miss a target that looked in reach.
**Check:** The attack applies a forward velocity or displacement with a named distance. On screen: the attacker visibly steps into the swing and does not slide past the target.
**Wrong → Right:** The character swings while rooted and whiffs an enemy just out of reach → a step-in of 0.25–1 body width (tuning start, unverified); God of War treats even the start of the axe recall as "weighty, like a mini-attack".
**Source:** https://www.gamedeveloper.com/design/recalling-the-leviathan-axe ; lunge distance (unverified)

## §4 Melee attack — generous hitbox
**Rule:** Make the player's attack hitbox larger than the drawn weapon.
**Why:** Makes a swing that looked like it connected actually connect; a hitbox traced to the blade misses targets the player believes they touched. Contested: generous shapes cost some visual honesty, so apply this to the player's offence only and keep threats to the player exact (game-feel §12).
**Check:** Draw the debug hitbox during active frames; it extends past the weapon art. On screen: a swing whose tip visibly grazes the enemy registers as a hit.
**Wrong → Right:** Hitbox equal to the blade's outline → hitbox extending past the weapon; Dark Souls 3 attack hitboxes are often several times the size of the weapon or limb.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/

## §5 Melee attack — recovery and input buffer
**Rule:** Make recovery longer than startup, buffer the next attack or dodge input through it for about 100–200 ms (tuning start, unverified), and allow a cancel into dodge or the next combo step late in recovery.
**Why:** Recovery shows the cost of attacking and is the opponent's punish window; the buffer makes the next action come out when the player asked for it rather than being dropped.
**Check:** Recovery frames exceed startup frames; an input pressed during recovery is stored and executed when it ends; a buffer constant exists and is non-zero. On screen: mashing attack produces a continuous combo with no dropped swings.
**Wrong → Right:** Inputs pressed during recovery are ignored, so every second press is lost → inputs buffered for 100–200 ms (tuning start, unverified); for enemies, Dark Souls 3 leaves a window of opportunity of at least 170 ms after the attack.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; buffer length and cancel timing (unverified)

## §6 Hit landed — hit-stop
**Rule:** Freeze attacker and victim for the same duration on contact, scaled by hit strength: light 2–4 f, medium 5–8 f, heavy 9–15 f, capped at about 20–30 f (all tuning starts, unverified).
**Why:** Transfers the weight of the blow and gives the eye time to register contact. Contested: fighting-game values are much longer (Smash Ultimate 15 f for a 15% hit; Capcom's illustrative light/medium/heavy 8/12/16 f) and are too long for games with many hits per second, so start at the low end.
**Check:** Freeze duration is computed from damage or weight with a global cap, applied equally to both parties, and inputs are buffered through it (game-feel §3, §4). On screen: a heavy hit holds visibly longer than a light one.
**Wrong → Right:** No freeze, or a fixed 15 f on every basic hit → scaled like Smash Melee's ⌊d/3+3⌋ f (a 15% hit = 8 f; cap 20 f), kept near 2–4 f (tuning start, unverified) for light hits.
**Source:** https://www.ssbwiki.com/Hitlag ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://game.capcom.com/cfn/sfv/column/131545?lang=en ; tier values (unverified)

## §7 Hit landed — victim shake during the stop
**Rule:** During hit-stop vibrate the victim's visual only, horizontally if grounded and vertically if airborne, with amplitude decaying over the freeze.
**Why:** Shows who took the blow and how hard; a motionless freeze reads as a stutter. Collision must stay put so follow-up hits land where the body is.
**Check:** The shake is a render offset, not a change to position or collider; amplitude decays to zero by the end of the freeze. On screen: the victim buzzes and settles while its hurtbox debug shape stays still.
**Wrong → Right:** The victim is frozen stiff, or its real position is jittered → render-only shake that starts large and shrinks, side-to-side on the ground and up-down in the air, as in Smash.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/

## §8 Hit landed — hit flash and hurt pose
**Rule:** On the contact frame turn the victim's sprite solid white for 1–3 f (tuning start, unverified) and switch it to a flinch pose, blending to the hurt pose over about 4 f.
**Why:** The flash is the unmistakable confirmation that the hit registered, and the pain reaction is the most obvious cue of damage. Keep the flash on the sprite, not the screen (game-feel §25).
**Check:** The hit handler sets a flash material or tint on the victim for a few frames and enters a hurt state in the same tick. On screen: with numbers hidden and audio muted, a viewer can still tell a hit from a miss.
**Wrong → Right:** The enemy's health number drops but its sprite does not change, or the whole screen flashes white → the victim alone flashes white for "a frame or two" and flinches on frame 1, blending to the hurt pose over 4 f as in Smash.
**Source:** https://arxiv.org/abs/2011.09201 ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation ; 1–3 f range (unverified)

## §9 Hit landed — knockback
**Rule:** Push the victim away from the attacker with an impulse scaled by damage and eased out; heavy hits travel about 1–3 body widths (tuning start, unverified).
**Why:** Shows the direction and strength of the hit and makes space after it. A victim that stays planted makes even a strong attack look weak.
**Check:** Knockback distance or velocity is a function of damage, direction is attacker-to-victim, and the motion decelerates. On screen: a light and a heavy hit push visibly different distances.
**Wrong → Right:** Every hit pushes the same fixed distance at constant speed, or none → "a few pixels" for light recoil-scale pushes and 1–3 body widths (tuning start, unverified) for heavy hits, decelerating to a stop.
**Source:** https://arxiv.org/abs/2011.09201 ; heavy-hit distance (unverified)

## §10 Hit landed — impact particles
**Rule:** Spawn an impact marker at the contact point with directional particles along the hit normal: about 5–20 particles (tuning start, unverified) living 150–400 ms (tuning start, unverified).
**Why:** Shows exactly where the hit connected and which way the force went. Particles at the victim's centre, or sprayed evenly in all directions, lose that information.
**Check:** Particles spawn at the contact position, their velocity follows the hit direction, and count and lifetime are bounded. On screen: the burst sits at the point of contact and does not cover the enemy's silhouette.
**Wrong → Right:** A long-lived radial burst at the victim's origin that hides the enemy → 5–20 particles (tuning start, unverified) at the contact point along the hit direction, gone in 150–400 ms (tuning start, unverified).
**Source:** https://arxiv.org/abs/2011.09201 ; particle count and lifetime (unverified)

## §11 Hit landed — impact sound
**Rule:** Play an impact sound made of a transient and a body on the contact frame, pitch-varied, with pitch and volume mapped to hit strength.
**Why:** Confirms contact for a player who is not looking at the target and separates a light hit from a heavy one by ear. An identical sample on every hit becomes painfully repetitive.
**Check:** The hit handler calls the varied-sound helper in the same tick as contact and passes strength; it is not fired from a later animation callback. On screen: with eyes closed a hit, a miss and a heavy hit sound different.
**Wrong → Right:** One fixed sample for every hit, triggered late → transient plus body with small random pitch shifts and pitch tied to strength (1 semitone = ×1.06).
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting

## §12 Hit landed — camera shake
**Rule:** Add trauma on contact by tier — light 0.1–0.2, medium 0.3–0.4, heavy 0.5–0.7 (all tuning starts, unverified) — so the resulting offset stays around 0.5–3% of the screen (tuning start, unverified), directed along the hit.
**Why:** Carries the force of the hit to the whole view so a heavy blow feels heavy. The same maximum shake on every hit leaves nothing for big moments and tires the eye.
**Check:** Hits call "add trauma" with a per-tier value on the shared shake system (game-feel §18) and pass a direction; the result is multiplied by the player's shake setting. On screen: light hits barely move the view and heavy hits clearly do.
**Wrong → Right:** Every hit sets shake to full → trauma 0.1–0.2 for light and 0.5–0.7 for heavy (tuning starts, unverified), squared by the trauma model so small hits stay subtle; Celeste shakes along the dash vector rather than at random.
**Source:** https://kidscancode.org/godot_recipes/4.x/2d/screen_shake/index.html ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://www.youtube.com/watch?v=AJdEqssNZ-U ; trauma values (unverified)

## §13 Hit landed — camera punch-in and rumble
**Rule:** On heavy hits only, punch the camera in 1–3% and ease back over 100–200 ms (tuning start, unverified), and send a rumble pulse of 50–150 ms (tuning start, unverified) whose strength follows the hit tier.
**Why:** Marks the hit as above normal and puts it in the player's hands. On every hit it becomes noise and breaks the budget.
**Check:** Punch-in is gated to the heavy tier; rumble strength and length come from tier presets and are multiplied by the haptic setting. On screen: only heavy hits zoom; rumble is never the only cue.
**Wrong → Right:** A zoom and a long strong rumble on every basic hit → punch-in on heavy hits only, and rumble from presets such as Celeste's Light/Medium/Strong × Short/Medium.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/110 ; punch-in and pulse values (unverified)

## §14 Hit landed — damage number
**Rule:** If the game shows damage numbers, pop each at the hit point with a scale overshoot of 1.2–1.5 settling to 1.0 (tuning start, unverified), then drift it up and fade it over 0.5–1.0 s (tuning start, unverified).
**Why:** Gives the exact amount for players who want it. It is a trailing layer: it must not replace the flash, reaction and sound, and it "works better in some games than others".
**Check:** Numbers spawn at the contact position, animate with overshoot, and are removed within about 1 s. On screen: hiding numbers leaves hits fully readable, and numbers never pile up over the enemy.
**Wrong → Right:** A number that appears and vanishes instantly as the only hit feedback → a number that pops at 1.2–1.5 scale, settles, rises and fades in 0.5–1.0 s (tuning starts, unverified), on top of flash, reaction and sound.
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation ; scale and timing values (unverified)

## §15 Hit landed — front-load multi-hit attacks
**Rule:** In a multi-hit attack give the first hits the strongest reaction and lighter feedback to the rest.
**Why:** The first contact tells the player the attack connected; repeating full-strength feedback on every sub-hit turns it into a blur and stretches hit-stop.
**Check:** Sub-hits of one attack use a decreasing or lower tier after the first. On screen: a multi-hit move reads as one strong connection followed by lighter beats.
**Wrong → Right:** All hits of a multi-hit super use identical maximum hit-stop and shake → the opening hits carry the strongest reaction, the approach Daniels credits in his SNK-versus-Capcom comparison.
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation

## §16 Critical hit — add a layer, not just size
**Rule:** Make a critical hit differ from a normal hit by at least one new layer — a distinct sound layer, an extra particle type, a number in a different colour or weight at 1.3–2× size (tuning start, unverified) — plus hit-stop ×1.5–2 (tuning start, unverified) and slightly more trauma.
**Why:** Tells the player this hit was special without reading the number. Scaling the same effects slightly is not noticed in a busy fight.
**Check:** The critical branch triggers something the normal branch does not, and its hit-stop still respects the global cap. On screen: with numbers hidden, a critical can be told from a normal hit.
**Wrong → Right:** A critical only shows a bigger number → normal = flash + spark + sound, critical = those plus a distinct sound layer and extra particles, with longer hit-stop; Smash gives sweetspots a larger hit-stop multiplier than sourspots and electric attacks ×1.5.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://www.ssbwiki.com/Hitlag ; multipliers and sizes (unverified)

## §17 Critical hit — frequency guard
**Rule:** If the critical chance can exceed about 30% (tuning start, unverified), demote critical feedback toward the normal tier.
**Why:** Feedback marks importance, and something that happens on a third of hits is not rare. Loud criticals at high frequency drown the fight in noise.
**Check:** Critical feedback tier is chosen with the build's critical rate in mind, or scales down as the rate rises. On screen: a high-critical build does not shake and flash constantly.
**Wrong → Right:** Top-tier feedback on criticals that land on most hits → at rates above about 30% (tuning start, unverified) criticals keep a distinct sound and number colour but drop the extra hit-stop and shake.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; threshold (unverified)

## §18 Miss — full swing, no impact layers
**Rule:** On a whiff play the complete swing animation and whoosh, and fire no hit-stop, no shake and no impact sound.
**Why:** The swing acknowledges the input; the absence of impact layers is the feedback that nothing was hit. The exposed recovery is the cost of missing.
**Check:** Hit-stop, shake and impact sound are triggered only from the contact event, never from the swing itself. On screen: a miss and a hit are clearly different with the same swing.
**Wrong → Right:** Shake and an impact thud fire at swing time whether or not anything was hit → whoosh and trail on every swing, impact layers only on contact, as Smash applies hit-stop only when an attack connects.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; whiff treatment (unverified)

## §19 Miss — a rolled miss is never silent
**Rule:** When an attack misses by dice roll (role-playing, tactics), show "Miss" or "Dodge" text, a sidestep animation on the target and a soft swish.
**Why:** Tells the player the attack was resolved and failed. A silent miss looks like a bug or a dropped input.
**Check:** The miss branch of attack resolution triggers text, a target animation and a sound. On screen: a missed attack is distinguishable from an attack that never happened.
**Wrong → Right:** The attack animation plays and nothing else changes → "Miss" text at the target, the target sidesteps, and a swish plays.
**Source:** No source located in the research; layer list is a tuning start (unverified)

## §20 Ranged shot — muzzle flash and recoil
**Rule:** On each shot show a bright muzzle flash for 1–3 f (tuning start, unverified) with slightly randomised shape or rotation, and push the weapon or shooter back a few pixels, returning with ease-out.
**Why:** Shows that the shot left the weapon, when, and with what force. A projectile that simply appears looks detached from the shooter.
**Check:** The fire handler spawns a flash with a lifetime of a few frames and applies a backward offset that eases to zero. On screen: each shot visibly kicks the weapon.
**Wrong → Right:** A bullet appears at the barrel with no change to the shooter → a 1–3 f flash (tuning start, unverified) and a recoil of "a few pixels" that snaps back.
**Source:** https://arxiv.org/abs/2011.09201 ; https://www.youtube.com/watch?v=AJdEqssNZ-U ; flash duration (unverified)

## §21 Ranged shot — camera kick
**Rule:** Kick the camera slightly opposite to the fire direction on each shot, adding only a small trauma of 0.05–0.15 (tuning start, unverified) for automatic fire.
**Why:** Carries recoil to the view so the weapon feels powerful. Too much on a fast-firing weapon makes aiming impossible.
**Check:** The fire handler passes the reversed aim direction to the shake system and uses a per-weapon trauma value; sustained fire does not saturate trauma. On screen: holding fire jitters the view slightly without losing the target.
**Wrong → Right:** Full random shake on every bullet of an automatic weapon → a small kick opposite to the shot with trauma 0.05–0.15 (tuning start, unverified).
**Source:** https://www.youtube.com/watch?v=AJdEqssNZ-U ; https://kidscancode.org/godot_recipes/4.x/2d/screen_shake/index.html ; trauma values (unverified)

## §22 Ranged shot — projectile readability
**Rule:** Draw projectiles bigger and brighter than realistic, make the tip the focal point with direction readable in a still frame (for example a blurred tail), and give fast or instant shots a tracer line that fades in 2–6 f (tuning start, unverified).
**Why:** Shows where the shot is and where it is going, for the player's own aim and for dodging enemy fire. Small realistic bullets are invisible at speed.
**Check:** Projectile art has a clear head and a trailing tail; instant shots draw a fading line; enemy projectiles use a reserved high-contrast colour (tuning start, unverified). On screen: pause on any frame and state each projectile's direction.
**Wrong → Right:** A tiny realistic dot with no trail, the same colour for player and enemy shots → an enlarged, bright projectile with a tail, enemy shots in their own colour, and a tracer that fades in 2–6 f (tuning start, unverified).
**Source:** https://www.youtube.com/watch?v=AJdEqssNZ-U ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; tracer fade and colour rule (unverified)

## §23 Ranged shot — fire, empty and reload sounds
**Rule:** Give each shot a bass-heavy transient plus tail with pitch variation, an empty weapon a dry click, and reload its own sequence of 2–3 beats (tuning start, unverified).
**Why:** The shot sound carries the weapon's power, the click tells the player why nothing fired, and the reload beats tell them when they can fire again.
**Check:** Fire uses the varied-sound helper; the empty and reload branches each have their own sounds. On screen: pressing fire on an empty weapon is audibly different from firing.
**Wrong → Right:** One identical thin sample per shot and silence when empty → transient plus tail with pitch variation, a dry click on empty, and a 2–3 beat (tuning start, unverified) reload sequence.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; https://www.youtube.com/watch?v=AJdEqssNZ-U ; layer details (unverified)

## §24 Ranged shot — impact and remains
**Rule:** On hitting a character run the hit-landed layers with shorter hit-stop than melee; on hitting a wall show a spark, a mark and a ricochet sound; leave casings or smoke behind.
**Why:** Shows where each shot ended and that it had an effect. Projectiles get less hit-stop because they land often and from a distance.
**Check:** Projectile hits use a reduced hit-stop value; the wall-hit branch spawns an effect, a mark and a sound; casings persist. On screen: a burst of fire leaves visible evidence on the wall and floor.
**Wrong → Right:** Bullets vanish silently on walls and freeze the game as long as a melee hit → wall spark, mark and ricochet; reduced hit-stop as Smash gives projectiles; shells that stay on the ground.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://www.youtube.com/watch?v=AJdEqssNZ-U ; https://arxiv.org/abs/2011.09201 ; wall-impact layers (unverified)

## §25 Player takes damage — hit-stop, hurt pose and knockback
**Rule:** When the player is hit, freeze for 4–10 f (tuning start, unverified), slightly longer than for dealing the same hit, flash the player sprite, switch to a hurt pose and knock the player away from the source.
**Why:** Makes the player notice they were hit and from where, and the knockback separates them from the threat. Contested: long freezes disrupt fast games, so cap this with the global hit-stop cap.
**Check:** The damage handler triggers freeze, flash, hurt state and a knockback directed source-to-player in one tick; inputs are buffered through the freeze. On screen: taking a hit is impossible to miss even in a crowd.
**Wrong → Right:** The health number drops while the character keeps running → a 4–10 f freeze (tuning start, unverified), sprite flash, hurt pose and a push away from the attacker.
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; freeze length (unverified)

## §26 Player takes damage — invulnerability and blink
**Rule:** Grant invulnerability after a hit for about 0.5–1.5 s (tuning start, unverified) and show it with a blink of at most 3 flashes per second if the sprite is large on screen, or with a steady translucency or outline.
**Why:** Shows the player they are briefly safe and prevents stacked hits that feel unfair. Contested: guidelines differ on what flash area is safe, so treat any fast blink larger than a character as regulated.
**Check:** An invulnerability timer exists; the blink rate constant is 3 Hz or less for large sprites, or the effect is non-flashing. On screen: the safe window is visible and its end is clear.
**Wrong → Right:** No invulnerability, so one enemy drains the health bar on contact, or a 30 Hz blink on a large character → a window like Terraria's default 0.67 s (up to about 2 s in Legacy of the Wizard) shown with a blink at or below 3 flashes per second.
**Source:** https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118 ; typical range (unverified)

## §27 Player takes damage — edge vignette and direction indicator
**Rule:** Pulse a red-tinted vignette at the screen edges for 150–300 ms (tuning start, unverified), never a full-screen saturated red flash, and when the source can be off-screen show an arc or arrow at the screen edge pointing to it that fades over 1–2 s (tuning start, unverified).
**Why:** Tells the player they were hurt and where the threat is while leaving the centre of the screen readable. A full-screen red flash hides the fight and breaks red-flash limits.
**Check:** The damage overlay is confined to the edges, is multiplied by the screen-flash setting, and a direction indicator is computed from the source position. On screen: after a hit from behind the player can turn toward the attacker without guessing.
**Wrong → Right:** The whole screen flashes saturated red on each hit → an edge-only tinted pulse of 150–300 ms (tuning start, unverified) plus an edge arrow toward the attacker fading over 1–2 s (tuning start, unverified).
**Source:** https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html ; durations and indicator (unverified)

## §28 Player takes damage — shake, rumble and sound
**Rule:** Add more trauma than for dealing damage, about 0.3–0.6 (tuning start, unverified), a stronger and longer rumble than for dealing damage, and a distinct hurt sound, with a brief low-pass duck of the music on heavy hits.
**Why:** Being hit matters more to the player than hitting, so it gets the stronger signal. If dealing and taking damage feel the same the player cannot tell which happened in a scramble.
**Check:** The take-damage handler uses its own trauma, rumble preset and sound, each above the dealing-damage equivalents and scaled by the player's settings. On screen: with eyes closed, taking a hit sounds different from landing one.
**Wrong → Right:** The same impact sound and shake for giving and receiving a hit → trauma 0.3–0.6 (tuning start, unverified), a stronger rumble and a dedicated hurt sound; Celeste shakes the view on hazards and death.
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; trauma and audio values (unverified)

## §29 Player takes damage — health-bar ghost segment
**Rule:** Drop the health bar to its new value instantly and leave a differently coloured ghost segment for the lost amount that holds about 0.3–0.6 s (tuning start, unverified) then drains over about 0.3–0.5 s (tuning start, unverified); jolt the bar on the hit.
**Why:** Shows how much that hit took, not just the new total. The lagging segment "makes big hits feel harder even though total damage is the same".
**Check:** The bar has two fills: current value (immediate) and a trailing value with hold and drain timers. On screen: after a big hit the lost chunk is visible for a moment before it drains.
**Wrong → Right:** The bar slides smoothly to the new value so the size of the hit cannot be read → instant drop with a trailing segment as in Street Fighter Alpha 3; Virtua Fighter shows the last hit and the whole combo in two shades.
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation ; hold and drain timings (unverified)

## §30 Low health — calm persistent cue
**Rule:** While health is low show a persistent vignette pulsing at no more than 1–2 Hz (tuning start, unverified), a heartbeat or low-pass filtered audio state, and a health bar that changes colour together with an icon or pulse.
**Why:** Keeps the danger in the player's awareness without them looking at the bar. A fast flash or a piercing looped beep punishes the player and breaks the 3-flashes-per-second limit; colour alone is missed by some players.
**Check:** A low-health threshold toggles a vignette with a pulse rate constant under 3 Hz, an audio state, and a bar change with a second non-colour cue. On screen: the state is obvious but the play area stays readable.
**Wrong → Right:** A full-screen red flash at high frequency with a looping alarm beep → an edge vignette pulsing at 1–2 Hz (tuning start, unverified), muffled audio with a heartbeat, and a bar that changes colour and shows an icon.
**Source:** https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/110 ; pulse rate and audio treatment (unverified)

## §31 Low health — exit cue and hidden mercy
**Rule:** Play a clear relief sound and remove the low-health cues the moment health rises above the threshold, and consider hidden mercy on the last sliver (extra effective health, last-hit protection).
**Why:** The exit cue tells the player they are safe again; without it they keep playing scared. Quiet mercy makes narrow escapes more common, which players remember as fair.
**Check:** Crossing the threshold upward triggers a sound and clears vignette and audio state in the same tick. On screen: healing visibly and audibly ends the danger state.
**Wrong → Right:** The vignette lingers after healing and no sound marks recovery → cues clear immediately with a relief sound; mercy follows Dead Cells' practice of quietly "cheating for the player".
**Source:** https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair ; exit cue and mercy mechanics (unverified)

## §32 Death — freeze, burst and sting
**Rule:** On the blow that kills the player, hold a freeze or slow-motion of 150–500 ms (tuning start, unverified), then break the character apart or ragdoll it with a shake and rumble, duck or cut the music and play a distinct death sound.
**Why:** Shows the player exactly what killed them and marks the end of the attempt. A character that simply disappears leaves the player unsure what happened.
**Check:** The death handler triggers freeze, a death visual, shake, rumble and audio change, all scaled by player settings. On screen: the cause of death is identifiable from the frozen frame.
**Wrong → Right:** The character vanishes and the level reloads → a 150–500 ms hold (tuning start, unverified), a burst, and a death sound; Celeste zeroes speed, shakes the level and plays a Light/Medium rumble.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://arxiv.org/abs/2011.09201 ; freeze length and audio treatment (unverified)

## §33 Death — fast retry
**Rule:** In games where death is frequent return the player to play in about 1 s (tuning start, unverified) with a fade or wipe, and never add a long unskippable screen after death.
**Why:** Death is already the punishment; waiting on top of it is a second one and makes players quit. Longer sequences are acceptable only when death is rare.
**Check:** Measure death-to-control time; any death screen accepts a skip. On screen: die repeatedly and confirm the wait never grows or blocks.
**Wrong → Right:** An unskippable multi-second "You Died" screen and reload on every death in a high-lethality game → a wipe and respawn in about 1 s (tuning start, unverified).
**Source:** https://arxiv.org/abs/2011.09201 ; retry time (unverified)

## §34 Respawn — spawn-in, protection and live input
**Rule:** On respawn play a spawn-in effect, grant invulnerability for about 1–2 s (tuning start, unverified), have the camera already in position, and accept and buffer input immediately.
**Why:** Shows where the player is and that they are safe for a moment. A respawn into immediate damage, or with dead input while the camera travels, feels like the game is cheating.
**Check:** Respawn sets an invulnerability timer, snaps the camera before control is given, and does not gate input on an animation. On screen: the player can move on the first frame they are visible.
**Wrong → Right:** The player reappears instantly beside an enemy, vulnerable, while the camera pans from the death spot → spawn effect, 1–2 s (tuning start, unverified) of protection, camera already placed, input live.
**Source:** https://arxiv.org/abs/2011.09201 ; respawn values (unverified)

## §35 Enemy death — killing-blow freeze, flash and pop
**Rule:** Give the killing blow the longest hit-stop of its tier, flash the enemy white, then burst, dissolve or ragdoll it along the hit direction with a death sound that is distinct from, and lower and heavier than, the hit sound.
**Why:** Tells the player the enemy is dead, not just hit, so they can turn to the next target. An enemy that plays the normal hit reaction and then vanishes leaves the kill unconfirmed.
**Check:** The kill branch uses a longer freeze than the hit branch (within the cap), a death visual with a direction, and its own sound. On screen: kills are distinguishable from hits by sight and by sound.
**Wrong → Right:** The enemy disappears on the frame its health reaches zero with the usual hit sound → top-of-tier freeze, white flash, a burst launched along the hit direction, and a heavier death sound.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://arxiv.org/abs/2011.09201 ; layer details (unverified)

## §36 Enemy death — remains and drops
**Rule:** Leave a corpse or debris, and make drops burst outward in an arc with a bounce, waiting 150–300 ms (tuning start, unverified) before any pickup magnet engages.
**Why:** Remains show the fight happened; the delay lets the player see what dropped before it is collected. Drops that are absorbed instantly are never noticed as a reward.
**Check:** The death handler spawns persistent remains and drops with an outward velocity and a magnet delay. On screen: after a fight the floor shows it, and drops are visible before they fly to the player.
**Wrong → Right:** Enemies leave nothing and loot is added silently to the inventory → corpses or debris persist and drops arc out, bounce and wait 150–300 ms (tuning start, unverified) before homing; Nijman gives enemies a 33% chance to explode harmlessly on death for variety.
**Source:** https://www.youtube.com/watch?v=AJdEqssNZ-U ; https://arxiv.org/abs/2011.09201 ; drop timing (unverified)

## §37 Enemy death — scale with enemy size
**Rule:** Scale death shake and effects with enemy size, give ordinary kills only a small kill-confirm marker or counter tick, and reserve the climactic tier (slow-motion, music change) for boss kills.
**Why:** Shows how important the kill was. If a basic enemy gets boss-level feedback, the boss kill cannot feel bigger.
**Check:** Death feedback parameters read the enemy's size or rank; slow-motion appears only in the boss branch. On screen: killing a small enemy, an elite and a boss feel like three different sizes of event.
**Wrong → Right:** Slow-motion and a full shake on every kill → small confirm for basic enemies, larger shake for large ones, slow-motion and a music change only for the boss.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; tier assignments (unverified)

## §38 Block — reduced impact with its own signature
**Rule:** On a blocked hit use shorter hit-stop than a clean hit, a distinct metallic clank with sparks, reduced knockback, and a chip and shake on the guard meter if one exists.
**Why:** Tells both sides the attack connected but was stopped. If a block looks and sounds like a clean hit the defender cannot tell whether their guard worked.
**Check:** The block branch has its own hit-stop multiplier below 1, its own sound and effect, and smaller knockback. On screen: a blocked hit and a clean hit are distinguishable with numbers hidden.
**Wrong → Right:** Blocked hits reuse the clean-hit sound, flash and freeze → shorter freeze, clank and sparks; Smash Ultimate multiplies hit-stop by 0.67 on shield.
**Source:** https://www.ssbwiki.com/Hitlag ; guard-meter feedback (unverified)

## §39 Parry — learnable window, top-tier payoff
**Rule:** Give a timed parry a clearly learnable window of about 6–12 f (tuning start, unverified) and top-tier feedback on success: a freeze of 8–15 f (tuning start, unverified) or brief slow-motion, a bright flash at the contact point, a unique high-pitched ring, strong rumble, camera punch-in, and the attacker staggering into a long punish window.
**Why:** Tells the player their timing was right and that it is now their turn. Contested: a long freeze suits a rare decisive event but disrupts fast games, so use slow-motion or the low end if parries are frequent; the attack signal must be readable or the window is unfair.
**Check:** The parry window is a named constant; success triggers layers the normal block does not; the attacker enters a stagger longer than its normal recovery. On screen: a successful parry is unmistakable and the opening it creates is usable.
**Wrong → Right:** A successful parry looks like a normal block and the attacker recovers immediately → ring, flash, an 8–15 f freeze (tuning start, unverified) and a long stagger, against an attack with at least 340 ms of signal plus active as in Dark Souls 3.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; window and freeze values (unverified)

## §40 Guard break — the opposite sting
**Rule:** When a guard breaks play a crunch sound, a flash and a long stagger on the defender, distinct from both block and parry.
**Why:** Tells the defender their guard is gone and they are open, and tells the attacker to follow up.
**Check:** The guard-break branch has its own sound, effect and stagger state. On screen: block, parry and guard break are three recognisably different events.
**Wrong → Right:** The guard meter empties with no cue and the next hit simply goes through → crunch, flash and a visible long stagger at the moment of the break.
**Source:** No source located in the research; layer list is a tuning start (unverified)

## §41 Charge — start cue, rising progress and stage marks
**Rule:** Give a cue on the press that starts a charge, then show progress with a growing glow or converging particles, a rising-pitch tone and increasing character shake, mark each charge level with a distinct flash and sound, and hold a steady pulsing cue at full charge.
**Why:** Tells the player the charge started, how far it is and when to release. Without stage marks the player releases early or holds long past full.
**Check:** Charge start triggers feedback in the same tick; a charge-ratio value drives glow, pitch and shake; each threshold fires a one-shot cue; full charge has a looping state. On screen: charge level can be read without a meter.
**Wrong → Right:** Holding the button shows nothing until release → immediate start cue, tone rising with charge, a flash and "ding" at each level, and a pulsing glow at full charge.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing ; layer details (unverified)

## §42 Charge — release scales with charge level
**Rule:** Scale every release layer with the charge level — hit-stop, trauma, recoil and the number of sound layers — and slow the player while charging.
**Why:** Shows the player what the wait bought. If a full charge releases like a tap the mechanic feels pointless; the slowed movement shows the weight being gathered.
**Check:** Release feedback parameters are functions of charge level and stay within the global caps; movement speed is reduced during charge. On screen: a tap, a half charge and a full charge release at three clearly different sizes.
**Wrong → Right:** Every release uses the same effect regardless of charge → uncharged = normal tier, full charge = heavy tier with longer hit-stop, more trauma, more recoil and an extra sound layer.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; movement slow (unverified)

## §43 Ability cast — anticipation and release
**Rule:** Precede each ability with anticipation (gathering particles, rising sound, a pose) whose length is proportional to its power, then release with a flash, shockwave, camera kick and bass hit sized to its importance.
**Why:** Anticipation tells everyone something big is coming and how big; the release marks the moment it takes effect. An ability that fires with no build-up looks the same as a basic attack.
**Check:** Each ability has a wind-up duration that grows with its power and a release effect assigned to a tier. On screen: abilities can be ranked by power from their build-up alone.
**Wrong → Right:** The most powerful ability appears instantly with the same small puff as the weakest → a longer gather and rising sound for the strong one, a short one for the weak one, and a release with shockwave and bass only on the strong one.
**Source:** https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; release layers (unverified)

## §44 Ability cast — exact area, quiet aftermath
**Rule:** Draw the area indicator at exactly the true hit area, keep routine abilities visually quiet and let only high-impact ones be loud, and make lingering embers or smoke fade without covering gameplay.
**Why:** The indicator tells players where it is safe to stand; a mismatch punishes them for trusting it. Lingering effects that cover the ground hide the next threat.
**Check:** Indicator size and damage area come from the same value; effect brightness and size follow the ability's gameplay impact; follow-through effects are short or drawn beneath characters. On screen: standing just outside the indicator is always safe and the area is readable right after the cast.
**Wrong → Right:** A decorative circle smaller than the real blast, and thick smoke that hides enemies afterwards → indicator edge equal to the damage edge, and thin fading embers below the characters.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; https://arxiv.org/abs/2011.09201

## §45 Cooldown ready — progress, ready cue and denied press
**Rule:** Show cooldown progress as a sweep or fill, mark readiness with an icon flash and scale pop of 1.1–1.2× over 150–250 ms (tuning start, unverified), a quiet chime and an in-world cue on the character, and answer a press during cooldown with a dull click and icon shake, buffering it if less than about 200 ms (tuning start, unverified) remains.
**Why:** Tells the player when the ability is back without watching the icon, and why a press did nothing. A silent denied press looks like a dropped input.
**Check:** The icon has a progress fill; the ready transition fires a one-shot cue on the icon and on the character; the denied branch has a sound and animation and a buffer threshold. On screen: readiness is noticeable while looking at the character, not the interface.
**Wrong → Right:** The icon silently switches from grey to coloured and presses during cooldown do nothing → radial sweep, a 1.1–1.2× pop (tuning start, unverified) with a chime and a glint on the character, and a click with icon shake on a denied press.
**Source:** https://arxiv.org/abs/2011.09201 ; ready-cue and buffer values (unverified)
