# Icons

Drawing, sizing and choosing icons so a set looks like one family and reads at small sizes.
For centring icons in shapes and beside text see optical-alignment; for icon contrast ratios
see colour-contrast.

## Contents

- §1 Never use emoji or text symbols as icons
- §2 Use one icon style across the game
- §3 Keep one stroke weight, corner radius and line ending
- §4 Make icons readable by silhouette at the smallest shipped size
- §5 Keep stroke width constant when an icon is resized
- §6 Never stretch or upscale icon art
- §7 Snap icon geometry to whole pixels
- §8 Size icons on keylines, not edge to edge
- §9 Match icon weight to the text beside it
- §10 Use filled and outline variants as a state convention
- §11 Size an icon to its adjacent text
- §12 Label icons that carry meaning
- §13 Make text inside button-prompt glyphs meet the text minimum
- §14 An empty slot keeps the filled shape
- §15 Painted icons use few tones, and small details become colour

## §1 Never use emoji or text symbols as icons
**Rule:** Draw every UI icon as art from the game's icon set; no emoji and no look-alike text symbols in buttons, headings, list bullets or counters.
**Why:** Emoji render differently on each operating system, cannot be recoloured or weight-matched, bring their own palette and ignore the art direction. Screen readers read a look-alike symbol by its real name ("Bust in silhouette"). Coin, heart, gear and sword emoji are the single most common mark of generated game UI.
**Check:** Search UI strings and layout files for emoji code points and pictographic symbols; none in interface elements.
**Wrong → Right:** A coin emoji before the gold amount and a gear emoji on the settings button → coin and gear icons drawn in the game's icon style.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §2 Use one icon style across the game
**Rule:** Take every icon from one family in one rendering style (all line, all flat, or all painted), and never mix styles within a bar or screen.
**Why:** A bar that mixes line, flat and 3D icons shows the UI was assembled from different sources, not designed. Reused components must keep consistent iconography so players learn each symbol once.
**Check:** Lay all icons on one sheet; every icon shares the same rendering style and source family. The same action uses the same icon on every screen.
**Wrong → Right:** Line-art settings gear, painted 3D shop bag and flat mail envelope in one bottom bar → all three redrawn in the flat style.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 ; https://m2.material.io/design/iconography/system-icons.html

## §3 Keep one stroke weight, corner radius and line ending
**Rule:** Draw every icon in a line-icon set with the same stroke width, the same corner radius and the same line-end style.
**Why:** A 2-unit rounded icon next to a 1.5-unit square-ended one is the most visible sign of an assembled set.
**Check:** Read the stroke width from every icon source file; one value. Reference baseline: 24-unit frame, 20-unit live area (2 units of padding), 2-unit stroke, 2-unit corner radius.
**Wrong → Right:** Icons with stroke widths of 1.5, 2 and 2.5 units in one toolbar → all at 2 units with matching rounded ends.
**Source:** https://m2.material.io/design/iconography/system-icons.html

## §4 Make icons readable by silhouette at the smallest shipped size
**Rule:** Design each icon around one idea with thick shapes so it is identifiable, and distinct from its neighbours, when filled solid black at its smallest shipped size (32–64 px).
**Why:** Small sizes and peripheral vision destroy internal detail; a detailed painted icon turns to mud at 48 px and two different abilities look the same.
**Check:** Fill each icon solid black at final size; each can still be named and told apart from the others in its bar (silhouette test is convention, unverified).
**Wrong → Right:** Painted ability icon with a full character scene, unreadable at 48 px → a single bold shape (one flame, one shield) that reads as a black silhouette.
**Source:** https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §5 Keep stroke width constant when an icon is resized
**Rule:** When a line icon is shown at a different size, keep its stroke at the same on-screen width or use a drawing made for that size; do not let the stroke scale with the icon.
**Why:** A 24 px icon with a 2 px stroke scaled to 48 px has a 4 px stroke, heavier than the text beside it; scaled to 16 px the stroke becomes 1.33 px and blurs.
**Check:** Measure the rendered stroke of the same icon family at each size used; within ±0.5 px, or stepped on purpose (for example 1.5 px at 16–20 px and 2 px at 24–32 px) (convention, unverified).
**Wrong → Right:** Empty-state icon made by scaling a 24 px, 2 px-stroke icon to 48 px, giving a 4 px stroke → a 48 px drawing with a 2 px stroke.
**Source:** Practitioner convention, library documentation not fetched (unverified)

