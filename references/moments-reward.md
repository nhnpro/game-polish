# Reward and resolution moments — feedback layers

One rule per layer for pickups, currency and XP, level-up, combos, turn-based actions, puzzles, purchases, building, opening, checkpoints and round end, in firing order. Frame counts assume 60 fps.
Almost every number here is "(tuning start, unverified)": no source was located, so start there and tune. Count-up and fly-to-counter timing is in motion-feedback; principles are in game-feel; option details are in accessibility.

## Contents

- §1 Pickup — idle attract and magnet
- §2 Pickup — collect pop
- §3 Pickup — rising-pitch blip
- §4 Pickup — counter reacts on arrival
- §5 Currency gain — burst out, then home in
- §6 Currency gain — staggered arrival with rising ticks
- §7 XP gain — count up and carry overflow
- §8 Level-up — climactic but never blocking in danger
- §9 Level-up — burst, fanfare and a reward on the beat
- §10 Level-up — choice screen with an input guard
- §11 Combo — counter pop and rising pitch
- §12 Combo — visible timeout and milestone layers
- §13 Combo — mild break
- §14 Turn-based action — pick-up and valid targets
- §15 Turn-based action — commit with overshoot and settle
- §16 Turn-based action — resolve one effect at a time
- §17 Turn-based action — tile match: staggered clear and settling fall
- §18 Turn-based action — cascade: escalate each chain step
- §19 Turn-based action — input during resolution and opponent turns
- §20 Puzzle success — lock, ripple and world reaction
- §21 Puzzle fail — invalid move
- §22 Puzzle fail — level lost
- §23 Purchase — affordability before and after the press
- §24 Purchase — press and currency drain
- §25 Purchase — item reaction and rarity scaling
- §26 Build — ghost preview with validity
- §27 Build — placement thunk and neighbour reaction
- §28 Build — rapid placement and completion
- §29 Chest open — prompt and anticipation
- §30 Chest open — lid snap and staggered contents
- §31 Chest open — short on repeat
- §32 Door open — sound sequence and camera cue
- §33 Checkpoint — activation and persistent state
- §34 Checkpoint — non-blocking save notice
- §35 Win round — decisive moment and music
- §36 Win round — banner with input guard and flash safety
- §37 Win round — results in sequence, skippable
- §38 Lose round — shorter, softer, fastest way back

## §1 Pickup — idle attract and magnet
**Rule:** Make collectables bob, sparkle or glint while idle, and pull them toward the player from about 1.5–3 body widths (tuning start, unverified) with accelerating motion.
**Why:** The idle motion tells the player the object can be collected; the magnet tells them a near pass counts. Static pickups look like scenery and exact-contact pickups get missed.
**Check:** Pickups have an idle animation and a collection radius larger than their art; magnet speed increases over time. On screen: running close to a pickup collects it.
**Wrong → Right:** A static coin collected only on exact overlap → a bobbing, glinting coin that accelerates toward the player from 1.5–3 body widths (tuning start, unverified).
**Source:** https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3 ; magnet range and idle motion (unverified)

## §2 Pickup — collect pop
**Rule:** On collection scale the pickup up to about 1.2–1.5× and remove it within 80–150 ms (tuning start, unverified) with a small particle burst; use no hit-stop and no shake for common pickups.
**Why:** Confirms the item was taken at the spot it was taken. Common pickups happen constantly, so anything heavier than a pop breaks the feedback budget.
**Check:** The collect handler plays a short scale-and-vanish and a burst, and does not call hit-stop or add trauma. On screen: collecting a row of coins does not shake or stall the game.
**Wrong → Right:** The coin disappears on the contact frame, or every coin shakes the screen → a 1.2–1.5× pop over 80–150 ms (tuning start, unverified) with a few particles and no camera or time effect.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; pop values (unverified)

## §3 Pickup — rising-pitch blip
**Rule:** Play a short bright sound per pickup and raise its pitch one step for each consecutive pickup (1 semitone = ×1.06), resetting after a gap of about 1 s (tuning start, unverified) and capping the rise at about 12 semitones (tuning start, unverified).
**Why:** Tells the player a streak of pickups is building, by ear. One identical blip repeated quickly becomes painfully repetitive.
**Check:** A consecutive-pickup counter feeds the pitch, with a reset timer and a cap. On screen: running through a line of coins plays a rising run that restarts after a pause.
**Wrong → Right:** The same sample at the same pitch for every coin → each coin ×1.06 above the last, capped, reset after about 1 s (tuning start, unverified); Peggle raises pitch per peg hit.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; https://patents.google.com/patent/US8128476 ; reset gap and cap (unverified)

