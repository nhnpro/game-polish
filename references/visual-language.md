# Visual language

Making UI belong to the game: art direction and genre, stretchable panels, button anatomy,
light direction, and item/button states that read at a glance.
For shadow systems see radius-spacing; for colour meaning and rarity see colour-contrast.
Much of this area is shipped-game convention with little written source; those rules are tagged.

## Contents

- §1 Derive the UI from the game world
- §2 Follow the genre's material vocabulary
- §3 Build panels as stretchable 9-slice art
- §4 Give game buttons volume
- §5 Move the button face down when pressed
- §6 Light every asset from one direction
- §7 Reverse the shading on sunken elements
- §8 Make every state readable without colour
- §9 Mark locked items with a lock, not dimming alone
- §10 Show unaffordable prices with colour and an icon
- §11 Tag new and equipped items
- §12 Show cooldowns with a wipe and a number
- §13 Never size a sliced panel below its borders
- §14 Tile patterned edges instead of stretching them
- §15 Make the fixed border cover the whole corner
- §16 Show the same panel art at one scale everywhere
- §17 Bars and the main view are different surfaces, divided by a line
- §18 Every element type has its own look, and the kit covers every state
- §19 Decide the style once, as numbers, before the second screen
- §20 Commit to one geometric shape grammar across every screen, not default rounded web boxes
- §21 Encode core stats by distinct shape+colour, show live advantage with directional glow, and desaturate unowned items
- §22 Ground playfields on low-chroma checkerboard trays, separate tools from utility by shape, and use 3-state consumable badges
- §23 Show inline `+Delta` upgrade previews with a `TRY` sandbox, magazine-grid mode tiles, and horizontal landscape passes
- §24 Derive an atomic geometric motif across screens, curve large rosters to the edge, and frame-break storefront heroes

## §1 Derive the UI from the game world
**Rule:** Before building, write one sentence naming the UI's fictional substance (for example "carved wood with gilt metal trim") and take the UI's materials, shapes and palette from the game's art.
**Why:** Web-style rounded cards and a blue primary button over a fantasy game look pasted on, and unattractive UI makes the whole product look cheap. Even an overlay HUD that is not part of the world should match the game's visual style.
**Check:** The substance sentence exists in the project. Put a UI screenshot beside the key art; shared hues, edge treatment and texture can be pointed to.
**Wrong → Right:** Flat white cards with thin grey borders over a hand-painted fantasy scene → parchment panels with painted edges using the scene's own browns and golds.
**Source:** https://gamedeveloper.com/design/user-interface-design-in-video-games ; https://www.pocketgamer.biz/pg-connects-london-the-untapped-artistry-of-ui

## §2 Follow the genre's material vocabulary
**Rule:** Name three reference games in the same genre and follow that genre's vocabulary unless there is a stated reason to break it.
**Why:** Genre conventions set what players expect and let them reuse what they learned elsewhere. Typical vocabularies: fantasy role-playing = parchment, carved wood or stone, gilt metal, serif or uncial display type; science fiction = thin lines, angled cuts, translucency, condensed sans; cozy = soft rounded shapes, pastel, hand-drawn line, paper or cloth; horror = minimal, desaturated, distressed type, large empty space; casual match = thick outlines, saturated candy colours, glossy bevels, chunky rounded type.
**Check:** Three named references are recorded. The UI's materials and type match the genre's list or the deviation is written down.
**Wrong → Right:** The same dark translucent-glass panels for a cozy farming game and a horror game → pastel paper panels for the first, sparse desaturated UI for the second.
**Source:** https://www.gameuidatabase.com (synthesis from browsing, no text source, unverified)

## §3 Build panels as stretchable 9-slice art
**Rule:** Build every resizable panel, frame and button background as a nine-part sprite whose corners never scale, whose edges stretch or tile along one axis only, and whose centre fills.
**Why:** Stretching a whole image non-uniformly turns round corners oval and makes borders fat on one axis and thin on the other.
**Check:** Resize a panel to 2 times its width and 0.5 times its height; the corners are identical to the original. On screen: the same panel art at different sizes has the same corner shape and border thickness.
**Wrong → Right:** One panel image stretched to fit a wide header, giving oval corners and thick side borders → the same art sliced into nine parts, corners unchanged at any size.
**Source:** https://docs.unity3d.com/Manual/sprite/9-slice/9-slicing.html (unverified)