## §6 Never stretch or upscale icon art
**Rule:** Display icons and sprites with their aspect ratio preserved, at or below their native resolution at the reference resolution, and at integer or consistent scale factors.
**Why:** Blurry or stretched sprites are the classic mark of programmer art; pixel art in particular breaks at non-integer scales.
**Check:** Every icon element preserves aspect ratio; no sprite's displayed size exceeds its source size at the reference resolution; pixel art uses integer scales only.
**Wrong → Right:** Square icon stretched to fill a rectangular slot, and a 64 px icon displayed at 256 px → square icon letterboxed in the slot, and a 256 px source used for the 256 px display.
**Source:** Practitioner convention, no fetched source (unverified)

## §7 Snap icon geometry to whole pixels
**Rule:** Place icons at integer positions with integer sizes at the rendered scale, so stroke edges land on pixel boundaries.
**Why:** An edge that falls between pixels is anti-aliased into a blurry 2 px grey line instead of a crisp 1 px line. It is most visible at 1x scale and on TVs.
**Check:** No icon container has a fractional x, y, width or height; no odd-sized icon is centred in an even-sized box (a 15 px icon in a 32 px box sits at an 8.5 px offset). On screen: zoom a screenshot; 1 px lines are one pixel wide and one colour.
**Wrong → Right:** 15 px icon centred in a 32 px box at offset 8.5 px → 16 px icon at offset 8 px.
**Source:** https://m2.material.io/design/iconography/system-icons.html ; mechanism derived in the research (derived)

## §8 Size icons on keylines, not edge to edge
**Rule:** Draw icons of different outline to different keyline sizes inside the same frame: in a 24-unit frame, square 18, circle 20, tall rectangle 16 by 20, wide rectangle 20 by 16.
**Why:** If every icon is scaled to touch all four edges of its box, circles look small beside squares, and icons from mixed sources with different internal padding make a ragged row.
**Check:** No icon touches all four edges of its frame; filled area across the set is within a bounded range. On screen: a row of icons at one nominal size looks even.
**Wrong → Right:** Square icon and round icon both drawn 20 units wide → square at 18 units, circle at 20 units.
**Source:** https://m2.material.io/design/iconography/system-icons.html

## §9 Match icon weight to the text beside it
**Rule:** Make an icon's stroke about as thick as the stems of the letters in its adjacent label.
**Why:** A hairline icon beside a semibold label, or a heavy icon beside light text, makes the pair look like parts from two sets.
**Check:** Compare icon stroke width with the letter stem width of the neighbouring text; roughly equal (regular 16 px text has stems of about 1.5–2 px (convention, unverified)).
**Wrong → Right:** 1 px-stroke icon beside a semibold 16 px label → icon with a 2 px stroke.
**Source:** https://developer.apple.com/design/human-interface-guidelines/sf-symbols ; https://vercel.com/design/guidelines

## §10 Use filled and outline variants as a state convention
**Rule:** Within one bar, give all icons the same variant and reserve the other variant (or a colour change on an all-filled bar) for the selected item only.
**Why:** Outline reads as default and filled reads as selected or emphasised; a random mix of filled and outline icons sends false signals about which tab is active.
**Check:** In each tab bar or toolbar, every unselected icon shares one variant; the only different one is the selected item.
**Wrong → Right:** Bottom bar with Home filled, Shop outline, Mail filled and Profile outline while Home is selected → Home filled, the other three outline.
**Source:** https://developer.apple.com/design/human-interface-guidelines/sf-symbols