## §4 Pickup — counter reacts on arrival
**Rule:** Send the collected icon to its counter and increase the counter when the icon arrives, with a small punch on the counter — see motion-feedback for timing.
**Why:** Shows where the item went and connects the world event to the number. A counter that changes with no visible cause is not noticed.
**Check:** The counter value shown changes on the arrival event, not on the collect event. On screen: the eye is led from the pickup to the counter and the counter moves when the icon reaches it.
**Wrong → Right:** The total changes silently in a corner at the moment of pickup → the icon travels to the counter and the counter punches and increments on arrival.
**Source:** No source located in the research; layer is a tuning start (unverified)

## §5 Currency gain — burst out, then home in
**Rule:** Spray coins or orbs outward from the source, wait 150–300 ms (tuning start, unverified), then home them to the player or counter.
**Why:** Shows the size of the reward before it is collected. Currency that is added instantly is never seen, so the reward does not register.
**Check:** Reward objects get an outward velocity and a homing delay. On screen: the amount of loot is visible for a moment before it flies in.
**Wrong → Right:** The total jumps with no objects shown → coins burst out, hang for 150–300 ms (tuning start, unverified), then home in.
**Source:** No source located in the research; values are tuning starts (unverified)

## §6 Currency gain — staggered arrival with rising ticks
**Rule:** Make the pieces arrive one after another rather than all at once, each with a tick whose pitch rises per arrival — see motion-feedback for the spread.
**Why:** Lets the player feel the amount: more pieces means a longer, higher run. Simultaneous arrival collapses a big reward into one sound.
**Check:** Arrival times are spread and each arrival calls a sound with a stepped pitch (1 semitone = ×1.06) up to a cap. On screen: a large reward sounds longer and climbs higher than a small one.
**Wrong → Right:** All coins land on one frame with one sound → staggered arrivals with a rising tick per coin.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting

## §7 XP gain — count up and carry overflow
**Rule:** Count the total up and fill the bar smoothly rather than snapping (see motion-feedback), show a "+N" near the source or counter, and carry overflow into the next level.
**Why:** Shows how much was gained and how close the next level is. A bar that snaps, or that discards overflow, hides progress the player earned.
**Check:** Gained amount is displayed as a delta; fill animates; XP beyond the level threshold is applied to the next level. On screen: a gain that crosses a level fills, rolls over and keeps filling.
**Wrong → Right:** The bar jumps to its new value and excess XP is lost at level-up → "+N" appears, the bar fills, rolls over at the threshold and continues with the remainder.
**Source:** No source located in the research; layer is a tuning start (unverified)

## §8 Level-up — climactic but never blocking in danger
**Rule:** Treat level-up as a top-tier event, but use a pause or slow-motion of 200–400 ms (tuning start, unverified) only if it cannot get the player killed; otherwise keep it non-blocking.
**Why:** Marks a rare, earned event. A pause or popup that takes control in the middle of a fight turns the reward into a death.
**Check:** The level-up handler does not swallow inputs; any pause is short, safe and buffered. On screen: levelling up mid-fight never causes a hit the player could not avoid.
**Wrong → Right:** A modal popup interrupts combat and eats the dodge press → a 200–400 ms (tuning start, unverified) beat only when safe, otherwise an effect around the character while play continues.
**Source:** https://arxiv.org/abs/2011.09201 ; https://kirsturino.github.io/home/blog/gamefeel1.html ; pause length (unverified)

## §9 Level-up — burst, fanfare and a reward on the beat
**Rule:** Emit a radial burst or pillar of light with a shockwave ring from the character, play a fanfare layered above the ducked music, flash and refill the XP bar with overflow, and grant a mechanical reward on the same beat (heal, small knockback around the player, or brief invulnerability).
**Why:** Tells the player and anyone watching that the character just got stronger. The mechanical reward also makes the moment safe.
**Check:** The handler triggers a character-centred effect, a fanfare with music ducking, a bar animation and a gameplay effect in the same tick. On screen: a level-up is noticeable while looking at the character.
**Wrong → Right:** Only the level number in the interface changes → burst and ring from the character, a fanfare over ducked music, the bar flashing and refilling, and a heal or knockback.
**Source:** No source located in the research; layers are tuning starts (unverified)