## §4 Give game buttons volume
**Rule:** Build a game button from a base fill, a darker bottom lip, a top highlight, an outline, a drop shadow, a label with its own outline or shadow, and an icon slot.
**Why:** Volume makes a button read as pressable against a busy scene; a flat rounded rectangle with centred white text reads as web UI.
**Check:** The button art contains each of these parts (anatomy list is convention, unverified). Observed proportions in casual mobile work (convention): top highlight 6–9% of button height, bottom lip 7–10% in a dark tone of the button's own hue, one hard unblurred shadow, label outline in that same dark tone rather than black, label cap height about 40% of the face. On screen: in a greyscale thumbnail of the screen the button is still identifiable as a button.
**Wrong → Right:** Flat single-colour rounded rectangle with white text → button with a lighter top edge, a darker lip along the bottom, an outline and a soft shadow beneath.
**Source:** https://construct.net/en/tutorials/design-professional-looking-911 ; https://www.behance.net/gallery/255154601/Spinner-Evolution-Game-UI-Component-System ; https://www.behance.net/gallery/241958545/Game-UI-Buttons-Casual-Mobile-Interface (proportions measured from images)

## §5 Move the button face down when pressed
**Rule:** In the pressed state, shift the button face down by the height of its lip, shrink the lip and shadow, and darken the face slightly.
**Why:** The physical shift is what tells the finger the press landed, especially on touch where there is no hover. An opacity change alone looks like a rendering glitch.
**Check:** Compare normal and pressed art or values: face offset equals lip height, lip and shadow are smaller, face is darker. The pressed state differs from normal by more than colour.
**Wrong → Right:** Pressed state that only lowers opacity → face moved down by the full lip height, lip hidden, face slightly darker.
**Source:** https://thoughtbot.com/blog/how-to-make-really-nice-buttons ; https://cfringerwtcc.itch.io/hexbreaker/devlog/554888/hexbreaker-button-sprite-swaps

## §6 Light every asset from one direction
**Rule:** Light every bevelled button, frame and icon from the same side, conventionally top or top-left, with shadow at the bottom or bottom-right.
**Why:** Highlights on different sides make assets look like they came from mismatched packs or separate generation runs.
**Check:** Lay all buttons, frames and icons on one sheet; every highlight is on the same side and every shadow on the opposite side.
**Wrong → Right:** Buttons highlighted along the top edge, item frames highlighted along the bottom → all highlighted along the top.
**Source:** https://www.joshwcomeau.com/css/designing-shadows/ ; https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html ; cross-asset rule is convention (unverified)

## §7 Reverse the shading on sunken elements
**Rule:** Shade inset elements (input fields, bar tracks, slots, pressed buttons) opposite to raised ones: dark along the top edge, light along the bottom.
**Why:** With light from above, a recess is shadowed at its top lip. A slot shaded like a raised button looks like a button and invites a press.
**Check:** For each inset element, the top inner edge is darker than the bottom inner edge; for each raised element, the reverse.
**Wrong → Right:** Empty inventory slot with a light top edge and dark bottom edge, reading as a raised tile → dark top inner edge and light bottom edge, reading as a recess.
**Source:** https://www.learnui.design/blog/7-rules-for-creating-gorgeous-ui-part-1.html

## §8 Make every state readable without colour
**Rule:** Give every item and button state at least one cue that survives a greyscale screenshot.
**Why:** A state shown by tint alone is invisible to colour-deficient players and easy to miss for everyone else.
**Check:** Take a greyscale screenshot of a screen that shows normal, selected, locked, new, equipped, unaffordable and cooling-down items; each state can be named.
**Wrong → Right:** Selected item marked by a slightly lighter tint → selected item with a frame and a larger scale.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103
**Scope:** reference-only

