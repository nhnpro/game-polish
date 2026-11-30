# Colour and contrast

Contrast ratios and how to measure them, colour as a second channel rather than the only one,
colour-blind-safe coding, neutrals, state and rarity colours, and the colour budget.
For outline/plate treatments of text over gameplay see typography-numbers.

## Contents

- §1 Meet the text contrast ratio
- §2 Measure against the worst background the text can meet
- §3 Never use colour as the only channel
- §4 Use orange against blue, not red against green
- §5 Follow the rarity ladder and add a second cue
- §6 Give each colour one meaning
- §7 Keep to a colour budget
- §8 Keep inactive text and unavailable states readable
- §9 Reserve glow, gradient and blur for one or two meanings
- §10 Give interactive states more contrast than rest
- §11 Give meaningful icons and control edges 3:1
- §12 Tint neutrals and avoid pure black and white surfaces
- §13 Do not put grey text on a coloured background
- §14 Define the palette as fixed ramps
- §15 Check the design in greyscale
- §16 Shift hue as lightness changes
- §17 Run a perceptual contrast check as well
- §18 The primary button keeps its own colour in every theme
- §19 Separate the foreground by lowering the background

## §1 Meet the text contrast ratio
**Rule:** Give body text a contrast ratio of at least 4.5:1 against its background, and large text at least 3:1, where game platforms define large as 52 px on console and 36 px on PC/VR at 1080p (body height), and 36 px at 100 DPI on mobile; the web's 24 px definition is too small for a screen across the room, without rounding.
**Why:** Below these ratios text is hard or impossible to read for many players and on poor screens. Pale grey captions on white measure about 2.5:1.
**Check:** Compute ratio = (L1 + 0.05) / (L2 + 0.05), where L = 0.2126 R + 0.7152 G + 0.0722 B on linearised colour values and L1 is the lighter colour. 4.499 fails. Logos and pure decoration are exempt. Measure the text fill against the surface directly behind it. An outline or drop shadow helps but does not count toward the ratio. When a label on a bright face (a light green or yellow button) fails, use a dark label before darkening the face.
**Wrong → Right:** Light grey caption on a white panel at about 2.5:1 → darker grey measuring 4.5:1 or more.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §2 Measure against the worst background the text can meet
**Rule:** Measure contrast against the actual composited background after opacity, scrims and gradients, at the worst pixel under the text; for text over gameplay, test over pure white, pure black and a noisy mid-tone screenshot.
**Why:** White text passes on the dark end of a gradient and fails on its light end; HUD text passes in a cave and vanishes against the sky.
**Check:** Sample the lightest and darkest pixels under each text element in a screenshot and compute §1 for both. Outline pixels count as part of the text only if the outline itself exceeds 2:1 against the background.
**Wrong → Right:** White title measured only against the dark start of a gradient, failing on the light end → measured at the lightest pixel under the text, with a scrim added until that pixel passes 4.5:1.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §3 Never use colour as the only channel
**Rule:** Back every colour-coded meaning (team, rarity, damage type, valid/invalid, health state, selected) with a shape, icon, pattern or text cue that is on by default.
**Why:** Red-green colour deficiency affects about 8–10% of males. A red/green success-or-error pair with no icon, or rarity shown only by border colour, is unreadable to them.
**Check:** Convert a screenshot to greyscale; every state and category can still be identified. Run a colour-blindness simulator over each screen.
**Wrong → Right:** Valid and invalid placement shown as green and red tint only → green tint with a tick and red tint with a cross.
**Source:** https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §4 Use orange against blue, not red against green
**Rule:** For two-sided colour coding (ally/enemy, team A/team B, good/bad) default to orange against blue with a lightness difference between them, such as light blue against dark orange.
**Why:** Orange against blue stays distinguishable for the three most common types of colour deficiency; adding a lightness difference covers more cases. Red often appears darker to colour-deficient players, so its contrast must be rechecked.
**Check:** The two coding colours differ in hue (orange/blue family) and in lightness; they remain distinct in greyscale and in a colour-blindness simulator.
**Wrong → Right:** Red enemy markers against green ally markers of equal lightness → dark orange enemy markers against light blue ally markers, each with its own shape.
**Source:** https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/

