# Slop tells

The recognisable marks of AI-made or programmer-art game UI, each as a rule saying what to do
instead. Thresholds come from practitioner catalogues: heuristics with strong agreement, not
measured research. Detailed rules live in the topic files named in each entry.

## Contents

- §1 State a design direction before applying any ban
- §2 Use drawn icons, never emoji, in one style
- §3 Do not ship a screen that could pass as a business dashboard
- §4 Give buttons volume instead of flat default rectangles
- §5 Replace placeholder defaults
- §6 Do not use the default indigo accent or purple-to-blue gradient
- §7 Choose fonts on purpose
- §8 Do not wrap everything in cards
- §9 Break identical grids
- §10 Do not centre everything
- §11 Vary spacing, radius and size by meaning
- §12 Do not put a rounded rectangle with a generic shadow on everything
- §13 Do not default to dark mode with neon glow
- §14 Do not fill headings or numbers with gradients
- §15 Do not use blurred glass everywhere
- §16 Do not ship stretched sprites or unsliced panels
- §17 Do not use generated UI images as final assets
- §18 Do not leave HUD text bare over gameplay
- §19 Do not show state or comparison by colour only
- §20 Do not use one-sided accent stripes
- §21 Do not lay out stats as rows of big-number cards
- §22 Do not use monospace type for atmosphere
- §23 Do not use pure black or pure white backgrounds
- §24 Do not fall into the replacement default
- §25 Do not fake imagery with abstract shapes
- §26 Cut generic and repeated copy
- §27 Do not put grey text on coloured panels
- §28 Do not ship SaaS pill badges, native dropdowns or three-dot overflow circles in game chrome
- §29 Do not cage every character, card and crest inside flush sterile rectangles
- §30 Do not wrap game screens in a persistent web navbar or print engineer telemetry labels

## §1 State a design direction before applying any ban
**Rule:** Before building, write down who the game is for, its genre, its reference games and the UI's intended look, and derive choices from that; do not rely on this list of bans alone.
**Why:** The tells are a moving target: banning one default produces the next. Models told "no purple, no default font" fall into a replacement look (ivory background, oversized serif, earth tones) that is just as recognisable.
**Check:** A written direction exists and names audience, genre and references (see visual-language §1 and §2). Each major visual choice can be traced to it.
**Wrong → Right:** Prompt of "make it look good, avoid purple gradients" producing the next generic look → a stated direction ("cozy farming game, pastel paper and hand-drawn line, three named references") followed by the checks below.
**Source:** https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md (inference in the research from two of its items)

## §2 Use drawn icons, never emoji, in one style
**Rule:** Replace every emoji or symbol character used as an icon with drawn icons in a single style.
**Why:** Emoji as icons is the single most common mark of generated game UI; mixed icon styles are the next.
**Check:** Search UI strings for emoji code points; none. All icons on a screen share one rendering style (see icons §1 and §2).
**Wrong → Right:** Coin, heart and gear emoji in the HUD → three icons drawn in the game's style.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §3 Do not ship a screen that could pass as a business dashboard
**Rule:** Reject any game screen made of cards with thin borders, a system font, a single blue or purple accent and generous white space; rebuild it from the game's art direction.
**Why:** Players recognise the generic generated look and read the game as low-effort.
**Check:** Show the screen without the game behind it; if it could be an analytics or admin tool, it fails. Compare with key art for shared material (see visual-language §1).
**Wrong → Right:** Inventory as white cards with thin grey borders and a blue button → inventory as slots and frames in the game's own materials.
**Source:** https://dev.to/olehvolos/users-can-tell-when-your-ui-was-ai-generated-and-they-dont-like-it-33kn ; https://nngroup.com/articles/genui-vs-vibe

## §4 Give buttons volume instead of flat default rectangles
**Rule:** Replace flat rounded rectangles with centred white text by buttons that have depth and a visibly different pressed look.
**Why:** The flat default button is the standard programmer-art control and does not read as pressable over a game scene.
**Check:** Button art has a lip, highlight and shadow, and the pressed art differs by more than opacity (see visual-language §4 and §5).
**Wrong → Right:** Flat single-colour button that only fades when pressed → bevelled button whose face moves down when pressed.
**Source:** https://construct.net/en/tutorials/design-professional-looking-911 ; checklist item is practitioner convention (unverified)
**Scope:** reference-only