## §9 Mark locked items with a lock, not dimming alone
**Rule:** Show a locked or unavailable item with a lock icon or "Not available" text in addition to dimming.
**Why:** Greyed-out alone is insufficient: a dimmed item can be read as unfocused, loading or simply dark art, and 30% opacity as the only treatment also makes the item's name unreadable.
**Check:** Every locked state adds an icon or text; dimmed text still measures at least 3:1 against its background.
**Wrong → Right:** Locked level tile at 30% opacity → tile dimmed, lock icon on top, name still readable at 3:1 or more.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/102

## §10 Show unaffordable prices with colour and an icon
**Rule:** When the player cannot afford something, set the price in the warning colour and add an icon or marker to it.
**Why:** A buy button that looks the same whether or not the player can pay leads to a refused tap with no explanation.
**Check:** Set the balance below the price; the price changes colour and gains a non-colour marker. Set it above; both revert.
**Wrong → Right:** Price shown in the same white whether affordable or not → price in the warning colour with a warning icon when the balance is too low.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; specific treatment is convention (unverified)

## §11 Tag new and equipped items
**Rule:** Mark new items with a badge, and equipped items with a tick or "E" tag plus a frame.
**Why:** In a grid of similar icons the player cannot find what just arrived or what is currently worn unless each carries its own marker.
**Check:** Grant a new item and equip another; in the grid each carries its marker, and the markers differ from each other in shape, not only in colour.
**Wrong → Right:** Equipped sword shown with a green border only → sword with a frame and an "E" tag in the corner.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; specific treatment is convention (unverified)

## §12 Show cooldowns with a wipe and a number
**Rule:** Show a cooldown as a radial wipe over the icon together with the remaining seconds.
**Why:** A number alone must be read; a wipe alone cannot be read precisely. Together the state is seen in peripheral vision and the exact time is there when looked at.
**Check:** Trigger an ability; its icon shows both a shrinking wipe and a seconds count until ready.
**Wrong → Right:** Ability icon with only "8" printed on it during cooldown → icon covered by a radial wipe with "8" on top.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; specific treatment is convention (unverified)
**Scope:** reference-only

## §13 Never size a sliced panel below its borders
**Rule:** Keep every stretchable panel at least as large as the sum of its two borders on each axis.
**Why:** Below that size the fixed corner regions overlap or get squashed and the corners deform.
**Check:** For each sliced element, width ≥ left border + right border and height ≥ top border + bottom border.
**Wrong → Right:** A panel with 24 px borders used for a 32 px-tall tag, corners crushed → a separate sprite with 12 px borders for small tags, or a tag height of at least 48 px (derived).
**Source:** https://docs.unity3d.com/Manual/sprite/9-slice/9-slicing.html (unverified)

## §14 Tile patterned edges instead of stretching them
**Rule:** Put no detail in a stretchable edge that will smear when stretched; tile patterned edges such as rope, studs or filigree.
**Why:** A stretched pattern shows elongated, blurred detail that gives away the trick.
**Check:** Each sliced sprite's edge regions are either uniform along the stretch axis or set to tile. On screen: at the widest panel size no edge detail looks elongated.
**Wrong → Right:** Rope border stretched to 3 times its length with visibly long strands → rope segment repeated along the edge.
**Source:** https://docs.unity3d.com/Manual/sprite/9-slice/9-slicing.html (unverified)

## §15 Make the fixed border cover the whole corner
**Rule:** Set each slice border at least as large as the corner radius plus any stroke and baked shadow.
**Why:** If part of the corner curve or shadow falls in the stretchable region, it is stretched and the corner distorts.
**Check:** In each sliced sprite, the border inset on each side ≥ corner radius + stroke width + shadow extent.
**Wrong → Right:** Sprite with a 16 px corner radius, 2 px stroke and a slice border of 12 px → slice border of at least 18 px (derived).
**Source:** Engine practice, no fetched source (unverified)

## §16 Show the same panel art at one scale everywhere
**Rule:** Display a given panel sprite at the same scale factor wherever it appears, so its corner radius and border thickness are the same on screen.
**Why:** One panel sprite shown at several scales produces visibly different corner radii and border widths across the UI.
**Check:** Compare the scale setting of every use of the same panel sprite; identical. On screen: measure the corner radius of the same panel style on two screens; equal.
**Wrong → Right:** The same frame sprite at scale 1 on the inventory and scale 2 on the shop, corners twice as round → scale 1 on both.
**Source:** Engine practice, no fetched source (unverified)

