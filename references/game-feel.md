# Game feel — cross-cutting principles

Rules that apply to every gameplay event: response time, leniency, fairness, feedback budget, layering, camera, audio, hit-stop, motion and traces. Frame counts assume 60 fps (1 f = 16.7 ms).
Per-event feedback stacks live in moments-combat, moments-movement and moments-reward. Numbers marked "(tuning start, unverified)" are practitioner starting values with no located source: tune them, do not treat them as facts.

## Contents

- §1 Respond to input on the next tick
- §2 Layer feedback across channels on the contact frame
- §3 Hit-stop scales with strength and has a hard cap
- §4 Hit-stop pauses the simulation, not the game
- §5 Shake the victim's visual during hit-stop, never its collision
- §6 Give every event an intensity tier and keep a budget
- §7 Feedback never hides gameplay
- §8 Feedback never blocks input
- §9 Buffer early inputs
- §10 Grant grace windows for late inputs
- §11 Collision favours the player
- §12 Threat indicators match the true damage area
- §13 Telegraph every enemy attack with a reactable window
- §14 Telegraph on more than one channel
- §15 Every action has a sound, built in layers
- §16 Vary every repeated sound
- §17 Use pitch to carry information
- §18 Drive camera shake from one decaying trauma value
- §19 Shake is additive, directional and light on rotation
- §20 Camera follows with a window and looks ahead
- §21 Never animate linearly or instantly
- §22 Squash and stretch on acceleration changes
- §23 Leave traces and make the world react
- §24 Match intensity and channel to the genre
- §25 Ship intensity sliders and respect flash limits

## §1 Respond to input on the next tick
**Rule:** Start a visible or audible change on the next simulation tick after a press, and keep input-to-first-change under 100 ms; budget 3 frames of game-side latency at 60 fps, about 50 ms (derived).
**Why:** A response in 50–100 ms feels tight, over 100 ms is noticeable and about 200 ms feels sluggish; the player presses again and reads the game as broken. Measured cost: in a 30-player navigation study, score fell about 4.4% per 100 ms of added latency and rated experience fell from about 4 to 2.2 out of 5 between 25 and 375 ms; aiming tasks lose more (in a 12,000-player aim-trainer test, 15–24% more hits at 55 and 25 ms than at 85 ms). The only accepted exception is a lock the player knowingly committed to, such as an attack animation already playing.
**Check:** For every verb, log the tick of the input and the tick of the first visible change and confirm the gap is at most 3 frames (derived). Read the code for input read in one system and applied a frame later in another, a sound fired by an animation event at the end of the wind-up, or an eased movement start that hides the first 100 ms. On screen: record at a high frame rate and count frames from press to first change.
**Wrong → Right:** Attack animation opens with 6 idle-like frames and the swing sound fires at the end of the wind-up → pose change and sound on tick 1 with the hitbox later; Dark Souls 3 measured 60–100 ms from press to response.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; https://www.gamedeveloper.com/programming/programming-responsiveness ; https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games ; https://kirsturino.github.io/home/blog/gamefeel1.html ; https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper-draft.pdf ; https://developer.nvidia.com/blog/improving-player-performance-with-low-latency-as-evident-from-fps-aim-trainer-experiments/

## §2 Layer feedback across channels on the contact frame
**Rule:** For each event fill layers in this order and stop when its tier is satisfied — actor pose, target reaction, local effect (flash, particles, trail), audio, haptics, camera, time (hit-stop, slow-motion), interface — and start every impact layer on the contact frame; only interface layers may trail.
**Why:** With one channel only (a number changes) the event does not register; with audio late on an animation callback the hit feels detached from the swing. Haptics must always be accompanied by a visual and an audio cue, so no single channel may carry the event alone.
**Check:** Read each event handler: all impact layers are triggered in the same tick as the contact, not from a later animation callback. Then test by subtraction: mute audio and the event is still readable; hide effects and it is still audible; disable shake and rumble and nothing essential is lost.
**Wrong → Right:** A hit only lowers a number, and its sound fires from an animation callback several frames later → the God of War axe recall stack: animation, curved path, an attached sound whose pitch and volume follow the spin, 3 distinct rumbles (trigger, flight, catch) and a small camera shake.
**Source:** https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation ; https://www.gamedeveloper.com/design/recalling-the-leviathan-axe ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/110