## §5 Replace placeholder defaults
**Rule:** Remove every placeholder before calling a screen done: filler text, the engine's default grey buttons, the engine's default font, untinted default white sprites and uniform 100% opaque black panels (threshold is a convention, unverified).
**Why:** Each of these says nobody looked at the screen after it first worked.
**Check:** Search for "Lorem ipsum" and the default font name; inspect for default control art, plain white sprites and fully opaque pure black panels.
**Wrong → Right:** Pause menu in the default font on a 100% opaque black rectangle with default grey buttons → the game's fonts, a tinted panel in the game's material and styled buttons.
**Source:** Practitioner checklist, no fetched source (unverified)

## §6 Do not use the default indigo accent or purple-to-blue gradient
**Rule:** Do not use indigo or violet accents in the range of #6366f1, #8b5cf6 and #7c3aed, or a gradient from purple (#7c3aed range) to blue (#3b82f6 range), unless the game's art direction calls for them (threshold is a convention, unverified).
**Why:** One catalogue calls this the number one tell of generated UI.
**Check:** Search colour values for these hex ranges and for purple-to-blue gradients; any hit must be justified by the stated direction.
**Wrong → Right:** #6366f1 buttons on a desert survival game → an accent taken from the game's palette.
**Source:** https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md ; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §7 Choose fonts on purpose
**Rule:** Do not set headings and body in the same generic default font; pick a display face and a body face that fit the game.
**Why:** A default system font everywhere with no display/body distinction reads as a web app. The default fonts are flagged because they are defaults, not because they are poor.
**Check:** Heading font and body font are not both from the generic default list; headings and body are visibly distinct (see typography-numbers §30).
**Wrong → Right:** One default sans serif for title, buttons and body → a characterful display face for titles and a plain legible face for body.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §8 Do not wrap everything in cards
**Rule:** Keep card-like containers to 6 or fewer in a screen's main area and never place a card inside a card (threshold is a convention, unverified).
**Why:** "Cards everywhere" is ranked the second most common tell; nested boxes add borders that carry no information.
**Check:** Count card-like containers in the main area (more than 6 fails) and cards inside cards (any fails). See radius-spacing §9.
**Wrong → Right:** Eight bordered cards inside a bordered panel → one panel with content grouped by spacing and dividers.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §9 Break identical grids
**Rule:** Where 3 or more sibling tiles would have the same size and near-identical structure, vary size, span or emphasis so the most important one is visibly different (threshold is a convention, unverified).
**Why:** Three identical icon-heading-sentence cards in a row is a stock generated layout and gives the eye no entry point.
**Check:** Count same-size siblings with the same internal structure (3 or more fails) and icon-above-heading blocks repeated 3 or more times.
**Wrong → Right:** Three equal shop offers, each icon above title above text → the featured offer at double width with larger art, two smaller offers beside it.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §10 Do not centre everything
**Rule:** Keep centred alignment to short isolated text; a screen with more than 70% of its headings and paragraphs centred across more than 4 elements fails (detector threshold, convention, unverified).
**Why:** Everything centred and perfectly symmetrical is a default, not a layout; multi-line centred text is also harder to read.
**Check:** Count centred headings and paragraphs against the total (see typography-numbers §26).
**Wrong → Right:** Title, five-line description, stats and footer all centred → title centred, description and stats start-aligned.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §11 Vary spacing, radius and size by meaning
**Rule:** Do not use one padding, one radius and one tile height for everything; a screen with 2 or fewer unique spacing values across more than 6 non-zero spacings fails (threshold is a convention, unverified).
**Why:** Uniform everything flattens the hierarchy: nothing is grouped and nothing is emphasised.
**Check:** List unique spacing values on the screen (see radius-spacing §2 and §4).
**Wrong → Right:** 16 px between every element → small gaps inside groups, larger gaps between groups, from one scale.
**Source:** https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c ; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §12 Do not put a rounded rectangle with a generic shadow on everything
**Rule:** Do not style more than 4 elements on a screen as a rounded rectangle (radius 8–20 px at 1x scale) with the same generic shadow; use the game's panel art and a defined elevation scale (threshold is a convention, unverified).
**Why:** The same soft box repeated everywhere is a default component style, not a design.
**Check:** Count elements with a radius of 8–20 px plus a shadow; more than 4 fails (see radius-spacing §11).
**Wrong → Right:** Every panel, tile and button a 12 px-radius box with the same shadow → framed panels in the game's material, shadow only on floating layers.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §13 Do not default to dark mode with neon glow
**Rule:** Do not use a dark background with glowing cyan or neon accents unless the stated direction calls for it; then keep to at most 2 saturated glowing shadows and 3 neon accents (threshold is a convention, unverified).
**Why:** Dark with glow is the generated default for anything described as a game or as technical, used for every genre alike.
**Check:** On a dark screen (background channels ≤ 45), count saturated glowing shadows (more than 2 fails) and neon accents with a channel above 200 and saturation above 0.6 (more than 3 fails). See colour-contrast §9.
**Wrong → Right:** Cozy puzzle game on near-black panels with cyan glow on every border → palette from the game's art, glow kept for one meaning.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §14 Do not fill headings or numbers with gradients
**Rule:** Set headings and key numbers in solid colour, not gradient-filled text, unless the game's title treatment is designed that way.
**Why:** Gradient text on headings and metrics is rated a top-severity tell.
**Check:** Search text styles for gradient fills on headings and numeric displays.
**Wrong → Right:** Score shown in purple-to-blue gradient text → score in a solid colour with an outline.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §15 Do not use blurred glass everywhere
**Rule:** Keep translucent background-blur surfaces to fewer than 3 per screen, and only where the direction calls for glass (threshold is a convention, unverified).
**Why:** Three or more blurred-glass panels is the "glass everywhere" default applied without regard to genre.
**Check:** Count surfaces that blur what is behind them; 3 or more fails.
**Wrong → Right:** HUD, inventory, tooltip and dialog all as frosted glass in a fantasy game → opaque panels in the game's material.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §16 Do not ship stretched sprites or unsliced panels
**Rule:** Display every sprite at its own aspect ratio and build every resizable panel as stretchable nine-part art.
**Why:** Oval corners, fat borders and squashed icons are the classic programmer-art marks.
**Check:** No icon is scaled non-uniformly; every resized panel keeps identical corners (see visual-language §3 and icons §6).
**Wrong → Right:** One panel image stretched to five sizes with five different corner shapes → one sliced panel with identical corners at every size.
**Source:** https://docs.unity3d.com/Manual/sprite/9-slice/9-slicing.html (unverified)

