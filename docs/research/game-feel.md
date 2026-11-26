# Game Feel for Gameplay Moments — Research Notes

Scope: the layered feedback a skilled designer attaches to each player action or game event. Engine-neutral. All frame counts assume 60 fps unless stated (1 f = 16.7 ms).

## Verification legend (read this first)

- **[V]** = I read it in the cited source during this research session (primary or the source's own page).
- **[V2]** = confirmed only through a secondary write-up, translation, or search snippet of the primary (primary was paywalled, 403/404, or video-only).
- **[U]** = **unverified**. Practitioner convention or my recollection; no source located this session. Treat every [U] number as a starting value to tune, not a fact. Most specific ms/px/scale numbers in the per-moment stacks are [U] — the literature is overwhelmingly qualitative ("a few frames", "a few pixels").

## Source key

| Key | Source | URL | How it was checked |
|---|---|---|---|
| CEL | Celeste `Player.cs` (released source, 60 fps, 320x180) | https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs | [V] read constants and calls |
| THOR | Maddy Thorson, "Celeste & Forgiveness" | https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html | [V] |
| SAK | Sakurai, Famitsu col. 490 "Thoughts on Hitstop" (Source Gaming translation); also his YouTube "Hit Stop" episode | https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/ | [V] column translation; video itself not read |
| SSB | SmashWiki "Hitlag" (formulas datamined from the games) | https://www.ssbwiki.com/Hitlag | [V] |
| CAP | Capcom "SF Seminar" column (hit/block stop) | https://game.capcom.com/cfn/sfv/column/131545?lang=en | [V2] search snippet only; page 403 |
| DS3 | "Anatomy of an Enemy Attack in Dark Souls 3" (Game Developer) | https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 | [V] |
| TELE | "Enemy Attacks and Telegraphing" (Game Developer) | https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing | [V] qualitative only |
| WEST | Mick West, "Programming Responsiveness" / "Measuring Responsiveness" | https://www.gamedeveloper.com/programming/feature-programming-responsiveness- ; https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games | [V] qualitative; ms thresholds [V2] via DS3 |
| SWINK | Steve Swink, *Game Feel* (2008) | book; summary https://kirsturino.github.io/home/blog/gamefeel1.html | [V2] |
| SURVEY | Pichlmair & Johansen, "Designing Game Feel: A Survey" | https://arxiv.org/abs/2011.09201 | [V] |
| NIJ | Jan Willem Nijman, "The Art of Screenshake" | https://www.youtube.com/watch?v=AJdEqssNZ-U ; report https://www.gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games | [V2] (report + SURVEY citations); video not read |
| JUICE | Jonasson & Purho, "Juice It or Lose It" (GDC Europe 2012) | https://gdcvault.com/play/1016487/Juice-It-or-Lose | existence [V]; technique details [U] (video only) |
| EIS | Squirrel Eiserloh, "Math for Game Programmers: Juicing Your Cameras With Math" (GDC 2016) | https://gdcvault.com/play/1023146/Math-for-Game-Programmers-Juicing | existence [V]; trauma model [V2] via KCC |
| KCC | KidsCanCode screen-shake recipe (implements the GDC talk's trauma model) | https://kidscancode.org/godot_recipes/4.x/2d/screen_shake/index.html | [V] |
| KEREN | Itay Keren, "Scroll Back: Theory and Practice of Cameras in Side-Scrollers" | https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers | [V] |
| GOW | Vince Napoli, "Recalling the Leviathan Axe" | https://www.gamedeveloper.com/design/recalling-the-leviathan-axe | [V] |
| DAN | Derek Daniels, "Damage Presentation" | https://derek-daniels.squarespace.com/blog/2013/3/1/damage-presentation | [V] |
| RIOT | Riot, "Clarity in League" (+ VFX style guide PDF, not read) | https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ | [V] |
| PITCH | "The Power of Pitch Shifting" (Game Developer) | https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting | [V] |
| PEG | Peggle patent US8128476 (rising pitch per peg) | https://patents.google.com/patent/US8128476 | [V2] snippet |
| WCAG | WCAG 2.3.1 Three Flashes or Below Threshold | https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html | [V] |
| XAG118 / XAG117 / XAG110 | Xbox Accessibility Guidelines: photosensitivity / motion / haptics | https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118 (…/117, …/110) | [V] |
| GAG | Game Accessibility Guidelines, flicker/patterns | https://gameaccessibilityguidelines.com/avoid-flickering-images-and-repetitive-patterns/ | [V] |
| KAO | Kao, "The effects of juiciness in an action RPG", Entertainment Computing 34 (2020), N=3018 | https://doi.org/10.1016/j.entcom.2020.100359 | [V2] via citing papers |
| HS | Sakamoto, "Hearthstone: How to Create an Immersive User Interface" (GDC 2015) | https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an | [V2] wiki/press summaries |
| DC | Bénard, Dead Cells "cheating for the player" (GDC 2019) | https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair | [V2], no numbers |

Sources requested but NOT successfully read: Eiserloh slides (TLS error), Nijman video, Juice-it-or-lose-it video, GMTK videos, Sakurai video, God of War GDC talks (Sheth / McDonald), Supergiant/Blizzard combat talks, Riot VFX style guide PDF, Swink's book text. Claims attributed to them are tagged [V2] or [U].

---

# Part 1 — Cross-cutting principles (rules)

### R1. Respond to input within ~100 ms, ideally within 3 frames
- **Rule**: Something visible/audible must change within 50–100 ms of a press. The first frame of the action's animation, a sound, or a state change must begin on the next simulation tick; never wait for an animation to "get to the good part".
- **Why**: Response 50–100 ms feels tight, >100 ms is noticeable, ~200 ms feels sluggish (West thresholds as quoted in DS3 [V2]); Dark Souls 3 itself measured 60–100 ms [V]. Swink: feedback at least every ~100 ms or the sense of control breaks; exception is a lock the player knowingly committed to (attack animation) [V2]. Model Human Processor: perceive ~100 ms (50–200), think ~70 (30–100), act ~70 (25–170) [V DS3].
- **How to check**: Log tick of input → tick of first visible change for every verb. Budget ≤ 3 frames of game-side latency at 60 fps (≈50 ms) [U — derived arithmetic, not a quoted standard]. Record at high fps and count frames.
- **Common AI failure**: input read in one system, applied next frame in another, animation starts with 6 idle-ish frames, sound triggered on animation event at the end of wind-up; tweened/eased movement start that hides the first 100 ms.
- **Source**: DS3, WEST, SWINK.

### R2. Buffer inputs and grant leniency windows (act on intent, not on the simulation)
- **Rule**: Every time-critical verb gets (a) an input buffer — a press slightly too early still fires when it becomes legal; (b) a grace window — a press slightly too late still counts; (c) spatial fudge — nudge the player around corners/onto ledges.
- **Why**: Celeste's controls "work on the player's intent rather than making a precise simulation" (SURVEY [V]); coyote time "makes it seem like the game knows your intentions" (Nijman via SURVEY [V]). Dead Cells ships "about 30–40 such small techniques" [V2 DC].
- **Reference values**: Celeste coyote `JumpGraceTime = 0.1 s` (6 f) [V CEL]; a wiki citing Thorson says 5 f [V2] — see Contested. Celeste jump buffer: `ConsumeBuffer()` confirmed [V]; duration 0.08 s (~5 f) is [U] (Input.cs not retrievable). Mario caches jump 1–2 f; Braid 0.23 s [V SURVEY]. Neon White coyote 0.3 s [V2]. Corner correction 4 px upward and 4 px on dash at 320x180 (≈half a tile) [V CEL]. Wall-jump detection 3 px in code [V CEL]; Thorson's article says 2 px, ~5 px for super wall-jumps [V THOR]. Disc Room: lethal hitboxes activate after up to 50 ms delay [V SURVEY]. Typical action-game attack buffer 100–200 ms [U].
- **How to check**: For each verb, there is a named constant for buffer time and grace time and they are non-zero. Test: press jump 4 frames before landing → jump happens; press jump 4 frames after leaving ledge → jump happens.
- **Common AI failure**: `if (grounded && justPressed)` with zero tolerance; attacks dropped during recovery frames; pixel-exact collisions killing the player.
- **Source**: CEL, THOR, SURVEY, DC.

### R3. Hurtboxes smaller, hitboxes/pickups larger than the art
- **Rule**: Player-favouring collision: player hurtbox smaller than sprite, player attack hitboxes larger than weapon, pickups collect from a radius.
- **Why**: Enemy/player attack hitboxes in DS3 are "often several times the size of the weapon or limb" for power fantasy, at a clarity cost [V DS3]. Riot: hitboxes must match what players see for *enemy* abilities, mismatch is a major frustration source [V RIOT]. So: generous for the player's offence, honest for threats against the player.
- **How to check**: Draw debug shapes. Player hurtbox ≤ ~60–80% of sprite [U]; threat indicators equal to true damage area.
- **Common AI failure**: sprite bounding box used for everything.
- **Source**: DS3, RIOT.

### R4. Telegraph every enemy attack; guarantee a reactable window
- **Rule**: Attack = Anticipation (readable opening pose) → Attack signal → Active → End pose → Return (the punish window). Signal + active must be reactable; the pose must read in silhouette; use more than one channel (animation + sound + VFX, sometimes rumble).
- **Why / values**: DS3 analysis: attack signal + attack ≥ 340 ms (longer for unfamiliar moves); hitbox active 2–4 f; bait end pose ≥ 240 ms; window of opportunity ≥ 170 ms; medium roll i-frames 433 ms from frame 1 [V DS3]. Sum of MHP stages ≈ 240 ms is the human floor [V DS3]. Telegraph channels: wind-up animation, charge particles gathering, "reverse vacuum" sound, bright flash before firing, voice lines [V TELE]. "If the player takes damage it must feel fair" [V TELE]. Bénard: punishing a player for what they couldn't know isn't fair [V2].
- **How to check**: Table of every enemy attack with windup ms; none below ~340 ms signal+active unless it does trivial damage; each has an audio cue; off-screen attackers have an indicator or audio [U].
- **Common AI failure**: enemy deals damage on contact or on the first frame of its attack state; all attacks share one animation; no sound.
- **Source**: DS3, TELE.

### R5. Feedback is proportional to importance; keep a budget so big moments stay big
- **Rule**: Define 3–4 intensity tiers (e.g. tick / normal / heavy / climactic) and assign every event to one. Each tier up adds a *new layer* (not just more of the same). Only the top tier may use full-screen effects, slow-motion, or long freezes.
- **Why**: Kao (N=3018): both *no* juice and *extreme* juice significantly reduce player experience [V2 KAO]; SURVEY reports medium and high beat none and extreme [V]. Riot: "the most important thing at any moment should get the most attention"; noise adds up; "spells with big gameplay effects can and should be noisy, to a degree" [V RIOT]. Sakurai scales hitstop with attack strength and caps it [V SAK]. Trauma-squared shake makes small events subtle and large ones large automatically [V KCC].
- **How to check**: A feedback matrix exists (event x layer). The most frequent event (e.g. basic hit, coin) has no screen-wide flash and shake ≤ lowest tier. Rare events are visibly, audibly bigger than common ones.
- **Common AI failure**: either nothing, or the same max-strength shake/flash on every hit.
- **Source**: KAO, RIOT, SAK, SURVEY.

### R6. Feedback must not hide gameplay or block input
- **Rule**: Effects are short, sit behind/around gameplay-critical shapes, and never take control away longer than the player expects. Freezes pause the simulation but keep buffering input. Celebration sequences are skippable or non-blocking.
- **Why**: "Decoding the actual system behind the game is cumbersome when the whole screen is filled with wobbling particle effects" [V SURVEY]. Riot ranks gameplay clarity above theme and delight; emphasise the focal point (e.g. projectile tip), reduce noise [V RIOT + V2 style guide]. Sakurai keeps hitstop short partly because a frozen pair is vulnerable to a third player [V SAK]. Swink: >100 ms without control is only OK if the player committed [V2].
- **How to check**: During any effect, can you still see player, enemy silhouettes, and incoming projectiles? Do inputs pressed during hit-stop execute afterwards? Is any un-skippable non-interactive sequence > ~1 s [U]?
- **Common AI failure**: full-screen white flash on hit; particles covering the enemy telegraph; level-up popup that swallows inputs mid-fight; `await sleep()` that drops inputs.
- **Source**: SURVEY, RIOT, SAK.

### R7. Layer across channels, fired on the same frame, in a known priority order
- **Rule**: For each event fill in this order and stop when the tier is satisfied: (1) the actor's own animation/pose change, (2) the target's reaction, (3) local VFX (flash, particles, trail), (4) audio, (5) haptics, (6) camera (kick, shake, zoom), (7) time (hit-stop, slow-mo), (8) UI (numbers, bars, counters). All impact layers start on the contact frame; UI may trail.
- **Why**: Daniels lists the damage stack: pain reaction, blood, screen shake, controller shake, slowdowns "in good places", health bar, damage numbers, lagging bar [V DAN]. God of War axe recall: animation + curved path + attached sound whose pitch/volume follows spin + three distinct rumbles (trigger, flight, catch) + small camera shake [V GOW]. Never rely on one channel: haptics must be accompanied by visual and audio [V XAG110].
- **How to check**: For any event, mute audio → still readable; hide VFX → still audible; disable shake/rumble → nothing essential lost.
- **Common AI failure**: one channel only (a number changes), or audio triggered late on an animation callback.
- **Source**: DAN, GOW, XAG110.

### R8. Camera: stable by default, lead the action, shake via trauma
- **Rule**: (a) Follow with a dead-zone/window plus smoothing, not a rigid lock. (b) Look ahead in the direction of travel/aim. (c) Shake is driven by a single `trauma` value 0–1 that events add to and that decays linearly; applied shake = trauma^2 (or ^3) x max offset/angle x smooth noise. (d) Shake is added to a base camera and never accumulates drift.
- **Why / values**: Camera window; lerp smoothing `a + t(b-a)`; forward focus — Defender focuses ~25% of screen width ahead; SMB uses a pull zone ~25% off-centre; platform snapping holds vertical until landing; cue focus blends toward points of interest [V KEREN]. Trauma model as implemented from the GDC talk: decay 0.8/s (full trauma gone in 1.25 s), exponent 2–3, max offset 100x75 px (on a ~1024x600 view ≈ 10% / 12%), max roll 0.1 rad (5.7°) "use sparingly, rotation is more disorienting", gradient noise instead of per-frame random so motion is smooth [V KCC; attribution to Eiserloh V2]. Nijman: shake/kick the camera slightly opposite to the fire direction [V2 NIJ]. Celeste uses directional shake along the dash vector for 0.2 s [V CEL].
- **How to check**: One shake system with additive trauma; exponent > 1; a global intensity multiplier (0–100%); shake in 3D is rotational, in 2D translational + small roll [U — recollection of EIS]; camera returns exactly to base.
- **Common AI failure**: `camera.pos += random()` each frame with constant amplitude and no decay; shakes that stack and send the camera off; camera hard-locked to the player with zero lookahead.
- **Source**: EIS, KCC, KEREN, NIJ, CEL.

### R9. Audio: every action has a sound; vary it; pitch carries information
- **Rule**: (a) No silent verbs. (b) Any sound that can play more than ~once per second gets random pitch and volume variation and/or multiple samples (round-robin, no immediate repeats). (c) Use rising pitch per step for chains; map pitch/volume to impact strength. (d) Layer big sounds: transient (click/crack) + body + tail/sub.
- **Why / values**: Frequently used sounds "quickly become painfully repetitive"; small random pitch shifts fix it; raise pitch in steps for successive actions in a chain; tie pitch to interaction strength; 1 semitone = x1.06 [V PITCH]. Peggle raises pitch per peg hit [V2 PEG]; Peggle 2 peg hits walk an ascending diatonic scale matched to the music's harmony [V2]. Variation range ±5–10% pitch (≈ ±1–2 semitones) and 3–5 round-robin samples: [U] — no source gave a number. Nijman: more bass on gunshots [U recollection].
- **How to check**: grep for every gameplay event → has a sound call; repeated sounds call a "play varied" helper; combo counter feeds pitch; cap the rising pitch (e.g. 12 semitones) then hold or wrap [U].
- **Common AI failure**: no audio at all, or one identical sample fired 10x/s ("machine-gun effect").
- **Source**: PITCH, PEG.

### R10. Accessibility: ship intensity sliders and respect flash limits
- **Rule**: Provide independent settings for screen shake (0–100%), screen flash/full-screen effects, camera bob/motion blur, and haptic strength (incl. off). Never exceed 3 flashes per second over a large area; avoid saturated red flashes; never encode information only in shake, flash, colour, or rumble.
- **Why / values**: WCAG 2.3.1: no more than three general or red flashes within any one second unless below the small-area threshold; general flash = opposing luminance changes ≥10% of max with the darker state below 0.80; red flash involves saturated red, R/(R+G+B) ≥ 0.8; safe area < 25% of any 10° field (~341x256 px at 1024x768) [V WCAG]. XAG 118: failure when flashes >~3/s and cover ~20%+ of screen; lower-intensity flashing fails if sustained; fix by lowering contrast, frequency, size; high-contrast stripe patterns over ~20% also fail [V]. GAG: >3 flashes/s over 25%+ of screen; any flashing sequence >5 s [V]. XAG 117: avoid or allow disabling camera shake, bob, motion blur; Halo Infinite exposes 0–100% sliders for screen shake, full-screen effects, speed lines [V]. XAG 110: haptics must be switchable off, adjustable in strength, never the sole channel [V].
- **How to check**: Settings exist and every shake/flash/rumble call multiplies by them. Any blink (i-frames, low-HP pulse) ≤ 3 Hz if it covers a large area; hit flash is local to the sprite, not the screen; low-HP vignette pulses ≤ 1–2 Hz [U].
- **Common AI failure**: full-screen white/red flash per hit at 10+ Hz; i-frame blink at 30 Hz on a large character; no settings.
- **Source**: WCAG, XAG117/118/110, GAG.

### R11. Hit-stop is the cheapest high-value layer — scale it, cap it, shake during it
- **Rule**: On a meaningful hit freeze attacker and victim for the same duration, scaled by strength with a hard cap; during the freeze shake the victim's *visual* only (not its collision), amplitude decaying over the freeze; skip or shorten for projectiles and for multi-target crowds.
- **Why / values**: Sakurai: both freeze for exactly the same time; stronger = longer; a cap exists; projectiles get less; electric gets more; attacker also vibrates; hurtboxes stay in place while visuals vibrate; grounded = side-to-side, airborne = up-down; amplitude scales with camera distance; vibration starts large and shrinks; 4 frames to blend from flinch to hurt pose; he would like longer but it disrupts multi-player [V SAK]. Smash formulas: Melee ⌊d/3+3⌋ f, Ultimate ⌊d·0.65+6⌋ f; a 15% hit = 8 f (Melee), 10 f (Brawl/4), 15 f (Ultimate); caps 20 f / 30 f; electric x1.5; Ultimate shortens long hitlag with more players (x0.75 at 8) [V SSB]. Capcom's illustrative light/medium/heavy = 8/12/16 f [V2 CAP — hypothetical example in the column]. Celeste freezes 0.05 s (3 f) on dash start, 0.1 s on explosion launch [V CEL]. "Freeze frames often just a few frames" [V SURVEY]. Holedown slows time instead of fully freezing [V SURVEY].
- **Suggested tiers [U, derived from the above]**: tick/DoT 0 f; light 2–4 f (30–70 ms); medium 5–8 f (80–130 ms); heavy 9–15 f (150–250 ms); kill/finisher up to 20–30 f or slow-mo. Single-player action games usually sit at the low end of fighting-game values because hits are far more frequent.
- **How to check**: Freeze duration is a function of damage/weight; global cap; freezing a mob of 10 does not stack to seconds (take max, not sum) [U]; inputs buffered through the freeze.
- **Common AI failure**: none at all; or a blocking sleep that freezes rendering, audio, and input.
- **Source**: SAK, SSB, CAP, CEL, SURVEY.

### R12. Juice differs by genre — match intensity and channel to the fantasy
- **Rule**: Pick the feel profile first, then fill the stacks.
  - **Action / brawler / shooter**: impact-first. Hit-stop, shake, knockback, flashes, bass. Readability under chaos is the constraint (R6).
  - **Platformer**: control-first. Forgiveness windows, squash/stretch, dust, tiny freezes; shake sparingly (Celeste: 3 f freeze + 0.2 s directional shake on dash only) [V CEL].
  - **Puzzle / match / card**: clarity + escalation. Tactile piece motion (overshoot, settle), rising pitch across a cascade [V PITCH, V2 PEG], staged resolution so cause→effect is readable, big finish only at chain end. Hearthstone: "our game is UI", unified by physical cues like bounce and over-rotation [V2 HS].
  - **Strategy / turn-based**: information-first. Feedback confirms state changes and outcomes; minimal camera disruption; speed-up/skip options; juice concentrated on rare decisive events [U].
  - **Cozy**: safety, abundance, softness (Project Horseshoe definition [V2]) — no punitive shake, no red flashes, soft easing, rounded pops, gentle pitched chimes, generous magnets; reward stacking > impact [U for the specific prescriptions].
- **Why**: juice exists to "empower the player and communicate the importance of events" [V SURVEY]; which events are important is genre-defined.
- **How to check**: A one-line feel statement exists ("crunchy", "floaty and soft", "snappy and clear") and no stack contradicts it.
- **Common AI failure**: identical generic tween-on-everything across genres; action-game shake in a cozy game.
- **Source**: SURVEY, CEL, HS, PEG.

### R13. Motion uses easing, anticipation, overshoot, and squash/stretch — never linear, never instant
- **Rule**: State changes animate with ease-out for responses (fast start, soft land), ease-in for anticipation, overshoot/back/elastic for pops. Volume-preserving squash/stretch on acceleration changes.
- **Why / values**: Celeste jump stretch scale (0.6, 1.4); landing squash lerps toward (1.6, 0.4) by fall speed; bounce (0.5, 1.5) [V CEL]. Celeste displacement burst uses QuadOut [V CEL]. JUICE's central demo is tweening/easing + squash/stretch on a Breakout clone [U details]. Scale recovers to 1 over ~100–200 ms [U].
- **How to check**: grep for linear interpolation on visible motion; any instant appear/disappear of gameplay objects.
- **Common AI failure**: objects teleport into existence; linear lerps; uniform scale pop only.
- **Source**: CEL, JUICE.

### R14. Leave traces (permanence) and give the world a reaction
- **Rule**: Actions leave short-lived or permanent marks: shell casings, scorch decals, corpses, dust, footprints, dents; nearby objects react (grass bends, lights flicker, debris bounces).
- **Why**: Trails, decals and persistence are a named support element [V SURVEY]; "Permanence" is one of Nijman's 30 steps [V2 NIJ]; Celeste emits dust on jump/land/wall-jump/skid [V CEL].
- **How to check**: After a fight, can a screenshot show that a fight happened?
- **Common AI failure**: enemies vanish on death, leaving nothing.
- **Source**: SURVEY, NIJ, CEL.

---

# Part 2 — Feedback stacks per moment

Format: `[ ] Layer — typical value — why — source/tag`. Order within each stack is firing order. Numbers tagged [U] are **unverified** tuning starts.

## 1. Melee attack (swing)
- [ ] Startup/anticipation — player light attack 2–6 f, heavy 10–25 f [U]; enemy attacks ≥ 340 ms signal+active [V DS3] — player attacks must feel instant (R1), enemy attacks must be readable (R4).
- [ ] First-frame response — pose change or sound on tick 1 even if the hitbox is later — R1 [V2 WEST].
- [ ] Active frames — 2–4 f [V DS3 for enemy attacks] — short window makes timing meaningful.
- [ ] Recovery — longer than startup; the punish window; ≥ 170 ms for enemies [V DS3]; cancellable into dodge/next combo step late in recovery [U].
- [ ] Smear/swing trail — arc drawn for active frames + 2–4 f fade [U] — makes a 2–4 f motion visible; DS3 calls the weapon arc the attack signal [V].
- [ ] Lunge/step-in — small forward impulse toward target or aim, ~0.25–1 body width [U] — closes gaps, sells commitment; God of War treats even the recall start as "weighty, like a mini-attack" [V GOW].
- [ ] Whoosh audio — on swing start, pitch-varied (R9) — confirms input even on a miss.
- [ ] Buffer — next attack/dodge input buffered through recovery, ~100–200 ms [U] — R2.
- [ ] Hitbox generosity — larger than the blade [V DS3] — R3.

## 2. Hit landed (the core stack)
- [ ] Hit-stop — light 2–4 f, medium 5–8 f, heavy 9–15 f, cap ~20–30 f [U tiers; anchored by V SSB/SAK/CAP] — transfers weight; same duration both sides [V SAK].
- [ ] Victim shake during stop — visual only, decaying, horizontal on ground / vertical in air [V SAK].
- [ ] Hit flash — victim sprite solid white for "a frame or two" [V SURVEY citing Nijman]; 1–3 f — unmistakable confirmation; keep it on the sprite, not the screen (R10).
- [ ] Hit reaction animation — flinch pose on frame 1, blend to hurt over ~4 f [V SAK] — "character pain reaction" is the most obvious cue [V DAN].
- [ ] Knockback — impulse away from attacker, scaled by damage; ease-out; "a few pixels" for recoil-scale pushes [V SURVEY]; heavy hits 1–3 body widths [U].
- [ ] Impact particles — directional sparks/blood along hit normal, 5–20 particles, 150–400 ms life [U]; impact marker at contact point [V SURVEY names "impact markers"].
- [ ] Sound — transient + body, pitch-varied; pitch/volume by strength [V PITCH]; distinct per surface/armour [U].
- [ ] Camera shake — add trauma: light 0.1–0.2, medium 0.3–0.4, heavy 0.5–0.7 [U values; model V KCC]; shake² gives max offset ~0.5–3% of screen [U]; directional along hit [V2 NIJ, V CEL].
- [ ] Camera kick/zoom — 1–3% punch-in on heavy, ease back 100–200 ms [U].
- [ ] Rumble — short pulse, strength by tier; Celeste uses Light/Medium/Strong x Short/Medium presets [V CEL]; 50–150 ms [U].
- [ ] Damage number — pops at hit point, scale overshoot 1.2–1.5→1.0, drifts up and fades 0.5–1.0 s [U]; "works better in some games than others" [V DAN].
- [ ] Enemy health bar — instant drop + lagging ghost segment [V DAN] (see 7).
- [ ] Multi-hit pacing — front-load the feel: SNK vs Capcom gives the first hits of a super the strongest reaction [V DAN].
- Check: with numbers hidden and audio muted, a viewer can still tell a hit from a miss and a light from a heavy.

## 3. Critical hit vs normal
- [ ] Add a layer, don't just scale — e.g. normal = flash+spark+sound; crit = + longer hit-stop (x1.5–2), bigger number in a different colour/weight, distinct sound layer (higher transient or sub thump), extra particle type, slightly more trauma [U]. Why: R5 — a tier is a new layer [V RIOT hierarchy principle].
- [ ] Smash precedent: sweetspots carry a larger hitlag multiplier than sourspots (Marth's tip) [V SAK]; electric x1.5 [V SSB].
- [ ] Number treatment — crit number 1.3–2x size, punchier overshoot, optional "!" [U].
- [ ] Frequency guard — if crit chance > ~30%, demote crit feedback so it stays special [U].

## 4. Miss / whiff
- [ ] Swing still fully animated with whoosh [U] — input acknowledged (R1).
- [ ] Deliberate absence — no hit-stop, no shake, no impact sound — the contrast *is* the feedback [U; follows V SAK: stop only on contact].
- [ ] Recovery exposure — whiff recovery is the punish window [V DS3 for enemies].
- [ ] RNG miss (RPG/tactics) — "Miss"/"Dodge" text, target sidestep animation, soft swish [U]. Never silent.
- [ ] Near-miss — Peggle's fever cam zooms/slow-mos on a narrow miss [V2] — optional drama for decisive shots.

## 5. Ranged shot
- [ ] Muzzle flash — 1–3 f, bright, slightly randomised shape/rotation [U; named step in V2 NIJ].
- [ ] Recoil on shooter — weapon/character pushed back "a few pixels" [V SURVEY citing Nijman]; weapon snaps back with ease-out [U].
- [ ] Camera kick — opposite to fire direction [V2 NIJ]; small trauma add 0.05–0.15 for automatic fire [U].
- [ ] Projectile readability — bigger, brighter than "realistic" (Nijman step 1 "increase bullet size" [V2]); tip is the focal point and direction readable even in a still frame, e.g. blurred tail [V RIOT]; enemy projectiles in a reserved high-contrast colour [U].
- [ ] Tracer/trail — for fast or hitscan shots, a line that fades in 2–6 f [U].
- [ ] Sound — bass-heavy transient + tail, pitch-varied (R9) [U].
- [ ] Casing/smoke permanence — shells persist [V2 NIJ "permanence"].
- [ ] Impact — on-hit stack from §2 (lighter hit-stop: projectiles get less [V SAK]); on wall: spark, decal, ricochet sound [U].
- [ ] Fire-rate/accuracy feel — Nijman: higher rate of fire, less accuracy, more enemies [U recollection].
- [ ] Empty/reload — dry click, reload has its own 2–3 beat sound sequence [U].

## 6. Player takes damage
- [ ] Hit-stop — slightly longer than when dealing the same hit, 4–10 f [U] — makes the player notice.
- [ ] Flash + hurt pose + knockback away from source [V DAN pain reaction] — knockback also separates player from the threat.
- [ ] I-frames — 0.67 s (Terraria default) to ~2 s (Legacy of the Wizard) [V2]; typical 0.5–1.5 s [U] — prevents stacked hits; makes the game feel fairer.
- [ ] I-frame blink — sprite alpha/visibility toggles; keep ≤ 3 flashes/s if the sprite is large on screen, or use a steady translucency/outline instead [V WCAG/XAG118 thresholds; application U].
- [ ] Screen-edge vignette/flash — red-tinted edge pulse 150–300 ms, never full-screen saturated red [U; red-flash limits V WCAG].
- [ ] Directional indicator — arc/arrow at screen edge pointing to the source, 1–2 s fade (first/third-person and top-down with off-screen threats) [U].
- [ ] Camera shake — trauma 0.3–0.6, larger than dealing damage [U]; Celeste shakes on death/hazards [V CEL].
- [ ] Rumble — stronger and longer than for dealing damage [V DAN lists controller shake; values U].
- [ ] Sound — distinct hurt vocal/impact; brief low-pass duck of music on heavy hits [U].
- [ ] Health bar — instant drop + delayed ghost chunk: trailing coloured segment holds ~0.3–0.6 s then drains over ~0.3–0.5 s [timings U]; "makes big hits feel harder even though total damage is the same" (SF Alpha 3); Virtua Fighter shows last hit vs whole combo in two shades [V DAN].
- [ ] Bar shake/flash — the HUD element itself jolts [U].

## 7. Low health state
- [ ] Persistent but calm vignette, pulsing ≤ 1–2 Hz [U; stay under 3 Hz V WCAG].
- [ ] Heartbeat / low-pass filtered audio; avoid a piercing looped beep [U].
- [ ] Health bar pulses or changes colour + icon (not colour alone) [U; multi-channel principle V XAG110/103].
- [ ] Optional mechanical mercy — hidden extra effective HP on the last sliver, last-hit protection [U; in the spirit of V2 DC "cheating for the player"].
- [ ] Exit cue — clear relief sound/visual when healed above threshold [U].

## 8. Death and respawn
- [ ] Freeze — 150–500 ms hit-stop or slow-mo on the killing blow [U].
- [ ] Death pose/burst — character breaks apart / ragdoll [V SURVEY lists ragdoll]; Celeste: `level.Shake()` + rumble Light/Medium, speed zeroed [V CEL].
- [ ] Audio — music ducks or cuts; distinct death sting [U].
- [ ] Time to retry — fast: fade/wipe and respawn in ~1 s for high-lethality games [U]; long only when death is rare.
- [ ] Respawn — spawn-in effect, brief invulnerability 1–2 s, camera already positioned, input live immediately and buffered [U].
- [ ] Keep it cheap — death feedback must not punish beyond the death (no long unskippable screens) — R6.

## 9. Enemy death
- [ ] Longer hit-stop on the killing blow than on normal hits (top of tier) [U; scaling V SAK].
- [ ] Final flash then pop — sprite flashes white, then burst/dissolve/ragdoll launched along the hit direction [U; ragdoll V SURVEY].
- [ ] Explosion variety — Nijman: 33% chance enemies explode harmlessly on death [V2 NIJ].
- [ ] Corpse/debris permanence [V2 NIJ; V SURVEY].
- [ ] Death sound distinct from hit sound, lower/heavier [U].
- [ ] Drops — burst outward in an arc with bounce, 150–300 ms delay before magnet engages so the player sees them [U].
- [ ] Kill confirm UI — small hit-marker variant / counter tick [U].
- [ ] Bigger shake than a hit, scaled by enemy size; boss kill = climactic tier (slow-mo, music change) [U; tiering R5].

## 10. Jump and land
- [ ] Coyote time — 0.1 s / 6 f in Celeste code [V CEL] (5 f per wiki citing Thorson [V2]); 0.3 s Neon White [V2] — forgives late presses.
- [ ] Jump buffer — Mario 1–2 f; Braid 0.23 s [V SURVEY]; Celeste ~0.08 s [U] — forgives early presses.
- [ ] Variable height — hold to sustain: Celeste `VarJumpTime = 0.2 s`, releasing ends the sustain [V CEL].
- [ ] Apex hang — gravity halved while |vy| < 40 px/s and jump held [V CEL, V THOR] — more air control at the top.
- [ ] Fall speed cap — MaxFall 160 px/s vs gravity 900 px/s² [V CEL]; falling faster than rising: fall gravity x1.5–2.5 [U].
- [ ] Corner correction — 4 px nudge when clipping a ceiling corner [V CEL].
- [ ] Take-off stretch — scale (0.6, 1.4) [V CEL].
- [ ] Take-off dust — 4 particles at feet [V CEL]; jump sound.
- [ ] Landing squash — up to (1.6, 0.4) scaled by fall speed [V CEL]; recover ~100–150 ms [U].
- [ ] Landing dust — 8 particles when fall speed ≥ half max [V CEL]; landing thud; rumble Light/Short [V CEL].
- [ ] Camera — hold vertical during jump, snap to platform on landing (platform snapping) [V KEREN].
- [ ] Wall-jump leniency — 2–3 px detection (≈ quarter tile) [V CEL/THOR]; lift momentum stored "a few frames" after a platform stops [V THOR].

## 11. Dash / dodge
- [ ] Instant start — 3 f freeze (0.05 s) on dash begin [V CEL] — a micro-anticipation that also lets the player aim.
- [ ] Duration / cooldown — 0.15 s dash, 0.2 s cooldown, 240 px/s (vs. run speed far lower) [V CEL].
- [ ] I-frames — DS3 medium roll 433 ms from frame 1 [V DS3]; shorter for dashes 100–250 ms [U].
- [ ] Rumble Strong/Medium on start [V CEL].
- [ ] Directional camera shake along dash vector, 0.2 s [V CEL].
- [ ] Displacement/distortion ring at origin, QuadOut [V CEL].
- [ ] Afterimages/trail — 3–5 ghost sprites fading over 150–300 ms [U]; skid dust every 0.02 s when sliding [V CEL].
- [ ] Stretch along travel direction [U]; whoosh sound.
- [ ] Momentum kindness — preserve pre-dash speed if it was higher [V CEL]; 4 px dash corner correction [V CEL].
- [ ] Ready indicator — character tint/hair colour or small flash when dash is restored [U recollection of Celeste].
- [ ] Perfect-dodge bonus tier — brief slow-mo + chime when dodging inside the active window [U].

## 12. Pickup / collect
- [ ] Idle attract — bob/sparkle/glint so it reads as collectable [U].
- [ ] Magnet — pulls from 1.5–3 body widths, accelerating (ease-in) [U] — R3 generosity.
- [ ] Collect pop — scale up 1.2–1.5x and vanish in 80–150 ms, small particle burst [U].
- [ ] Sound — short bright blip; rising pitch per consecutive pickup, one semitone = x1.06 per step [V PITCH]; reset after ~1 s gap [U].
- [ ] Fly-to-counter — icon travels to the HUD counter over 300–600 ms on a curved path; counter increments on *arrival* [U].
- [ ] Counter reaction — punch-scale 1.2–1.3x, count-up tick [U].
- [ ] Haptic tick — very light, optional [U].
- [ ] No hit-stop, no shake for common pickups — R5.

## 13. Currency / XP gain
- [ ] Source burst — orbs/coins spray out then home in after 150–300 ms [U].
- [ ] Staggered arrival — arrive over 300–800 ms, each with a pitch-rising tick [V PITCH principle].
- [ ] Number roll-up — count over 0.3–1.0 s regardless of amount (ease-out), skippable [U].
- [ ] Bar fill — smooth fill with a leading glow; overflow carries into the next level [U].
- [ ] "+N" floating text near the source or counter [U].

## 14. Level-up
- [ ] Climactic tier (rare) — brief slow-mo or 200–400 ms pause *if* it will not get the player killed; otherwise non-blocking [U; R6].
- [ ] Radial burst/pillar of light from the character, shockwave ring [U].
- [ ] Fanfare sting, layered above music, ducking it [U].
- [ ] Bar flashes, empties, refills with overflow [U].
- [ ] Mechanical reward on the beat — heal, small AoE knockback, or brief invulnerability so the pause is safe [U].
- [ ] Choice UI (if any) appears after the burst, pauses the sim, with inputs not carried over from combat mashing (≥ 200–300 ms input guard) [U].

## 15. Combo / streak
- [ ] Counter — pops (scale 1.3→1.0) on each increment; grows/changes colour at thresholds [U].
- [ ] Rising pitch per step [V PITCH; V2 PEG]; cap or follow a scale (Peggle 2 diatonic to the harmony) [V2].
- [ ] Timeout bar — visible decay timer so the player can see the window [U].
- [ ] Escalation — add layers at milestones (x5, x10...): music layer, screen-edge glow, announcer [U].
- [ ] Break — distinct deflating sound, counter shatters/drops; mild, not punishing [U].
- [ ] Combo damage readout — second bar shade for total combo damage [V DAN, Virtua Fighter].

## 16. Cooldown ready
- [ ] Visible progress — radial sweep/fill while cooling [V SURVEY names cooldown visualisation].
- [ ] Ready flash — icon flash/shine sweep + scale pop 1.1–1.2x, 150–250 ms [U].
- [ ] Soft "ready" chime, quiet, distinct per ability if few abilities [U].
- [ ] In-world cue — character glint/weapon glow so the player need not look at the HUD [U].
- [ ] Denied press — dull click + icon shake when pressed while cooling; buffer the press if < ~200 ms remains [U; R2].

## 17. Ability cast
- [ ] Anticipation — gather particles, rising sound, pose [V TELE describes charge-up pattern]; duration proportional to power.
- [ ] Release — flash, shockwave, camera kick, bass hit [U].
- [ ] Area clarity — indicator matches the true hit area exactly [V RIOT].
- [ ] Noise by importance — high-impact spells may be loud; routine ones quiet [V RIOT].
- [ ] Follow-through — lingering embers/smoke that fade without covering gameplay [U; R6].
- [ ] Resource UI — mana/energy bar drops with a ghost chunk like health [U].

## 18. Block / parry
- [ ] Block — shorter hit-stop than a clean hit, with a distinct metallic clank and sparks; reduced knockback; shield-specific hitlag multiplier 0.67 in Smash Ultimate [V SSB].
- [ ] Guard meter feedback — bar chip + shake [U].
- [ ] Parry (timed) — top-tier feedback: longer freeze (8–15 f) or brief slow-mo, bright flash at contact, unique high-pitched ring, attacker staggers into a long punish window, strong rumble, camera punch-in [U].
- [ ] Parry window — clearly learnable; ~6–12 f start, generous early in the game [U]; attack signal must be readable to make it fair [V DS3].
- [ ] Guard break — opposite sting: crunch sound, long stagger, flash [U].

## 19. Charge-and-release
- [ ] Charge start — immediate cue on press (R1).
- [ ] Charge progress — growing glow/particles converging, rising pitch tone, character shake increasing, optional light rumble ramp [U; pitch-as-information V PITCH].
- [ ] Stage thresholds — distinct flash + "ding" at each charge level [U].
- [ ] Full charge — steady state cue (pulsing glow) so holding is readable [U].
- [ ] Release — everything scales with charge level: hit-stop, trauma, recoil, sound layer count [R5/R11].
- [ ] Movement trade-off — slow the player while charging to sell weight [U].

## 20. Turn-based action (card play, tile match, cascade)
- [ ] Hover/pick-up — card lifts, scales 1.1–1.2x, tilts with drag velocity [U; physicality V2 HS].
- [ ] Valid-target highlight while dragging [U].
- [ ] Commit — card slams with overshoot and settle (bounce/over-rotation are Hearthstone's unifying cues [V2 HS]); board dust/shake scaled by card cost [U].
- [ ] Resolve in sequence — one effect at a time, 100–300 ms apart, so cause→effect reads; speed up when many resolve; allow fast-forward [U].
- [ ] Match/clear — pieces pop with 50–100 ms stagger, particles in piece colour [U].
- [ ] Cascade escalation — each chain step raises pitch [V PITCH; V2 PEG] and adds a tier of intensity; chain counter text ("x3") [U].
- [ ] Gravity fall — pieces fall with ease-in and a 1-bounce settle [U].
- [ ] Input during resolution — either buffer the next move or clearly lock; never silently drop [R2/R6].
- [ ] Opponent turn — same clarity, faster; never hide what happened [U].

## 21. Puzzle success / fail
- [ ] Success — pieces lock with a click, cascade "ripple" through the solved elements, ascending chord, brief glow; world reacts (door opens) within ~0.5 s so the link is clear [U].
- [ ] Peggle model — slow-mo, zoom, and a music sting at the decisive moment ("Extreme Fever") [V2].
- [ ] Fail (invalid move) — short shake of the offending piece (2–3 oscillations, 150–250 ms), soft "nope" sound, piece returns with ease-out; no loss of control [U].
- [ ] Fail (level lost) — gentle; fast retry (R6).
- [ ] Partial progress — each correct step gives a small confirm so the player learns [U].

## 22. Purchase / upgrade
- [ ] Affordability — clear can/can't-afford state before the press [U].
- [ ] Press — button press-in + cash/"ka-ching" sound [U].
- [ ] Currency drain — counter rolls down; coins fly from counter to item (reverse of pickup) [U].
- [ ] Item reaction — item pops, shines, stat numbers tick up with a green delta shown for ~1 s [U]; Hearthstone's shop "rocks and turns" physically [V2 HS].
- [ ] Insufficient funds — price flashes/shakes, dull sound; no state change [U].
- [ ] Rarity scaling — bigger reveal for rarer items (R5).

## 23. Build / place
- [ ] Ghost preview — translucent, snapped to grid, green/red validity with an icon or pattern (not colour only) [U; multi-channel V XAG110/103].
- [ ] Place — drop from slight height with squash on landing, dust ring, thunk; scale overshoot 1.1→1.0 over ~150 ms [U].
- [ ] Neighbours react — adjacent tiles bump/connect visibly [U].
- [ ] Invalid — ghost shakes, error blip [U].
- [ ] Rapid placement — pitch-varied sounds (R9); drag-to-place supported [U].
- [ ] Completion (timed builds) — "ready" pop and chime like cooldown ready [U].

## 24. Door / chest open
- [ ] Interact prompt appears in range; highlight outline [U].
- [ ] Anticipation — chest shakes/rattles 200–500 ms, sound builds [U].
- [ ] Open — lid snaps with overshoot, light burst from inside, sound hit [U].
- [ ] Contents — items arc out one by one (staggered 80–150 ms), each with its own tier of fanfare by rarity [U].
- [ ] Door — handle sound, creak, slam/settle; camera cue toward what opened if remote (cue focus [V KEREN]).
- [ ] Skippable / fast on repeat — first chest can be long, the hundredth must be quick (R5/R6).

## 25. Checkpoint / save
- [ ] Activation — object transforms (flag raises, flame lights) with a pop, short chime, small particle burst [U].
- [ ] Persistent state — stays visibly lit so the player knows it is active (permanence [V SURVEY]).
- [ ] Non-blocking — no pause; brief unobtrusive "Saved" indicator in a corner 1–2 s [U].
- [ ] Optional heal with its own visible feedback [U].
- [ ] Camera may weight toward checkpoints as cues [V KEREN].

## 26. Win / lose round
- [ ] Decisive moment — slow-mo / long freeze on the final blow or final piece; zoom to it [V2 Peggle; U values 0.5–1.5 s].
- [ ] Music — stinger then victory/defeat theme; cut or duck gameplay music [U].
- [ ] Banner — text scales in with overshoot; confetti/particles (win) or desaturation (lose) [U].
- [ ] Results — stats count up sequentially with ticks, skippable on any press; rewards fly to counters (§13) [U].
- [ ] Input guard — ignore inputs for ~300–500 ms after the banner appears so mashing from gameplay does not skip it; then accept immediately [U].
- [ ] Lose — shorter, softer, with the fastest route back to play; show progress made [U].
- [ ] Flash safety — confetti/flash sequences obey ≤ 3 flashes/s [V WCAG].

---

# Part 3 — Surprising or contested points

1. **Hard numbers are scarce in primary sources.** The canonical talks (Nijman, Jonasson & Purho) are qualitative; the academic survey can only cite "a frame or two", "a few pixels", "a few frames". Real numbers come from shipped code/data (Celeste source, Smash formulas) and one analytical article (DS3). Most numeric "rules of thumb" circulating online are unsourced.
2. **Celeste coyote time: 5 or 6 frames.** Source constant is 0.1 s (6 f at 60 fps) [V]; a wiki attributing to Thorson says 5 f [V2]. Wall-jump distance likewise: 3 px in code vs "2 pixels" in Thorson's article.
3. **Fighting-game hit-stop is far longer than most action games should use.** Smash Ultimate gives 15 f for a 15% hit and caps at 30 f; Capcom's illustrative 8/12/16 f. Sakurai says he would like *more* but multi-player limits it; Ultimate shortens hitlag as player count rises. For games with many hits per second these values are too long — hence my [U] lower tiers.
4. **More juice is not monotonic.** Kao's large study: none and extreme both hurt player experience. Purho also gave a counter-talk ("Don't Juice It or Lose It" exists on GDC Vault) arguing polish can cost something.
5. **Three slightly different flash thresholds.** All agree on >3 flashes/s; area differs: WCAG ~25% of a 10° field (a small region, ~341x256 px at 1024x768), Xbox ~20% of screen, GAG 25% of screen. Use the strictest: treat any fast flash larger than a character as regulated.
6. **Shake exponent and attribution.** The trauma² (or ³) model is universally attributed to Eiserloh's GDC 2016 talk, but I could only verify it through an implementation write-up, not the slides. The 2D-translational vs 3D-rotational advice is from my recollection of the talk [U].
7. **Hitboxes: bigger vs honest.** DS3 analysis praises oversized hitboxes for power; Riot insists indicators match hitboxes exactly. Resolution used here: generous for the player's own offence and pickups, exact for threats the player must dodge.
8. **Celeste uses very little shake.** A game famous for feel relies on 3-frame freezes, squash/stretch, dust, displacement rings, rumble, and forgiveness — directional shake only on dash and special events.