## §17 Bars and the main view are different surfaces, divided by a line
**Rule:** Give the top bar and bottom bar a surface that differs from the main view (a darker or lighter fill, at least a clear value step) and mark each boundary with a separator: a 1–2 px line or a hard edge shadow. Inside panels, divide rows, label-value pairs and HUD sections with thin lines or alternating fills instead of relying on spacing alone.
**Why:** When the bar and the content share one background, the eye cannot tell where navigation ends and play begins, and grouped values read as one run of text. A line costs a pixel and makes the structure readable at a glance.
**Check:** In a greyscale screenshot, the top bar, main view and bottom bar are three visibly different bands with a line or edge between each. Every list with three or more rows and every block of two or more label-value pairs has row dividers or alternating fills.
**Wrong → Right:** HUD, board area and tray all on the same teal gradient → a darker top bar with a light hairline under it, the board area on the lighter gradient, a darker bottom bar with a hairline above it; result tally rows split by hairlines.
**Source:** https://m3.material.io/components/divider/overview ; https://developer.apple.com/design/human-interface-guidelines/layout (convention)

## §18 Every element type has its own look, and the kit covers every state
**Rule:** List the element types the game uses (panel, modal frame, tooltip, divider, button at each weight, toggle, slider or stepper, slot, tab, list row, bar, icon, badge, toast or banner, empty and error state, close or back, scroll cue) and give each its own look. Lay them out as a grid of element against state. Every cell holds a design or the word "dropped" with a reason. Never let one element stand in for another: a button used as a tab, a panel used as a modal, a tooltip used as an error. Build every screen from the grid, and remove parts that no screen uses.
**Why:** A missing element does not stop the game, so the nearest one gets borrowed, and after twenty such stand-ins two different things on screen look identical. Players then call the UI confusing without being able to say why. An undocumented gap is found at week ten. A written drop is a decision.
**Check:** Write the element-by-state grid for the build. Every cell is filled or marked dropped with a reason. Walk every screen and name the element type each part uses. No part is a one-off, and no two types share a look (in particular toast against tooltip, tab against button, modal against panel). Every element in the grid is used by at least one screen.
**Wrong → Right:** Tabs drawn as ordinary buttons, a failed purchase shown in a tooltip, and an empty slot that looks like a filled one → segmented tabs with a selected state, an error banner with an icon and a fix, and a recessed empty slot, all listed in the kit grid.
**Source:** https://blog.makko.ai/2d-game-ui-kit-checklist/

## §19 Decide the style once, as numbers, before the second screen
**Rule:** Before building a second screen, write the style down as values, not adjectives: corner radius, border and outline weight, the raised and sunken convention, light direction, a text ramp of about three sizes and two weights (convention, unverified), plus named display exceptions such as the logo and one hero number (Moves, timer) that are listed as exceptions, not added ad hoc, the panel and accent colours, the one attention colour, and the canvas size and display scale for each asset class. State a tie-breaker: when a style rule makes something harder to read or identify, readability wins. Build and check a panel, a button in every state and a bar first, then everything else.
**Why:** "Warm, chunky, friendly" cannot be checked against an asset, so it drifts with every new screen, artist or generation pass. Three sizes of the same background end up in circulation because nobody wrote the number down. The panel, button and bar together exercise the palette, shape language, weight ramp and state set. A wrong decision shows on asset three instead of asset sixty.
**Check:** Find the written style values. Every line is a number, a colour value, a direction or a pair of reference images, with no adjective standing alone. Measure three built screens: the radius, outline weight, light direction and text sizes all come from that list. The tie-breaker is written down.
**Wrong → Right:** "Style: cosy and soft", with radii of 8, 12 and 20 px across screens and five text sizes → "Radius 12 px, outline 3 px in the hue's dark tone, light from top-left, text 14/18/28 px at 600/800 weight, attention colour #FFC83D on one element per screen; readability beats style".
**Source:** https://blog.makko.ai/game-art-bible-template/ ; https://blog.makko.ai/2d-game-ui-kit-checklist/