## §10 Level-up — choice screen with an input guard
**Rule:** If a choice screen follows, show it after the burst, pause the simulation, and ignore inputs for at least 200–300 ms (tuning start, unverified) so presses carried over from combat do not pick an option.
**Why:** Protects the player's choice. Without the guard, the attack button they were mashing selects the first upgrade before they have read it.
**Check:** The choice screen opens with an input-guard timer and the simulation is paused. On screen: mashing attack through a level-up does not select anything.
**Wrong → Right:** The upgrade menu opens under the player's thumb and the next attack press confirms the default → inputs ignored for 200–300 ms (tuning start, unverified), then accepted.
**Source:** No source located in the research; value is a tuning start (unverified)

## §11 Combo — counter pop and rising pitch
**Rule:** Pop the combo counter on each increment (scale 1.3 settling to 1.0; tuning start, unverified) and raise the hit or collect sound's pitch per step, capped or following a musical scale.
**Why:** Tells the player the streak grew, by eye and by ear. A counter that changes silently is ignored in the middle of the action.
**Check:** Each increment triggers a scale animation and feeds the pitch step with a cap. On screen: a long combo sounds like it is climbing and the counter visibly kicks.
**Wrong → Right:** The counter text changes with no motion and every step sounds the same → a 1.3→1.0 pop (tuning start, unverified) and pitch ×1.06 per step; Peggle 2 walks an ascending scale matched to the music's harmony.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; https://patents.google.com/patent/US8128476 ; pop scale (unverified)

## §12 Combo — visible timeout and milestone layers
**Rule:** Show the combo's remaining time as a visibly draining bar, grow or recolour the counter at thresholds, and add a new layer at milestones such as ×5 and ×10 (a music layer, a screen-edge glow, an announcer).
**Why:** The timer tells the player how long they have to keep the streak alive; milestone layers tell them it has reached a new level. A hidden timer makes the combo end feel arbitrary.
**Check:** A timeout indicator is bound to the combo timer; milestone thresholds trigger one-shot additions, not just bigger versions of the same effect. On screen: the player can see the window closing.
**Wrong → Right:** The combo resets without warning and ×10 looks like any other step → a draining bar beside the counter and a new layer at ×5 and at ×10.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; layers and thresholds (unverified)

## §13 Combo — mild break
**Rule:** When the combo breaks play a distinct deflating sound and drop or shatter the counter, without shake, flash or loss of control.
**Why:** Tells the player the streak ended so they know to start again. A harsh break punishes twice; a silent one leaves them thinking the combo is still running.
**Check:** The break branch has its own sound and counter animation and triggers no camera or time effect. On screen: the end of a combo is noticed but does not interrupt play.
**Wrong → Right:** The counter silently returns to zero, or the screen flashes red → a soft deflating sound and the counter falling away.
**Source:** No source located in the research; layer is a tuning start (unverified)

## §14 Turn-based action — pick-up and valid targets
**Rule:** When a card or piece is hovered or picked up lift it, scale it to about 1.1–1.2× (tuning start, unverified) and tilt it with drag velocity, and highlight valid targets while it is dragged.
**Why:** Tells the player which piece they hold and where it can go before they commit. Pieces that slide flat under the pointer feel like spreadsheet cells.
**Check:** Hover and drag states change scale, height and rotation; a valid-target query drives highlights during drag. On screen: the held piece stands out and legal destinations are marked.
**Wrong → Right:** The card follows the pointer unchanged and targets are unmarked → the card lifts to 1.1–1.2× (tuning start, unverified), tilts as it moves, and legal targets glow.
**Source:** https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an ; scale and highlight (unverified)

## §15 Turn-based action — commit with overshoot and settle
**Rule:** When a card or piece is committed land it with overshoot and a settle, and scale the board's reaction (dust, small shake) with the card's cost or importance.
**Why:** Tells the player the move is locked in and how big it was. A piece that stops dead in its slot gives no sense of commitment.
**Check:** The place animation uses an overshooting curve and a parameter tied to cost drives the board reaction. On screen: a cheap card taps down and an expensive one slams.
**Wrong → Right:** The card moves linearly to its slot and stops → a slam with overshoot and settle; bounce and over-rotation are the physical cues that unify Hearthstone's interface.
**Source:** https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an ; cost scaling (unverified)

