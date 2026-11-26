# Static visual craft: checkable rules AI-generated UI misses

Research date: 2026-11-26. Scope: static visual craft (no motion, no interaction design), with game-UI notes.

**Verification legend**
- [V] = number/claim read from the cited source during this research.
- [D] = derived by arithmetic/geometry from stated assumptions (derivation shown); not a quoted source claim.
- [U] = unverified: from practitioner knowledge, or the source could not be fetched (Medium 403s, Apple/Material JS-only pages). Treat as a strong convention, not a citation.

**Sources that could not be fetched** (rules leaning on them are [U]): Luke Jones "Optical Adjustment" (medium.com/@lukejones/optical-adjustment-b55492a1165c), Slava Shestopalov "Optical Effects in User Interfaces" (medium.com/design-bridges/optical-effects-9fca82b4cd9a), Refactoring UI "7 Practical Tips for Cheating at Design" (medium.com/refactoring-ui/...), m3.material.io pages, developer.apple.com HIG pages (Apple numbers were read from a July-2025 mirror at unpkg.com/apple-hig-mcp and confirmed by search summary, so marked [V-mirror]).

Rule format: **Rule** / Why / Check / AI failure / Source.

---

## A. Optical vs mathematical centering

**A1. Centre a play triangle (or any triangle/arrow/chevron) by its centroid, not its bounding box: shift it toward its point by up to w/6 (w = triangle extent along the pointing axis).**
- Why: [D] A triangle's centroid sits 1/3 of the way from base to tip; the bounding-box centre is at 1/2. Box-centring leaves the visual mass 1/6 of the width too far toward the base, so the icon reads as leaning backward. Equivalent construction: centre the triangle's circumscribed circle in the container.
- Check: compute centroid of the path's filled area; |centroid − container centre| ≤ 0.5px on the pointing axis. In practice the applied shift is between w/12 and w/6 (larger for big filled triangles, smaller for thin outlines).
- AI failure: `display:flex; align-items:center; justify-content:center` around a ▶ glyph or SVG and stopping there.
- Source: geometry [D]; construction described at https://medium.com/tab-design/alignment-of-a-play-icon-6ac66b907290 [U, via search summary]; "Adjust ±1px when perception beats geometry" https://vercel.com/design/guidelines [V].

**A2. Every element must align to something intentional: a grid, a baseline, an edge, or an optical centre.**
- Why: stray alignments read as accidents; the eye detects 1–2px disagreement between neighbouring edges.
- Check: list the x/y edges of all elements in a view; the count of distinct left edges and baselines should be small (typically ≤ 3–4 per region), and every one explainable.
- AI failure: each component is internally centred but neighbours share no edges.
- Source: https://vercel.com/design/guidelines ("Every element aligns with something intentionally whether to a grid, baseline, edge, or optical center") [V].

**A3. Vertically centre button/label text on its cap-height (or x-height for all-lowercase strings), not on the font's line box.**
- Why: [D] the browser/engine centres the ascent+descent box. Visible offset of the caps centre from the box centre = (capHeight − ascent + descent) / 2 (em units, descent positive). When non-zero, text sits high or low. Fonts with tall ascenders or deep descenders (many display/game fonts, CJK fallbacks) are off by 0.03–0.1em = 1–3px at 24–32px.
- Check: render the label "H" in the button; measure the pixel gap above cap top and below baseline; they must be equal ±1px. Repeat with the actual fallback font.
- AI failure: equal `padding-top/bottom` with an unusual font; label visibly rides high. Worse in game engines (uGUI/TMP), where font ascent/descent are baked per font asset.
- Source: derivation [D]; Vercel ±1px rule [V].

**A4. Where supported, trim the text box to cap-height and baseline (`text-box: trim-both cap alphabetic`) so padding is measured from the ink, then use equal padding.**
- Why: removes the font's built-in half-leading and ascender/descender slack, which is the root cause of A3 and of "equal padding that doesn't look equal".
- Check: with trim on, top padding = bottom padding numerically and visually. MDN lists `text-box-trim` as Baseline "newly available" since August 2026; provide a fallback (asymmetric padding) for older engines. Over edge values: `text | cap | ex`; under edge: `text | alphabetic`.
- AI failure: unaware of the property; compensates with magic `line-height:1` + `padding-bottom` hacks that break on a font swap.
- Source: https://developer.mozilla.org/en-US/docs/Web/CSS/text-box-trim [V].

**A5. Mixed-case labels with descenders ("Play again", "Equip") look low if you centre the full ink box; centre on cap-height/baseline and let descenders hang.**
- Why: descenders are sparse ink; the eye locates the word by its x-height band and baseline.
- Check: the baseline of every button label in a row is on the same y regardless of whether that label has descenders.
- AI failure: auto-sizing text boxes to ink bounds so "Shop" and "Upgrade" sit at different heights in adjacent buttons.
- Source: [U] (typographic convention); consistent with A4's `cap alphabetic` edges [V].

**A6. In an icon+label button, use less padding on the icon side than the text side.**
- Why: an icon's glyph has internal whitespace inside its bounding box, and a compact shape reads as further from the edge than text does; equal padding looks lopsided.
- Check: padding(icon side) < padding(text side), commonly by 2–4px at 32–40px button height (e.g. 12 vs 16) [U for the numbers]; verify by squinting that the content block looks centred.
- AI failure: symmetric `px-4` on every button regardless of content.
- Source: https://jakub.kr/writing/details-that-make-interfaces-feel-better ("slightly less padding on the icon side"; "fix icon shapes in the SVG itself when possible, otherwise adjust with margin or padding") [V].

**A7. Align an icon to adjacent text on the text's cap-height centre, and size it to the text: icon height roughly equal to cap-height × 1.3–1.5, or the line-height box.**
- Why: `vertical-align: middle` aligns to x-height/2 above baseline, which sits low for cap-led labels; baseline alignment sits high.
- Check: icon vertical centre = baseline − capHeight/2 (±0.5px). SF Symbols scales are "defined relative to the cap height" of the system font for exactly this reason.
- AI failure: inline SVG at default baseline alignment, sitting 2–3px above the text centre.
- Source: SF Symbols guidance (mirror) https://unpkg.com/apple-hig-mcp@1.1.3/content/sf-symbols.md [V-mirror]; size ratio [U].

**A8. Centre asymmetric icons (bell with clapper, speech bubble with tail, pin, send/paper-plane, badge-bearing icons) by visual mass, ignoring protrusions.**
- Why: tails and badges extend the bounding box without adding mass.
- Check: mask out the protrusion; the remaining body should be centred. Apple's custom symbols use negative side margins so badges don't shift the base glyph.
- AI failure: centred bounding box → chat bubble sits high, notification bell with dot shifts left.
- Source: SF Symbols custom-symbol margins [V-mirror]; Vercel ±1px [V].

**A9. Give round and pointed shapes overshoot: circles, and pointed tops/bottoms extend slightly past the flat edge line that squares sit on.**
- Why: a curve touches the alignment line at only one point, so it reads as smaller/short. Type designers overshoot round glyphs ("O") past baseline and cap-height for this reason.
- Check: in an icon set, circle keyline diameter > square keyline side (Material: 20dp circle vs 18dp square in a 24dp frame, i.e. +11%). In type, overshoot is typically ~1–3% of height [U].
- AI failure: all icons scaled to fill the same box edge to edge; circles look small beside squares, or (if scaled to fill) squares look huge.
- Source: Material 2 system icons keylines https://m2.material.io/design/iconography/system-icons.html [V, low-confidence fetch]; overshoot percentage [U].