## §20 Commit to one geometric shape grammar across every screen, not default rounded web boxes
**Rule:** Declare one intentional **silhouette shape grammar** for the game's UI family—such as chamfered hexagons and opposing angled trapezoids (sci-fi/comic), beveled timber frames (fantasy), chunky outlined enamel capsules (arcade), or crisp tactical brackets—and carry it consistently across avatars, primary CTAs, corner action bars, location shields and badges instead of defaulting every control to uniform `8 px` rounded app rectangles.
**Why:** Generic uniform rounded rectangles are the strongest visual tell of an unstyled web template; one shared geometric silhouette unifies HUD, lobby, shop and modals into an unmistakable game identity even in greyscale.
**Check:** Inspect avatars, primary CTA, secondary corner buttons and badges across three screens: they share one coherent silhouette family rather than generic flat rounded boxes.
**Wrong → Right:** Circular avatars, generic rounded-rectangle Play buttons and flat pill tabs copied from a web framework → chamfered hexagonal avatars, hexagonal primary CTAs, opposing inward-angled Retreat/End-Turn corner buttons and hexagonal shields sharing one unified silhouette language.
**Source:** https://www.tiffanysmart.com/work/marvel-snap ; https://www.gameuidatabase.com

## §21 Encode core stats by distinct shape+colour, show live advantage with directional glow, and desaturate unowned items
**Rule:** Pair recurring high-frequency stats with **distinct silhouettes as well as distinct colours** (for example circular Cost badge vs hexagonal Power badge) so players never confuse them under motion or colour-vision deficiency; communicate live spatial advantage (such as winning a lane or holding an objective) through **directional glow and value brightness** on the winning side rather than extra text badges; and drop locked or unowned entries in dense collection grids into low-value monochrome silhouettes so owned items pop immediately by luminance.
**Why:** Shape+colour encoding stays readable in peripheral vision and colourblindness, directional glow communicates board state in under 200 ms with zero text clutter, and value desaturation separates owned from locked inventory cleanly even in greyscale.
**Check:** View cards, active play zones and collection grids in greyscale and deuteranopia simulation: primary stats remain distinguishable by shape, the winning side reads immediately without extra banners, and owned vs unowned grid entries separate cleanly by value alone.
**Wrong → Right:** Two identical round pills for Cost and Power, a `"WINNING!"` text sticker cluttering every lane, and bright full-colour locked cards stamped with `"LOCKED"` banners → blue circle Cost vs orange hexagon Power, winning lane border glowing bright gold toward the leader, and unowned cards recessed into dark monochrome silhouettes.
**Source:** https://www.tiffanysmart.com/work/marvel-snap ; https://www.deconstructoroffun.com/blog/2023/5/23/marvel-snap-the-definitive-deconstruction

## §22 Ground playfields on low-chroma checkerboard trays, separate tools from utility by shape, and use 3-state consumable badges
**Rule:** Keep dense puzzle or tactical board backgrounds in **two subtle low-saturation checkerboard values** so high-chroma pieces pop cleanly, giving every interactive piece family a **distinct geometric silhouette** (round fruit, pentagonal crest, vertical book, flared flask) that survives greyscale and red-green colour-vision collapse; crown compact top HUD wells with overlapping header tabs and a **frame-break reactive character crest** where personality matters; and separate **gameplay tool buttons** from **utility controls** by both shape and colour while encoding consumable tool states with three actionable micro-badges — a full-width **`Free`** ribbon, a corner stock **count** pill, or a bright **`+` top-up** pill when empty (never leaving empty boosters looking broken or disabled).
**Why:** Low-chroma neutral boards eliminate figure-ground fatigue, silhouette-distinct pieces stay 100% playable under deuteranopia, shape-separated utility gears prevent accidental pause taps in the thumb zone, and 3-state badges turn empty boosters into clear next actions.
**Check:** Inspect the playfield under greyscale and deuteranopia simulation and check the bottom action tray: every piece family stays distinct by outline alone, board background never competes with pieces, tools differ from utility controls in shape and colour, and empty boosters display an active `+` top-up badge (`[look]`).
**Wrong → Right:** Four identically shaped coloured gems on a busy dark gradient beside five identical grey square buttons where empty boosters are dimmed out → low-chroma lilac checkerboard tray, four silhouette-distinct pieces, four glossy square-rounded green boosters (`Free` / red `8` / green `+`) paired with one circular purple utility gear.
**Source:** https://www.artstation.com/artwork/6L01Vn ; https://www.theexperimentation.group/our-work/field-notes

