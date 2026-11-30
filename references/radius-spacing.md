# Radius, spacing, shadows and borders

Corner radius (nesting, scale, continuous corners), spacing (scale, grouping), shadows and
elevation, and borders. Pixel values are at 1x scale unless a ratio is given.
For stretchable panel art and bevel lighting see visual-language.

## Contents

- §1 Make nested corners concentric
- §2 Use spacing to show grouping
- §3 Never make a child rounder than its parent
- §4 Take every radius from a short named scale
- §5 Take every spacing value from one scale
- §6 Know where the concentric formula stops
- §7 Offset outlines take the element's radius plus the offset
- §8 Scale radius with the element
- §9 Limit containers and never nest cards
- §10 Give all shadows one light direction
- §11 Define elevation as 3–5 fixed levels
- §12 Build shadows from at least two layers
- §13 Tint shadows toward the surface colour
- §14 Pair shadows with a translucent hairline
- §15 Start with generous whitespace
- §16 Use continuous corners on large rounded shapes
- §17 Do not smooth pills or small elements
- §18 Outline images and avatars

## §1 Make nested corners concentric
**Rule:** Set the radius of a rounded element nested inside a rounded container to the container's radius minus the gap between them (padding plus any border on the child's side), never below 0.
**Why:** Two corner arcs look parallel only when they share a centre. Equal radii on parent and child make the gap bulge at the corners.
**Check:** For each nested pair, inner radius = max(0, outer radius − padding − border). On screen: the band between the two corners has the same thickness along the curve as along the straight edges.
**Wrong → Right:** Panel radius 16 px with 8 px padding and an inner button also at 16 px → inner button at 8 px (16 − 8, derived).
**Source:** https://cloudfour.com/thinks/the-math-behind-nesting-rounded-corners/ ; https://jakub.kr/writing/details-that-make-interfaces-feel-better ; https://vercel.com/design/guidelines

## §2 Use spacing to show grouping
**Rule:** Make the space inside a group smaller than the space between groups, aiming for at least 2 times (convention, unverified).
**Why:** Proximity is the first cue the eye uses to group things. With one gap value everywhere, a heading floats halfway between the section it introduces and the one above, and labels detach from their values.
**Check:** For every heading, the space above it is larger than the space below it; for every label-and-control row, the internal gap is smaller than the gap to the next row. A screen with 2 or fewer unique spacing values across more than 6 non-zero spacings fails.
**Wrong → Right:** 16 px between every element on a settings panel → 8 px between a label and its control, 24 px between rows, 32 px between sections.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §3 Never make a child rounder than its parent
**Rule:** Keep every nested element's radius less than or equal to its container's radius.
**Why:** An inner corner rounder than the surface it sits on looks like a part borrowed from another product.
**Check:** For every nested pair, child radius ≤ parent radius. Look especially for fully rounded pill buttons inside nearly square panels with tight padding.
**Wrong → Right:** Pill buttons with fully round ends inside a 4 px-radius panel, beside 8 px inputs → buttons and inputs at 4 px or less.
**Source:** https://vercel.com/design/guidelines

## §4 Take every radius from a short named scale
**Rule:** Define about 3–5 radius steps (convention, unverified) plus "fully round", assign them by element size, and use no other value.
**Why:** Radius is part of the product's shape language. Near-equal values such as 6, 8, 10 and 12 on one screen look like mistakes; the same exaggerated radius on every element is the opposite failure.
**Check:** Count distinct radius values in the build; at most 5 plus fully round. Larger surfaces use larger steps. A radius above about half the short side makes a pill, so use it only on purpose.
**Wrong → Right:** Radii of 6, 8, 10, 12 and 14 px scattered over one screen → a scale of 4, 8 and 16 px plus fully round.
**Source:** https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c ; scale size is convention (unverified)

## §5 Take every spacing value from one scale
**Rule:** Use only values from one spacing scale (4, 8, 12, 16, 24, 32, 48, 64 is the common one) whose neighbouring steps differ by at least about 25% (convention, unverified).
**Why:** Without a scale, paddings drift to 13, 15 and 17 px and edges that should line up miss by a pixel or two.
**Check:** List the distinct padding, margin and gap values in the build; every one is a member of the scale.
**Wrong → Right:** Paddings of 13, 15 and 17 px on three sibling panels → 16 px on all three.
**Source:** Practitioner convention, no fetched source (unverified)

