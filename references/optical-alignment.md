# Optical alignment

Centring and aligning by what the eye sees (ink, visual mass) instead of by bounding boxes.
Covers text in buttons, icons beside text, icons in shapes, shape weight and edge alignment.
For icon drawing rules see icons; for padding scales see radius-spacing.

## Contents

- §1 Centre button text on its cap height
- §2 Measure padding from the ink, not the line box
- §3 Keep one baseline across a row of labels
- §4 Align an icon to the cap-height centre of its text
- §5 Use less padding on the icon side of an icon-and-label button
- §6 Centre a triangle by its centroid
- §7 Centre asymmetric icons by their body
- §8 Set margins from the glyph's ink on the side with a caret or close mark
- §9 Match sibling shapes by area, not by bounding box
- §10 Let round and pointed shapes overshoot the line
- §11 Align columns by visual edge
- §12 Align every element to something intentional
- §13 Hang punctuation and outdent round or diagonal capitals at display size
- §14 Re-check optical centring with every shipped font

## §1 Centre button text on its cap height
**Rule:** Vertically centre a button or label's text so the gap above the capital letters' top equals the gap below the baseline, within 1 px.
**Why:** Layout systems centre the font's full ascent-plus-descent box, not the visible letters, so with many display and game fonts the label rides visibly high or low. The offset is (capHeight − ascent + descent) / 2 in em units, typically 0.03–0.1 em, which is 1–3 px at 24–32 px text.
**Check:** Render the label "H" in the button and measure the pixel gap above the cap top and below the baseline; they must be equal ±1 px. On screen: the label does not look like it is floating toward the top or sinking toward the bottom of the button.
**Wrong → Right:** Equal top and bottom padding around the font's line box, leaving 14 px above the caps and 11 px below the baseline → padding adjusted (or measured from the ink) so both gaps are 12–13 px, equal ±1 px.
**Source:** https://vercel.com/design/guidelines ; offset formula derived by geometry in the research (derived)

## §2 Measure padding from the ink, not the line box
**Rule:** Where the text system can trim the text box to cap height and baseline, enable it and use equal padding; otherwise store a per-font vertical offset and apply it to every label using that font.
**Why:** The font's built-in slack above and below the letters is the cause of "equal padding that does not look equal". Per-button magic offsets break the moment the font is swapped.
**Check:** Search for one-off vertical nudges on individual labels; there should be one offset per font (or a trim setting), not one per button. On screen: every button using the same font has the same optical centring.
**Wrong → Right:** Twelve buttons each with a hand-tuned bottom padding of 2, 3 or 4 px → one cap-height trim or one per-font offset applied to the shared button style, with numerically equal padding.
**Source:** https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim
**Scope:** reference-only

## §3 Keep one baseline across a row of labels
**Rule:** Position labels by baseline and cap height and let descenders hang, so every label in a row sits on the same y regardless of its letters.
**Why:** If text boxes are sized to the ink bounds, "Shop" and "Upgrade" sit at different heights in adjacent buttons because one has a descender. The eye locates a word by its x-height band and baseline, not by its descenders.
**Check:** Read the baseline y of every label in a row of buttons or tabs; all values are identical. On screen: draw a horizontal line under the letters of the first label; every other label sits on it.
**Wrong → Right:** "Shop" centred on its ink and "Upgrade" centred on its ink, baselines 2 px apart → both centred on cap height, baselines on the same y, the "p" and "g" hanging below.
**Source:** Typographic convention, no fetched source (unverified); consistent with https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim

## §4 Align an icon to the cap-height centre of its text
**Rule:** Place an icon that sits beside text so its vertical centre equals the text baseline minus half the cap height, within 0.5 px.
**Why:** Aligning the icon to the text baseline makes it sit high; aligning to the middle of the lowercase letters makes it sit low beside capitalised labels. Either way the icon and its label look like they belong to different rows.
**Check:** Compute icon centre y and (baseline y − capHeight / 2); the difference is ≤ 0.5 px. On screen: a horizontal line through the middle of the capital letters passes through the middle of the icon.
**Wrong → Right:** Coin icon placed at the default baseline position, sitting 2–3 px above the centre of "1,250" → coin centre on the digits' cap-height centre, ±0.5 px.
**Source:** https://developer.apple.com/design/human-interface-guidelines/sf-symbols

