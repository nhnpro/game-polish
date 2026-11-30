# Accessibility

Options and limits every game UI needs: reduced motion, effect intensity, flashing, subtitles, remapping, hold and timing alternatives, colour options, text scaling, high contrast, and where the settings live.
Contrast ratios: see colour-contrast. Colour-only state coding: see states. Minimum text sizes: see typography-numbers.

## Contents

- §1 A reduced-motion option replaces motion, not feedback
- §2 Shake, bob, blur, flash and full-screen effects each slide to zero
- §3 Haptics have a switch and an intensity slider
- §4 Nothing flashes more than 3 times per second over a large area
- §5 Moving backgrounds behind text can be stopped
- §6 Accessibility settings are reachable before gameplay
- §7 Subtitles are on or offered before the first audio
- §8 Subtitle lines are short, labelled and readable
- §9 Subtitle size and background are adjustable
- §10 Important non-speech sounds are captioned
- §11 Critical cues use more than one sense
- §12 Controls can be fully remapped
- §13 Every hold has a toggle alternative
- §14 The UI needs only single, separate presses
- §15 Non-gameplay timers can be avoided
- §16 Colour options change the colours, not a screen filter
- §17 Text scales to 200%
- §18 The system text size is respected on mobile
- §19 No text is baked into images
- §20 A high-contrast mode exists
- §21 Settings persist and preview their effect
- §22 Volume is split by category
- §23 Each setting has a one-line description
- §24 Fix access barriers before challenge barriers
- §25 Expose semantic names, roles and live states for UI narration

## §1 A reduced-motion option replaces motion, not feedback
**Rule:** Provide a "Reduce motion" option, defaulting to the system setting where one exists, that replaces slides, zooms, bounces and parallax with short fades or instant changes while keeping every state change perceivable.
**Why:** Large on-screen movement makes some players nauseous. Deleting all feedback instead makes presses feel dead and state changes invisible.
**Check:** Find the reduced-motion flag and confirm each translation, zoom, bounce, parallax and auto-playing loop has a fade or instant alternative. On screen: enable it; nothing moves more than a few pixels, nothing bounces or loops, and every state change is still visible.
**Wrong → Right:** 0 reduced-motion paths, or all feedback removed when it is on → popup slide replaced by a short fade, press and state changes still shown.
**Source:** https://www.w3.org/TR/WCAG22/ ; https://developer.apple.com/design/human-interface-guidelines/accessibility ; https://vercel.com/design/guidelines ; https://emilkowal.ski/ui/great-animations

## §2 Shake, bob, blur, flash and full-screen effects each slide to zero
**Rule:** Give screen shake, camera bob, motion blur, flashes and full-screen effects separate intensity sliders that go to 0, where 0 removes the effect completely, including any shake applied to the UI layer.
**Why:** These effects cause motion sickness and discomfort for some players; an on/off switch forces them to lose all of an effect when a lower level would do.
**Check:** Find one setting per effect and confirm every place the effect is triggered multiplies by it, including UI shake. On screen: set each to 0 and trigger the effect; nothing moves, blurs or flashes.
**Wrong → Right:** Hard-coded shake on the HUD layer with no setting → shake strength multiplied by a 0–100% slider, with 0 producing no shake anywhere.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117

## §3 Haptics have a switch and an intensity slider
**Rule:** Provide an on/off setting and an intensity slider for haptics, and never make vibration the only channel carrying a piece of information.
**Why:** Some players find vibration painful and many devices have none, so anything conveyed only by haptics is lost to them.
**Check:** Find the haptic settings and confirm every vibration call goes through them; each haptic cue has a visual or audio partner. On screen: turn haptics off; no information is lost.
**Wrong → Right:** Vibration triggered unconditionally → vibration scaled by the intensity setting, skipped when off, always paired with a visual or sound.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/110 ; https://gameaccessibilityguidelines.com/full-list/

## §4 Nothing flashes more than 3 times per second over a large area
**Rule:** Keep flashing to at most 3 flashes per second over about 20% or more of the screen, treat saturated red flashes more strictly, and avoid high-contrast stripe patterns over large areas.
**Why:** Flashing can trigger photosensitive seizures (about 1 in 4,000 people). A flash is a luminance change of 10% or more where the darker value is below 0.8; a flash counts as red when R/(R+G+B) is 0.8 or more.
**Check:** Review the rate and screen coverage of hit flashes, low-health pulses, reward bursts and loading effects against those thresholds. On screen: step through the worst cases frame by frame and run a photosensitivity analysis tool on them.
**Wrong → Right:** Full-screen white flash on every hit and a rapid red low-health vignette pulse → flash limited in area and to 3 per second or fewer, low-health shown by a slow pulse plus an icon.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/118 ; https://www.w3.org/TR/WCAG22/ ; https://gameaccessibilityguidelines.com/full-list/