## §6 Know where the concentric formula stops
**Rule:** When the gap is greater than or equal to the outer radius, clamp the inner radius to 0, or, if the gap is large, give the child its own radius from the scale.
**Why:** With a large gap the corners are too far apart to compare, and a hard square child in a soft parent can look harsh. There is no settled rule here: one practitioner source says padding above 24 px means an independent radius, and reviewers of the formula note it can look too tight and assumes equal horizontal and vertical padding.
**Check:** No computed radius is negative. Where padding exceeds 24 px (single practitioner source), the child's radius is a deliberate scale value. Where horizontal and vertical padding differ, the corner was checked by eye.
**Wrong → Right:** 12 px-radius panel with 16 px padding and the formula applied blindly, giving a negative radius → clamped to 0, or the smallest scale step if a square corner looks harsh.
**Source:** https://github.com/w3c/csswg-drafts/issues/7707 ; https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/surfaces.md
**Scope:** reference-only

## §7 Offset outlines take the element's radius plus the offset
**Rule:** Give an outline, ring or outer border drawn k px outside an element a radius of the element's radius plus k, and clip images inside rounded containers to the concentric inner radius.
**Why:** It is the same geometry as §1: a ring that reuses the element's own radius pinches at the corners, and a square-cornered image pokes out of a rounded card.
**Check:** Ring radius = element radius + ring offset. Every image inside a rounded container is clipped with the radius from §1.
**Wrong → Right:** 8 px-radius button with a selection ring 4 px outside it, also at 8 px → ring at 12 px (8 + 4, derived).
**Source:** https://cloudfour.com/thinks/the-math-behind-nesting-rounded-corners/ ; application to rings derived in the research (derived)

## §8 Scale radius with the element
**Rule:** When the same component appears at different sizes, keep its radius-to-short-side ratio within a narrow band instead of reusing one pixel value.
**Why:** 8 px on a 32 px tile is 25% of the side and looks very soft; 8 px on a 320 px tile is 2.5% and looks nearly square. The component's shape identity changes with its size.
**Check:** Compute radius ÷ short side for each size of the same component; the values are close.
**Wrong → Right:** Item thumbnail with an 8 px radius at both 32 px and 320 px → 8 px at 32 px and 80 px at 320 px (25% of the side, derived).
**Source:** Practitioner convention, no fetched source (unverified)
**Scope:** reference-only

## §9 Limit containers and never nest cards
**Rule:** Group with spacing, a divider or a background change before reaching for another bordered box, and never place a card inside a card.
**Why:** Boxes inside boxes add borders and padding that carry no information and make every screen look the same.
**Check:** Count card-like containers in the main area; more than 6 fails, and any card inside a card fails.
**Wrong → Right:** Stats panel where each of 8 stats sits in its own bordered card inside a bordered panel → one panel, stats separated by spacing and two dividers.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §10 Give all shadows one light direction
**Rule:** Use the same horizontal-to-vertical offset ratio and direction for every shadow, with light coming from above.
**Why:** Shadows falling in different directions break the impression that the UI exists in one space.
**Check:** For every shadow, offsetX ÷ offsetY is identical (one source uses 1:2); no raised element has a shadow pointing upward. On screen: all shadows fall the same way.
**Wrong → Right:** Panel shadow offset (0, 8), button shadow offset (4, 4), tooltip shadow offset (0, −2) → all with the same ratio, pointing down.
**Source:** https://www.joshwcomeau.com/css/designing-shadows/ ; https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html

## §11 Define elevation as 3–5 fixed levels
**Rule:** Define 3–5 shadow levels in which offset and blur grow and opacity falls as height increases, and use only those.
**Why:** The same large shadow on everything flattens the hierarchy; a higher element with a tighter, darker shadow than a lower one contradicts itself.
**Check:** Reference levels: small = offset 0.5 px / 1 px, blur 1 px, opacity 0.7; medium = up to 3 px / 6 px, blur 6 px, opacity 0.333; large = up to 16 px / 32 px, blur 32 px, opacity 0.2. Every shadow in the build is one of the defined levels.
**Wrong → Right:** The largest shadow on buttons, cards, tooltips and dialogs alike → small on buttons, medium on cards and tooltips, large on dialogs.
**Source:** https://www.joshwcomeau.com/css/designing-shadows/ ; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §12 Build shadows from at least two layers
**Rule:** Compose each shadow from a tight contact layer and a soft ambient layer (or more), and bake it into the art where runtime layers are costly.
**Why:** A single blurred grey shadow looks like a smudge; real objects cast a sharp dark edge near contact and a wide soft falloff.
**Check:** Each shadow level has ≥ 2 layers. Reference: five layers with vertical offset and blur of 1, 2, 4, 8 and 16 px, each at 0.075 opacity, in place of one layer at 6 px and 0.3 opacity.
**Wrong → Right:** One shadow, offset 6 px, blur 6 px, opacity 0.3 → five stacked layers at 1, 2, 4, 8 and 16 px, each at 0.075 opacity.
**Source:** https://www.joshwcomeau.com/css/designing-shadows/ ; https://vercel.com/design/guidelines