## §3 Hit-stop scales with strength and has a hard cap
**Rule:** On a meaningful hit freeze attacker and victim for the same duration, computed from damage or weight and clamped by one global cap; start from tick 0 f, light 2–4 f, medium 5–8 f, heavy 9–15 f, finisher up to 20–30 f or slow-motion (all tuning starts, unverified).
**Why:** Without a freeze a hit has no weight; with one fixed long freeze every hit feels the same and the game stutters. Contested: fighting games use far longer values (Smash Ultimate gives 15 f for a 15% hit and caps at 30 f) and Sakurai says he would like more, but games with many hits per second cannot afford that, so the safer option is the low end.
**Check:** Freeze duration is a function of damage or weight, not a constant; a global cap exists; a damage-over-time tick gives 0 f. On screen: a heavy hit visibly holds longer than a light one and neither interrupts the flow of a fast combo.
**Wrong → Right:** No freeze at all, or Smash Ultimate's 15 f for a 15% hit copied onto a basic attack that lands many times per second → a scaled formula such as Smash Melee's ⌊d/3+3⌋ f (a 15% hit = 8 f) with a cap (Smash caps at 20 f / 30 f), kept near 2–4 f (tuning start, unverified) for frequent light hits; Celeste ships a 3 f freeze.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://www.ssbwiki.com/Hitlag ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://arxiv.org/abs/2011.09201 ; tier values (unverified)
**Scope:** reference-only

## §4 Hit-stop pauses the simulation, not the game
**Rule:** Implement hit-stop as a pause of the affected simulation that keeps rendering, audio and input buffering running, take the maximum (not the sum) when several hits land together, and shorten or skip it for projectiles and crowds.
**Why:** A blocking sleep freezes rendering and audio and drops the inputs pressed during it, so the player's next action never comes out. Summed freezes on a mob turn into seconds of lost control, and a frozen pair is exposed to third parties, which is why Smash keeps hit-stop short and shortens it as player count rises.
**Check:** No thread sleep or blocking wait in the hit path; inputs pressed during the freeze execute when it ends; hitting 10 enemies at once produces one freeze of the longest duration (take-max is a tuning start, unverified). On screen: effects and sound keep playing during the hold.
**Wrong → Right:** A blocking sleep per hit, so one swing through 10 enemies adds 10 freezes and swallows the dodge press → one freeze of the single longest duration with the dodge buffered and fired on release; Smash Ultimate multiplies long hit-stop by 0.75 at 8 players and gives projectiles less.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://www.ssbwiki.com/Hitlag ; take-max rule (unverified)

## §5 Shake the victim's visual during hit-stop, never its collision
**Rule:** During the freeze offset only the victim's drawn sprite or model — side-to-side when grounded, up-down when airborne, amplitude starting large and shrinking to zero by the end — and leave its collision shapes in place.
**Why:** The vibration shows which body absorbed the blow and how hard; a completely still freeze looks like a dropped frame. Moving the collision shape with the shake makes follow-up hits miss or land unpredictably. Smash also vibrates the attacker; treat that as optional.
**Check:** The shake writes to a render offset, not to the entity position or collider; amplitude is multiplied by a decaying factor over the freeze; the axis depends on grounded state. On screen: the victim buzzes and settles, and a second hit during the shake still connects where the body is.
**Wrong → Right:** The victim's position is randomised each frame of the freeze at constant amplitude, moving its hurtbox → render-only offset, horizontal on the ground, vertical in the air, decaying, with the hurt pose blended in over 4 frames as in Smash.
**Source:** https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/
**Scope:** reference-only

