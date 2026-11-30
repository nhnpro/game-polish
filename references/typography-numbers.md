# Typography and numbers

How numbers and text are set so they stay still, stay readable and survive translation.
Covers digits, counters, text sizes, line setting, wrapping, truncation, scripts and fonts.
For contrast ratios see colour-contrast; for icon-to-text alignment see optical-alignment.

## Contents

- §1 Use fixed-width digits for any number that changes in place
- §2 Reserve width for the largest value
- §3 Zero-pad time and keep separators fixed
- §4 Build currency displays as icon, fixed gap, anchored amount
- §5 Abbreviate large numbers with one scheme
- §6 Round balances down and costs up
- §7 Format digits with the player's locale
- §8 Keep value and unit together
- §9 Right-align numeric columns
- §10 Use lining digits in UI
- §11 Keep fixed-width digits out of running prose
- §12 Make 0 and O distinguishable in codes
- §13 Raise punctuation that sits beside capitals and digits
- §14 Never change font weight to show a state
- §15 Meet the platform minimum text size
- §16 Budget for translation growth by string length
- §17 Give text over gameplay or art its own contrast
- §18 Do not auto-shrink text on every label
- §19 Never bake text into images
- §20 Cover every shipped language with matched fonts
- §21 Reserve vertical clearance for stacked marks
- §22 Decide truncate or wrap for every text role
- §23 Limit line length
- §24 Set line height by text size
- §25 Space out capitals and keep them short
- §26 Start-align multi-line text
- §27 Balance the lines of short headings
- §28 Avoid one-word last lines in paragraphs
- §29 Apply each script's line-break rules
- §30 Pair a display face with a plain body face
- §31 Do not use thin weights for UI text
- §32 Adjust letter-spacing to text size
- §33 Use real typographic characters
- §34 One place for counts, and a clear zero
- §35 Never concatenate translated fragments; use parameterized plural templates
- §36 Stress-test layouts with pseudolocalization

## §1 Use fixed-width digits for any number that changes in place
**Rule:** Set timers, scores, currency, counters, health, ammo, percentages and table columns in tabular (fixed-width) digits.
**Why:** In proportional digits "1" is narrower than "0", so every change of value shifts the glyphs after it and the layout around it. The timer shimmies sideways every second.
**Check:** Measure the rendered width of "111" and "000" in the element's font and settings; they are equal. If the font has no tabular digits, each digit is placed in a fixed-width cell. On screen: watch a countdown go from 11 to 09; the separator and the other digits do not move.
**Wrong → Right:** Countdown in default proportional digits, width changing as 11 becomes 10 → tabular digits, width("111") = width("000").
**Source:** https://interfaces.rauno.me/ ; https://vercel.com/design/guidelines ; https://jakub.kr/writing/details-that-make-interfaces-feel-better

## §2 Reserve width for the largest value
**Rule:** Give every changing number a slot wide enough for its realistic maximum, anchor the number inside it (right-align quantities, fixed slot for timers), and define what is shown past the maximum.
**Why:** Fixed-width digits do not help when the digit count changes: 9 to 10 to 100 lengthens the string, a centred counter re-centres and its icon and neighbours shift.
**Check:** Set the value to its minimum and to its realistic maximum (for example 999,999 or 99:59); the container, its icon and its siblings do not move. An overflow behaviour (cap, compact notation) is written in code.
**Wrong → Right:** Coin counter in a centred pill that grows and pushes the neighbouring icon as coins go from 9 to 99,999 → pill sized for 999,999, amount right-aligned, icon fixed.
**Source:** Practitioner convention, no fetched source (unverified); tabular principle https://vercel.com/design/guidelines

## §3 Zero-pad time and keep separators fixed
**Rule:** Show time with leading zeros in every field after the first (03:07, not 3:7) and make the separators fixed-width too.
**Why:** Without padding the width changes at 10 seconds; in many fonts the colon and full stop stay proportional even with tabular digits, giving 1 px shifts.
**Check:** Measure the width of "11:11" and "00:00"; they are equal. Step the timer across 10 seconds and across a minute; nothing moves.
**Wrong → Right:** "3:7" becoming "3:10" and widening → "03:07" becoming "03:10" with identical width.
**Source:** Practitioner convention, no fetched source (unverified)