## §5 Follow the rarity ladder and add a second cue
**Rule:** Colour item tiers in the established order (grey poor, white common, green uncommon, blue rare, purple epic, orange or gold legendary) and show each tier by a second cue as well: frame shape, pip count or tier label.
**Why:** Players already know this order from most loot games, so invented tier colours (red for common) mislead. Colour alone fails players with colour deficiency.
**Check:** Tier colours match the ladder; a greyscale screenshot still shows each item's tier through the frame, pips or label.
**Wrong → Right:** Epic item marked only by a purple border → purple border plus a distinct frame shape and four pips.
**Source:** https://en.wikipedia.org/wiki/Loot_(video_games) ; https://www.gamespot.com/articles/how-color-coded-loot-conquered-gaming/1100-6473027/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §6 Give each colour one meaning
**Rule:** Write a colour-meaning table for the game (for example gold = earned/premium currency, blue = selection/info, orange/red = danger or unaffordable) and keep each colour to its meaning within each context; where one colour must serve two contexts (such as rarity frames and currency icons), list the collision in the table and separate the contexts by shape or placement. Do not reuse the earned-reward colour for a "get more / buy" (`+`) badge on zero-count items—use a distinct utility or secondary-action colour instead.
**Why:** If green means "confirm" in one menu and "uncommon" in another, or gold means both "you earned this" and "spend to buy more", players cannot learn what a colour signals. Conventions such as the rarity ladder (§5) reuse common colours, so the table records those collisions instead of pretending they do not exist.
**Check:** The table exists; every use of a semantic colour in the build matches its entry, and zero-count "+" badges do not collide with the earned-currency colour. Colour names in code describe function (danger, reward), not appearance.
**Wrong → Right:** Accent colours picked per screen, or gold used for both earned coins and zero-count "+" buy badges → red reserved for danger/unaffordable, gold reserved for earned rewards, and zero-count "+" badges in a separate neutral/utility colour.
**Source:** https://abratabia.com/game-ui-design/game-ui-mistakes.php ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §7 Keep to a colour budget
**Rule:** Limit each screen to one dominant neutral for panels, one or two accents (convention, unverified) and the fixed semantic colours, and reserve the highest saturation for interactive and reward elements.
**Why:** When the background is as saturated as the buttons, nothing stands out. On TVs colours vary between sets and saturated extremes bloom and band, so subtle colour differences cannot be relied on.
**Check:** Count distinct hues on a screen. The most saturated element is the primary action or a reward; the primary-action colour appears on at most 1–2 elements per view.
**Wrong → Right:** Rainbow gradients on every panel with a background as saturated as the buttons → neutral panels, one accent, full saturation only on the main button and the reward.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §8 Keep inactive text and unavailable states readable
**Rule:** Keep the text of inactive or unavailable controls at 3:1 contrast or more, and mark unavailability with a second cue, not dimming alone.
**Why:** Sources disagree: the web contrast standard exempts disabled controls, while the console accessibility guideline requires 3:1 for inactive text and says greying out alone is insufficient. Use the stricter rule, because a player must still be able to read what the locked thing is.
**Check:** Measure disabled text against its background; ≥ 3:1. No control uses reduced opacity as its only disabled treatment.
**Wrong → Right:** Locked item shown at 30% opacity only → dimmed but still 3:1 text, plus a lock icon.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §9 Reserve glow, gradient and blur for one or two meanings
**Rule:** Assign glow to at most one or two meanings (convention, unverified), such as rarity, energy or selection, and do not use gradient-filled text, background blur or neon accents as general decoration.
**Why:** Glow is a legitimate game-UI material, but if everything glows nothing is highlighted.
**Check:** List every glowing element and the meaning it signals; one or two meanings in total. These counts fail: gradient-filled text on headings or numbers; 3 or more blurred-glass surfaces; a dark screen (background channels ≤ 45) with more than 2 saturated glowing shadows; more than 3 neon accents (a channel above 200 with saturation above 0.6) on dark.
**Wrong → Right:** Glow on every button, panel border and title → glow on the selected item and on legendary rewards only.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; game note is practitioner convention (unverified)

## §10 Give interactive states more contrast than rest
**Rule:** Order state contrast so that rest < hover or focus < pressed, and give the selected state a second cue besides colour (shape, indicator, icon fill or position).
**Why:** A state that is fainter than the resting state, or differs only by a slight tint, is missed.
**Check:** Compute the contrast of each state against the surrounding surface; it rises from rest to hover/focus to pressed. State indicators measure at least 3:1 against adjacent colours.
**Wrong → Right:** Hover state that lightens a button toward the panel colour → hover state with a stronger edge and fill than the resting state.
**Source:** https://vercel.com/design/guidelines ; https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html

## §11 Give meaningful icons and control edges 3:1
**Rule:** Keep icons that carry meaning, and the boundaries that identify a control, at 3:1 contrast or more against adjacent colours.
**Why:** A faint icon or an input whose edge melts into the panel cannot be found.
**Check:** Measure each meaningful icon and control boundary against what it sits on; ≥ 3:1. As a second check, fine outline icons want a perceptual contrast score of Lc 45 and solid icons Lc 30 (see §17).
**Wrong → Right:** Mid-grey outline icon on a dark grey panel below 3:1 → lighter icon measuring 3:1 or more.
**Source:** https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html ; https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html

## §12 Tint neutrals and avoid pure black and white surfaces
**Rule:** Give the grey ramp a slight, consistent tint toward the game's main hue, and do not use exact pure black or pure white as a large surface colour.
**Why:** Pure neutrals look sterile beside saturated colours, and pure black or white surfaces maximise glare.
**Check:** Every grey in the ramp has a non-zero saturation of the same hue; no screen background is exactly pure black or pure white.
**Wrong → Right:** Pure black panels behind warm fantasy art → very dark brown-tinted panels.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; tinting practice is convention (unverified)