## §6 Give every event an intensity tier and keep a budget
**Rule:** Define 3–4 intensity tiers (for example tick, normal, heavy, climactic), assign every event to one, make each tier up add a new layer instead of more of the same, and allow full-screen effects, slow-motion and long freezes only in the top tier.
**Why:** If every hit gets the maximum shake and flash, the boss kill has nothing left and the screen is noise. A study of 3018 players found that both no juice and extreme juice significantly reduce player experience; medium and high beat both.
**Check:** A feedback matrix (event × layer) exists in the design or code. The most frequent event (basic hit, coin) has no screen-wide flash and uses at most the lowest shake tier. On screen: rare events are visibly and audibly bigger than common ones.
**Wrong → Right:** The same maximum-strength shake and full-screen flash on every basic hit and every coin → 4 tiers: tick = sound only; normal = sprite flash + spark + sound; heavy = adds hit-stop and shake; climactic = adds slow-motion and a full-screen effect.
**Source:** https://doi.org/10.1016/j.entcom.2020.100359 ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://arxiv.org/abs/2011.09201 ; https://arxiv.org/abs/2512.13695

## §7 Feedback never hides gameplay
**Rule:** Keep effects short and place them behind or around gameplay-critical shapes so the player, enemy silhouettes, enemy telegraphs and incoming projectiles stay visible during every effect.
**Why:** When the screen is filled with particles the player cannot decode the game underneath and takes hits they could not see coming. Gameplay clarity ranks above theme and delight: emphasise the focal point (for example a projectile's tip) and reduce everything else.
**Check:** Effects draw below or beside the player, enemies and projectiles in the layer order, and none covers the full screen outside the top tier (§6). On screen: pause on the busiest frame of any effect and confirm player, enemies and projectiles can all be pointed to.
**Wrong → Right:** A full-screen white flash on each hit and impact particles drawn over the enemy's wind-up pose → a flash limited to the victim's sprite and particles that leave the enemy silhouette and incoming projectiles readable.
**Source:** https://arxiv.org/abs/2011.09201 ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/

## §8 Feedback never blocks input
**Rule:** Never take control away longer than the player committed to: freezes keep buffering input, celebration sequences are skippable or non-blocking, and no non-interactive sequence longer than about 1 s (tuning start, unverified) is unskippable.
**Why:** More than 100 ms without control is acceptable only when the player chose it. A level-up popup that swallows inputs mid-fight, or a wait that drops presses, gets the player hit for something the game did.
**Check:** Search for blocking waits and modal popups triggered during gameplay; each either keeps the simulation interactive or pauses it safely and accepts a skip. Inputs pressed during any freeze execute afterwards. On screen: mash through every celebration and confirm it can be skipped or played through.
**Wrong → Right:** A level-up popup appears mid-fight, swallows the dodge press and holds for several seconds → a non-blocking burst around the character while play continues, with any choice screen pausing the simulation and skippable on a press.
**Source:** https://arxiv.org/abs/2011.09201 ; https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ ; https://kirsturino.github.io/home/blog/gamefeel1.html ; 1 s limit (unverified)

## §9 Buffer early inputs
**Rule:** Give every time-critical verb a named, non-zero input buffer so a press made slightly too early still fires on the first tick it becomes legal; start attacks at 100–200 ms (tuning start, unverified).
**Why:** With zero tolerance, a jump pressed a frame before landing or an attack pressed during recovery is silently dropped, and the player concludes the game ignored them. Buffering makes the controls act on the player's intent rather than on the exact simulation state.
**Check:** Each verb has a buffer-time constant greater than zero and the press is stored, not tested only on the frame it happens. Test: press jump 4 frames before landing and the jump happens on landing; press attack during recovery and it comes out when recovery ends.
**Wrong → Right:** Jump fires only when grounded and pressed on the same frame → the press is held in a buffer: Mario caches jump for 1–2 f, Braid for 0.23 s, Celeste for about 0.08 s (tuning start, unverified).
**Source:** https://arxiv.org/abs/2011.09201 ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html ; attack buffer and Celeste buffer duration (unverified)

## §10 Grant grace windows for late inputs
**Rule:** Give every time-critical verb a named, non-zero grace window so a press made slightly too late still counts, and delay lethal checks slightly in the player's favour.
**Why:** Players press at the moment they see, which is already a few frames behind the simulation; without grace they fall off ledges they believe they jumped from. A grace window "makes it seem like the game knows your intentions". Dead Cells ships about 30–40 such small techniques.
**Check:** Each verb has a grace-time constant greater than zero. Test: press jump 4 frames after leaving a ledge and the jump happens. On screen: the player never falls from an edge they clearly meant to jump from.
**Wrong → Right:** Leaving the ground cancels the jump on the same frame → Celeste allows the jump for 0.1 s (6 f) after leaving the ledge, Neon White for 0.3 s, and Disc Room activates lethal hitboxes after a delay of up to 50 ms.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://arxiv.org/abs/2011.09201 ; https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair

## §11 Collision favours the player
**Rule:** Make the player's hurtbox smaller than the sprite (about 60–80% of it; tuning start, unverified), the player's attack hitboxes larger than the weapon, pickups collectable from a radius, and nudge the player around corners and onto ledges they nearly cleared.
**Why:** Using the sprite's bounding box for everything kills the player on pixel contact they could not see and makes their own swings miss targets that look touched. Contested: one school praises oversized hitboxes for power, another demands shapes match the art exactly; the safer split is generous for the player's own offence and pickups, exact for threats (§12).
**Check:** Draw debug shapes: player hurtbox inside the sprite, attack hitbox extends past the weapon, pickup trigger wider than the pickup art, and a corner-nudge constant exists. On screen: a near-graze does not hurt and a near-touch still collects.
**Wrong → Right:** One sprite-sized box for hurtbox, hitbox and pickups, with a pixel clip on a ceiling corner stopping the jump → shrunken hurtbox, attack hitbox several times the size of the weapon as in Dark Souls 3, and Celeste's 4 px corner correction at 320x180 (about half a tile).
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; hurtbox ratio (unverified)

## §12 Threat indicators match the true damage area
**Rule:** Draw every enemy attack indicator, projectile and danger zone at exactly the size and shape of the area that deals damage.
**Why:** When a threat hits outside what was drawn the player is punished for something they could not see, and a mismatch between visuals and hitbox is a major source of frustration. Contested with §11: generosity applies to the player's own offence, never to threats against the player.
**Check:** Overlay debug damage shapes on the indicator art for each enemy attack; the outlines coincide. On screen: standing just outside the drawn edge never takes damage.
**Wrong → Right:** A circular warning decal drawn smaller than the explosion's damage radius → the decal's edge and the damage radius are the same value, read from one constant.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3

## §13 Telegraph every enemy attack with a reactable window
**Rule:** Build each enemy attack as anticipation pose → attack signal → active → end pose → return, with signal plus active at least 340 ms unless the attack does trivial damage, and a punish window of at least 170 ms afterwards (values measured in one game, Dark Souls 3; tuning start for others, unverified).
**Why:** The human floor for perceive-think-act is about 240 ms; an attack faster than that cannot be reacted to, so damage feels unfair. If the player takes damage it must feel like their mistake.
**Check:** Make a table of every enemy attack with its wind-up in ms; none falls below 340 ms signal plus active unless damage is trivial; no enemy deals damage on contact or on the first frame of its attack state. On screen: a new player can dodge each attack on reaction after seeing it once or twice.
**Wrong → Right:** The enemy deals damage on the first frame of its attack state → Dark Souls 3 values: signal + attack ≥ 340 ms (longer for unfamiliar moves), hitbox active 2–4 f, bait end pose ≥ 240 ms, window of opportunity ≥ 170 ms.
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing

## §14 Telegraph on more than one channel
**Rule:** Give every enemy attack an anticipation pose that reads in silhouette plus at least one other cue (charge particles gathering, a rising "reverse vacuum" sound, a bright flash before firing, a voice line), and give off-screen attackers an indicator or audio cue.
**Why:** A telegraph on one channel is missed when that channel is busy or unavailable, and attacks that share one animation cannot be told apart. The player then cannot learn which response each attack needs.
**Check:** Each attack in the table from §13 lists a distinct pose and an audio cue; no two attacks share the same wind-up animation; off-screen attackers have an indicator or sound (tuning start, unverified). On screen: with the sound muted, and again with eyes off the enemy, the attack can still be anticipated.
**Wrong → Right:** All enemy attacks share one animation and are silent → each has its own opening pose, a gathering-particle cue and a wind-up sound, and a shooter outside the view is announced by sound.
**Source:** https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing ; https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3

## §15 Every action has a sound, built in layers
**Rule:** Attach a sound to every gameplay verb and event, and build big sounds from a transient (click or crack), a body and a tail or sub layer.
**Why:** A silent action feels like it did not happen, and a single thin sample cannot make a heavy event feel heavier than a light one. Sound is also the channel that survives when the player is looking elsewhere.
**Check:** Search the code for every gameplay event and confirm each has a sound call. Heavy events reference more than one audio layer. On screen: play with eyes closed and name each event from sound alone.
**Wrong → Right:** Jump, land, hit and pickup are silent, and the explosion is one short sample → every verb has a sound, and the explosion plays a crack, a body and a sub tail together.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting

## §16 Vary every repeated sound
**Rule:** Route any sound that can play more than about once per second through a helper that randomises pitch and volume and picks from several samples without immediate repeats; start at ±5–10% pitch, about ±1–2 semitones (tuning start, unverified), and 3–5 samples (tuning start, unverified).
**Why:** One identical sample fired 10 times a second becomes the "machine-gun effect": the ear locks onto the repetition and it turns painful quickly. Small random pitch shifts are enough to break it.
**Check:** Repeated sounds call a "play varied" helper rather than a plain play; the helper has pitch range, volume range and a no-repeat sample list. On screen: hold fire or run through a line of pickups and listen for an identical repeating tone.
**Wrong → Right:** One footstep or gunshot sample at fixed pitch, 10 times per second → 3–5 samples (tuning start, unverified) in round-robin with ±5–10% pitch (tuning start, unverified) and slight volume variation.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; variation ranges (unverified)

## §17 Use pitch to carry information
**Rule:** Raise pitch one step per successive action in a chain (1 semitone = ×1.06), map pitch and volume to impact strength, and cap the rise (for example at 12 semitones; tuning start, unverified) then hold or wrap.
**Why:** Rising pitch tells the player the chain is still alive and growing without them reading a counter; a flat tone makes the tenth step feel like the first. Without a cap the tone climbs until it is shrill.
**Check:** The combo or chain counter feeds the pitch parameter; a maximum is defined; the counter's reset also resets the pitch. On screen: collect a long chain and confirm the tone climbs, then stops climbing, and restarts after a break.
**Wrong → Right:** Every peg or coin in a chain plays the same note → each step multiplies pitch by 1.06 up to a cap; Peggle raises pitch per peg hit, and Peggle 2 walks an ascending scale matched to the music's harmony.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; https://patents.google.com/patent/US8128476 ; cap value (unverified)

## §18 Drive camera shake from one decaying trauma value
**Rule:** Run all shake through a single trauma value from 0 to 1 that events add to and that decays linearly, and apply shake = trauma raised to the power 2 or 3 × maximum offset or angle × smooth noise.
**Why:** A per-frame random offset at constant amplitude with no decay looks like a glitch, and independent shakes stack and throw the camera off. Squaring trauma makes small events subtle and large ones large automatically. The model is attributed to a GDC 2016 talk but was verified only through an implementation write-up.
**Check:** One shake system exists; events call "add trauma" rather than moving the camera; the exponent is greater than 1; a decay rate is defined; noise is a smooth function, not a new random value each frame. On screen: shake swells and dies away smoothly and two overlapping hits do not double the amplitude beyond the maximum.
**Wrong → Right:** Camera position gets a new random offset each frame at constant amplitude → trauma decays at 0.8 per second (full trauma gone in 1.25 s), exponent 2–3, maximum offset 100x75 px on a roughly 1024x600 view (about 10% / 12%), maximum roll 0.1 rad (5.7°), driven by gradient noise.
**Source:** https://kidscancode.org/godot_recipes/4.x/2d/screen_shake/index.html ; https://gdcvault.com/play/1023146/Math-for-Game-Programmers-Juicing

## §19 Shake is additive, directional and light on rotation
**Rule:** Add shake as an offset on top of a base camera so the camera returns exactly to base, point it along the event's direction where there is one, and use roll sparingly.
**Why:** Shake written into the camera's own position accumulates drift and leaves the view off-target. Rotation is more disorienting than translation. A kick opposite to the fire direction or along the dash vector tells the player which way the force went.
**Check:** The shake offset is stored separately from the follow position and is zero when trauma is zero; directional events pass a vector; roll has its own smaller maximum. In 2D use translation plus a small roll and in 3D use rotation (tuning start, unverified). On screen: after any shake the framing is identical to before.
**Wrong → Right:** Each shake adds a random offset to the camera's position and several in a row leave it displaced → offset layered on the base camera and cleared at zero trauma; Celeste shakes along the dash vector for 0.2 s, and gun fire kicks the camera slightly opposite to the shot.
**Source:** https://kidscancode.org/godot_recipes/4.x/2d/screen_shake/index.html ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://www.youtube.com/watch?v=AJdEqssNZ-U ; 2D/3D split (unverified)

## §20 Camera follows with a window and looks ahead
**Rule:** Follow the player with a dead-zone window plus smoothing rather than a rigid lock, and shift the focus ahead in the direction of travel or aim.
**Why:** A hard-locked camera transmits every small movement to the whole screen and shows as much behind the player as in front, so threats appear late. Holding vertical position during a jump and snapping on landing keeps the ground reference steady.
**Check:** The camera has a window or dead zone, a smoothing factor of the form a + t(b − a), and a look-ahead offset that follows facing or aim. On screen: small movements inside the window do not move the view and more of the screen is ahead of the player than behind.
**Wrong → Right:** Camera position equals player position every frame → window plus smoothing with forward focus: Defender focuses about 25% of the screen width ahead, Super Mario Bros. uses a pull zone about 25% off-centre, and platform snapping holds the vertical position until the player lands.
**Source:** https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers

## §21 Never animate linearly or instantly
**Rule:** Animate every visible state change with ease-out for responses (fast start, soft landing), ease-in for anticipation and overshoot for pops; no gameplay object appears, disappears or moves by a linear interpolation or an instant jump.
**Why:** Objects that teleport into existence or slide at constant speed read as mechanical and unfinished, and the player gets no cue about what just started or ended. A fast start also keeps the response inside the budget of §1.
**Check:** Search for linear interpolation on visible motion and for instant show/hide of gameplay objects; each has an easing curve. On screen: spawns, pops and returns visibly accelerate or settle. Scale changes recover to 1 over about 100–200 ms (tuning start, unverified).
**Wrong → Right:** A pickup's scale snaps from 0 to 1 and a knocked-back enemy moves at constant speed → pop with overshoot and settle, and knockback with ease-out; Celeste's displacement burst uses a quadratic ease-out.
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://gdcvault.com/play/1016487/Juice-It-or-Lose ; recovery time (unverified)

## §22 Squash and stretch on acceleration changes
**Rule:** On take-off, landing, bounce and impact scale the character on two axes in opposite directions (taller and thinner when launching, wider and flatter when landing) and recover to scale 1; never use a uniform scale pop for these.
**Why:** Opposed-axis scaling shows the direction and size of the force; a uniform pop only shows that something happened. Without it a jump looks like a rigid sprite sliding on a curve.
**Check:** Jump, land and bounce set a non-uniform scale (x and y differ, one above 1 and one below) that returns to (1, 1). On screen: the character visibly stretches upward on take-off and flattens on landing in proportion to fall speed.
**Wrong → Right:** Scale (1.2, 1.2) on every jump and landing → Celeste values: jump stretch (0.6, 1.4), landing squash toward (1.6, 0.4) by fall speed, bounce (0.5, 1.5).
**Source:** https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://gdcvault.com/play/1016487/Juice-It-or-Lose

## §23 Leave traces and make the world react
**Rule:** Make actions leave short-lived or permanent marks (shell casings, scorch marks, corpses, dust, footprints, dents) and make nearby objects react (grass bends, lights flicker, debris bounces).
**Why:** When enemies vanish on death and leave nothing, the fight feels like it never happened and the world feels like a backdrop. Traces show the player their effect on the world after the moment has passed.
**Check:** Death, impact, shot and movement handlers spawn something that outlives the event. On screen: take a screenshot after a fight and confirm it shows that a fight happened.
**Wrong → Right:** Enemies and bullets disappear on the frame they die or hit → corpses and casings persist, impacts leave marks, and the character emits dust on jump, land, wall-jump and skid as Celeste does.
**Source:** https://arxiv.org/abs/2011.09201 ; https://www.youtube.com/watch?v=AJdEqssNZ-U ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs

## §24 Match intensity and channel to the genre
**Rule:** Write a one-line feel statement before adding feedback and choose the profile that fits: action is impact-first, platformers are control-first, puzzle, match and card games are clarity-plus-escalation, strategy and turn-based games are information-first, cozy games are soft and non-punitive.
**Why:** Feedback exists to empower the player and communicate which events matter, and which events matter differs by genre. Action-game shake in a cozy game, or the same generic tween on everything, contradicts the fantasy.
**Check:** A feel statement exists ("crunchy", "floaty and soft", "snappy and clear") and no event's stack contradicts it. Platformer: forgiveness windows and squash before shake. Puzzle/card: staged resolution, rising pitch, big finish only at chain end. Strategy: minimal camera disruption with speed-up or skip options (tuning start, unverified). Cozy: no punitive shake and no red flashes (tuning start, unverified).
**Wrong → Right:** Heavy screen shake and hit-stop on every tile match in a cozy puzzle game → overshoot-and-settle piece motion with rising pitch across the cascade; for comparison Celeste, a platformer known for feel, uses only a 3 f freeze and 0.2 s of directional shake on dash.
**Source:** https://arxiv.org/abs/2011.09201 ; https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs ; https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an ; https://patents.google.com/patent/US8128476 ; strategy and cozy prescriptions (unverified)

## §25 Ship intensity sliders and respect flash limits
**Rule:** Multiply every shake, full-screen effect, camera-motion and haptic call by an independent player setting (0–100%, haptics including off), keep any flash larger than a character at or below 3 flashes per second, avoid saturated red flashes, and never encode information only in shake, flash, colour or rumble. Option details are in accessibility.
**Why:** Fast large flashes can trigger seizures, and shake and motion make some players ill. Contested: all guidelines agree on more than 3 flashes per second but differ on area (25% of a 10° field of view, about 341x256 px at 1024x768; about 20% of the screen; 25% of the screen), so the safer option is to treat any fast flash larger than a character as regulated.
**Check:** Settings exist and every shake, flash and rumble call multiplies by them. Any blink that covers a large area runs at 3 Hz or less; the hit flash is local to the sprite, not the screen. On screen: set every slider to 0 and confirm no information is lost.
**Wrong → Right:** A full-screen white or red flash per hit at 10+ Hz, an invulnerability blink at 30 Hz on a large character, and no settings → sprite-local hit flash, blink at or below 3 flashes per second, and 0–100% sliders for screen shake and full-screen effects as in Halo Infinite.
**Source:** https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/110 ; https://gameaccessibilityguidelines.com/avoid-flickering-images-and-repetitive-patterns/
