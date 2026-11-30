# Audio feedback

UI foley, gameplay sound layering, auditory fatigue prevention, mix buses and audio-visual sync.
Applies whenever the game ships with sound. For captions and subtitle rules see accessibility.

## Contents

- §1 Keep UI foley short and crisp
- §2 Vary pitch or timbre on repeated sounds
- §3 Cap polyphony and retrigger rate on dense streams
- §4 Duck music during pause, dialogue, death and fanfare
- §5 Provide separate volume buses
- §6 Trigger sound on the visual contact frame
- §7 Distinguish UI actions by pitch contour and envelope
- §8 Keep blocked and error sounds soft, never punishing
- §9 Keep non-diegetic UI audio dry and clear of world reverb
- §10 Degrade gracefully when audio hardware or autoplay is blocked

## §1 Keep UI foley short and crisp
**Rule:** Keep routine UI sounds short: hover or focus ticks about 20–60 ms, button confirms about 80–150 ms, and panel transitions about 120–250 ms (tuning start, practitioner).
**Why:** Long UI tails overlap when a player moves quickly through a menu or inventory grid, turning crisp navigation into muddy audio soup.
**Check:** Inspect UI sound asset lengths or synth envelope durations; focus ticks ≤ 60 ms, standard confirms ≤ 150 ms. On device: rapidly move across 8 menu items; each tick stays distinct without smearing.
**Wrong → Right:** A 400 ms chime on every focus move that blurs into chords on fast d-pad scrolling → a 35 ms dry click on focus and a 110 ms confirm tone on press.
**Source:** https://www.audiokinetic.com/en/community/blog/approaching-ui-audio-ui-design-perspective-2/ ; https://www.arcellasound.com/post/the-psychology-of-ui-ux-sound-design-architecting-feedback-in-aaa-games

## §2 Vary pitch or timbre on repeated sounds
**Rule:** Apply subtle pitch randomization (about ±3–5%, tuning start) or round-robin asset variations (3+ samples) to any sound that can fire more than twice in a second, including focus ticks, footsteps, hits and pickups.
**Why:** Playing the exact same waveform repeatedly triggers instant listener fatigue ("machine-gun effect") and makes the interface feel robotic.
**Check:** Read the audio trigger code for repeated UI and gameplay sounds; each applies a pitch jitter range or cycles non-repeating sample variants. On device: tap a counter or scroll 10 rows; it sounds organic rather than robotic.
**Wrong → Right:** One static coin pickup clip played at pitch 1.0 ten times in a row → 3%–5% random pitch offset (or stepped musical scale during streaks) across 3+ sample variants.
**Source:** https://www.asoundeffect.com/game-audio-immersion/ ; https://www.strayspark.studio/blog/game-ui-ux-design-principles

## §3 Cap polyphony and retrigger rate on dense streams
**Rule:** Enforce a per-sound cooldown floor (about 40–80 ms, tuning start) and a voice cap (about 3–5 concurrent voices per event type, tuning start) when dozens of coins, hits or scroll steps fire at once.
**Why:** Uncapped simultaneous triggers clip the master bus, distort speakers and spike CPU usage during reward showers or multi-hit attacks.
**Check:** Inspect the sound playback wrapper for voice limits and minimum retrigger intervals. On device: collect 20 coins in one frame or hold down d-pad scroll; audio stays clean with zero clipping.
**Wrong → Right:** Spawning 25 overlapping coin sounds on the same frame causing digital clipping → voice cap of 4 with a 50 ms minimum interval and gentle ascending pitch.
**Source:** https://www.asoundeffect.com/game-audio-immersion/ ; https://www.audiokinetic.com/en/community/blog/approaching-ui-audio-ui-design-perspective-2/

## §4 Duck music during pause, dialogue, death and fanfare
**Rule:** Attenuate background music (about 6–12 dB, tuning start) with a smooth fade (about 150–300 ms, tuning start) whenever pause menus, spoken dialogue, defeat screens or major reward fanfares take focus, and restore smoothly on exit.
**Why:** Full-volume combat music competing with menu foley, voice lines or a victory jingle causes cognitive overload and masks important cues.
**Check:** Inspect mix snapshots or bus gain automation on pause, dialogue, death and win events. On device: pause mid-action or trigger a level-win fanfare; music steps back cleanly without an abrupt hard cut.
**Wrong → Right:** Combat music stays at 100% while the pause menu or victory fanfare plays over it → music ducks smoothly by 8 dB over 200 ms and returns when play resumes.
**Source:** https://www.arcellasound.com/post/the-psychology-of-ui-ux-sound-design-architecting-feedback-in-aaa-games ; https://gameaccessibilityguidelines.com/full-list/