## §16 Turn-based action — resolve one effect at a time
**Rule:** Resolve effects in sequence about 100–300 ms apart (tuning start, unverified), speed up when many resolve, and allow fast-forward.
**Why:** Lets the player read cause and effect: this card did that. Simultaneous resolution makes the outcome look arbitrary; fixed slow pacing becomes a wait.
**Check:** Effects are queued with a per-step delay that shrinks as the queue grows; a fast-forward or skip input exists. On screen: after a complex play the player can say what caused each change.
**Wrong → Right:** All damage, draws and deaths apply on one frame → one effect per step, 100–300 ms apart (tuning start, unverified), faster for long chains, skippable.
**Source:** https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an ; step spacing (unverified)

## §17 Turn-based action — tile match: staggered clear and settling fall
**Rule:** Pop matched pieces with a 50–100 ms stagger (tuning start, unverified) and particles in the piece colour, then drop the pieces above with ease-in and a single bounce on settling.
**Why:** The stagger shows which pieces formed the match and in what order; the fall shows how the board changed. An instant clear and refill leaves the player unable to follow.
**Check:** Clear animations are offset per piece; the fall uses an accelerating curve with a settle. On screen: the match shape is readable as it clears and the new board state is traceable.
**Wrong → Right:** Matched tiles vanish together and replacements appear in place → pops 50–100 ms apart (tuning start, unverified), then an accelerating fall with one bounce.
**Source:** No source located in the research; values are tuning starts (unverified)

## §18 Turn-based action — cascade: escalate each chain step
**Rule:** On each successive chain step raise the clear sound's pitch (1 semitone = ×1.06), add a tier of intensity, and show a chain counter such as "x3"; keep the big finish for the end of the chain.
**Why:** Tells the player the chain is growing and that later steps are worth more. Flat feedback makes a long cascade feel like a series of unrelated matches.
**Check:** Chain depth feeds pitch and the feedback tier; a chain label is shown from the second step. On screen: a cascade audibly climbs and visibly grows.
**Wrong → Right:** Every cascade step looks and sounds like the first → pitch up one step per chain link with a growing effect and an "x3" label; Peggle raises pitch per peg hit.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; https://patents.google.com/patent/US8128476 ; chain label and tiering (unverified)

## §19 Turn-based action — input during resolution and opponent turns
**Rule:** During resolution either buffer the next move or show a clear lock, never drop input silently, and show the opponent's turn with the same clarity at a faster pace.
**Why:** Tells the player whether their tap was accepted. A tap that vanishes during an animation makes them distrust the controls; a hidden opponent turn makes the board change without explanation.
**Check:** Input during resolution is queued or the interface shows a locked state; opponent actions run through the same feedback at a shorter delay. On screen: tapping during a cascade either queues the move or visibly refuses it.
**Wrong → Right:** Taps during resolution are discarded with no cue and the opponent's move is applied instantly → the move is buffered or a lock is shown, and the opponent's play animates quickly but completely.
**Source:** https://arxiv.org/abs/2011.09201 ; opponent-turn pacing (unverified)

## §20 Puzzle success — lock, ripple and world reaction
**Rule:** On solving lock the pieces with a click, run a ripple through the solved elements with an ascending chord and brief glow, and make the world react (the door opens) within about 0.5 s (tuning start, unverified); give each correct partial step a small confirm.
**Why:** Tells the player the puzzle is solved and what it unlocked. If the door opens later or elsewhere with no link, the player does not connect it to the solution.
**Check:** The solved event triggers piece feedback and the world consequence with a short delay; intermediate correct steps have their own small cue. On screen: the consequence is seen while the solution is still on screen.
**Wrong → Right:** The final piece is placed and nothing changes until the player walks away → click, ripple, chord, and the door opening within about 0.5 s (tuning start, unverified); for a decisive moment Peggle adds slow-motion, zoom and a music sting.
**Source:** https://patents.google.com/patent/US8128476 (Peggle, known second-hand) ; layers and delay (unverified)