**A10. Equalise visual size across shapes by area, not bounding box: a circle needs a diameter ~1.13x a square's side to carry equal weight.**
- Why: [D] equal area: pi(d/2)^2 = s^2 gives d = s*sqrt(4/pi) = 1.128s. A triangle or diamond needs to be larger still.
- Check: filled-pixel count of sibling icons/avatars/badges within ~±10% of each other at the same nominal size.
- AI failure: 40px circular avatar next to a 40px square thumbnail; the square dominates.
- Source: [D]; Material keylines (20 vs 18 = 1.11) [V, low-confidence].

**A11. Hang punctuation and optically align text edges: opening quotes, bullets and list numbers sit outside the text's left edge; round/diagonal capitals (O, A, T, W, V) may need a ~1–2px outdent at display sizes.**
- Why: optical margin alignment keeps the left edge straight; indented quotes create a visible notch.
- Check: `hanging-punctuation: first` (Safari only at time of writing [U]) or negative `text-indent` equal to quote width on pull quotes; large headings align by stem not sidebearing.
- AI failure: large hero heading beginning with "T" or a quote mark visibly indented relative to the body text below.
- Source: [U] (Butterick/Bringhurst convention; not fetched).

**A12. When a control has a visual affordance on one side (dropdown caret, close "x", chevron), reduce that side's padding so the glyph's ink, not its box, sets the margin.**
- Why: same mechanism as A6; icon boxes carry ~2–4px of internal air at 16–24px.
- Check: distance from ink edge of the glyph to the container edge ≈ distance from text ink to the opposite edge, ±2px.
- AI failure: close buttons floating too far inside modal corners; carets with a fat right margin.
- Source: Jakub Krehel [V for principle].

---

## B. Numerals

**B1. Use tabular (fixed-width) figures for any number that changes in place or is compared vertically: timers, scores, currencies, counters, HP/ammo, leaderboards, table columns, progress percentages.**
- Why: proportional "1" is narrower than "0"; value changes shift every following glyph and the layout around it.
- Check: CSS `font-variant-numeric: tabular-nums` (OpenType `tnum`) on the element; or measure: width("111") == width("000").
- AI failure: default proportional figures on a countdown; the timer shimmies horizontally every second.
- Source: https://interfaces.rauno.me/ ("tabular figures should be applied with font-variant-numeric: tabular-nums") [V]; https://vercel.com/design/guidelines ("Use font-variant-numeric: tabular-nums or a monospace like Geist Mono") [V]; https://jakub.kr/writing/details-that-make-interfaces-feel-better [V].

**B2. Use proportional figures for numbers inside running prose.**
- Why: "proportional figures are preferred because they tend to have more even spacing"; tabular 1s leave gaps in body text.
- Check: tnum is scoped to numeric components, not set globally on `body`.
- AI failure: (rarer) global tabular-nums making "2011" in paragraphs look gappy.
- Source: https://practicaltypography.com/alternate-figures.html [V].

**B3. Use lining figures in UI, with caps, and for all data; reserve oldstyle figures for lowercase body text in editorial contexts.**
- Why: "Lining figures are always preferred for all caps text because they come closest to cap height." Oldstyle with caps "look wrong." Lining/oldstyle and tabular/proportional are independent axes.
- Check: no `onum`/oldstyle default in the chosen display font for HUD numbers (some serif and fantasy display faces default to oldstyle; force `lnum`).
- AI failure: picks a characterful serif for a fantasy game whose default figures are oldstyle; "LEVEL 39" has digits dipping below the baseline.
- Source: https://practicaltypography.com/alternate-figures.html [V].

**B4. Tabular figures alone don't stop jitter when digit count changes: reserve width for the maximum value (min-width in `ch`, or right-align in a fixed slot) and decide what happens at overflow.**
- Why: 9 → 10 → 100 changes string length; centred counters re-centre, neighbours shift.
- Check: set the value to its realistic max (e.g. 999,999 or 99:59) and min; the container and siblings must not move. Right-align quantities; left-align or fixed-slot timers.
- AI failure: coin counter in a centred pill that grows and pushes the neighbouring icon as coins increase.
- Source: [U] (practice); tabular principle [V].

**B5. In time displays, keep separators fixed too: use a font/feature where ":" and "." are tabular or place digits in fixed cells; pad with leading zeros (03:07, not 3:7).**
- Why: colon and period remain proportional in many fonts' tnum sets; blinking or changing units cause 1px shifts.
- Check: width of "11:11" == width of "00:00".
- AI failure: MM:SS without zero padding; width changes at 10 seconds.
- Source: [U].

**B6. Enable slashed zero (`font-variant-numeric: slashed-zero`, OpenType `zero`) wherever 0/O can be confused: codes, IDs, room/lobby codes, coordinates, seeds, serials, monospaced data. Do not use it for prices or scores.**
- Why: disambiguation matters where characters are read individually; in ordinary quantities the slash is noise.
- Check: friend codes / redeem codes render with distinguishable 0 O, 1 l I (Inter: `zero`, or `ss02` "Disambiguation").
- AI failure: lobby code "O0I1" in a geometric sans with identical glyphs.
- Source: https://rsms.me/inter/ (features tnum, zero, ss02, case, frac) [V].

**B7. Use the font's case-sensitive forms (`case`) or manual baseline shift for punctuation next to caps and figures: parentheses, colons, hyphens, slashes in "LV. 12", "3/5", "(NEW)".**
- Why: default punctuation is centred on x-height and looks low next to lining figures/caps.
- Check: colon in a timer is vertically centred on digit height; the slash in "3/5" spans digit height.
- AI failure: low-sitting colon in "12:45" set in all-caps HUD type.
- Source: https://rsms.me/inter/ (`case`: raises punctuation to match capitals and figures) [V].

**B8. Group digits with the locale's separator and never hand-roll it: use `Intl.NumberFormat`/CLDR (or the engine's culture-aware formatter).**
- Why: 123,456.79 (en) vs 123.456,79 (de) vs 1,23,000 (en-IN lakh grouping); wrong separators read as a different number.
- Check: grep for manual `toLocaleString('en-US')`, regex comma insertion, or `ToString("N0")` with invariant culture on player-facing numbers.
- AI failure: hard-coded commas; German players see "1,500" and read one-and-a-half.
- Source: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl/NumberFormat/NumberFormat [V].

**B9. Abbreviate large numbers with locale-aware compact notation, a fixed significant-digit policy, and an explicit rounding mode; never round a balance up.**
- Why: compact units differ by locale (en "988M", fr "988 millions", zh-CN "9.9亿", which groups by 10^4 not 10^3); default rounding is half-expand, so 1,999 coins may display "2K" while a 2,000 item is unaffordable.
- Check: `notation:"compact"`, `maximumSignificantDigits` 3 (or 1 decimal max), `roundingMode:"trunc"`/floor for currencies the player spends; costs round up, balances round down. Show the exact value on tap/hover.
- AI failure: custom `formatK()` that outputs "1.0K", "999.9K" then "1000.0K", English suffixes in every locale.
- Source: MDN Intl.NumberFormat [V]; spend/afford rounding policy [U].

**B10. Keep number and unit together and keep a consistent gap: non-breaking space between value and unit; icon-to-number gap constant across the HUD.**
- Why: "100" at line end with "km" on the next line is a reading error.
- Check: `&nbsp;` (or `white-space:nowrap`) between value and unit/currency; currency symbol position comes from the locale formatter (prefix in en, suffix in de/fr).
- AI failure: "$" hard-prefixed for all locales; units wrapping.
- Source: https://vercel.com/design/guidelines ("Use a non-breaking space to keep units, shortcuts & names together") [V]; MDN (de-DE "123.456,79 €") [V].

**B11. Right-align numeric columns (leaderboards, stat tables, price lists) with tabular figures and equal decimal places; left-align names.**
- Why: aligning place values lets magnitude be compared by string length alone.
- Check: units digit of every row falls on the same x; rank column is fixed-width.
- AI failure: centred score columns; rank "1" and "10" not aligned.
- Source: Butterick (tabular figures "essential for vertically aligned columns") [V].