## §5 Moving backgrounds behind text can be stopped
**Rule:** Provide a setting to pause or disable menu backgrounds, tickers and other content that moves, blinks or auto-updates behind or beside text.
**Why:** Movement behind text pulls the eye away and makes reading hard or impossible for some players.
**Check:** Find an "animate background" style option and a stop control for auto-scrolling tickers; motion lasting more than 5 s beside content can be paused, stopped or hidden. On screen: turn it off; the background behind settings text is still.
**Wrong → Right:** Looping particle or video background behind settings text with no off switch → the same background with an "Animate background" option that freezes it.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://vercel.com/design/guidelines ; https://gameaccessibilityguidelines.com/full-list/

## §6 Accessibility settings are reachable before gameplay
**Rule:** Make accessibility settings reachable on first launch, before any cutscene, tutorial or other content that needs them, by a path that is itself accessible.
**Why:** A player who needs subtitles, large text or remapping cannot get through an unskippable intro to reach the menu that would enable them.
**Check:** Trace the first-launch flow: settings are offered or reachable before the first cinematic or tutorial. On screen: on a fresh install, enable subtitles and large text and remap a control before the first cutscene.
**Wrong → Right:** Settings available only from the in-game pause menu, after an unskippable intro → first launch offers accessibility settings before any content plays.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §7 Subtitles are on or offered before the first audio
**Rule:** Turn subtitles on by default or offer them before the first spoken line, so the first cutscene is subtitled without a visit to settings.
**Why:** A deaf or hard-of-hearing player otherwise misses the opening of the game.
**Check:** Read the default value of the subtitle setting and the first-launch flow. On screen: fresh install; the first spoken line has subtitles.
**Wrong → Right:** Subtitles off by default → subtitles on by default, or a subtitle prompt on first launch.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §8 Subtitle lines are short, labelled and readable
**Rule:** Limit subtitles to 40 characters per line and 2 lines (3 exceptionally), in mixed case, with the speaker's name at each change of speaker, placed where they never cover key UI.
**Why:** Long lines cannot be read before they are replaced, and unlabelled lines do not tell the player who is speaking.
**Check:** Read the subtitle layout's line-length and line-count limits and the speaker-label logic. On screen: the longest line in the script fits within 40 characters per line and 2 lines.
**Wrong → Right:** 80-character lines with no speaker labels → lines of 40 characters or fewer, 2 lines, speaker name on each change.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104 ; https://gameaccessibilityguidelines.com/if-any-subtitles-captions-are-used-present-them-in-a-clear-easy-to-read-way/

## §9 Subtitle size and background are adjustable
**Rule:** Make subtitle text at least the platform text minimum by default, scalable to 200%, with a sans-serif option and an optional solid background whose opacity is adjustable from 0 to 100%, previewed live in settings.
**Why:** Small unbacked white text disappears against bright scenes. Sources differ on the default size: one ties it to the general text minimum, another says no smaller than 46 px at 1080p, so the larger figure is the safer default.
**Check:** Find subtitle size, font and background-opacity settings and their ranges, and a preview on the settings screen. On screen: set size to maximum and background to 100%; the preview updates and the text is readable over the brightest scene.
**Wrong → Right:** Small white subtitles with no background and no size option → subtitles at 46 px at 1080p by default, scalable to 200%, with a background slider from 0 to 100%.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104 ; https://gameaccessibilityguidelines.com/if-any-subtitles-captions-are-used-present-them-in-a-clear-easy-to-read-way/

## §10 Important non-speech sounds are captioned
**Rule:** Caption important non-speech sounds, show a direction indicator for off-screen sources, and let caption categories be toggled separately.
**Why:** Dialogue-only subtitles leave a deaf player unaware of the off-screen threat everyone else heard.
**Check:** List gameplay-critical sounds; each has a caption and, if positional, a direction indicator. On screen: mute the game; the location of an off-screen threat can still be told.
**Wrong → Right:** Dialogue-only subtitles → captions for key sounds with direction arrows, in a separately toggled category.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104 ; https://gameaccessibilityguidelines.com/full-list/