## §21 Puzzle fail — invalid move
**Rule:** On an invalid move shake the offending piece briefly (2–3 oscillations over 150–250 ms; tuning start, unverified), play a soft negative sound and return the piece with ease-out, without taking control away.
**Why:** Tells the player which piece was wrong and that nothing was lost. A silent refusal looks like a missed input; a harsh one discourages experimenting.
**Check:** The invalid branch animates the specific piece, plays a sound, changes no state and does not lock input. On screen: the wrong piece wiggles and goes back while the player can already try again.
**Wrong → Right:** The piece snaps back with no cue, or an error dialog appears → the piece shakes 2–3 times in 150–250 ms (tuning start, unverified), a soft "nope" sounds, and it eases back.
**Source:** No source located in the research; values are tuning starts (unverified)

## §22 Puzzle fail — level lost
**Rule:** Keep the lost-level sequence gentle and short and put retry one press away.
**Why:** The failure itself is the feedback; delay and harsh effects on top of it push the player to quit.
**Check:** The fail sequence is skippable and retry is the default action. On screen: from failure to playing again takes one press.
**Wrong → Right:** A long unskippable failure animation followed by a menu → a brief soft cue and an immediate retry option.
**Source:** https://arxiv.org/abs/2011.09201

## §23 Purchase — affordability before and after the press
**Rule:** Show whether each item can be afforded before the press, and on a press with insufficient funds flash or shake the price with a dull sound and change no state.
**Why:** Tells the player what they can buy without trial and error, and why a press did nothing.
**Check:** Item state reflects current currency; the insufficient-funds branch has its own animation and sound and no side effects. On screen: unaffordable items are distinguishable at a glance, by more than colour.
**Wrong → Right:** All buy buttons look the same and an unaffordable press does nothing → unaffordable prices are marked, and pressing one shakes the price with a dull sound.
**Source:** No source located in the research; layer is a tuning start (unverified)

## §24 Purchase — press and currency drain
**Rule:** On a successful purchase press the button in, play a purchase sound, and count the currency down as it visibly moves from the counter to the item — see motion-feedback for timing.
**Why:** Shows what was paid and where it went. A total that changes silently makes the player check whether the purchase happened.
**Check:** The buy handler triggers button, sound, counter roll-down and a counter-to-item transfer effect. On screen: the cost is seen leaving the counter.
**Wrong → Right:** The number changes instantly and the item is silently added → button press-in, "ka-ching", counter rolling down and coins flowing to the item.
**Source:** No source located in the research; layer is a tuning start (unverified)

## §25 Purchase — item reaction and rarity scaling
**Rule:** Make the bought or upgraded item pop and shine, tick its stats up with the change shown as a marked delta for about 1 s (tuning start, unverified), and scale the reveal with rarity.
**Why:** Shows what the player got for their money. If only the wallet changes, the purchase feels like a loss.
**Check:** The item has a purchase animation; changed stats display a delta with a sign, not colour alone; rarity selects the feedback tier. On screen: after an upgrade the player can say which stat rose and by how much.
**Wrong → Right:** The stat text is replaced with the new value and nothing else moves → item pop and shine, stats ticking up with a delta shown for about 1 s (tuning start, unverified), and a bigger reveal for rarer items; Hearthstone's shop physically rocks and turns.
**Source:** https://gdcvault.com/play/1022036/Hearthstone-How-to-Create-an ; delta duration (unverified)

## §26 Build — ghost preview with validity
**Rule:** Before placement show a translucent preview snapped to the grid whose validity is shown by colour plus an icon or pattern, and on an invalid attempt shake the preview and play an error blip.
**Why:** Tells the player exactly where the piece will go and whether it is allowed before they commit. Colour alone is missed by some players.
**Check:** A preview object follows the cursor on the grid with a validity state that drives two cues; the invalid-place branch has feedback and no side effects. On screen: validity is readable in greyscale.
**Wrong → Right:** No preview, and an invalid click does nothing → a snapped translucent ghost marked valid or invalid by colour and icon, shaking with a blip on an invalid click.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/110 ; preview layers (unverified)

