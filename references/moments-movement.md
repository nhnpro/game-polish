# Movement moments — feedback layers

One rule per layer for jump-and-land and dash/dodge, in firing order. Frame counts assume 60 fps (1 f = 16.7 ms). Celeste values are from its released source at a 320x180 view; convert pixel values by ratio to your own view size.
Numbers marked "(tuning start, unverified)" have no located source: start there and tune. Principles are in game-feel.

## Contents

- §1 Jump — coyote time
- §2 Jump — input buffer
- §3 Jump — take-off stretch, dust and sound
- §4 Jump — variable height
- §5 Jump — reduced gravity at the apex
- §6 Jump — corner correction and wall leniency
- §7 Jump — fall speed cap and faster fall
- §8 Jump — camera holds vertical
- §9 Land — squash scaled by fall speed
- §10 Land — dust, thud and light rumble
- §11 Dash — instant start with a micro-freeze
- §12 Dash — short burst, short cooldown
- §13 Dodge — invulnerability from the first frame
- §14 Dash — start burst: rumble, directional shake, ring, whoosh
- §15 Dash — trail and stretch
- §16 Dash — momentum kindness
- §17 Dash — ready indicator on the character
- §18 Dodge — perfect-dodge bonus tier

## §1 Jump — coyote time
**Rule:** Allow a jump for a short grace time in seconds (not raw frames, so 30, 60 and 120 fps feel identical) after the character leaves the ground without jumping; start at 0.08–0.14 s (about 0.1 s / 6 f at 60 fps).
**Why:** Tells the player the game understood what they meant: they pressed jump at the edge they saw. Without it they fall off ledges they believe they jumped from, and frame-counted timers break on 120 Hz screens.
**Check:** A named grace-time constant in seconds exists and is non-zero; the jump condition tests "time since grounded ≤ grace", not "grounded", and clears on jump. Test: press jump 80 ms after walking off a ledge at 60 and 120 fps and the jump happens identically.
**Wrong → Right:** Jump allowed only while grounded, or counted in raw frames → Celeste's grace time of 0.1 s (6 f at 60 fps); Neon White uses 0.3 s.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html ; https://arxiv.org/abs/2011.09201 ; https://gamineai.com/blog/input-buffering-and-coyote-time-in-2d-a-godot-4-and-unity-friendly-timing-primer

## §2 Jump — input buffer
**Rule:** Store a jump press made just before landing in a frame-rate-independent timer (about 0.08–0.15 s, tuning start) and consume it immediately on the first grounded tick so it never double-fires.
**Why:** Tells the player an early press still counts. Without it, a press one frame before touchdown is dropped and the character lands and stands still; failing to clear the buffer on jump triggers unwanted double jumps.
**Check:** A named buffer-time constant in seconds exists and is non-zero; the press sets a timer that is cleared the instant the jump fires. Test: press jump 80 ms before landing and the jump happens once on landing.
**Wrong → Right:** The press is tested only on the frame it happens, or the buffer timer is never cleared → buffered and consumed on landing: Mario caches jump for 1–2 f, Braid for 0.23 s, Celeste for about 0.08 s (tuning start, practitioner).
**Source:** https://arxiv.org/abs/2011.09201 ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://gamineai.com/blog/input-buffering-and-coyote-time-in-2d-a-godot-4-and-unity-friendly-timing-primer

## §3 Jump — take-off stretch, dust and sound
**Rule:** On take-off stretch the character tall and thin, emit a small puff of dust at the feet and play a jump sound, all on the tick the jump starts.
**Why:** Shows the push off the ground and confirms the press at once. A rigid sprite that starts rising with no other change looks like it is being moved, not jumping.
**Check:** The jump handler sets a non-uniform scale (x below 1, y above 1), spawns particles at the feet and calls a sound in the same tick. On screen: the take-off frame is visibly stretched.
**Wrong → Right:** No scale change, no dust, no sound → Celeste: scale (0.6, 1.4) and 4 dust particles at the feet on take-off.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §4 Jump — variable height
**Rule:** Sustain upward speed only while jump is held, up to a maximum sustain time, and end the sustain on release.
**Why:** Lets the player choose jump height with the length of the press, which makes the character feel under their control. A fixed-height jump overshoots small gaps and feels stiff.
**Check:** A sustain-time constant exists; releasing jump during it cuts the rise. Test: a tap and a full hold produce clearly different heights.
**Wrong → Right:** Every press gives the same full jump → hold-to-sustain with Celeste's sustain time of 0.2 s, ended early on release.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §5 Jump — reduced gravity at the apex
**Rule:** Halve gravity near the top of the jump while jump is held and vertical speed is close to zero.
**Why:** Gives the player a moment of extra air control at the top to line up a landing. Without it the peak passes too fast to adjust.
**Check:** Gravity is multiplied by 0.5 when the absolute vertical speed is under a threshold and jump is held. On screen: the character hangs briefly at the top of a held jump.
**Wrong → Right:** Constant gravity throughout → Celeste halves gravity while |vertical speed| < 40 px/s at a 180 px tall view (about 0.22 view heights per second, derived) and jump is held.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html