## §17 Do not use generated UI images as final assets
**Rule:** Do not ship a generated image of a button, panel or screen as-is; rebuild it as separate parts with live text, tileable edges, one light direction and a separate image for each state.
**Why:** Generated UI images carry baked or garbled text, inconsistent bevel lighting and borders that do not tile, and they have no pressed or disabled versions.
**Check:** No UI image contains lettering (see typography-numbers §19); bevels are lit from one side (see visual-language §6); panel edges stretch or tile cleanly; each button has art for each state.
**Wrong → Right:** A single generated "START" button image with misspelled baked text → blank sliced button art, a live label and separate pressed art.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102 ; checklist item is practitioner convention (unverified)

## §18 Do not leave HUD text bare over gameplay
**Rule:** Give every piece of text drawn over gameplay an outline, shadow or plate.
**Why:** Bare text over a moving scene disappears whenever the background matches its colour.
**Check:** Every HUD text style has an outline, shadow or backing plate (see typography-numbers §17).
**Wrong → Right:** Plain white timer over the scene → white timer with a black outline.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101
**Scope:** reference-only

## §19 Do not show state or comparison by colour only
**Rule:** Add a shape, icon or text cue to every state and every better/worse comparison that is currently shown by colour alone.
**Why:** Colour-only coding fails colour-deficient players and is a mark of UI nobody tested.
**Check:** Greyscale screenshot; every state and comparison is still readable (see colour-contrast §3 and visual-language §8).
**Wrong → Right:** Stat comparison shown as green or red numbers only → numbers with up and down arrows as well.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103
**Scope:** reference-only