## §27 Build — placement thunk and neighbour reaction
**Rule:** On placement drop the piece from a slight height with a landing squash, a dust ring and a thunk, settling from about 1.1 to 1.0 scale over about 150 ms (tuning start, unverified), and make adjacent pieces visibly bump or connect.
**Why:** Tells the player the piece is now part of the world and how it joined its neighbours. A piece that simply appears looks like a preview that never committed.
**Check:** The place handler plays a drop animation with non-uniform squash, spawns dust, calls a sound, and notifies neighbours. On screen: placed pieces land and neighbours respond.
**Wrong → Right:** The ghost turns opaque and nothing else happens → the piece drops, squashes, settles 1.1→1.0 in about 150 ms (tuning start, unverified) with dust and a thunk, and neighbours nudge.
**Source:** No source located in the research; values are tuning starts (unverified)

## §28 Build — rapid placement and completion
**Rule:** Vary the pitch of placement sounds for rapid or drag placement, and mark a finished timed build with a ready pop and chime.
**Why:** Varied sounds keep fast building from turning into one repeating tone; the completion cue tells the player the building is usable without them watching it.
**Check:** Placement sounds go through the varied-sound helper; the build-complete event fires a one-shot cue on the building. On screen: laying a row of pieces sounds varied, and a completed build is noticed from elsewhere on the map.
**Wrong → Right:** The same thunk many times in a row and a build that finishes silently → pitch-varied placement sounds and a pop with a chime on completion.
**Source:** https://www.gamedeveloper.com/audio/the-power-of-pitch-shifting ; completion cue (unverified)

## §29 Chest open — prompt and anticipation
**Rule:** Show an interact prompt and highlight when the player is in range, and before opening shake or rattle the chest for about 200–500 ms (tuning start, unverified) with a building sound.
**Why:** The prompt tells the player the object can be used; the rattle builds expectation so the reveal lands. A chest that opens instantly gives the reward no build-up.
**Check:** A range check drives a prompt and highlight; the open sequence starts with a timed anticipation. On screen: the chest reacts before the lid moves.
**Wrong → Right:** No prompt and the lid is open on the frame of the press → prompt and outline in range, then a 200–500 ms (tuning start, unverified) rattle with rising sound.
**Source:** https://www.gamedeveloper.com/design/enemy-attacks-and-telegraphing ; duration and prompt (unverified)

## §30 Chest open — lid snap and staggered contents
**Rule:** Snap the lid open with overshoot, a light burst and a sound hit, then arc the items out one by one about 80–150 ms apart (tuning start, unverified), each with a fanfare sized to its rarity.
**Why:** Shows each item the player received and which ones matter. Items that appear all at once, or go straight to the inventory, are not seen.
**Check:** The lid animation overshoots; contents spawn on a stagger; rarity selects each item's effect and sound. On screen: every item can be identified as it leaves the chest and the rare one stands out.
**Wrong → Right:** A text list of loot replaces the chest → lid snap with light, items arcing out 80–150 ms apart (tuning start, unverified), common ones with a small pop and the rare one with a larger reveal.
**Source:** https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ ; stagger and layers (unverified)

## §31 Chest open — short on repeat
**Rule:** Make opening sequences skippable or shorter on repeats: the first chest may be long, the hundredth must be quick.
**Why:** A sequence that delights once becomes a wait when repeated, and the player starts to resent the reward.
**Check:** The open sequence accepts a skip input or has a shortened variant after the first time. On screen: opening many chests in a row does not hold the player up.
**Wrong → Right:** The same unskippable multi-second opening on every chest → full sequence on first or rare chests, a quick or skippable version on the rest.
**Source:** https://arxiv.org/abs/2011.09201 ; https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/

## §32 Door open — sound sequence and camera cue
**Rule:** Give a door a handle sound, a creak and a slam or settle, and if the thing that opened is away from the player blend the camera toward it.
**Why:** Tells the player what their action changed and where. A remote door that opens off-screen leaves the player unsure whether anything happened.
**Check:** The door has distinct start, move and end sounds; remote openings register a camera point of interest. On screen: after pulling a lever the player sees which door opened.
**Wrong → Right:** The door's collision disappears silently off-screen → handle, creak and settle sounds, and the camera weighted toward the door as a cue focus.
**Source:** https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers ; sound sequence (unverified)