## §6 Jump — corner correction and wall leniency
**Rule:** When the character clips a ceiling corner by a few pixels nudge it sideways past the corner, detect wall jumps from a few pixels away from the wall, and keep a moving platform's lift momentum available for a few frames after it stops.
**Why:** Tells the player a jump that looked like it cleared did clear. A pixel of overlap that kills all upward speed feels like hitting an invisible wall.
**Check:** Named constants exist for corner-correction distance and wall-jump detection distance and are non-zero. Test: jump with the head overlapping a ledge corner by a small amount and the character slides past.
**Wrong → Right:** Any ceiling overlap stops the jump and wall jumps need exact contact → Celeste nudges up to 4 px at 320x180 (about half a tile; 1.25% of view width, derived) and detects wall jumps from 3 px in code (its designer's article says 2 px, about a quarter tile).
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html

## §7 Jump — fall speed cap and faster fall
**Rule:** Cap fall speed, and make falling faster than rising with a fall-gravity multiplier of about 1.5–2.5 (tuning start, unverified).
**Why:** A capped fall keeps long drops readable and controllable; a faster fall makes the jump feel snappy instead of floaty.
**Check:** A maximum fall speed constant exists and velocity is clamped to it; gravity while falling is greater than while rising. On screen: long falls do not accelerate until the character is a blur.
**Wrong → Right:** Uncapped acceleration with the same gravity up and down → Celeste caps fall at 160 px/s against gravity of 900 px/s² at a 180 px tall view (about 0.89 view heights per second and 5 view heights per second squared, derived).
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; fall-gravity multiplier (unverified)

## §8 Jump — camera holds vertical
**Rule:** Hold the camera's vertical position during a jump and move it to the new height only when the character lands on a platform.
**Why:** Keeps the ground reference steady so the player can judge the landing. A camera that follows every hop makes the whole level bob.
**Check:** Vertical follow is gated on grounded state or a vertical window, not tied to the character's y every frame. On screen: repeated jumps on flat ground do not move the view vertically.
**Wrong → Right:** Camera y equals character y each frame → platform snapping: vertical position held until landing, then eased to the new platform.
**Source:** https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers

## §9 Land — squash scaled by fall speed
**Rule:** On landing squash the character wide and flat by an amount proportional to fall speed, then recover to normal scale in about 100–150 ms (tuning start, unverified).
**Why:** Shows how hard the landing was. The same squash for a small hop and a long fall, or none, removes the sense of weight.
**Check:** Landing sets a non-uniform scale (x above 1, y below 1) interpolated by fall speed and returns to (1, 1). On screen: a long fall flattens the character more than a hop.
**Wrong → Right:** A fixed uniform pop on every landing → Celeste lerps toward (1.6, 0.4) by fall speed.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; recovery time (unverified)

## §10 Land — dust, thud and light rumble
**Rule:** On a landing above a fall-speed threshold emit dust at the feet, play a landing sound and send a light short rumble.
**Why:** Marks the moment of ground contact so the player knows they can act again. Gating by fall speed keeps small hops quiet so the effect stays meaningful.
**Check:** The landing handler compares fall speed with a threshold before spawning dust and rumble; the sound uses variation. On screen: hard landings puff dust and small steps down do not.
**Wrong → Right:** No landing feedback, or full dust on every small step down → Celeste emits 8 dust particles when fall speed is at least half the maximum, with a Light/Short rumble.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §11 Dash — instant start with a micro-freeze
**Rule:** Start the dash on the tick of the press and open it with a freeze of about 3 f (0.05 s).
**Why:** The freeze is a tiny anticipation that marks the start and gives the player a moment to settle the direction. A longer wind-up makes the dash feel late.
**Check:** The dash state is entered in the tick of the press; a freeze constant near 0.05 s exists and inputs are read during it. On screen: the dash has a brief snap at the start and no visible delay.
**Wrong → Right:** A wind-up animation of several frames before any movement → Celeste's 0.05 s (3 f) freeze, then full speed.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §12 Dash — short burst, short cooldown
**Rule:** Make the dash a short fixed burst at a speed far above run speed, followed by a short cooldown.
**Why:** Tells the player the dash is a committed, discrete move with a clear start and end. A long or slow dash reads as a run-speed boost.
**Check:** Named constants exist for dash time, dash speed and cooldown; dash speed is well above run speed. On screen: the dash covers its distance in a fraction of a second.
**Wrong → Right:** A dash that lasts as long as the button is held at slightly above run speed → Celeste: 0.15 s dash at 240 px/s on a 320 px wide view (0.75 view widths per second, derived) with a 0.2 s cooldown.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §13 Dodge — invulnerability from the first frame
**Rule:** Start dodge invulnerability on frame 1 of the move; start dashes at 100–250 ms (tuning start, unverified) and rolls longer.
**Why:** Tells the player the dodge works when pressed on reaction. Invulnerability that starts late makes a correctly timed dodge still take damage.
**Check:** The invulnerability flag is set in the tick the dodge starts and its duration is a named constant. On screen: dodging into an attack on the frame it lands avoids it.
**Wrong → Right:** Invulnerability begins some frames into the roll animation → Dark Souls 3's medium roll is invulnerable for 433 ms from frame 1.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; dash range (unverified)

## §14 Dash — start burst: rumble, directional shake, ring, whoosh
**Rule:** On dash start send a strong short rumble, shake the camera along the dash vector briefly, emit a displacement ring at the origin with ease-out, and play a whoosh.
**Why:** Shows the direction and force of the dash and where it began. Random shake hides the direction; no burst makes the dash look like a teleport.
**Check:** The dash handler passes the dash direction to the shake system, spawns an origin effect and triggers rumble and sound in the start tick, each scaled by player settings. On screen: the view nudges along the dash line, not randomly.
**Wrong → Right:** The character changes position with no other change → Celeste: Strong/Medium rumble, directional shake along the dash vector for 0.2 s and a displacement burst with a quadratic ease-out.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §15 Dash — trail and stretch
**Rule:** During the dash stretch the character along the travel direction and leave 3–5 afterimages fading over 150–300 ms (tuning start, unverified); emit skid dust while sliding.
**Why:** Shows the path just travelled so the player can read distance and direction after a move too fast to follow.
**Check:** The dash spawns timed ghost sprites with a fade and sets a directional stretch; sliding spawns dust on an interval. On screen: a paused frame after a dash shows where it started.
**Wrong → Right:** The character is in one place, then another, with nothing between → 3–5 fading afterimages (tuning start, unverified) and a stretch along the dash; Celeste emits skid dust every 0.02 s when sliding.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; afterimage count, fade and stretch (unverified)

## §16 Dash — momentum kindness
**Rule:** Keep the pre-dash speed after the dash if it was higher than the dash's exit speed, and nudge the character around corners it clips during a dash.
**Why:** Tells the player a dash never makes them slower or snags on a pixel. Losing speed or stopping dead on a corner feels like a punishment for using the move.
**Check:** The dash end compares stored pre-dash speed with exit speed and keeps the larger; a dash corner-correction constant exists. On screen: dashing while already fast does not slow the character.
**Wrong → Right:** Dash always resets speed to a fixed exit value and stops on any corner overlap → Celeste preserves the higher pre-dash speed and applies a 4 px dash corner correction at 320x180.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §17 Dash — ready indicator on the character
**Rule:** Show dash availability on the character itself (a tint or colour change) and give a small flash when the dash is restored.
**Why:** Tells the player whether they can dash without looking away from the character. A press that does nothing because the dash was not back yet feels like a dropped input.
**Check:** The dash-available flag drives a visible property of the character and its restore triggers a one-shot cue. On screen: the character looks different with and without a dash.
**Wrong → Right:** Availability shown only on a corner icon, or not at all → the character's tint or hair colour changes while the dash is spent and flashes when it returns.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs (unverified)

## §18 Dodge — perfect-dodge bonus tier
**Rule:** If the game rewards dodging inside an attack's active window, mark it with a brief slow-motion and a chime that a normal dodge does not get.
**Why:** Tells the player their timing was exact and invites them to repeat it. With no distinct cue the player cannot learn the timing.
**Check:** A perfect-dodge branch exists and triggers layers the normal dodge does not, scaled by player settings and non-blocking. On screen: a perfect dodge is recognisable without a text prompt.
**Wrong → Right:** A perfect dodge looks identical to any dodge → a short slow-motion and a chime only when the dodge overlaps the attack's active frames (2–4 f in Dark Souls 3 enemy attacks).
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; bonus-tier layers (unverified)