## §4 Build currency displays as icon, fixed gap, anchored amount
**Rule:** Put the currency icon left of the amount, centre it on the digits' cap height, keep the same gap on every currency display, and anchor the amount so the icon never moves when the value changes.
**Why:** A repeated component that looks different in each place, or whose icon slides when the amount grows, reads as unfinished.
**Check:** Change the amount from 9 to 99,999; the icon's position is unchanged. Compare the icon-to-number gap across all currency displays; one value.
**Wrong → Right:** Icon baseline-aligned below the number and drifting left as digits are added → icon fixed, centred on the digit height, amount growing into reserved space.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 ; alignment specifics are convention (unverified)

## §5 Abbreviate large numbers with one scheme
**Rule:** Format every large number through one shared function with a fixed significant-digit count (3 significant digits, or at most 1 decimal) and one suffix scheme (1.2K, 3.4M, 5.6B).
**Why:** A raw 1234567890 overflows its button, and "1.2k" beside "1,200" on one screen looks like two different systems. Players of idle games report long letter-suffix ladders (K, M, B, T, AA, AB…) get hard to track, so that genre should offer scientific notation as a setting.
**Check:** Search the code for number-to-text conversions on player-facing values; all go through one formatter. Feed it 999, 1,000, 999,950 and the game's maximum; no output such as "1.0K", "1000.0K" or a string wider than its slot.
**Wrong → Right:** Hand-written formatter printing "999.9K" then "1000.0K" → "999K" then "1M", 3 significant digits throughout.
**Source:** https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat ; https://blog.innogames.com/dealing-with-huge-numbers-in-idle-games/ ; https://gamedeveloper.com/design/names-of-large-numbers-for-idle-games

## §6 Round balances down and costs up
**Rule:** When abbreviating, truncate (round down) amounts the player owns and round up amounts the player must pay, and show the exact value on tap or hover.
**Why:** Default rounding is to nearest, so 1,999 coins can display as "2K" while a 2,000-coin item is unaffordable. The player sees enough money and a refused purchase.
**Check:** Read the rounding mode in the formatter for owned amounts (floor/truncate) and for prices (ceiling). Test 1,999 owned against a 2,000 price; the display does not show them as equal.
**Wrong → Right:** Balance 1,999 shown as "2K" → shown as "1.99K", exact "1,999" on tap.
**Source:** https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat ; spend/afford policy is practitioner convention (unverified)

## §7 Format digits with the player's locale
**Rule:** Produce digit grouping, decimal marks and compact units with a locale-aware formatter; never insert separators by hand.
**Why:** The same number is 123,456.79 in English, 123.456,79 in German and 1,23,000 in Indian grouping. A German player reads a hard-coded "1,500" as one and a half. Compact units differ too: "988M" in English, "988 millions" in French, and Chinese groups by ten-thousands.
**Check:** Search for manual comma insertion, a fixed English locale, or culture-invariant formatting on player-facing numbers; none remain. Switch language to German; separators swap.
**Wrong → Right:** "1,500" hard-coded in every language → "1,500" in English, "1.500" in German.
**Source:** https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat

## §8 Keep value and unit together
**Rule:** Join a number to its unit or currency symbol with a non-breaking space (or forbid wrapping inside the pair), and take the symbol's position from the locale formatter.
**Why:** "100" at the end of one line and "km" at the start of the next is a reading error. The currency symbol is a prefix in English and a suffix in German and French ("123.456,79 €").
**Check:** Narrow the container until the text wraps; value and unit move together. No currency symbol is concatenated as a fixed prefix in code.
**Wrong → Right:** "Range: 100" / "km" split over two lines → "100 km" kept on one line.
**Source:** https://vercel.com/design/guidelines ; https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat

## §9 Right-align numeric columns
**Rule:** In leaderboards, stat tables and price lists, right-align numbers with tabular digits and equal decimal places, left-align names, and give the rank column a fixed width.
**Why:** When place values line up, the player compares magnitudes by string length alone. Centred score columns hide which score is bigger.
**Check:** The units digit of every row falls on the same x. Rank "1" and rank "10" are aligned on their last digit.
**Wrong → Right:** Scores 980 and 12,400 centred in their cells → both right-aligned, units digits on one x.
**Source:** https://practicaltypography.com/alternate-figures.html

## §10 Use lining digits in UI
**Rule:** Use lining (cap-height) digits for all HUD and data numbers, and switch off old-style digits if the display font defaults to them.
**Why:** Some serif and fantasy display faces default to old-style digits that dip below the baseline; "LEVEL 39" then has digits of uneven height that look wrong beside capitals.
**Check:** Render "0123456789" beside "H" in each numeric font; every digit is close to cap height and none descends below the baseline.
**Wrong → Right:** "LEVEL 39" with the 3 and 9 hanging below the baseline → all digits at cap height.
**Source:** https://practicaltypography.com/alternate-figures.html

## §11 Keep fixed-width digits out of running prose
**Rule:** Apply tabular digits only to numeric components, not globally; numbers inside sentences use proportional digits.
**Why:** Tabular 1s leave gaps in body text, so a year like "2011" in a paragraph looks loosely spaced.
**Check:** The tabular setting is scoped to counters, timers and tables, not set on the root text style.
**Wrong → Right:** Tabular digits on every text element, lore paragraphs showing gappy "2011" → tabular on HUD and tables only.
**Source:** https://practicaltypography.com/alternate-figures.html

## §12 Make 0 and O distinguishable in codes
**Rule:** Render room codes, friend codes, redeem codes, seeds and coordinates in a font or font setting where 0 and O, and 1, l and I, are visibly different; do not use a slashed zero for prices or scores.
**Why:** Codes are read one character at a time and retyped, so identical glyphs cause failed joins and redemptions. In ordinary quantities the slash is noise.
**Check:** Render "O0I1l" in the code font; all five glyphs differ.
**Wrong → Right:** Lobby code "O0I1" in a geometric sans with identical glyphs → same code with slashed zero and distinct 1/I.
**Source:** https://rsms.me/inter/

## §13 Raise punctuation that sits beside capitals and digits
**Rule:** Use the font's capital-height punctuation forms, or shift the baseline by hand, for colons, slashes, hyphens and brackets in strings like "12:45", "3/5", "LV. 12" and "(NEW)".
**Why:** Default punctuation is centred on lowercase height and looks low next to digits and capitals.
**Check:** The colon in a timer is vertically centred on the digit height; the slash in "3/5" spans the digit height.
**Wrong → Right:** Colon in "12:45" sitting near the baseline → colon centred between digit top and baseline.
**Source:** https://rsms.me/inter/
**Scope:** reference-only

## §14 Never change font weight to show a state
**Rule:** Keep the same font weight for selected, hovered and focused text; show the state by colour, background, underline or indicator.
**Why:** A heavier weight makes glyphs wider and reflows the row, so neighbouring tabs jump when one is selected.
**Check:** Compare weight values between the normal and selected styles; identical. Select each tab in turn; no neighbour moves.
**Wrong → Right:** Active tab switching to bold and pushing the next tab right → same weight, active tab marked with an underline and colour.
**Source:** https://interfaces.rauno.me/

## §15 Meet the platform minimum text size
**Rule:** Keep the smallest text at or above the platform floor at default settings: console/TV 26 px at 1080p (52 px at 4K); PC and VR 18 px at 1080p (36 px at 4K); handheld PC 12 px at 1280x800 with 9 px as the hard minimum; mobile 18 px at 100 DPI scaling linearly (36 px at 200 DPI); iOS 11 pt minimum with 17 pt default; tvOS 23 pt minimum with 29 pt default.
**Why:** Text of 12–14 px designed on a desktop monitor is unreadable from a sofa or on a handheld. The published TV numbers disagree (23 pt, 26 px, 28 px at 1080p) and are measured differently, so for cross-platform work use the strictest and treat it as a floor, not a target: 28 px at 1080p is the stricter TV figure.
**Check:** Take a screenshot at the target resolution and measure the smallest text from ascender to descender. Include text inside button-prompt glyphs. On screen: view at 30 cm on a handheld or from sofa distance on a TV.
**Wrong → Right:** 14 px tooltip text at 1080p on console → 26 px or more (28 px for a TV-first game).
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://partner.steamgames.com/doc/steamdeck/compat ; https://developer.apple.com/design/human-interface-guidelines/typography ; https://gameaccessibilityguidelines.com/use-an-easily-readable-default-font-size/