## §20 Do not use one-sided accent stripes
**Rule:** Do not mark panels, rows or callouts with a thick coloured stripe along one side only (one side 3 px or more with the other sides under 2 px, at 1x scale) on more than 2 elements (threshold is a convention, unverified).
**Why:** The left-edge accent stripe is a stock generated decoration listed by three separate catalogues.
**Check:** Count elements whose border is ≥ 3 px on one side and < 2 px on the others; more than 2 fails.
**Wrong → Right:** Every quest row with a 4 px coloured left stripe → quest type shown by an icon, rows separated by spacing.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §21 Do not lay out stats as rows of big-number cards
**Rule:** Do not present stats as 2 or more identical "large number over small label" cards or add decorative trend lines; set stats in an aligned table or list with one emphasised value (threshold is a convention, unverified).
**Why:** The hero-metric card row is a dashboard default that gives every number the same weight.
**Check:** Count large numeric display elements with the same big-number-small-label structure; 2 or more fails. No chart or trend line is purely decorative.
**Wrong → Right:** Results screen with four equal cards, each a huge number over a tiny label → the score large, other stats in a right-aligned table below.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §22 Do not use monospace type for atmosphere
**Rule:** Keep monospaced type to content that needs it (codes, aligned data) or to a direction that calls for it; more than 2 non-code monospaced elements on a screen fails (threshold is a convention, unverified).
**Why:** Monospace sprinkled over labels for a "technical" feel is a generated default.
**Check:** Count monospaced text elements that are not codes or aligned data.
**Wrong → Right:** Section labels, buttons and tooltips in monospace → monospace on the lobby code only.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §23 Do not use pure black or pure white backgrounds
**Rule:** Use tinted near-black or near-white for large surfaces instead of exact pure black or pure white.
**Why:** Exact pure values are what a model emits when no palette was chosen.
**Check:** No screen or panel background is exactly pure black or pure white (see colour-contrast §12).
**Wrong → Right:** Pure black menu background → very dark blue-tinted background matching the game's night palette.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §24 Do not fall into the replacement default
**Rule:** Do not answer a ban on purple-and-dark with the ivory background, oversized serif, earth tones and one italic or recoloured word in the headline, unless the direction calls for that look.
**Why:** This "calm editorial" look is the newer default models fall into after the first one is banned, and it is already catalogued as a tell.
**Check:** If the screen has an ivory background, a very large serif title and one decoratively styled word, find the line in the stated direction that justifies it.
**Wrong → Right:** Sci-fi shooter menu on ivory with an oversized serif title and one italic word → condensed sans, thin lines and angled cuts from the genre's vocabulary.
**Source:** https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §25 Do not fake imagery with abstract shapes
**Rule:** Use the game's real art (characters, items, environments) where a screen needs imagery, not abstract blobs or shapes drawn in code.
**Why:** Abstract blobs and code-drawn stand-ins signal that no art was available and none was asked for.
**Check:** Every decorative image on a screen is game art or deliberate UI ornament from the art direction.
**Wrong → Right:** Title screen with blurred coloured blobs behind the logo → title screen with the game's key art.
**Source:** https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md

## §26 Cut generic and repeated copy
**Rule:** Write specific labels and remove repetition: a heading and the line under it must not share more than 40% of their words longer than 3 letters, and the same button label must not appear 3 or more times on a screen (threshold is a convention, unverified).
**Why:** Generated copy over-writes and repeats itself; one catalogue notes that cutting 30% of the copy often improves a screen.
**Check:** Compare each heading with the text that follows it; count repeated button labels.
**Wrong → Right:** Heading "Daily Rewards" over "Claim your daily rewards every day" → heading "Daily Rewards" over "Day 3 of 7: 200 gold".
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md ; https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c