## §33 Checkpoint — activation and persistent state
**Rule:** On activation transform the checkpoint (a flag rises, a flame lights) with a pop, a short chime and a small particle burst, and keep it visibly lit afterwards.
**Why:** Tells the player their progress is safe, at the moment it happens and every time they pass it again. A checkpoint that looks the same before and after leaves them unsure.
**Check:** The checkpoint has inactive and active visual states and the active state persists; activation fires a one-shot cue. On screen: an activated checkpoint is distinguishable from an unvisited one.
**Wrong → Right:** The save happens invisibly at a trigger → the flag raises with a chime and burst and stays raised.
**Source:** https://arxiv.org/abs/2011.09201 ; activation layers (unverified)

## §34 Checkpoint — non-blocking save notice
**Rule:** Never pause for a save; show a brief unobtrusive "Saved" indicator in a corner for about 1–2 s (tuning start, unverified), and give any heal at the checkpoint its own visible feedback.
**Why:** Confirms the save without interrupting play. A blocking save dialog during movement breaks flow and can drop inputs.
**Check:** Saving does not pause the simulation or open a modal; a timed corner indicator exists; a checkpoint heal triggers the normal heal feedback. On screen: the player keeps control through the save.
**Wrong → Right:** A centred "Game Saved — OK" dialog that must be dismissed → a corner indicator for 1–2 s (tuning start, unverified) while play continues.
**Source:** https://arxiv.org/abs/2011.09201 ; indicator duration (unverified)

## §35 Win round — decisive moment and music
**Rule:** Mark the final blow or final piece with slow-motion or a long freeze of about 0.5–1.5 s (tuning start, unverified) and a zoom toward it, then play a stinger and switch from gameplay music to the result theme.
**Why:** Tells the player this was the moment that decided the round. Cutting straight to a results screen throws away the peak of the match.
**Check:** The round-end event triggers a time effect and camera focus on the deciding object, then an audio transition, all scaled by player settings. On screen: the last hit is seen clearly before any banner.
**Wrong → Right:** The results screen appears on the frame the last enemy dies → 0.5–1.5 s (tuning start, unverified) of slow-motion and zoom on the final blow, then a stinger; Peggle does this with slow-motion, zoom and a music sting at the decisive moment.
**Source:** https://patents.google.com/patent/US8128476 (Peggle, known second-hand) ; duration and music layers (unverified)

## §36 Win round — banner with input guard and flash safety
**Rule:** Scale the result banner in with overshoot and celebration particles, ignore inputs for about 300–500 ms (tuning start, unverified) after it appears and then accept them immediately, and keep confetti and flash sequences at or below 3 flashes per second.
**Why:** The guard stops presses left over from gameplay skipping the result before it is seen; accepting input right after keeps it from becoming a wait. Fast flashing celebrations are a seizure risk.
**Check:** The banner opens with an input-guard timer; celebration effects have no element flashing above 3 Hz over a large area and are scaled by the flash setting. On screen: mashing through the final blow does not skip the banner, and one deliberate press does.
**Wrong → Right:** The attack press that won the round also dismisses the victory screen, under a strobing full-screen flash → a 300–500 ms (tuning start, unverified) guard, then skippable, with confetti instead of strobing.
**Source:** https://www.w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html ; guard duration and banner layers (unverified)

## §37 Win round — results in sequence, skippable
**Rule:** Reveal result stats one after another with ticks and send rewards to their counters, skippable on any press — count the totals up as described in motion-feedback.
**Why:** Lets the player take in each result and feel the reward arrive. An unskippable tally becomes a wait when rounds repeat.
**Check:** Results are queued; any press completes the sequence to its final values. On screen: one press jumps to the finished results with correct totals.
**Wrong → Right:** All stats appear at once as static text, or a tally that cannot be skipped → sequential reveal with ticks that completes instantly on a press.
**Source:** https://arxiv.org/abs/2011.09201 ; sequence layers (unverified)

## §38 Lose round — shorter, softer, fastest way back
**Rule:** Make the defeat sequence shorter and softer than the victory one (desaturation rather than flashes), show the progress made, and make retry the quickest action.
**Why:** Tells the player the round is over without punishing them further and points them back into play. A long harsh defeat screen is where players quit.
**Check:** The lose sequence is shorter than the win sequence, has no shake or red flash, shows progress, and focuses the retry action. On screen: from defeat to the next attempt is one press.
**Wrong → Right:** A long defeat animation with a red flash and the retry button buried in a menu → a brief desaturated banner, progress shown, retry focused by default.
**Source:** https://arxiv.org/abs/2011.09201 ; lose-sequence layers (unverified)