## §16 Budget for translation growth by string length
**Rule:** Size text containers for expansion that depends on the English length: up to 10 characters 200–300%; 11–20 characters 180–200%; 21–30 characters 160–180%; 31–50 characters 140–160%; over 70 characters about 130%.
**Why:** The usual "German is 30–40% longer" holds only for long text; a button label can double or triple, and long compound words do not wrap. Buttons sized to "Play" clip or overflow in German, Russian and Portuguese.
**Check:** Pseudo-localise (pad short strings to at least 2 times, long strings to 1.3 times) and view every button and tab; nothing clips. Buttons size to their content with a minimum width, not a fixed width, and may take a second line.
**Wrong → Right:** Fixed-width button exactly fitting "Play" (4 characters) → content-sized button with a minimum width that still fits a 12-character label (300% of 4, derived).
**Source:** https://www.w3.org/International/articles/article-text-size

## §17 Give text over gameplay or art its own contrast
**Rule:** Put an outline, shadow, plate, scrim or blur behind any text drawn over gameplay or imagery.
**Why:** The background is unpredictable: white HUD text disappears over a bright sky. Working treatments include a full overlay of about 35% black, a box behind the text, a blur behind the text, a floor fade from transparent to about 20% black with a slight text shadow, white text with a black outline, and subtitles on a semi-opaque plate.
**Check:** Every text style used over gameplay or art has one of these treatments in its definition. Place the text over pure white, pure black and a noisy mid-tone screenshot; it stays readable on all three (ratios in colour-contrast).
**Wrong → Right:** Plain white score text directly over the scene → white text with a black outline, or on a semi-opaque dark plate.
**Source:** https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-2.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §18 Do not auto-shrink text on every label
**Rule:** Choose one size per text style and apply it to all siblings; allow automatic shrinking only on single labels with truly variable content, with a tight minimum and maximum.
**Why:** Automatic fitting gives neighbouring buttons different font sizes, so a row of buttons shows five sizes, and it costs extra layout passes.
**Check:** Read the font size of sibling buttons at runtime; identical. Search for auto-fit settings; each has a narrow min–max range and a floor at the platform minimum (§15), not a range like 1 to 300.
**Wrong → Right:** Auto-fit on every button with range 1–300, labels rendering at five sizes → one size for the button style; long labels wrap to two lines.
**Source:** https://discussions.unity.com/t/tmp-textmeshpro-massive-cpu-time-for-tmp-generatetext-on-android/859192 ; https://discussions.unity.com/t/font-size-in-auto-sized-tmp-text-delayed/859894

## §19 Never bake text into images
**Rule:** Draw all text as live text over the art; only logos may contain lettering.
**Why:** Text inside an image cannot be translated, scaled, recoloured or read aloud, and generated button images often contain misspelled or garbled lettering.
**Check:** Inspect the art folder for button, banner and badge images that contain words; none except logos.
**Wrong → Right:** A "PLAY" button delivered as one image with the word painted in → blank button art plus a live text label.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §20 Cover every shipped language with matched fonts
**Rule:** Make sure every font has, or falls back to, glyphs for every supported language, and choose fallback fonts whose weight and letter height match the primary face.
**Why:** Missing glyphs show as empty squares; a mismatched system fallback changes weight and baseline in the middle of a word.
**Check:** Render one test string per language in every text style (Vietnamese stacked marks such as "ễ", Thai tone marks, joined right-to-left Arabic, Chinese/Japanese/Korean); no squares, and fallback glyphs match the primary face in weight and height.
**Wrong → Right:** Latin-only display font showing squares for "ễ" → a fallback chain covering Vietnamese, Thai, Arabic and East Asian scripts, weight-matched.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://docs.unity3d.com/Packages/com.unity.textmeshpro@3.2/manual/FontAssetsFallback.html