## §11 Size an icon to its adjacent text
**Rule:** Make an icon that sits inline with text about 1.3–1.5 times the text's cap height (convention, unverified), or the height of the line box.
**Why:** An icon much larger than the letters dominates the label; one smaller than the capitals looks like punctuation.
**Check:** Icon height ÷ cap height of the neighbouring text is about 1.3–1.5, the same for every icon-and-text pair in that text style.
**Wrong → Right:** Currency icons at three different heights beside the same size of number → one icon height, about 1.4 times the digits' cap height.
**Source:** https://developer.apple.com/design/human-interface-guidelines/sf-symbols ; size ratio is convention (unverified)

## §12 Label icons that carry meaning
**Rule:** Give every meaningful icon a visible text label or a text name available on demand; use icon-only controls only for universally known symbols.
**Why:** An unfamiliar icon alone forces the player to tap it to learn what it does.
**Check:** List icon-only controls; each is a universally known symbol (close, back, settings, play) or has a label or tooltip text.
**Wrong → Right:** Five unlabeled custom icons in a crafting toolbar → each with a short label underneath.
**Source:** https://vercel.com/design/guidelines

## §13 Make text inside button-prompt glyphs meet the text minimum
**Rule:** Size controller and keyboard prompt glyphs embedded in text so their internal lettering meets the platform minimum text size, and enlarge the surrounding text if the glyph would not fit the line.
**Why:** A prompt glyph scaled to fit a line of small text makes the letter inside it too small to read, so the player cannot tell which button is meant.
**Check:** Measure the letter inside each prompt glyph at the target resolution; it meets the platform minimum (see typography-numbers §15). Glyphs scale together with the text when text size changes.
**Wrong → Right:** Prompt glyph shrunk to match 18 px text on console, its inner letter far below the 26 px minimum at 1080p → text and glyph both enlarged until the inner letter measures at least 26 px.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §14 An empty slot keeps the filled shape
**Rule:** Draw an empty star, heart, pip or slot with the same silhouette as the filled one, as a dark recess or outline, not as a grey copy.
**Why:** A grey copy reads as disabled or broken; a recess in the same shape reads as "not yet earned" and lets the player count filled against empty at a glance.
**Check:** Show a 2-of-3 result and a partly full row of pips: the empty ones share the filled outline and read as recessed (darker inside, highlight at the bottom edge), and the count is clear in greyscale.
**Wrong → Right:** Two gold stars and one flat grey star → two gold stars and one dark maroon star-shaped socket of the same size.
**Source:** https://www.behance.net/gallery/252711573/Level-Completed-Pop-up-Leaderboard-Gameplay-UI (observed; convention unverified)

## §15 Painted icons use few tones, and small details become colour
**Rule:** Render painted icons and small sprites with a flat base, one shadow step and one highlight step for each material (about four tones at most, convention, unverified). Any detail too small to survive the smallest shipped size is shown as colour, not drawn as a shape. Outline weight is matched at the displayed size, so a large and a small source read equally heavy on screen. The outer outline is the darkest line.
**Why:** Soft airbrushed gradients and fine drawn detail turn to mush at icon size, and icons drawn on different canvases end up with mismatched line weights once scaled.
**Check:** Count the tones in one material region of each icon: four or fewer. Shrink each to its smallest shipped size next to its neighbours: no detail has turned to noise, and outlines look equally heavy. Trace the outer edge: it is closed and darker than every interior line.
**Wrong → Right:** A coin icon with a twelve-step gradient and engraved text that blurs at 24 px, beside a gem with a thinner outline → a coin with base, shadow and highlight only, its engraving reduced to a darker ring, and outlines matched at 24 px.
**Source:** https://blog.makko.ai/game-art-bible-template/