## §27 Do not put grey text on coloured panels
**Rule:** Replace neutral grey text on coloured surfaces with a tint of the surface hue or translucent white or black; more than 2 instances on a screen fails (threshold is a convention, unverified).
**Why:** Grey on colour looks muddy and is a catalogued tell.
**Check:** Find text with channels between 80 and 180 and a spread under 15 on a coloured ancestor (see colour-contrast §13).
**Wrong → Right:** Grey subtitle on a green panel → pale green subtitle.
**Source:** https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md

## §28 Do not ship SaaS pill badges, native dropdowns or three-dot overflow circles in game chrome
**Rule:** Keep pill-shaped tag chips to 4 or fewer per screen (tuning start) and replace unstyled native dropdown menus and generic three-dot kebab buttons with genre-native sculpted selectors, wax/crest seals, or bottom key-legend actions.
**Why:** Pill-badge spam (`Epic`, `Rare`, `Tier +3`, currency pills), browser-default dropdown boxes and kebab circles instantly reveal a web-app skeleton under dark game paint.
**Check:** Scan for unstyled native dropdown controls, three-dot overflow triggers and excessive pill-radius badge rules (> 4 selectors fails). See game-art-craft §13.
**Wrong → Right:** Rounded purple `Epic` pill, native rarity `<select>` box and circular `...` kebab icon → sculpted metallic rarity crest, bare engraved small-caps label and diegetic ribbon tabs.
**Source:** https://dev.to/olehvolos/users-can-tell-when-your-ui-was-ai-generated-and-they-dont-like-it-33kn ; https://nngroup.com/articles/genui-vs-vibe

## §29 Do not cage every character, card and crest inside flush sterile rectangles
**Rule:** On hero, boon, altar and featured shop screens, let at least one focal element break cleanly across its container boundary (character portrait overlapping a modal column, selected card pop-scaling over neighbours, or ornamental crest wings protruding past a frame edge) while keeping all text and tap targets unobstructed.
**Why:** Every visual element trapped inside flush clipped boxes produces rigid spreadsheet geometry that players immediately clock as machine-generated UI.
**Check:** Inspect full-screen renders: confirm deliberate focal frame-breaks paired with sculpted 9-slice panel/medallion framing rather than bare thin-bordered rectangles. See game-art-craft §7 and §15.
**Wrong → Right:** Every portrait, icon and card trapped inside neat `10 px` rounded rectangles with uniform spacing → character portrait breaking over the left architectural column and focused tarot card pop-scaling cleanly over adjacent slots.
**Source:** https://www.gamedeveloper.com/design/6-game-ui-you-should-study ; https://www.artstation.com/linodriegheart/blog/9AmX/design-principles-in-concept-art-and-design

## §30 Do not wrap game screens in a persistent web navbar or print engineer telemetry labels
**Rule:** Remove persistent website-style top header bars from combat, modal and ritual screens (use a minimal bottom key-legend bar and full-bleed world staging instead), and never print robotic status captions (`Active`, `Inactive`, `Equipped`, `9 ITEMS`, `82% UNOBSTRUCTED`) when visual illumination, desaturation or diegetic art already communicates state.
**Why:** A shared SaaS top bar across combat and upgrade screens plus database-style status labels on empty icon cards are hallmark tells of AI-built prototypes.
**Check:** Inspect each screen for persistent web-app navbars and robotic status/telemetry copy; confirm state reads visually via illuminated foil vs. desaturated dormant art. See game-art-craft §13 and §14.
**Wrong → Right:** Top bar `GAME · UI LAB | Tabs | Obols` over nine empty boxes labeled `Active` / `Inactive` → dimmed live sanctum backdrop, bottom key-legend strip `[1] Boons [2] Altar [3] HUD`, and full-bleed art cards whose active glow reads without a single status word.
**Source:** https://dev.to/olehvolos/users-can-tell-when-your-ui-was-ai-generated-and-they-dont-like-it-33kn ; https://nngroup.com/articles/genui-vs-vibe