## §21 Reserve vertical clearance for stacked marks
**Rule:** Test Vietnamese capitals with stacked marks and Thai tone marks in every clipped or tight container, and give Thai and Vietnamese multi-line text a line height of at least about 1.4–1.5 (convention, unverified).
**Why:** Thai needs about 150% of the vertical space of Latin text, and Vietnamese capitals with two stacked marks exceed many fonts' declared ascent. A line height of 1 with clipping cuts the accents off.
**Check:** Render "Ẳ Ễ Ộ ặ" and "ที่ ปี้ กู้ ผู้" in every button, tab and single-line label; no mark is clipped and none touches the line above.
**Wrong → Right:** Heading with line height 1.0 inside a clipping box, the mark on "Ẳ" cut off → line height about 1.4–1.5 or extra top padding, marks fully visible.
**Source:** https://www.w3.org/International/articles/article-text-size ; https://googlefonts.github.io/gf-guide/metrics.html

## §22 Decide truncate or wrap for every text role
**Rule:** Give every text element an explicit overflow policy: single-line identifiers (names, tabs, buttons) truncate with the ellipsis character "…" and expose the full string elsewhere; content (descriptions, quest text, errors) wraps or scrolls; numbers, prices and the distinguishing end of a string are never truncated.
**Why:** With no policy a long username overflows its container or pushes siblings off screen. Truncating "1,250,0…" or showing two items as "Legendary Sword of…" destroys the meaning.
**Check:** Each text element declares its overflow behaviour. Test each with an empty string and a string 3 times the usual length; layout holds and meaning survives.
**Wrong → Right:** 30-character player name overflowing the leaderboard row → name truncated with "…", score beside it shown in full.
**Source:** https://vercel.com/design/guidelines ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §23 Limit line length
**Rule:** Keep body text to 45–90 characters per line including spaces, and in game text blocks to at most 80 glyphs, or 40 for Chinese, Japanese and Korean.
**Why:** On long lines the eye loses its place on the way back to the next line; very short lines chop phrases apart.
**Check:** Count the characters on the longest line of description, lore and dialogue boxes at the widest supported resolution, including ultra-wide.
**Wrong → Right:** Dialogue box spanning a 1920 px screen with well over 80 characters per line → box width capped so lines hold at most 80 characters.
**Source:** https://practicaltypography.com/summary-of-key-rules.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §24 Set line height by text size
**Rule:** Use a line height of 1.5 for multi-line game text blocks (never below 1.2), about 1.0–1.2 for headings, a fixed line box for single-line labels, and paragraph spacing of at least 2 times the line spacing.
**Why:** Large type with body line spacing looks disconnected; small type with tight spacing collides. Sources differ on body text (print typography says 1.2–1.45, the console accessibility guideline says at least 1.5 when the player cannot adjust it), so use 1.5 for game text.
**Check:** No heading above 32 px (at 1x scale) has line height ≥ 1.5; no multi-line body text is below 1.2.
**Wrong → Right:** One global 1.5 line height applied to a 48 px two-line title → title at 1.1, body at 1.5.
**Source:** https://practicaltypography.com/summary-of-key-rules.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://developer.apple.com/design/human-interface-guidelines/typography