## §11 Critical cues use more than one sense
**Rule:** Express every critical cue through at least two channels out of visual, audio and haptic.
**Why:** A cue carried by one sense is missed by anyone who cannot use that sense, or who is playing muted or in a noisy room.
**Check:** List critical cues (low health, incoming attack, error, success) and the channels each uses; none has only 1. On screen: play muted, then play without looking at the cue's location; it is still noticed.
**Wrong → Right:** Low health signalled by a sound only → low health signalled by sound, an on-screen icon and a haptic pulse.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §12 Controls can be fully remapped
**Rule:** Let players remap every action in-game, by action, including menu confirm and back and per-stick axis inversion, report conflicts instead of silently overwriting, offer restore-defaults, and show the new mapping in every prompt.
**Why:** Players with limited reach or one hand need different bindings; UI code that checks fixed keys ignores the remap and the prompts then lie.
**Check:** Search UI code for direct key or button checks; all input goes through remappable actions. On screen: remap every action including confirm and back; conflicts are reported and all prompts update.
**Wrong → Right:** Menus that check a hard-coded key → menus that read the "confirm" action, remappable, with prompts drawn from the binding.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://gameaccessibilityguidelines.com/full-list/

## §13 Every hold has a toggle alternative
**Rule:** Provide a toggle or press alternative for every hold input, including "hold to skip".
**Why:** Sustained pressure is painful or impossible for some players, so a hold-only action is unavailable to them.
**Check:** List every hold interaction and its alternative setting. On screen: with the alternative enabled, complete each one without holding.
**Wrong → Right:** "Hold to skip" as the only way to skip → hold to skip, plus an option that makes it press then confirm.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://gameaccessibilityguidelines.com/full-list/

## §14 The UI needs only single, separate presses
**Rule:** Make all UI operable with single, non-simultaneous presses, with no required chords or rapid mashing, and make analog sensitivity adjustable by at least plus or minus 50%.
**Why:** Chorded shortcuts and mash inputs exclude players who use one hand or an adaptive controller.
**Check:** Find any UI path that requires two inputs at once or repeated rapid presses; each has a single-press route. On screen: adjust a slider and use every shortcut with one finger.
**Wrong → Right:** Slider adjustable only by holding one button while moving the stick → slider adjustable with single left/right presses.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/107 ; https://gameaccessibilityguidelines.com/full-list/

## §15 Non-gameplay timers can be avoided
**Rule:** For every time limit outside core gameplay (auto-dismissing tutorials, toasts with actions, idle timeouts), let the player disable it, extend it to at least 10 times the default, or be warned with at least 20 s to extend it by a simple press; advance dialogue and tutorial text on input.
**Why:** Players who read slowly or use assistive input lose the message, or the action inside it, when it disappears on a timer.
**Check:** List every timer outside core gameplay and the option attached to it; notification duration is a setting. On screen: leave each timed element alone; it either stays or warns before closing.
**Wrong → Right:** Tutorial tooltip that fades after 3 s → tooltip that stays until the player presses continue.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/116 ; https://www.w3.org/TR/WCAG22/ ; https://gameaccessibilityguidelines.com/full-list/

## §16 Colour options change the colours, not a screen filter
**Rule:** After removing colour-only coding, let players choose the colours of key categories (enemy, ally, rarity) through presets or free choice, previewed in context; do not rely on a full-screen filter.
**Why:** A filter toggle shifts every colour and changes nothing structural (that filters are weak is community consensus, unverified); the guideline's goal is configurable colours per category, ideally free choice.
**Check:** Find per-category colour settings with an in-context preview. On screen: simulate deuteranopia, protanopia and tritanopia; all categories remain distinguishable by shape or icon, and the chosen colours apply.
**Wrong → Right:** "Colour-blind mode" toggle that applies a post-process filter → colour pickers or presets for enemy, ally and rarity colours, with a preview.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 (filter weakness unverified)

## §17 Text scales to 200%
**Rule:** Let text scale up to 200% of the minimum size without loss of content, without two-axis scrolling and with headers still distinct, scaling icons and glyphs with it.
**Why:** Players with low vision, or sitting far from the screen, cannot read default sizes; platform magnifiers are not an acceptable substitute.
**Check:** Find the text-scale setting and its maximum (200% or more) and confirm it applies to all UI text. On screen: set it to maximum on the densest screen; no clipping, no overlap, one scroll direction only.
**Wrong → Right:** Text scale that stops at a small increase or applies to subtitles only → all UI text scalable to 200% with layouts that reflow.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://www.w3.org/TR/WCAG22/ ; https://gameaccessibilityguidelines.com/full-list/ ; https://developer.apple.com/design/human-interface-guidelines/accessibility