## §5 Use less padding on the icon side of an icon-and-label button
**Rule:** In a button with an icon on one side and text on the other, make the padding on the icon side smaller than the padding on the text side.
**Why:** An icon carries empty space inside its own bounding box and a compact shape reads as further from the edge than text does, so equal padding makes the content look pushed toward the text side.
**Check:** Compare the two side paddings; icon side < text side, commonly by 2–4 px at a 32–40 px button height (convention, unverified), for example 12 against 16. On screen: squint; the icon-plus-label block looks centred in the button.
**Wrong → Right:** 16 px padding on both sides of an icon-left button → 12 px on the icon side and 16 px on the text side.
**Source:** https://jakub.kr/writing/details-that-make-interfaces-feel-better

## §6 Centre a triangle by its centroid
**Rule:** Centre a play triangle, arrow or chevron by the centroid of its filled area, shifting it toward its point by up to one sixth of its extent along the pointing axis.
**Why:** A triangle's centre of mass is one third of the way from base to tip while its bounding-box centre is at one half, so a box-centred play icon looks like it leans backward in its circle.
**Check:** Compute the centroid of the filled shape; its distance from the container centre on the pointing axis is ≤ 0.5 px. The applied shift is between w/12 and w/6 (larger for big filled triangles, smaller for thin outlines). On screen: the triangle looks centred in its circle, and the circle drawn through its three corners is concentric with the button.
**Wrong → Right:** A filled play triangle 48 px wide with its bounding box centred in a round button → the same triangle shifted 8 px toward its tip (w/6, derived).
**Source:** https://medium.com/tab-design/alignment-of-a-play-icon-6ac66b907290 (unverified) ; https://vercel.com/design/guidelines

## §7 Centre asymmetric icons by their body
**Rule:** Centre icons with a tail, badge or other protrusion (speech bubble, bell with clapper, map pin, paper plane, icon with a notification dot) by the body, ignoring the protrusion.
**Why:** Tails and badges enlarge the bounding box without adding visual mass, so a box-centred chat bubble sits high and a bell with a dot shifts sideways.
**Check:** Mask out the protrusion and measure the remaining body; it is centred in the container. On screen: adding or removing the badge does not move the base icon.
**Wrong → Right:** Bell icon shifts left by half the badge width when the unread dot appears → badge overhangs the icon's box and the bell stays centred in both states.
**Source:** https://developer.apple.com/design/human-interface-guidelines/sf-symbols ; https://vercel.com/design/guidelines

## §8 Set margins from the glyph's ink on the side with a caret or close mark
**Rule:** When a control has a small glyph on one side (dropdown caret, close cross, chevron), reduce that side's padding until the distance from the glyph's ink to the container edge is within 2 px of the distance from the text's ink to the opposite edge.
**Why:** Icon boxes carry about 2–4 px of internal empty space at 16–24 px size, so equal box padding leaves close buttons floating too far inside panel corners and carets with a fat outer margin.
**Check:** Measure ink-to-edge on both sides; they differ by ≤ 2 px. On screen: the close cross sits in the panel corner at the same optical inset as the title text on the other side.
**Wrong → Right:** Close cross with 16 px box padding, ink 20 px from the corner while the title ink is 16 px from the left → box padding reduced so the cross's ink is 16 px from the corner, ±2 px.
**Source:** https://jakub.kr/writing/details-that-make-interfaces-feel-better

## §9 Match sibling shapes by area, not by bounding box
**Rule:** Size sibling shapes of different outline (circle avatar beside square thumbnail, round badge beside square badge) so their filled areas are within about ±10% of each other; a circle needs a diameter about 1.13 times a square's side.
**Why:** At equal bounding boxes a square has more area than a circle and dominates it; a triangle or diamond looks smaller still. The row reads as inconsistently sized.
**Check:** Count filled pixels of sibling icons, avatars and badges at the same nominal size; they are within about ±10%. On screen: no shape in the row looks a size larger or smaller than its neighbours.
**Wrong → Right:** 40 px circular avatar next to a 40 px square item thumbnail → 45 px circle next to the 40 px square (1.13 times, derived).
**Source:** Equal-area geometry in the research (derived) ; https://m2.material.io/design/iconography/system-icons.html