**B12. Don't change font weight to signal a selected/hovered numeric or text state.**
- Why: weight changes glyph widths and reflows the row (Inter's tnum keeps "the same width across all weights", but letters do not).
- Check: selected tabs/rows keep the same weight; state is shown by colour/background/underline.
- AI failure: `font-bold` on the active tab causing neighbours to jump.
- Source: https://interfaces.rauno.me/ ("Font weight should not change on hover or selected state to prevent layout shift") [V]; Erik Kennedy rule 5 [V].

---

## C. Radius

**C1. Nested rounded rectangles must be concentric: inner radius = outer radius − gap, where gap = parent padding + child-side border width.**
- Why: two corner arcs look parallel only if they share a centre; equal radii make the gap bulge at the corner.
- Check: for each nested pair, `r_inner == max(0, r_outer − padding − border)`. In CSS: `calc(var(--outer-radius) - var(--padding))`.
- AI failure: `rounded-xl` on both card and the image/button inside it.
- Source: https://cloudfour.com/thinks/the-math-behind-nesting-rounded-corners/ [V]; https://jakub.kr/writing/details-that-make-interfaces-feel-better ("outer radius equals the inner radius plus the padding") [V]; https://vercel.com/design/guidelines ("Child radius ≤ parent radius & concentric so curves align") [V].

**C2. Know where the formula stops: when gap ≥ outer radius the result is ≤ 0. Clamp to 0 or, if the gap is large, treat the child as an independent surface with a radius from the scale.**
- Why: with a large gap the corners are too far apart for the eye to compare; a square child inside a soft parent can look harsh, so a small independent radius is acceptable.
- Check: no negative/absurd computed radii; rule of thumb from one design-system reference: padding > 24px means independent radius. Also note the formula assumes equal horizontal and vertical padding (corner centres on a 45-degree line); unequal padding needs elliptical radii or a judgement call.
- AI failure: applies the formula blindly (0px child in a 12px-radius parent with 16px padding) or ignores it entirely.
- Source: CSSWG issue https://github.com/w3c/csswg-drafts/issues/7707 (45-degree assumption; optical vs mathematical debate) [V via search summary]; 24px threshold https://cdn.jsdelivr.net/npm/@hegemonart/get-design-done@1.60.4/reference/surfaces.md [V via search summary, single practitioner source].

**C3. Child radius must never exceed parent radius.**
- Why: an inner corner rounder than its container reads as a mismatch from two different products.
- Check: for every nested pair r_child ≤ r_parent.
- AI failure: pill buttons (9999px) inside a 4px-radius card with tight padding, plus 8px inputs beside them.
- Source: https://vercel.com/design/guidelines [V].

**C4. Use a small, named radius scale (about 3–5 steps) and assign by element size, not by whim.**
- Why: radius is part of the product's shape language; many near-equal values (6, 8, 10, 12) look like errors.
- Check: count distinct border-radius values in the build; expect ≤ 5 plus "full". Larger surfaces take larger steps; a radius above ~half the short side becomes a pill, so pick deliberately.
- AI failure: "inconsistent radii" is a headline slop tell; the opposite tell is every element at the same exaggerated radius.
- Source: Kosta Canatselis, "Spot the slop" (uniform padding/radius/card height) https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c [V]; scale size [U].

**C5. Scale radius with the element when it resizes; do not keep a fixed px radius on a thumbnail that appears at 32px and 320px.**
- Why: 8px on a 32px tile is 25% of the side (very soft); on 320px it is 2.5% (nearly square). Shape identity changes.
- Check: radius/short-side ratio for the same component across sizes stays within a narrow band (app-icon style ~22% of side is a common convention [U]).
- AI failure: one `rounded-lg` class reused at every size.
- Source: [U].

**C6. For large, prominent rounded shapes (app icons, hero cards, modals, big buttons) prefer continuous-curvature corners (squircle/superellipse) over circular arcs.**
- Why: a circular arc's curvature jumps from 0 to 1/R at the tangent point, which the eye reads as a kink; continuous corners ramp curvature. Figma's corner smoothing at 0.6 (60%) "just about nails the iOS shape"; a pure superellipse (n≈5) does not match exactly.
- Check: Figma corner smoothing 60% for iOS-like; CSS `corner-shape: squircle` (= `superellipse(2)`), marked Limited availability on MDN, so ship `border-radius` as the fallback. In engines, use a 9-slice sprite or SDF shader authored with a smoothed corner.
- AI failure: unaware; also mixes squircle icons with circular-arc cards.
- Source: https://www.figma.com/blog/desperately-seeking-squircles/ [V]; https://developer.mozilla.org/en-US/docs/Web/CSS/corner-shape [V].

**C7. Smoothed corners consume more edge length than circular ones; don't apply smoothing where radius is near half the height (pills) or to small elements.**
- Why: smoothing needs straight run to ramp into; at pill proportions it has none and degenerates.
- Check: smoothing only on elements where radius ≤ ~1/3 of the short side [U].
- Source: Figma article (general mechanism) [V]; threshold [U].

**C8. Borders, focus rings and shadows follow the same corner: an outline offset by k px needs radius r + k.**
- Why: same concentricity geometry as C1.
- Check: focus ring radius = element radius + ring offset; image-inside-card clip radius follows C1.
- AI failure: focus ring with the element's own radius, pinching at the corners; square-cornered images overflowing rounded cards.
- Source: C1 sources [V]; application to rings [D].

**C9. In 9-sliced game UI sprites, corners must not be scaled non-uniformly, and the slice border must be ≥ the corner radius plus any stroke/shadow.**
- Why: stretching the corner region distorts the arc; elements below 2x border size squash corners.
- Check: no sliced Image smaller than 2x its border in either axis; pixels-per-unit multiplier consistent so the same sprite has the same on-screen radius everywhere.
- AI failure: one panel sprite stretched to many sizes with visibly different corner radii.
- Source: [U] (engine practice).

---

## D. Text

**D1. Balance multi-line headings and short centred copy (`text-wrap: balance`); don't balance body text or bordered/contained headings.**
- Why: a headline with one word on the last line looks broken. But balancing narrows the text block without shrinking the box ("creates imbalance to the contained element"), so in a bordered card it leaves a lopsided right gap.
- Check: headings ≤ 6 lines only (Chrome's documented limit); selector targets h1–h6/blockquote, not `*`. In engines without it, insert manual breaks per locale or compute balanced width by binary search on container width.
- AI failure: two-line hero heading with a one-word second line.
- Source: https://developer.chrome.com/docs/css-ui/css-text-wrap-balance [V].

**D2. Use `text-wrap: pretty` on paragraphs to avoid short last lines (orphans); last line should hold at least 2 words.**
- Why: a single trailing word wastes a line and breaks the block's shape. WebKit's `pretty` evaluates the whole paragraph (short last lines, rag, fewer hyphens); Chromium's adjusts only the final lines.
- Check: no paragraph, tooltip or dialog body ends in a single short word; in engines, bind the last two words with a non-breaking space.
- AI failure: tooltips/dialogs ending "…to continue\nplaying."
- Source: https://webkit.org/blog/16547/better-typography-with-text-wrap-pretty/ [V]; Jakub Krehel [V].

**D3. Keep body line length to 45–90 characters including spaces (≤ 80 non-space glyphs, or ≤ 40 for CJK, in games).**
- Why: long lines make the return sweep fail; short lines chop phrases.
- Check: `max-width: ~65ch` on prose; count characters in the longest line of description/lore/dialogue boxes at the largest supported resolution (ultra-wide).
- AI failure: full-width paragraphs on desktop/ultra-wide; dialogue boxes spanning 1920px.
- Source: https://practicaltypography.com/summary-of-key-rules.html (45–90) [V]; Xbox Accessibility Guideline 101 (80 / 40 CJK) https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101 [V].

**D4. Set line-height inversely to font size: body 1.2–1.45x (1.5x for game text blocks per XAG), headings ~1.0–1.2x, single-line UI labels at a fixed line box.**
- Why: leading is there to guide the eye back across a line; big type with body leading looks disconnected, small type with tight leading collides.
- Check: no heading > 32px with line-height ≥ 1.5; no multi-line body < 1.2. Apple's own ramp: body 17/22 (1.29), tvOS body 29/36 (1.24), tvOS Title 1 76/96 (1.26), xSmall body 14/19.
- AI failure: one global `leading-relaxed`/1.5 applied to 48px headings.
- Source: Butterick ("120–145% of the point size") [V]; XAG 101 (1.5 minimum for multi-line blocks) [V]; Apple HIG mirror https://unpkg.com/apple-hig-mcp@1.1.3/content/typography.md [V-mirror].

**D5. Tighten tracking as type gets larger; loosen it as type gets smaller.**
- Why: text fonts are spaced for ~12–16px; at display sizes default spacing looks loose, at caption sizes it clogs.
- Check: Inter v3 dynamic metrics: tracking(em) = a + b·e^(c·size), a = −0.0223, b = 0.185, c = −0.1745. Computed [D]: 8px +0.024em, 12px ≈ 0, 16px −0.011em, 24px −0.020em, large → −0.022em. (Inter 4 replaced this with an optical-size axis; the old page is archived.) Apple SF Pro table: 12pt 0, 17pt −26/1000em, but SF Display optical sizes at 24pt+ go slightly positive (+3 to +14), so always use the font's own table or opsz axis when it has one.
- AI failure: default tracking at 72px (too airy), or `tracking-tight` applied to 12px captions.
- Source: https://d.rsms.me/inter-website/v3/dynmetrics/ [V]; Apple HIG mirror tracking table [V-mirror].

**D6. Add 5–12% letter-spacing to all-caps and small-caps labels, and keep all-caps to less than one line.**
- Why: capitals are designed to follow lowercase; set together they crowd. Long caps runs lose word shape.
- Check: any `text-transform: uppercase` element has letter-spacing 0.05–0.12em and is a short label; lines of game text can be shown in sentence case (XAG: one- or two-word labels exempt).
- AI failure: uppercase eyebrow/HUD labels at default or negative tracking. Listed slop symptom: "Missing letter-spacing on ALL CAPS and small text".
- Source: Butterick [V]; XAG 101 [V]; refero anti-AI-slop list https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md [V].

**D7. Don't go below weight 400 for UI text; avoid Ultralight/Thin/Light especially at small sizes; medium headings read best at 500–600.**
- Why: thin strokes drop below one device pixel and lose contrast; on TVs and compressed streams they vanish.
- Check: no font-weight < 400 on text < ~24px; if a thin custom font is used, size it above the platform minimum.
- AI failure: "elegant" 300-weight grey body copy.
- Source: https://interfaces.rauno.me/ [V]; Apple HIG mirror ("avoid Ultralight, Thin, and Light") [V-mirror].

**D8. Decide truncate vs wrap per text role and encode it: single-line identifiers (names, tabs, buttons) truncate with a real ellipsis "…" and expose the full string; content (descriptions, quest text, errors) wraps or scrolls; never truncate numbers, prices, or the differentiating end of a string.**
- Why: truncating "1,250,0…" or two items both showing "Legendary Sword of…" destroys meaning.
- Check: every text element has an explicit overflow policy; test with a 3x-length string and an empty string. "Layouts handle short, average, & very long content." Use the ellipsis character, not three periods.
- AI failure: no policy; long usernames overflow containers or push siblings off-screen.
- Source: https://vercel.com/design/guidelines [V]; XAG 101 (scaled text must remain readable by scroll/pop-up/abbreviation) [V].

**D9. Budget for text expansion by string length, not a flat percentage: the shorter the English string, the bigger the growth.**
- Why: IBM/W3C averages for English to European languages: ≤10 chars 200–300%; 11–20 180–200%; 21–30 160–180%; 31–50 140–160%; 51–70 151–170%; >70 130%. The usual "German +30–40%" only holds for long text; button labels can double or triple. Compounds ("Eingabeverarbeitungsfunktionen") don't wrap.
- Check: pseudo-localise (pad short strings 2x+, long 1.3x); buttons size to content with min-width, not fixed width; allow 2-line labels or auto-shrink with a floor size.
- AI failure: fixed-width buttons sized to the English label; text clipped or overflowing in de/ru/pt.
- Source: https://www.w3.org/International/articles/article-text-size [V].

**D10. CJK text can be shorter in characters but wider and taller per character; give it its own line-break and size rules.**
- Why: "Desktop" → "デスクトップ" has fewer characters but more width. CJK breaks between any characters except where kinsoku rules forbid (no line-start closing punctuation); Korean should break at word spaces (`word-break: keep-all`). CJK needs a larger minimum size than Latin for stroke-dense glyphs [U].
- Check: CJK line width ≤ 40 glyphs; `line-break: strict`/engine kinsoku tables enabled; no lone punctuation at line start; fonts "include complete character sets for all supported languages" (no tofu, no mixed-weight fallback glyphs).
- AI failure: Latin-only font with system fallback producing mismatched weight/baseline; mid-word Korean breaks.
- Source: W3C text-size article [V]; XAG 101 (40 CJK glyphs; complete character sets) [V]; kinsoku/keep-all specifics [U].

**D11. Reserve vertical clearance for stacked diacritics (Vietnamese Ẳ Ấ Ễ, Thai tone marks over upper vowels) and deep descenders: test them in every clipped or tight-line-height container.**
- Why: Thai needs ~150% of Latin vertical space in W3C's comparison; Vietnamese capitals with stacked marks (e.g. U+1EAE) exceed many fonts' ascent, and Windows clips at winAscent/winDescent. `line-height: 1` + `overflow: hidden`, or a tight TMP text rect with masking, cuts marks off.
- Check: render "Ẳ Ễ Ộ ặ" and "ที่ ปี้ กู้ ผู้" in every button, tab and single-line label; no clipping, no collision with the line above; line-height ≥ ~1.4–1.5 for th/vi multi-line text [U for exact ratio].
- AI failure: headings with `leading-none` and overflow hidden; Vietnamese accents decapitated.
- Source: https://www.w3.org/International/articles/article-text-size (Thai ~150%) [V]; https://googlefonts.github.io/gf-guide/metrics.html and TypeDrawers threads (win metrics clipping, Vietnamese stacked marks) [V via search summary]. Thai-specific metric figures [U].

**D12. Respect platform minimum text sizes; treat them as floors, not targets.**
- Why/Check (measure the rendered pixel height, ascender to descender, on a screenshot at target resolution):
  - Apple (pt, default/min): iOS/iPadOS 17/11; macOS 13/10; tvOS 29/23; visionOS 17/12; watchOS 16/12. [V-mirror]
  - Xbox XAG 101 default minimums: console 26px @1080p (52px @4K); PC/VR 18px @1080p (36px @4K); mobile 18px @100 DPI scaling linearly (36 @200, 72 @400 DPI). Text scalable to 200%. [V]
  - TV 10-foot: 28px minimum at 1080p (Amazon figure, cited by Game Accessibility Guidelines; "use 28px as a minimum rather than a target"). [V]
  - Steam Deck: never below 9px character height at 1280x800; Valve recommends 12px; readable at 30cm. [V]
  - Web body: 15–25px (Butterick). [V]
- AI failure: 12–14px HUD text designed on a desktop monitor, shipped to TV/handheld; text inside button glyphs smaller than surrounding text (XAG requires glyph-internal text to meet the minimum too).
- Source: https://unpkg.com/apple-hig-mcp@1.1.3/content/typography.md ; https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101 ; https://gameaccessibilityguidelines.com/use-an-easily-readable-default-font-size/ ; https://partner.steamgames.com/doc/steamdeck/compat ; https://practicaltypography.com/summary-of-key-rules.html

**D13. Body text contrast ≥ 4.5:1; large text (≥ 24px, or ≥ 18.5px bold) ≥ 3:1; never round (4.499 fails).**
- Why: WCAG 2.x SC 1.4.3. Ratio = (L1 + 0.05)/(L2 + 0.05), L = 0.2126R + 0.7152G + 0.0722B on linearised sRGB.
- Check: compute against the actual composited background (after opacity, scrims, gradients; worst-case pixel under the text). Disabled controls, pure decoration and logotypes are exempt.
- AI failure: grey-400 on white captions (~2.5:1); white text on a light part of a gradient; "Gray text on colored backgrounds" (pixelslop pattern 24).
- Source: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html [V].

**D14. Also check APCA, which accounts for size, weight and polarity: Lc 90 preferred / Lc 75 minimum for body; Lc 60 for other content text; Lc 45 for large/heavy headlines and fine icons; Lc 30 absolute minimum for placeholder/disabled text and solid icons; Lc 15 for non-text dividers.**
- Why: WCAG 2 over-rates dark-on-dark and under-rates some light pairs; APCA ties required contrast to font size/weight (e.g. Lc 75: 18px/400 or 16px/500 or 14px/700; Lc 60: 24px/400 or 16px/700; Lc 45: 36px/400 or 24px bold).
- Check: run both; APCA is the WCAG 3 candidate, not adopted, so WCAG 2 remains the legal bar.
- AI failure: dark-mode UIs that "pass 4.5:1" with thin 13px mid-grey text that is unreadable.
- Source: https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html [V]; Vercel "Prefer APCA over WCAG 2" [V].

**D15. Text over imagery or gameplay must carry its own contrast: outline, shadow, plate, scrim or blur; verify against the worst-case background.**
- Why: backgrounds are unpredictable. Kennedy's methods: full-image overlay (~35% black), text-in-a-box, blur behind text, floor fade (transparent to ~20% black at bottom, plus slight text shadow), elliptical scrim. Games: Fenyx-style white text with black outline; Gears 5 subtitles on a semi-opaque plate.
- Check: place the text over pure white, pure black and a noisy mid-tone screenshot; must pass D13 in all three. Outline pixels count as text only if they exceed 2:1 against the background (XAG measurement rule).
- AI failure: white HUD text directly over a bright skybox; hero text over a photo with no treatment.
- Source: https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-2.html [V]; XAG 101 [V].

**D16. Left-align (start-align) multi-line text by default; centre only short, isolated text (≤ 2–3 lines).**
- Why: a ragged left edge forces the eye to hunt for each line start. XAG: text should be left/right-aligned by language, "not centered or fully justified". Butterick: "Use centered text sparingly."
- Check: share of multi-line centred paragraphs; pixelslop flags >70% centre-aligned headings/paragraphs across >4 elements.
- AI failure: "everything centred", including 5-line descriptions.
- Source: XAG 101 [V]; Butterick [V]; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md [V].

**D17. Use real typographic characters: curly quotes and apostrophes, ellipsis "…", en/em dashes distinct from hyphens, multiplication sign for "x2", straight marks only for feet/inches.**
- Check: grep player-facing strings for `"`, `'`, `...`, ` - `, `x[0-9]`.
- AI failure: straight quotes and triple periods everywhere.
- Source: Vercel guidelines [V]; Butterick [V].

**D18. Enable kerning and legibility rendering; apply antialiased smoothing consistently; don't scale text nodes directly in animations.**
- Check: `text-rendering: optimizeLegibility`, `-webkit-font-smoothing: antialiased` at the root (note: this makes macOS text thinner, so recheck D7/D13); animate a wrapper, not the text node.
- Source: https://interfaces.rauno.me/ [V]; Jakub Krehel [V]; Vercel [V]; Butterick ("Kerning should always be turned on") [V].

**D19. Paragraph spacing ≥ 2x line spacing in game text blocks, or 4–10pt between paragraphs in documents; never both indent and space.**
- Source: XAG 101 [V]; Butterick [V].

**D20. Provide a plain sans-serif alternative when the display font is stylised, and never set long text in the stylised face.**
- Source: XAG 101 ("Include at least one sans serif type-face option"; non-stylised option for stylistic fonts) [V].

---

## E. Icons

**E1. One stroke weight, one corner radius, one terminal style across the whole icon set.**
- Why: mixed sets (2px rounded next to 1.5px square next to filled) are the most visible sign of assembled, not designed, UI.
- Check: Material baseline: 24dp frame, 20dp live area (2dp padding), 2dp stroke, 2dp corner radius. Extract stroke-width from every SVG; expect one value. All icons from one family.
- AI failure: icons pulled from several libraries, or emoji mixed with line icons.
- Source: https://m2.material.io/design/iconography/system-icons.html [V, low-confidence fetch]; refero list "Emoji as icons" [V].

**E2. When an icon is resized, keep stroke weight constant in screen pixels (or use the size-specific drawing/optical size); don't scale strokes with the icon.**
- Why: a 24px/2px icon scaled to 48px has a 4px stroke that is heavier than the adjacent text; scaled to 16px it becomes 1.33px and blurs.
- Check: rendered stroke width for the same family at different sizes within ±0.5px, or deliberately stepped (e.g. 1.5px @16–20, 2px @24–32). Use `vector-effect: non-scaling-stroke`, library stroke props (Lucide `absoluteStrokeWidth`), or Material Symbols' opsz axis [U for the API names].
- AI failure: `size={48}` on a stroke icon in an empty state, producing a chunky outline.
- Source: [U] (library docs not fetched).

**E3. Match icon weight to adjacent text weight.**
- Why: SF Symbols ship in nine weights matching San Francisco specifically so symbols "align with adjacent text". A bold label beside a hairline icon (or the reverse) clashes.
- Check: icon stroke ≈ stem thickness of the neighbouring text (regular 16px text stem ≈ 1.5–2px [U]).
- AI failure: 1px-stroke icons beside semibold labels.
- Source: SF Symbols (mirror) [V-mirror]; Vercel ("When text & icons sit side by side, adjust weight, size, spacing, or color so they don't clash") [V].

**E4. Draw icons on a keyline grid so different silhouettes have equal visual weight: square 18, circle 20, vertical rectangle 16x20, horizontal 20x16 inside a 24 frame.**
- Why: A9/A10 applied to icon sets.
- Check: no icon simply scaled to touch all four edges of its box; filled-area variance across the set is bounded.
- AI failure: icons from mixed sources with inconsistent internal padding, so a row of 24px icons has ragged sizes.
- Source: Material 2 system icons [V, low-confidence fetch].

**E5. Snap icon geometry to whole pixels at the rendered size: integer positions and sizes, strokes centred so edges land on pixel boundaries (odd stroke widths need half-pixel coordinates).**
- Why: off-grid edges anti-alias into a blurry 2px grey line instead of a crisp 1px line; most visible at 1x and on TVs.
- Check: no fractional x/y/width/height on icon containers; no `transform: translate(-50%)` on odd-sized icons; in engines, UI rects at integer positions and Canvas pixel-perfect or integer scale factors.
- AI failure: 15px icons centred in 32px boxes (8.5px offset), 0.5px blur everywhere.
- Source: Material icon "pixel grid rules" [V, low-confidence]; mechanism [D].

**E6. Fill vs outline is a state convention, not decoration: outline for unselected/default beside text, fill for selected/emphasis; one convention per bar.**
- Why: Apple: outline suits toolbars and lists; fill "suits selection states"; tab bars favour fill, toolbars outline.
- Check: within one tab bar all icons share a variant except the selected one (or all filled with colour as the selector); never a random mix.
- AI failure: nav with some filled and some outlined icons unrelated to state.
- Source: SF Symbols (mirror) [V-mirror].

**E7. Hit target ≥ 44pt (iOS) / 48dp (Android) / 24 CSS px absolute floor (WCAG 2.5.8 AA), independent of the visual size; expand invisibly.**
- Why: a 16–24px glyph is a fine visual but an unusable target. WCAG 2.5.8: ≥ 24x24 CSS px, or a 24px-diameter circle around each undersized target must not intersect another; 2.5.5 (enhanced): 44x44. Vercel: visual target < 24px expands to ≥ 24px; mobile minimum 44px.
- Check: computed hit rect of every interactive element; no dead zones between adjacent list items; label and control share one target.
- AI failure: 16px "x" close button with a 16px hit area; tightly packed icon rows.
- Source: https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html [V]; https://vercel.com/design/guidelines [V]; https://interfaces.rauno.me/ (no dead areas) [V]; Apple 44pt and Material 48dp [U, pages not fetchable].

**E8. Icons that carry meaning need a text label or accessible name; icon-only is reserved for universally known glyphs.**
- Source: Vercel ("Convey the same meaning with text"; "Provide a descriptive aria-label") [V].

**E9. Icon contrast: meaningful icons and control boundaries ≥ 3:1 against adjacent colours; fine outline icons want APCA Lc 45, solid icons Lc 30.**
- Check: includes state indicators (selected, focused). Disabled components are exempt.
- Source: https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html [V]; APCA [V].

**E10. Never use emoji as UI icons.**
- Why: emoji render differently per OS/vendor, can't be recoloured or weight-matched, carry their own colour palette, and are the cheapest thing for a model to emit.
- Check: grep UI strings/markup for emoji code points in buttons, headings, list bullets, feature cards.
- AI failure: rocket/sparkle/check emoji as feature icons.
- Source: refero anti-AI-slop [V]; search summary of slop guides [V].

**E11. Controller/keyboard glyphs embedded in text must have internal text at the minimum text size and fit the line box; grow the surrounding text if needed.**
- Source: XAG 101 (glyph-internal text meets minimum; glyphs scale to 200% with text) [V].

---

## F. Spacing, alignment, layout

**F1. Take every spacing value from one scale (4/8-based: 4, 8, 12, 16, 24, 32, 48, 64) and let neighbouring steps differ by at least ~25%.**
- Why: a scale makes relationships deliberate and prevents 13/15/17px drift.
- Check: distinct padding/margin/gap values in the build are all scale members.
- AI failure: arbitrary values; or the opposite (F2).
- Source: [U] (Refactoring UI / Material convention; pages not fetched).

**F2. Don't use the same spacing everywhere: spacing must encode grouping. Space within a group < space between groups (aim for ≥ 2x).**
- Why: proximity is the first grouping cue. Label-to-its-input gap must be smaller than input-to-next-label gap; heading closer to the content it introduces than to the content above.
- Check: for each heading, margin-top > margin-bottom; for each form row, internal gap < external gap. pixelslop flags "≤ 2 unique spacing values across > 6 non-zero values" as "Same Spacing Everywhere".
- AI failure: uniform `gap-4`/`space-y-4` on everything; headings equidistant between sections.
- Source: pixelslop catalogue [V]; Kosta Canatselis ("Uniform everything... flattens hierarchy") [V]; 2x ratio [U].

**F3. Start generous: when in doubt, double the whitespace.**
- Why: Kennedy: gap between menu items ≈ 2x text height in good UI; cramped is the default failure of developers and dense HUD mock-ups.
- Source: https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html [V].

**F4. Align by visual edge, not bounding box: text with a rounded-container sibling aligns to the container's content, icons align by ink, buttons with invisible backgrounds (ghost/text buttons) outdent so their label aligns with surrounding text.**
- Check: draw a vertical line down the left edge of a column; text ink, icon ink and card content all touch it (ghost button gets negative margin equal to its padding).
- AI failure: ghost button label indented 16px relative to the paragraph above it.
- Source: Vercel alignment rule [V]; technique [U].

**F5. Prefer fewer containers: don't wrap everything in a card, and never nest cards.**
- Why: boxes within boxes add borders and padding that carry no information; grouping can be done with spacing, a divider, or a background change.
- Check: pixelslop thresholds: > 6 card-like containers in main ("Cards wrapping everything"); any card inside a card ("Nested cards", detected when > 1).
- AI failure: "Cards everywhere" is refero's #2 tell.
- Source: pixelslop [V]; refero [V].

**F6. Break uniform grids on purpose: vary size/span/emphasis so the most important item is visibly different.**
- Check: pixelslop: ≥ 3 same-size siblings with near-identical structure = "Identical card grids"; icon-above-heading repeated ≥ 3 times.
- AI failure: three identical icon+heading+sentence cards.
- Source: pixelslop [V]; refero ("Cookie-cutter card grids", "Perfectly symmetrical everything") [V].

**F7. Handle safe areas, notches and overscan; verify at smallest, typical and ultra-wide sizes.**
- Check: safe-area insets applied; HUD anchored to safe rect; at ultra-wide the HUD does not sprawl to the far corners (zoom to 50% to simulate).
- Source: Vercel [V].

**F8. One light source for the whole UI: every shadow shares the same x:y offset ratio and direction; light comes from above.**
- Why: mixed directions break the illusion of one space. Top edges lighter, bottom edges darker; inset controls (inputs, pressed buttons, tracks) are shaded opposite to raised ones.
- Check: for all box-shadows, offsetX/offsetY ratio identical (Comeau uses 1:2); no upward shadows on raised elements; game bevels/gradients lit from the same side on every sprite.
- AI failure: different shadow presets per component; glows with no direction standing in for elevation.
- Source: https://www.joshwcomeau.com/css/designing-shadows/ ("every shadow on the page should share the same ratio") [V]; Kennedy rule 1 [V].

**F9. Elevation is a system: as height increases, offset and blur increase and opacity decreases; define 3–5 levels and use nothing else.**
- Check: Comeau's levels: small 0.5px 1px 1px @0.7; medium up to 3px 6px 6px @0.333; large up to 16px 32px 32px @0.2. Higher elements never have tighter, darker shadows than lower ones.
- AI failure: `shadow-lg` on everything; "box shadow everywhere".
- Source: Comeau [V]; pixelslop S6 [V].

**F10. Build shadows from at least two layers (tight contact shadow + soft ambient shadow).**
- Check: example: `0 1px 1px, 0 2px 2px, 0 4px 4px, 0 8px 8px, 0 16px 16px` each at 0.075 alpha, versus single `0 6px 6px @0.3`. Cost is roughly proportional to layer count; in game engines bake to a sprite.
- AI failure: one blurry grey `0 4px 6px rgba(0,0,0,.1)`.
- Source: Comeau [V]; Vercel ("Mimic ambient + direct light with at least two layers") [V].

**F11. Tint shadows toward the background's hue; don't use neutral black on coloured surfaces.**
- Why: black over a saturated colour desaturates it to muddy grey. Match hue, lower saturation and lightness (Comeau: on a blue surface `hsl(220deg 60% 50%)`; black looked grey, 100% saturation looked like a glow).
- Check: shadow hue ≈ surface hue ±15 degrees on any non-neutral background; same for borders and secondary text.
- AI failure: `rgba(0,0,0,.3)` on a brand-coloured panel; grey text on coloured backgrounds.
- Source: Comeau [V]; Vercel ("On non-neutral backgrounds, tint borders/shadows/text toward the same hue") [V].

**F12. Border + shadow: use a semi-transparent hairline with the shadow (or a 0-blur 1px shadow ring) rather than an opaque grey border.**
- Why: a translucent edge adapts to whatever is behind and keeps the edge crisp where the shadow is faint.
- Check: light: `0 0 0 1px rgba(0,0,0,.06), 0 1px 2px -1px rgba(0,0,0,.06), 0 2px 4px rgba(0,0,0,.04)`; dark: `0 0 0 1px rgba(255,255,255,.08)`. In dark themes shadows are nearly invisible, so elevation comes from lighter surfaces plus a light hairline.
- AI failure: opaque `#e5e7eb` border plus a shadow, doubling the edge; drop shadows on near-black backgrounds.
- Source: Jakub Krehel [V]; Vercel ("Combine borders & shadows; semi-transparent borders improve edge clarity") [V].

**F13. Give images and avatars a 1px inner outline at ~10% opacity so light images don't bleed into the background.**
- Check: `outline: 1px solid rgba(0,0,0,.1); outline-offset: -1px` (white at 10% in dark mode).
- Source: Jakub Krehel [V].

---

## G. Colour

**G1. Design in greyscale first; add colour last and only with purpose.**
- Why: forces hierarchy to come from size, weight, spacing and value contrast, which is also what survives colour-blindness.
- Check: desaturate a screenshot; hierarchy and all states must still be readable.
- Source: Kennedy part 1 ("Black and White First") [V].

**G2. Define the palette up front as fixed ramps: 8–10 greys, 5–10 shades per primary/accent (100–900), no on-the-fly lighten/darken.**
- Check: every colour in the build maps to a token; count of unique raw colour literals outside the token file ≈ 0.
- AI failure: dozens of one-off hex values and opacity variants.
- Source: https://www.refactoringui.com/previews/building-your-color-palette [V].

**G3. Tint neutrals (slightly cool or warm, matching the brand hue) and avoid pure #000/#fff as large surface colours.**
- Why: pure neutrals look sterile beside saturated brand colours; pure black/white surfaces maximise glare and halation.
- Check: grey ramp has consistent non-zero saturation; body background is not exactly #000000 or #ffffff (pixelslop pattern 16, severity 1).
- AI failure: hard-coded `bg-black`/`bg-white`.
- Source: pixelslop [V]; tinting practice [U] (Refactoring UI, not fetched).

**G4. Shift hue as lightness changes when building ramps and shading: shadows drift toward cooler/bluer hues, highlights toward warmer/yellower, rather than only adding black or white.**
- Why: natural light is warm and shade is cool; single-hue ramps look flat and chalky, a staple of game art colour theory.
- Check: hue of the 100 and 900 steps differ from the 500 step by a deliberate, monotonic amount (commonly 5–20 degrees).
- AI failure: ramps made by changing only L in HSL.
- Source: [U] (Refactoring UI book; game-art convention; not fetched).

**G5. Don't put grey text on a coloured background; use a tint of the background hue or adjust opacity of white/black.**
- Check: pixelslop pattern 24: grey text (R 80–180, channel spread < 15) on a coloured ancestor, > 2 instances.
- Source: pixelslop [V]; Vercel hue rule [V].

**G6. State colours: hover/active/focus must have more contrast than rest; states must be distinguishable without colour.**
- Check: contrast(rest) < contrast(hover) < contrast(active); selected state has a second cue (shape, weight of indicator, icon fill, position).
- Source: Vercel (":hover, :active, :focus have more contrast than rest state") [V]; WCAG 1.4.11 (state indicators 3:1) [V].

**G7. Never convey essential information by colour alone; for two-sided coding use orange vs blue with a lightness difference, not red vs green.**
- Why: red/green deficiency affects ~8–10% of males; "Orange vs blue works for the three most common types"; light blue against dark orange covers more cases. Red often appears darker to colour-deficient players, so recheck contrast.
- Check: every colour-coded element (team, rarity, damage type, valid/invalid, health states) has a shape/icon/pattern/text backup on by default; run a simulator (Colour Oracle; Unreal's built-in).
- AI failure: red/green success/error with no icon; rarity conveyed by border colour only.
- Source: https://gameaccessibilityguidelines.com/ensure-no-essential-information-is-conveyed-by-a-fixed-colour-alone/ [V].

**G8. Use accent colour by role: one colour per function (primary action, danger, success, warning, info), and don't let a CTA colour leak into backgrounds or decoration.**
- Check: token names describe function, not appearance; primary-action colour appears on ≤ 1–2 elements per view.
- AI failure: "Token role drift"; gradients named `gradient-start`.
- Source: refero [V]; Kosta Canatselis [V].

**G9. Limit gradients, glow and blur to places where they mean something.**
- Check (pixelslop thresholds): gradient text on headings/metrics (sev 3); ≥ 3 `backdrop-filter` elements = "glassmorphism everywhere"; dark body (channels ≤ 45) with > 2 saturated glowing box-shadows; > 3 neon accents (max channel > 200, saturation > 0.6) on dark; purple (#7c3aed range) to blue (#3b82f6 range) gradient.
- Game note: glow is a legitimate game-UI material (rarity, energy, selection), but should be reserved for one or two meanings; if everything glows, nothing is highlighted.
- Source: pixelslop [V]; game note [U].

---

## H. Visual hierarchy

**H1. One primary action per view; everything else is visibly secondary or tertiary.**
- Check: count of primary-styled buttons per screen = 1 (per modal/panel = 1). pixelslop "Every button is primary": ≥ 3 buttons with style uniformity > 0.6.
- AI failure: several filled accent buttons competing.
- Source: pixelslop [V]; Kosta Canatselis (primary element "bigger, closer, heavier") [V].

**H2. Use three button levels, distinguished by fill, not just colour: primary (solid, high contrast), secondary (outline or low-contrast fill), tertiary (text/ghost).**
- Check: each level is distinguishable in greyscale; levels map to action importance, not to semantic meaning.
- Source: [U] (Refactoring UI "action hierarchy"; not fetched).

**H3. Destructive actions are not automatically primary-red: on the page they are secondary/tertiary; the bold red treatment belongs on the confirmation step where destruction is the primary action. Separate them spatially from the safe action.**
- Check: no big red button next to the main CTA at equal weight; destructive confirmation names the action ("Delete save"), and for irreversible game actions (delete save, spend premium currency, dismantle) requires confirm or hold.
- AI failure: red "Delete" at the same size and adjacency as "Save".
- Source: [U] (Refactoring UI; not fetched).

**H4. Build hierarchy with weight and colour before size; de-emphasise secondary content instead of only enlarging primary content.**
- Why: Kennedy's "up-pop/down-pop": levers are size, colour, weight, caps, italics, tracking, margins; only page titles are fully "up-popped"; most elements mix up and down styles (e.g. small + caps + bold, or large + light colour).
- Check: ≤ 2–3 text colours (primary, secondary, tertiary) and ≤ 2 weights per view; labels are quieter than their values ("Gold: 1,250": the number wins).
- AI failure: same font, weight and colour throughout; hierarchy by font size alone; "Hero metric layout" (big number + small label repeated).
- Source: Kennedy part 2 [V]; refero ("Same font and weight throughout", "No display/body distinction") [V]; pixelslop pattern 6 [V].

**H5. Squint test: blur the screen (or squint) and the first thing you see must be the most important thing, the second the next.**
- Check: apply a ~5–10px gaussian blur or downscale to ~10% and upscale; rank visible blobs; compare to the intended priority order. In a HUD: threat/health/objective outrank chrome.
- AI failure: decoration (gradient, glow, illustration) is the most salient thing; evenly weighted cards with no entry point.
- Source: [U] (widely taught heuristic; no primary source fetched).

**H6. Don't repeat information: a heading and its subtitle should not say the same thing.**
- Check: pixelslop: heading and following sibling share > 40% of words > 3 letters.
- Source: pixelslop [V]; refero ("AI over-writes"; cutting 30% of copy often improves a page) [V].

**H7. Design the non-happy states: empty, loading, error, disabled, max-length, zero and overflow values.**
- Source: Kosta Canatselis ("Missing states") [V]; Vercel (short/average/very long content) [V].

---

## I. Known AI-slop tells (what designers report, 2025–2026)

Collected from practitioner catalogues; these are opinions with unusually strong agreement, not research. Detection thresholds are pixelslop's.

| # | Tell | Detection | Source |
|---|---|---|---|
| I1 | Indigo/violet accent (#6366f1, #8b5cf6, #7c3aed), purple-to-blue gradients | hex match; gradient purple to blue | refero ("THE #1 TELL"), pixelslop 5, Canatselis |
| I2 | Inter/Roboto/system-ui for both heading and body, no deliberate pairing | body and h1 both in generic list | pixelslop 8, Canatselis, refero |
| I3 | Emoji as icons | emoji code points in UI | refero 5 |
| I4 | Cards everywhere, nested cards, identical card grids | F5/F6 thresholds | refero 2, pixelslop 7/9/23 |
| I5 | Everything centred, perfectly symmetrical | > 70% centred | pixelslop 17, refero |
| I6 | Uniform padding/radius/card height; same spacing everywhere | ≤ 2 unique spacing values | Canatselis, pixelslop 21 |
| I7 | Rounded rectangle + generic shadow on everything | radius 8–20px + shadow, > 4 | pixelslop 10 |
| I8 | Dark mode by default with glowing/neon/cyan accents | dark body + saturated shadows | refero 3, pixelslop 3/4/22 |
| I9 | Gradient text on headings and metrics | `background-clip: text` | pixelslop 1 |
| I10 | Glassmorphism everywhere | ≥ 3 backdrop-filters | pixelslop 2 |
| I11 | One-sided accent border (left stripe on cards/callouts) | one side ≥ 3px, others < 2px, > 2 | refero 6, pixelslop 15, Canatselis |
| I12 | Hero metric layout / stat cards, decorative sparklines | ≥ 2 big numeric elements | pixelslop 6/11 |
| I13 | Icon-above-heading feature triplets | ≥ 3 | pixelslop 18 |
| I14 | Every button primary; identical CTA labels ("Get Started", "Learn More") | H1 threshold; label repeated ≥ 3 | pixelslop 20, S14 |
| I15 | Monospace for "tech vibes" outside code | > 2 non-code mono elements | pixelslop 12 |
| I16 | Pure #000/#fff backgrounds | exact match | pixelslop 16 |
| I17 | Generic hero: full-width, h1 + p + 1–3 CTAs; left text/right image | ≥ 4 of 5 signals | pixelslop 25, refero |
| I18 | "Calm editorial" autopilot: ivory background, oversized serif, one italic word, earth tones (the newer, post-purple default) | visual | refero 4 |
| I19 | Decorative one-word treatment (one word italic/recoloured in a headline) | visual | refero |
| I20 | Missing letter-spacing on caps/small text; no display/body distinction | D6 | refero |
| I21 | Abstract blobs, CSS fakes instead of real imagery | visual | refero 9 |
| I22 | Generic, over-written copy ("Scale without limits"); heading/subheading redundancy | H6 | Canatselis, refero, pixelslop 19 |
| I23 | Only the happy path designed | H7 | Canatselis |
| I24 | Grey text on coloured backgrounds | G5 | pixelslop 24 |

Sources: https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c (2026-07-23) ; https://raw.githubusercontent.com/referodesign/refero_skill/f78b4eccf112d7a179b92afeafdd7e8684560ac2/references/anti-ai-slop.md ; https://cdn.jsdelivr.net/npm/pixelslop@0.3.8/dist/skill/resources/ai-slop-patterns.md ; also surfaced, not read: https://uxdesign.cc/ai-design-isnt-ugly-it-s-fluent-and-that-s-the-problem-131b2f4eb78c , https://builtin.com/articles/ai-design-slop-era , https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list

**I25. The tells are a moving target: banning them produces the next default.** refero's list already records the replacement aesthetic (I18) that models fall into when told "no purple, no Inter". A skill should require a stated, context-derived direction (who is it for, what genre, what references) rather than only a ban list. [inference from refero items 4 and 7 "Reference averaging"]

---

## J. Game-UI-specific translations of the above (mostly [U]: engine practice, not sourced)

- **J1.** HUD numbers (timer, score, ammo, currency) use tabular digits; in TextMeshPro, use a font asset with tabular figures or the `<mspace>` tag, and right-align in a fixed-width rect (B1, B4). [U]
- **J2.** Author UI at the lowest target resolution first (1280x800 Steam Deck, 1080p TV at 3m), then scale up; check D12 on a real device, since a desktop monitor at 60cm hides size failures. Steam Deck 9px floor and XAG 26px@1080p are [V].
- **J3.** Diegetic or stylised fonts are for titles and short labels; body, numbers and tooltips use a plain companion face, with full glyph coverage for every shipped locale (D20, D10) [V for the principle via XAG].
- **J4.** Text on gameplay always gets outline/plate/scrim; subtitles on a semi-opaque plate (D15) [V via XAG examples].
- **J5.** Rarity/team/element coding needs shape or icon redundancy; default palette orange/blue-safe (G7) [V].
- **J6.** Bevels, inner highlights and drop shadows on all sprites are lit from the same direction (F8) [V principle].
- **J7.** 9-slice corner integrity and integer pixel placement (C9, E5) [U].
- **J8.** Button glyph prompts scale with text and sit on the cap-height centre (A7, E11) [V via XAG for sizing].
- **J9.** Localisation pass with pseudo-loc at 2–3x for short labels plus Thai/Vietnamese clearance strings (D9, D11) [V for the numbers].

---

## Contested or surprising points

1. **`text-wrap: balance` line limit**: Chrome's docs say six lines; the WebKit blog (as summarised) attributes a four-line limit to Chromium. Use ≤ 6 and treat longer blocks as unbalanced. Unresolved here.
2. **Concentric radius is mathematically right but not always optically right**: CSSWG #7707 participants argue pure subtraction looks too tight and that it assumes equal x/y padding. There is no sourced geometric rule for gap ≥ radius; "independent radius above 24px padding" is one practitioner's convention.
3. **Tracking is not monotonic in every font**: Inter's formula tightens steadily with size, but Apple's SF table goes negative to ~20pt and then positive again at 24pt+, because SF switches optical-size designs. "Tight for large" is only safe for fonts without an opsz axis.
4. **"German +30–40%" is misleadingly low** for UI: IBM's table gives 200–300% for strings ≤ 10 characters.
5. **TV minimum sizes disagree**: Apple tvOS 23pt minimum, Xbox 26px@1080p, Amazon 28px@1080p. Units differ (tvOS pt on a 1920x1080 canvas), and XAG measures ascender-to-descender body height on a screenshot, which is not the same as nominal font size.
6. **APCA vs WCAG 2**: Vercel says prefer APCA; APCA is still only a WCAG 3 candidate. The two can disagree in both directions, especially in dark mode.
7. **Antialiased font smoothing** is recommended by Rauno and Krehel but thins text on macOS, which works against the "no weights under 400" rule for small light-on-dark text.
8. **Inter as a tell**: Inter is flagged because it is the default, not because it is poor; its documented features (tnum, zero, case, ss02, opsz) are exactly what generated UI fails to switch on.
9. **Slop catalogues are themselves partly AI-era artefacts** (npm skill packages, wikis). Their thresholds are heuristics chosen by their authors, not measured against designer judgement.
10. **MDN reports `text-box-trim` as Baseline newly available (August 2026)** while `corner-shape` remains Limited availability; a skill should recommend the former with fallback and the latter only as progressive enhancement.