## §18 The system text size is respected on mobile
**Rule:** On mobile, read the system text-size setting and use it to seed the game's text scale in text-heavy UI; never clamp text to a single size.
**Why:** A player who set large text system-wide gets tiny text in the game and may not find the in-game option.
**Check:** Confirm the default text scale is derived from the system setting where the platform exposes it. On screen: set the system text size to its largest; menus are still usable.
**Wrong → Right:** System text size ignored → default text scale seeded from the system setting.
**Source:** https://developer.apple.com/design/human-interface-guidelines/designing-for-games ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §19 No text is baked into images
**Rule:** Render all text as live text, never as part of an image, with logos as the only exception.
**Why:** Baked text cannot be scaled, recoloured for high contrast, translated or read out by narration.
**Check:** Review image assets for labels drawn into the picture. On screen: raise text scale and switch language; every label changes.
**Wrong → Right:** Button art with "PLAY" drawn into the texture → blank button art with a live text label.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102
**Scope:** reference-only

## §20 A high-contrast mode exists
**Rule:** Provide a high-contrast mode that raises text and essential UI to at least 7:1, defaulting to the system contrast setting where one exists (measurement method: see colour-contrast).
**Why:** Default contrast that is adequate for most players is still unreadable for some, especially over busy scenes.
**Check:** Find the high-contrast setting and measure text against its worst background pixel with the mode on. On screen: enable it; text and essential UI stand out over the brightest and darkest scenes.
**Wrong → Right:** 0 contrast options → high-contrast mode at 7:1 or more, on by default when the system setting is on.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §21 Settings persist and preview their effect
**Rule:** Save every setting across sessions, and show a live preview on the same screen for options with a visual effect (subtitles, UI scale, colour palette).
**Why:** Options with no preview force trial and error through several menus; settings lost on restart force the player to redo them every session.
**Check:** Confirm settings are written to storage on change and loaded at launch, and that visual options update a preview. On screen: change subtitle size and the preview updates; relaunch and the setting is kept.
**Wrong → Right:** Subtitle size option with no preview, reset on restart → preview line that resizes as the slider moves, value kept after relaunch.
**Source:** https://gameaccessibilityguidelines.com/full-list/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §22 Volume is split by category
**Rule:** Provide separate volume sliders for UI and effects, music, and speech.
**Why:** Players who need dialogue louder than music, or effects quieter, cannot get that from one master slider.
**Check:** Count the volume sliders in settings; at least 3 exist and each controls its own category. On screen: mute music; speech and effects still play.
**Wrong → Right:** 1 master slider → 3 sliders: effects, music, speech.
**Source:** https://gameaccessibilityguidelines.com/full-list/

## §23 Each setting has a one-line description
**Rule:** Show a one-line plain-language description for each setting when it is focused, and explain game-specific terms inline.
**Why:** An unexplained jargon toggle cannot be judged, so players leave it alone even when it would help them.
**Check:** Confirm every option has a description string. On screen: focus each option; helper text appears.
**Wrong → Right:** A toggle labelled only "Aim slowdown curve" → the same toggle with a one-line description shown on focus.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §24 Fix access barriers before challenge barriers
**Rule:** When time is short, first remove barriers to input and perception (remapping, readable text, a second channel for audio or colour cues), then add flexibility to the challenge (slower speed, assists, skip, frequent saves) without removing the challenge for players who want it.
**Why:** A player who cannot press the button or see the cue never reaches the challenge, so assists are worthless to them. Accessibility here means more ways through, not an easier game for everyone.
**Check:** List the barriers found; every input and perception barrier is fixed or planned before any challenge assist; each challenge assist is optional and off by default unless the player chooses it at start.
**Wrong → Right:** An easy mode shipped while the game still needs a held button nobody can remap and colour-only enemy cues → remapping, a hold-to-toggle option and shape cues first, then the assist mode.
**Source:** https://accessible.games/apx

## §25 Expose semantic names, roles and live states for UI narration
**Rule:** Give every interactive control, icon-only button, tab, modal and live status readout a programmatic accessible name, role and current state (selected, disabled, value/max) so screen readers and platform UI narration can announce them accurately.
**Why:** An icon button with no accessible label is announced as "button", and a custom game widget without state metadata is unusable for blind and low-vision players relying on UI narration.
**Check:** Inspect interactive elements and icon buttons in the UI tree; none lacks a readable accessible name/label, modals expose modal semantics, and toggles/tabs/sliders report current values.
**Wrong → Right:** Icon-only gear button and canvas menu with zero accessible labels → explicit accessible name ("Settings"), role ("button" / "dialog" / "switch"), and live state attributes.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/120