## §10 Let round and pointed shapes overshoot the line
**Rule:** Let circles and pointed shapes extend slightly past the alignment line that flat-edged shapes sit on, instead of scaling every shape to touch the same box edges.
**Why:** A curve or point touches the line at a single spot, so at the same height it reads as shorter than a square. Type designers overshoot round letters past the baseline for the same reason.
**Check:** In an icon set the circular keyline is larger than the square one: a 20-unit circle against an 18-unit square in a 24-unit frame, about 11% more. In lettering the overshoot is about 1–3% of height (convention, unverified). On screen: circles and squares in one row look the same size.
**Wrong → Right:** Circle icon and square icon both drawn 18 units wide in a 24-unit frame → square 18 units, circle 20 units.
**Source:** https://m2.material.io/design/iconography/system-icons.html

## §11 Align columns by visual edge
**Rule:** Align the ink of text, icons and container content to one shared edge; a button with no visible background is outdented by its own padding so its label lines up with the text around it.
**Why:** Aligning bounding boxes leaves a text-only button's label indented relative to the paragraph above it, and icons indented by their internal padding. The column edge looks ragged.
**Check:** Draw a vertical line down the left edge of a column; text ink, icon ink and card content all touch it. A background-less button has a negative offset equal to its horizontal padding.
**Wrong → Right:** Text-only "Details" button whose label starts 16 px to the right of the description above it → button outdented by its 16 px padding so both start on the same x.
**Source:** https://vercel.com/design/guidelines ; outdent technique is practitioner convention (unverified)

## §12 Align every element to something intentional
**Rule:** Give every element an alignment target (a grid line, a baseline, a neighbour's edge or an optical centre) and keep the number of distinct left edges and baselines in a region small.
**Why:** The eye detects a 1–2 px disagreement between neighbouring edges. Components that are each centred internally but share no edges with their neighbours read as placed by accident.
**Check:** List the x and y edges of all elements in a region; distinct left edges and baselines are typically ≤ 3–4 per region and each one can be explained. On screen: overlay guide lines; no element sits 1–2 px off a line its neighbours use.
**Wrong → Right:** Panel title at x = 24, stat rows at x = 22, footer text at x = 26 → all three at x = 24.
**Source:** https://vercel.com/design/guidelines

## §13 Hang punctuation and outdent round or diagonal capitals at display size
**Rule:** In large headings and pull quotes, place opening quotation marks, bullets and list numbers outside the text's left edge, and outdent headings that start with O, A, T, W or V by about 1–2 px (convention, unverified) so the stems line up.
**Why:** An opening quote mark or a letter with a slanted or round left side leaves a visible notch in the left edge of the text block.
**Check:** Compare the x of the first heavy stroke of the heading with the left edge of the body text below it; they match. On screen: a big title starting with "T" or a quote mark does not look indented against the text under it.
**Wrong → Right:** Quote mark at the body's left edge with the first letter indented by the quote's width → quote mark hanging outside the edge, first letter on the edge.
**Source:** Typographic convention, no fetched source (unverified)
**Scope:** reference-only

## §14 Re-check optical centring with every shipped font
**Rule:** Repeat the measurements in §1 and §4 with each font the product actually renders, including the fallback fonts used for other languages.
**Why:** The vertical offset depends on each font's ascent and descent, so a button that is centred in the Latin display font can ride 1–3 px high or low when a fallback font renders Japanese or Thai.
**Check:** For each font and fallback, render "H" (or a full-height glyph of that script) in the standard button and compare the gaps above and below; equal ±1 px. On screen: switch language; labels do not jump up or down inside buttons.
**Wrong → Right:** Offset tuned for the display font only; fallback text sits 3 px low → a separate offset stored for each font, each measured to ±1 px.
**Source:** https://vercel.com/design/guidelines ; per-font measurement derived in the research (derived)