## §25 Space out capitals and keep them short
**Rule:** Add 5–12% letter-spacing (0.05–0.12 em) to all-capitals labels and keep all-capitals text to short labels of less than one line.
**Why:** Capitals are designed to follow lowercase letters; set together at default spacing they crowd. Long runs of capitals lose word shape and read slowly.
**Check:** Every all-capitals style has letter-spacing between 0.05 and 0.12 em. No sentence or paragraph is set in capitals; one- or two-word labels are fine.
**Wrong → Right:** "DAILY REWARDS" header at 0 letter-spacing and an all-capitals item description → header at 0.08 em, description in sentence case.
**Source:** https://practicaltypography.com/summary-of-key-rules.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §26 Start-align multi-line text
**Rule:** Align text of more than 2–3 lines to the reading-start edge; centre only short, isolated text; never fully justify.
**Why:** A ragged starting edge makes the eye hunt for the beginning of each line. Centred five-line item descriptions are a common generated-UI default.
**Check:** Every description, tooltip body and dialogue block longer than 3 lines is start-aligned. A screen where more than 70% of headings and paragraphs are centred across more than 4 elements fails.
**Wrong → Right:** Five-line centred item description → same text left-aligned (right-aligned in right-to-left languages), title above may stay centred.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §27 Balance the lines of short headings
**Rule:** Break a 2–3 line heading or short centred message so its lines are near-equal in length; do not balance body text or headings inside a bordered box that hugs them.
**Why:** A heading with a single word on its last line looks broken. Balancing narrows the text without shrinking its box, so inside a tight bordered card it leaves a lopsided gap.
**Check:** No heading of up to 6 lines ends in a one-word line. Where the text system cannot balance automatically, line breaks are set per language or the width is searched for the narrowest value that keeps the line count.
**Wrong → Right:** "Your daily reward is ready to" / "claim" → "Your daily reward" / "is ready to claim".
**Source:** https://developer.chrome.com/docs/css-ui/css-text-wrap-balance

## §28 Avoid one-word last lines in paragraphs
**Rule:** Make the last line of every paragraph, tooltip and dialogue body hold at least 2 words, for example by joining the last two words with a non-breaking space.
**Why:** A single trailing word wastes a line and breaks the shape of the text block.
**Check:** Read each multi-line text at every supported width and language; no body ends in a single short word.
**Wrong → Right:** "Press any button to continue" / "playing." → "Press any button to" / "continue playing."
**Source:** https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/ ; https://jakub.kr/writing/details-that-make-interfaces-feel-better

## §29 Apply each script's line-break rules
**Rule:** Enable the line-breaking rules for Chinese and Japanese (no closing punctuation at the start of a line) and break Korean only at word spaces.
**Why:** These scripts may break between almost any two characters, so without the rules a line starts with a lone full stop or a Korean word splits in the middle. Their glyphs are also wider and taller than Latin letters even when the string has fewer characters.
**Check:** Render long Chinese, Japanese and Korean strings in a narrow box; no line begins with closing punctuation, no Korean word is split, and lines hold at most 40 glyphs.
**Wrong → Right:** Japanese line starting with "。" → the break moved one character earlier so the mark stays with its sentence.
**Source:** https://www.w3.org/International/articles/article-text-size ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 ; line-break specifics are convention (unverified)

## §30 Pair a display face with a plain body face
**Rule:** Use at most two font families plus a numeric face: one characterful display face for titles and short labels, and one plain, highly legible face (sans serif by default) for body text, numbers and tooltips.
**Why:** One system font for everything reads as a web app; a stylised or blackletter face for paragraphs is unreadable. The console accessibility guideline asks for a non-stylised option whenever a stylised font is used.
**Check:** Count font families in use; no decorative face is used below heading size or for text longer than a short label.
**Wrong → Right:** Blackletter font for quest descriptions → blackletter for the quest title only, plain sans serif for the description.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §31 Do not use thin weights for UI text
**Rule:** Keep UI text at weight 400 or heavier, and never use light or thin weights on text smaller than about 24 px (at 1x scale).
**Why:** Thin strokes fall below one device pixel and lose contrast; on TVs and compressed video streams they vanish.
**Check:** Search text styles for weights below 400; none on text under about 24 px.
**Wrong → Right:** Weight-300 grey body copy → weight 400 body, weight 500–600 for medium headings.
**Source:** https://interfaces.rauno.me/ ; https://developer.apple.com/design/human-interface-guidelines/typography