## §23 Show inline `+Delta` upgrade previews with a `TRY` sandbox, magazine-grid mode tiles, and horizontal landscape passes
**Rule:** On character and gear upgrade screens, display exact **inline green `+Delta` stat gains** (such as `HEALTH 6240 +480 ⬆`) directly beside current values *before* the player taps `UPGRADE`, paired with a live **`TRY`** sandbox button next to `SELECT` so players can test-drive characters or skins before spending currency; organize multi-mode event selectors as an **asymmetric magazine grid** (full-height featured mode tiles beside 2-row colour-coded compact mode cards topped with dark rotation countdown strips and `(i)` rule icons); and on landscape Season Passes, pin a **left Season Hero card** beside a **horizontal dual-track timeline** (Premium top row, numbered milestone spine with current-tier pointer in the center, Free bottom row).
**Why:** Inline deltas eliminate blind upgrade anxiety, `TRY` buttons boost conversion through hands-on feel, asymmetric colour-coded mode grids communicate rotation urgency and hierarchy faster than text lists, and horizontal dual-track passes match wide landscape ergonomics naturally.
**Check:** Inspect character upgrade, mode selector and landscape pass screens: upgrade gains preview inline before spending, a test-drive option sits cleanly beside select, mode tiles differentiate featured vs. secondary events by both scale and colour with visible timers, and landscape passes scroll smoothly along one horizontal axis (`[look]`).
**Wrong → Right:** A blind `"Upgrade Lv 4 -> 5"` button with hidden stat numbers, a plain text list of 6 game modes and a cramped vertical pass on a landscape phone → inline green `+480` stat previews + `TRY` CTA, asymmetric colour-coded mode grid with countdown strips, and a horizontal dual-track pass pinned beside the Season Hero.
**Source:** https://www.deconstructoroffun.com/blog/2024/2/11/brawl-stars-to-the-moon ; https://www.deconstructoroffun.com/blog/2024/9/30/4-x-reasons-why-squad-busters-suffers-while-brawl-stars-soars

## §24 Derive an atomic geometric motif across screens, curve large rosters to the edge, and frame-break storefront heroes
**Rule:** Extract **one reusable atomic shape motif** from the game's logo or world (such as an angled `~10°` triangular shard, tuning start) and repeat it as a modular building block across nav indicators, portrait frames, ability tiles, speech wedges and bundle cards; on large character-select rosters (`>= 18` heroes, convention), arrange portraits along a **curved edge-hugging radial arc** (with role filters along the outer rim and live synergy badges on eligible icons) so `>= 65%` of the center 3D entrance stage stays unobstructed; and in cosmetic storefronts, let featured characters **break cleanly above slanted card borders** over high-contrast dark price footers showing struck-through base prices and rarity glyphs.
**Why:** One modular shape motif unifies twenty complex screens at a glance, an edge-hugging arc prevents 30+ hero tiles from swallowing the 3D character showcase, and frame-break store silhouettes elevate cosmetic desire without adding visual clutter.
**Check:** Inspect Hub, Hero Select and Store side by side: all three reuse one unmistakable geometric motif, Hero Select keeps `>= 65%` of the 3D showcase clear with readable synergy badges, and featured store art breaks cleanly above card edges without obscuring prices (`[look]`).
**Wrong → Right:** Covering the bottom 60% of a hero-select screen with a generic flat rectangle of 35 identical boxes and trapping store skins inside cramped square thumbnails → a quarter-circle right-edge hero arc preserving 70% of the 3D stage and slanted frame-break bundle cards anchored by crisp dark price bars.
**Source:** https://interfaceingame.com/games/marvel-rivals/ ; https://www.reddit.com/r/gamedev/comments/1havqyq/how_good_does_marvel_rivals_look_ive_made_some/