## §13 Tint shadows toward the surface colour
**Rule:** On any coloured background, give shadows (and borders) the background's hue at lower saturation and lightness instead of neutral black.
**Why:** Black over a saturated colour desaturates it to muddy grey; a fully saturated shadow looks like a glow.
**Check:** On non-neutral backgrounds, shadow hue is within about ±15 degrees of the surface hue. On screen: the shadow reads as a darker version of the surface, not as a grey stain.
**Wrong → Right:** Black shadow at 0.3 opacity on a blue panel → shadow in the panel's blue hue (220 degrees) at 60% saturation.
**Source:** https://www.joshwcomeau.com/css/designing-shadows/ ; https://vercel.com/design/guidelines

## §14 Pair shadows with a translucent hairline
**Rule:** Edge a shadowed surface with a 1 px semi-transparent line instead of an opaque grey border, and on dark themes show elevation with a lighter surface plus a light hairline instead of a drop shadow.
**Why:** A translucent edge adapts to whatever is behind it and keeps the edge crisp where the shadow is faint; an opaque border plus a shadow doubles the edge. Shadows are nearly invisible on near-black backgrounds.
**Check:** Light theme reference: 1 px ring of black at 0.06 opacity plus shadows at 0.06 and 0.04 opacity. Dark theme reference: 1 px ring of white at 0.08 opacity. No opaque grey border coexists with a shadow.
**Wrong → Right:** Opaque light-grey border plus a drop shadow on a card → 1 px black ring at 0.06 opacity plus the shadow.
**Source:** https://jakub.kr/writing/details-that-make-interfaces-feel-better ; https://vercel.com/design/guidelines
**Scope:** reference-only

## §15 Start with generous whitespace
**Rule:** When unsure between two spacing steps, take the larger; the gap between menu items should be about 2 times the text height.
**Why:** Cramped is the default failure of developer-made layouts and dense HUD mock-ups: items touch, and nothing has room to be read.
**Check:** Measure the gap between adjacent menu items against their text height; about 2 times.
**Wrong → Right:** Menu items with 24 px text stacked 8 px apart → about 48 px apart.
**Source:** https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html

## §16 Use continuous corners on large rounded shapes
**Rule:** For large, prominent rounded shapes (app icon, hero panel, dialog, big button) author the corner with continuous curvature instead of a plain circular arc, and do not mix the two corner types among siblings.
**Why:** A circular arc's curvature jumps from zero to full at the point where it meets the straight edge, which the eye reads as a slight kink on big shapes; a continuous corner ramps into the curve.
**Check:** Large panel and button art is drawn with a smoothed corner (a design-tool corner smoothing of 60% matches the familiar phone-icon shape). Sibling shapes at the same level all use the same corner type.
**Wrong → Right:** Smoothed-corner app icons sitting on a circular-arc panel of similar size → both drawn with the same smoothed corner.
**Source:** https://www.figma.com/blog/desperately-seeking-squircles/ ; https://developer.mozilla.org/en-US/docs/Web/CSS/corner-shape
**Scope:** reference-only

## §17 Do not smooth pills or small elements
**Rule:** Apply corner smoothing only where the radius is at most about one third of the short side (convention, unverified); leave pills and small elements as circular arcs.
**Why:** A smoothed corner uses more of the edge than a circular one and needs straight run to ramp into; at pill proportions there is none and the shape degenerates.
**Check:** For every smoothed shape, radius ÷ short side ≤ about 1/3.
**Wrong → Right:** Corner smoothing on a 32 px-tall pill with a 16 px radius → plain circular ends on the pill, smoothing kept for the large panel behind it.
**Source:** https://www.figma.com/blog/desperately-seeking-squircles/ ; threshold is convention (unverified)
**Scope:** reference-only

## §18 Outline images and avatars
**Rule:** Give images, thumbnails and avatars a 1 px inner outline at about 10% opacity (black on light themes, white on dark).
**Why:** Without it a light image bleeds into a light background and loses its edge.
**Check:** Every image element has a 1 px inset outline at about 0.1 opacity. On screen: a mostly white thumbnail on a white panel still shows its shape.
**Wrong → Right:** White-background item art on a pale panel with no edge → the same art with a 1 px inset black outline at 10% opacity.
**Source:** https://jakub.kr/writing/details-that-make-interfaces-feel-better