## §32 Adjust letter-spacing to text size
**Rule:** Use the font's own size-specific spacing table or optical-size feature when it has one; otherwise tighten spacing slightly on large text and loosen it slightly on very small text.
**Why:** Text fonts are spaced for about 12–16 px, so default spacing looks airy on big titles and clogged in tiny captions. This is not uniform across fonts: one common UI font tightens steadily with size while another goes slightly positive again at 24 pt and above, so "tighter when larger" is only safe for fonts without optical sizes.
**Check:** For a font without optical sizes, compare against this reference curve (derived): 8 px +0.024 em, 12 px about 0, 16 px −0.011 em, 24 px −0.020 em, larger sizes approaching −0.022 em. No caption at 12 px or below has negative spacing.
**Wrong → Right:** 72 px title at default spacing and 12 px caption tightened → title at about −0.02 em, caption at 0.
**Source:** https://d.rsms.me/inter-website/v3/dynmetrics/ ; https://developer.apple.com/design/human-interface-guidelines/typography
**Scope:** reference-only

## §33 Use real typographic characters
**Rule:** In player-facing strings use curly quotes and apostrophes, the single ellipsis character "…", proper dashes, and the multiplication sign for multipliers ("×2").
**Why:** Straight quotes, three full stops and a letter "x" for multiplication are visible marks of text nobody proofread.
**Check:** Search player-facing strings for straight quote marks, "...", " - " and the letter x followed by a digit.
**Wrong → Right:** "Don't stop... x2 bonus" with straight apostrophe and three dots → "Don’t stop… ×2 bonus".
**Source:** https://vercel.com/design/guidelines ; https://practicaltypography.com/summary-of-key-rules.html

## §34 One place for counts, and a clear zero
**Rule:** Put item counts in one position across the whole game (for example the icon's bottom-right, outlined digits) and replace the count at zero with one "get more" sign, which never uses the primary button's colour.
**Why:** Players learn where to look once. A "+" in the start button's green beside the start button competes with it and blurs what green means.
**Check:** List every counted icon (goals, boosters, rewards, inventory, wallet): the count sits in the same corner with the same style; at zero each shows the same sign; that sign's colour differs from the primary button's.
**Wrong → Right:** Goal counts under the icon, booster counts top-left, and a green "+" next to a green Play → all counts bottom-right in outlined white digits; zero shows a gold "+" badge.
**Source:** https://www.behance.net/gallery/243499321/Match-Villains-UX-Driven-Pre-Level-In-Game-UI-Design ; https://www.behance.net/gallery/234807517/Match-Villains-Case-Study ; https://www.behance.net/gallery/252711573/Level-Completed-Pop-up-Leaderboard-Gameplay-UI (observed in 5 of 7 galleries; convention unverified)

## §35 Never concatenate translated fragments; use parameterized plural templates
**Rule:** Externalize every player-facing string as a complete parameterized template (such as `"{count} coins earned"` with locale-aware plural rules) rather than concatenating fragments like `"You found " + n + " " + item`.
**Why:** Word order, grammatical gender and plural forms (languages with 2 to 6 plural categories) vary across locales; concatenated English fragments produce broken or nonsensical translations.
**Check:** Search UI code for string concatenation combining prose literals with dynamic variables or naive `n == 1 ? "" : "s"` plural logic; replace with full message templates and CLDR plural selectors.
**Wrong → Right:** `"Need " + diff + " more coin" + (diff === 1 ? "" : "s")` → pluralized template key `shop.shortfall` with `{count}` parameter.
**Source:** https://asialocalize.com/blog/best-practices-for-game-localization/ ; https://www.gridly.com/blog/game-ui-design-localization-best-practices/

## §36 Stress-test layouts with pseudolocalization
**Rule:** Before shipping, run every screen through a pseudolocalized pass that expands strings by about 30–50%, adds tall accented glyphs and brackets (`[!! Ŧḗşŧ !!]`), and tests right-to-left mirroring where supported.
**Why:** Pseudolocalization catches hardcoded untranslated strings, clipped diacritics and overflowing buttons immediately without waiting for paid translation drops.
**Check:** Toggle pseudolocalization (or 1.4× bracketed test strings) on every screen and dialog; every string shows brackets (proving externalization), nothing clips vertically or horizontally, and no layout overlaps.
**Wrong → Right:** Discovering 14 clipped buttons and 6 untranslated labels the week before launch → automated pseudolocalization pass catching every truncation and hardcoded string early.
**Source:** https://www.gridly.com/blog/game-ui-design-localization-best-practices/ ; https://asialocalize.com/blog/best-practices-for-game-localization/