## §13 Do not put grey text on a coloured background
**Rule:** On a coloured surface, set secondary text in a tint of that surface's hue or in translucent white or black, not in neutral grey.
**Why:** Neutral grey on a saturated colour looks muddy and loses contrast.
**Check:** Find text whose channels sit between 80 and 180 with a spread under 15 (neutral grey) on a coloured ancestor; more than 2 instances fails.
**Wrong → Right:** Neutral grey subtitle on a blue panel → pale blue subtitle, or white at reduced opacity.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://vercel.com/design/guidelines

## §14 Define the palette as fixed ramps
**Rule:** Define the palette before building: 8–10 greys and 5–10 shades of each primary and accent colour, and take every colour in the build from those tokens.
**Why:** Lightening and darkening on the fly produces dozens of one-off colours and opacity variants that almost match.
**Check:** Count raw colour literals outside the palette definition; about zero.
**Wrong → Right:** 40 different hand-typed colour values across the UI → 9 greys and 7 shades each of two hues, referenced by name.
**Source:** https://www.refactoringui.com/previews/building-your-color-palette

## §15 Check the design in greyscale
**Rule:** Establish hierarchy with size, weight, spacing and light-dark contrast first, and confirm that a desaturated screenshot keeps the hierarchy and every state readable.
**Why:** What works in greyscale is what survives colour deficiency and bad screens; colour added last then has a purpose.
**Check:** Desaturate a screenshot of each screen; the most important element is still the first thing seen and all states can be told apart.
**Wrong → Right:** Main button distinguished from secondary buttons only by hue, identical in greyscale → main button also darker, larger or filled.
**Source:** https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html

## §16 Shift hue as lightness changes
**Rule:** When building a colour ramp or shading art, move darker steps toward cooler hues and lighter steps toward warmer hues, by a deliberate amount that changes in one direction along the ramp, commonly 5–20 degrees (convention, unverified).
**Why:** Ramps made by changing lightness alone look flat and chalky; natural light is warm and shade is cool.
**Check:** Compare the hue of the lightest and darkest steps with the middle step; they differ, and the hue moves steadily along the ramp.
**Wrong → Right:** Green ramp with the same hue at every step → darkest step shifted about 15 degrees toward blue, lightest about 15 degrees toward yellow.
**Source:** Practitioner and game-art convention, no fetched source (unverified)

## §17 Run a perceptual contrast check as well
**Rule:** In addition to §1, check text with the APCA perceptual contrast method: Lc 90 preferred and Lc 75 minimum for body text; Lc 60 for other content text; Lc 45 for large or heavy headlines; Lc 30 as the absolute minimum for placeholder or disabled text; Lc 15 for dividers.
**Why:** The ratio in §1 over-rates dark-on-dark pairs, so a dark theme can pass 4.5:1 with thin 13 px mid-grey text that is unreadable. The two methods can disagree in both directions; the perceptual method is a candidate standard, not adopted, so the ratio in §1 stays the formal bar and both must pass.
**Check:** Compute the Lc value for each text style. Reference pairings: Lc 75 suits 18 px at weight 400, 16 px at 500 or 14 px at 700; Lc 60 suits 24 px at 400 or 16 px at 700; Lc 45 suits 36 px at 400 or 24 px bold.
**Wrong → Right:** 13 px thin mid-grey text on a dark panel passing 4.5:1 but scoring below Lc 75 → lighter, heavier text reaching Lc 75.
**Source:** https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html ; https://vercel.com/design/guidelines

## §18 The primary button keeps its own colour in every theme
**Rule:** When a theme, season or level re-skins panels, the primary button's colour stays one that no panel, frame or badge on that screen uses.
**Why:** Re-theming is usually done by swapping the base fill. When the new base is the primary colour (a green theme behind a green Play), the button stops standing out and the screen loses its one focal point.
**Check:** For each theme, list the colours of panels, frames and badges on screens with a primary button: none matches the button's hue.
**Wrong → Right:** Green theme with a green Play on a green panel → green theme panels, with Play switched to the reserved orange in that theme or the panel shifted to teal.
**Source:** https://www.behance.net/gallery/234807517/Match-Villains-Case-Study (observed; convention unverified)

## §19 Separate the foreground by lowering the background
**Rule:** Characters, game pieces and interactive controls carry clearly more saturation than the scene or panel behind them, roughly twice its mean saturation (observed, unverified). When something fails to stand out, desaturate or darken the background. Do not brighten the foreground. The loudest "act now" colour appears on one element per screen at most.
**Why:** Pushing the foreground each time something gets lost ends in a cast of neon fighting itself and a UI with nowhere louder to go. There is far more room at the bottom of the saturation range than at the top. A second attention-coloured element cancels the first.
**Check:** Measure the mean saturation of the pieces or controls against the background behind them. The foreground is clearly higher, about double. Look at the change history for any separation fix: it lowered the background. Count elements in the attention colour on each screen: at most one.
**Wrong → Right:** Gems lost on a vivid purple board, fixed by adding glow and brightening the gems → board darkened and desaturated until the gems separate, with the glow removed; only the Play button uses the attention gold.
**Source:** https://blog.makko.ai/game-art-bible-template/