## §5 Provide separate volume buses
**Rule:** Route audio through independent player-adjustable buses—at minimum Master, Music, SFX and UI (plus Voice when speech exists)—each persisted across sessions.
**Why:** Players with hearing sensitivities, streamers, and players listening to their own music need to silence music without losing gameplay cues or turn down UI clicks without muting combat.
**Check:** Inspect the audio mixer routing and settings screen; Master, Music, SFX, UI (and Voice if applicable) are independently controllable and saved.
**Wrong → Right:** A single Mute toggle or one Master slider → independent sliders for Master, Music, SFX, UI and Voice (where used).
**Source:** https://gameaccessibilityguidelines.com/full-list/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §6 Trigger sound on the visual contact frame
**Rule:** Fire impact, confirm and pickup sounds on the exact logical/visual contact frame, keeping audio-visual offset within about 20–40 ms (practitioner, empirical).
**Why:** Humans detect audio-visual desynchronization around 40–50 ms; late sound makes hits feel disconnected and buttons feel laggy even when visuals are fast.
**Check:** Confirm sound playback is triggered directly in the contact/press handler with preloaded/decoded buffers, never delayed by streaming disk I/O or end-of-animation callbacks. On device: strike a target or tap confirm; sound locks tightly to the flash/press frame.
**Wrong → Right:** Loading audio from disk on first click causing a 180 ms delay → preloaded audio buffers triggered directly on the contact or input frame.
**Source:** https://www.gamedeveloper.com/programming/programming-responsiveness ; https://arxiv.org/abs/2011.09201

## §7 Distinguish UI actions by pitch contour and envelope
**Rule:** Give focus ticks, confirms, cancels/backs and error/blocked cues distinct pitch contours and envelopes (for example rising fifth for confirm, falling interval for cancel, short low muted double-thud for blocked) rather than only changing volume.
**Why:** Distinct sonic grammar lets players navigate menus rapidly and notice errors without reading every label, and supports low-vision players relying on audio cues.
**Check:** Compare confirm, cancel and error sound designs; each differs in pitch direction and timbre, not merely loudness. On device: close your eyes and press confirm, back and a disabled button; each is unmistakably distinct.
**Wrong → Right:** Same generic beep reused for select, back and cannot-afford → crisp tick for focus, bright rising confirm, soft falling back, low muted double-thud for blocked.
**Source:** https://www.arcellasound.com/post/the-psychology-of-ui-ux-sound-design-architecting-feedback-in-aaa-games ; https://www.audiokinetic.com/en/community/blog/approaching-ui-audio-ui-design-perspective-2/

## §8 Keep blocked and error sounds soft, never punishing
**Rule:** Use a short, low-frequency muted thud or soft wooden knock for invalid moves and disabled presses, avoiding loud harsh buzzers or piercing high-frequency alarms.
**Why:** Players frequently hit boundaries, locked slots or invalid swaps while playing fast; harsh error buzzers feel scolding and induce fatigue.
**Check:** Listen to every invalid-action and disabled-button sound at normal volume; none peaks louder than confirm sounds or carries harsh high-frequency buzz.
**Wrong → Right:** Loud game-show buzzer when tapping an unaffordable shop item → soft muted low thud paired with a clear visual shortfall cue.
**Source:** https://www.arcellasound.com/post/the-psychology-of-ui-ux-sound-design-architecting-feedback-in-aaa-games

## §9 Keep non-diegetic UI audio dry and clear of world reverb
**Rule:** Route non-diegetic HUD and menu foley through a dry stereo bus bypassed from 3D world reverb, occlusion and distance attenuation (unless the UI is explicitly diegetic in the 3D scene).
**Why:** Cave reverb or muffled underwater filters applied to pause-menu clicks make the interface feel broken and detached from the player's hands.
**Check:** Inspect audio bus routing; UI bus connects directly to Master rather than the world reverb send.
**Wrong → Right:** Pause menu clicks echoing through the dungeon reverb zone → dry UI bus routed cleanly to Master.
**Source:** https://www.audiokinetic.com/en/community/blog/approaching-ui-audio-ui-design-perspective-2/

## §10 Degrade gracefully when audio hardware or autoplay is blocked
**Rule:** Wrap audio context creation, resume and playback so blocked browser autoplay, missing audio hardware or muted devices never throw uncaught errors, freeze gameplay or hide required visual feedback.
**Why:** Web browsers block audio before a user gesture, and desktop/mobile devices can lose audio output mid-session; gameplay and UI feedback must still communicate every event visually.
**Check:** Run the build with audio hardware unavailable or autoplay blocked; zero console/runtime errors occur, audio unlocks cleanly on the first user gesture, and every feedback event remains readable visually.
**Wrong → Right:** Uncaught audio-context error crashing the button click handler on first tap → guarded unlock on first gesture with complete visual feedback regardless of sound state.
**Source:** https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices
