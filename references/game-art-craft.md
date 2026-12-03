# Game Art Direction, Materiality & Painted UI Craft

Engine-agnostic game art principles that separate hand-crafted shipped games (*Hearthstone*, *Gwent*, *Slay the Spire*, *Balatro*, *Darkest Dungeon*, *AFK Journey*) from sterile, AI-feeling web dashboards dressed in dark gradients and geometric clipart.

## Contents

- §1 Full-bleed living world canvas (kill the boxed Hero)
- §2 Big-Medium-Small (BMS) & 70/30 area of rest
- §3 Real painted game art over geometric vector clipart
- §4 Curated surface patina and micro-texture (break digital sterility)
- §5 Two-temperature lighting, rim separation and cast contact shadows
- §6 Sculpted diegetic framing (filigree, rivets, ribbons and wax seals)
- §7 Frame-breaking depth and silhouette heartbeat
- §8 Physical card-hand craft (arced fanning, top-left mana and full art windows)
- §9 Full-body armory paper-doll and illuminated collection framing
- §10 Unified style anchor and cross-asset cohesion pass
- §11 Home-screen vertical balance and bottom-stack discipline
- §12 Natural sculpted geometry, true Z-depth, single focus and diegetic creativity
- §13 De-Webification pass: destroy SaaS controls, pill-badge spam and persistent navbar sandwiches
- §14 Art-first cards, theatrical world continuity and visual state over engineer telemetry
- §15 Mandatory frame-breaking silhouettes and sculpted 9-slice architectural carpentry

## §1 Full-bleed living world canvas (kill the boxed Hero)

**Rule:** On Home hubs, Hero stages, and Battle arenas, the painted environment and Hero art bleed edge-to-edge across the full viewport behind floating UI chrome; never trap the Hero character or combat arena inside a bordered rounded-rectangle web card surrounded by empty margin.

**Why:** Wrapping the Hero inside a `1 px` bordered container with padding immediately signals "SaaS web dashboard" instead of a living game world. Full-bleed atmospheric backdrops with subtle edge vignettes draw the player into the setting while lower-detail shadowed floor/sky regions act as natural resting space behind floating chrome.

**Check:** Inspect the full-screen render at 390×844 and 1440×900: confirm the world scene reaches all four viewport edges and UI bars/buttons float cleanly over gradient scrims or sculpted pedestals rather than enclosing the Hero in a box.

**Wrong → Right:** A small vector knight centered inside a dark-brown rounded rectangle with a `1.5 px` border → a full-bleed torchlit gothic keep painting filling 100% of the screen, with Sir Aldric framed naturally under cathedral arches and sculpted gold/iron controls floating over the shadowed stone floor.

**Source:** Game Developer (*6 Game UI You Should Study*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; Pixune (*Game Art Design: 12 Principles*): https://pixune.com/blog/principles-of-game-art-design/

---

## §2 Big-Medium-Small (BMS) & 70/30 area of rest

**Rule:** Organize shapes, ornament density, and value masses using Big-Medium-Small proportions (`~60–70%` low-detail resting area, `~20–30%` medium framing forms, `~10%` high-contrast focal detail, tuning start) so the eye lands immediately on the Hero portrait, active card art, or Primary CTA without visual fatigue.

**Why:** Equal-sized boxes, equal border weights, and uniform texture density flatten visual hierarchy and cause immediate "AI-generated template" fatigue. Resting areas (shadowed stone, atmospheric fog, calm vellum wells) make high-detail focal bullseyes feel dramatic and hand-authored.

**Check:** Run the 8 px squint blur and inspect detail density: confirm ~65–70% of the viewport reads as calm resting space while sharpest contrast and finest ornament concentrate solely on the Hero face/weapon, Primary CTA, and active interactive targets.

**Wrong → Right:** Every panel, stat chip, slot, and nav tab outlined with identical medium-contrast borders across the entire screen → calm darkened environment and muted frame fields contrasting against a crisp, warm-lit Hero portrait, gilded Primary CTA, and richly painted card faces.

**Source:** ArtStation (*Design Principles in Concept Art and Design — BMS & 70/30 Rule*): https://www.artstation.com/linodriegheart/blog/9AmX/design-principles-in-concept-art-and-design; Pixune (*Attention to Detail & Areas of Rest*): https://pixune.com/blog/principles-of-game-art-design/

---

## §3 Real painted game art over geometric vector clipart

**Rule:** Never draw complex game characters, bosses, environments, card illustrations, or hero equipment portraits using primitive geometric vector shapes (stacked rectangles, triangles, and flat circles); author, paint, or generate cohesive illustrated art assets with real form, shading, brushwork, and cleaned edges.

**Why:** A 6-path geometric "knight" or "boss" floating in a flat gradient instantly shatters immersion and exposes a prototype as machine-generated code art. Players judge a game's craft in under one second by the quality and cohesion of its character, card, and world illustrations.

**Check:** Inspect every character, boss, environment backdrop, card art window, and equipment emblem at 100% and 200% zoom: confirm genuine illustrated/painted lighting, anatomy/material form, and zero primitive clipart stand-ins.

**Wrong → Right:** A grey helmet rectangle + red trapezoid cloak drawn with 8 inline vector paths → a painterly dark-fantasy oil/gouache illustration of an armored knight with weathered steel reflections, flowing crimson mantle folds, and torchlit gothic depth.

**Source:** ArtStation (*Balatro vs. Slay the Spire / Gwent / Hearthstone Card Art Breakdown*): https://www.artstation.com/blogs/retrostyle-games1/PQMKA/balatro-game-art-style-a-complete-visual-breakdown; Innovecs (*Character Concept Art That Players Never Forget*): https://www.innovecsgames.com/blog/character-concept-for-your-game/

---

## §4 Curated surface patina and micro-texture (break digital sterility)

**Rule:** Layer restrained, source-studied material patina (aged parchment fibers, forged iron grain, carved stone noise, faint halftone/print wear at `~4–12%` opacity, tuning start) onto UI plaques, card bodies, and banners so surfaces read as physical objects from the game's world rather than smooth digital plastic.

**Why:** Perfectly smooth mathematical gradients and flat solid fills are the single strongest subconscious cue of sterile web/AI UI. Subtle, deliberate material imperfections signal craft, period, and physical weight without harming text legibility when kept low-contrast behind copy.

**Check:** Inspect panel surfaces and card frames at 100% scale: verify visible tactile grain/patina on metal, stone, wood, or vellum surfaces while confirming body text contrast stays ≥ 4.5:1 (APCA |Lc| ≥ 60).

**Wrong → Right:** Flat smooth `linear-gradient(#29221c, #1e1915)` boxes → forged dark-iron plaques overlaid with subtle brushed-metal grain, warm hammered-brass edge highlights, and aged vellum texture inside card description wells.

**Source:** ArtStation (*Lo-Fi Texture & Curated Imperfection in Game Art*): https://www.artstation.com/blogs/retrostyle-games1/PQMKA/balatro-game-art-style-a-complete-visual-breakdown; 80 Level (*2D Material Chips, Cracks & Patina Pass*): https://80.lv/articles/sculpting-nature-inspired-bas-reliefs-on-a-stone-wall-in-a-moody-ancient-forest-environment

---

## §5 Two-temperature lighting, rim separation and cast contact shadows

**Rule:** Anchor scenes and UI panels with two-temperature lighting (such as warm amber/gold key light from upper-left paired with cool slate/indigo ambient shadow fill), crisp rim separation on focal characters, and soft grounded contact shadows beneath standing figures, cards, and modals.

**Why:** Monotone single-hue shading looks muddy and flat. Warm-vs-cool light contrast separates silhouettes effortlessly in both full colour and greyscale, while grounded contact shadows anchor characters and floating UI physically to the world instead of letting them look pasted on.

**Check:** Inspect characters, cards, and primary buttons: verify consistent directional key light, warm/cool hue shift between highlights and shadows, and dark occluded contact shadows directly beneath feet, card edges, and modal frames.

**Wrong → Right:** Uniform brown-on-brown shading with no shadow beneath combatants → warm torchlight amber rim highlights on the knight's left pauldrons, cool moonlit indigo shadows on the right, and deep contact shadows grounding both fighters to the stone bridge.

**Source:** Pixune (*Game Art Design: 12 Principles*): https://pixune.com/blog/principles-of-game-art-design/; ArtStation (*Color, Warm-Tinted Darks & Vignette Depth*): https://www.artstation.com/blogs/retrostyle-games1/PQMKA/balatro-game-art-style-a-complete-visual-breakdown

---

## §6 Sculpted diegetic framing (filigree, rivets, ribbons and wax seals)

**Rule:** Replace plain rounded-rectangle borders on major UI containers, headers, and badges with sculpted, genre-authentic framing—corner filigree brackets, hammered rivets, notched iron shields, heraldic ribbon tails, and wax-seal medallions—while keeping interior reading wells uncluttered and high-contrast.

**Why:** Plain uniform borders make medieval, sci-fi, and fantasy UIs look indistinguishable from web apps. Placing decorative craft strictly on outer corners, seams, and crest anchors delivers unmistakable game identity while preserving clean, fast-scanning interiors.

**Check:** Inspect top bars, modal dialogs, primary CTAs, and card frames: confirm bespoke sculpted corner details/medallions on primary chrome and uncluttered high-contrast interiors behind every text line.

**Wrong → Right:** Generic `12 px` rounded rectangle modals and pill tags → chamfered iron-and-brass plaques with corner rivets, subtle filigree crest toppers, pointed heraldic banner ribbons, and embossed wax-seal stat medallions.

**Source:** Game Developer (*6 Game UI You Should Study — Framing Ornament vs. Clean Interiors*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; Aalto University (*Visual Design of the UI as a Narrative Tool in Video Games*): https://aaltodoc.aalto.fi/bitstreams/8d4e206c-198c-46dc-b78c-195a788e659c/download

---

## §7 Frame-breaking depth and silhouette heartbeat

**Rule:** Break sterile rectangular alignment deliberately at key focal points—letting the Hero's crown/weapon overlap backdrop arches, active bottom-dock emblems rise above the dock rim, card art or badges straddle frame borders, and primary CTAs carry an expressive silhouette "heartbeat" (notched or crested edges).

**Why:** Endless parallel straight lines and flush-cropped rectangles read as mechanical and lifeless. Controlled frame-breaks create immediate multi-plane depth and draw the player's eye cleanly to the active tab, focal Hero, or playable card.

**Check:** Verify that at least the Hero focal subject, active navigation item, and primary card/badge medallions feature intentional silhouette overlap without obscuring any readable text or intersecting neighbouring hit targets.

**Wrong → Right:** Flush flat bottom-dock buttons inside a straight bar and cropped square thumbnails → active dock crest rising slightly above the forged stone rim with a subtle warm glow, and card mana/power seals straddling sculpted metallic card corners.

**Source:** ArtStation (*Silhouette Heartbeat & Overlap Depth*): https://www.artstation.com/linodriegheart/blog/9AmX/design-principles-in-concept-art-and-design; Innovecs (*Silhouette Readability at Any Size*): https://www.innovecsgames.com/blog/character-concept-for-your-game/

---

## §8 Physical card-hand craft (arced fanning, top-left mana and full art windows)

**Rule:** Render playable battle cards as physical, collectible objects arranged in a gentle overlapping arced fan (`±6°–14°` spread, lifting straight upright on hover/focus, tuning start) with **top-left cost medallions** readable while fanned, rich painted artwork occupying `>= 45–55%` (tuning start) of card height, distinct type frames, and dark or parchment-separated text wells.

**Why:** Flattening battle cards into a rigid 2×2 grid of square web buttons destroys the tactile magic of holding a physical hand of cards. Players immediately recognize card games by the silhouette of fanned cards, prominent painted artwork, and scannable top-left costs.

**Check:** Inspect the Battle HUD at portrait (390×844) and landscape (1440×900): verify cards fan cleanly with readable top-left costs, lift smoothly without hiding neighbouring tap targets on selection, and feature real painted artwork rather than tiny icons.

**Wrong → Right:** A flat 2×2 grid of rounded buttons containing a 20 px icon and one line of grey text → an overlapping arced fan of sculpted parchment-and-iron cards with full painted battle art, embossed top-left Cobalt Mana wax seals, distinct crimson/blue metallic frames, and crisp lift-on-focus selection.

**Source:** ArtStation (*Balatro / Hearthstone / Gwent Physical Card Craft*): https://www.artstation.com/blogs/retrostyle-games1/PQMKA/balatro-game-art-style-a-complete-visual-breakdown; Mark Rosewater / MTG Card Frame Readability Critique (*Top-Left Mana While Fanned*): https://www.reddit.com/r/magicTCG/comments/2u4ouo/after_reading_about_how_maro_would_change_the/

---

## §9 Full-body armory paper-doll and illuminated collection framing

**Rule:** Stage Hero Equipment around a full-body painted character standing inside an atmospheric in-world armory or keep—floating ornate metallic gear sockets directly left and right of the hero without trapping the hero in an inner rectangle—and present Inventory/Grimoire items as richly illustrated portraits inside sculpted rarity bezels with desaturated silhouettes for unowned entries.

**Why:** Putting six plain buttons around a tiny box wastes the emotional fantasy of outfitting a warrior and turns RPG progression into a spreadsheet. Grounding the standing Hero in a real armory backdrop with floating sockets and illuminated ledger cards makes every gear swap feel tangible.

**Check:** Inspect Hero Equipment and Inventory screens: confirm zero inner box enclosing the Hero portrait, ornate metallic rarity sockets framing painted item art, clear inline `+Delta` comparisons with directional chevrons, and instant visual separation between owned and unowned items.

**Wrong → Right:** Six grey rounded boxes around a dark bordered rectangle containing a tiny vector helmet → full-bleed torchlit armory featuring Sir Aldric standing tall between six floating forged-iron sockets, anchored above a compact sculpted vellum stat-delta ledger and anvil forge CTA.

**Source:** Game Developer (*6 Game UI You Should Study*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; Innovecs (*Character & Prop Integration*): https://www.innovecsgames.com/blog/character-concept-for-your-game/

---

## §10 Unified style anchor and cross-asset cohesion pass

**Rule:** Define one written **Style Anchor** before creating or generating any art asset—locking medium/brushwork, line weight, camera elevation, key/rim light direction, palette temperature, and atmospheric vignette—and run a final cohesion check across all screens so backdrops, portraits, cards, and equipment icons look painted by one artist for one game.

**Why:** Mixing hyper-detailed realistic paintings with flat geometric vectors, inconsistent light angles, or mismatched saturation levels immediately screams "cobbled-together AI slop." Unified lighting, vignette framing, and material language make even a tight asset set feel like a cohesive shipped production.

**Check:** Place all primary screens (Home, Hero Equipment, Inventory, Battle HUD) side-by-side in a 4-panel review sheet: verify consistent lighting temperature, brushstroke fidelity, metallic frame language, and vignette depth across every panel.

**Wrong → Right:** A realistic painted backdrop paired with flat cartoon vector icons and bright neon web buttons → every backdrop, hero portrait, card artwork, equipment icon, and iron/brass UI frame sharing the same painterly dark-medieval brushwork, warm amber torchlight key, cool indigo shadow fill, and aged patina.

**Source:** Pixune (*Cohesive Art Style & Emotional Tone*): https://pixune.com/blog/principles-of-game-art-design/; Innovecs (*Unified Style Guide & Review Pass*): https://www.innovecsgames.com/blog/character-concept-for-your-game/

---

## §11 Home-screen vertical balance and bottom-stack discipline

**Rule:** On portrait Home screens, stack at most **2 interactive control layers** in the lower thumb zone (one focused Primary Play CTA plus one Bottom Navigation Dock—never insert a third redundant row of secondary navigation buttons between them), limit lower Hero copy to **1–2 concise lines** (keeping RPG stat dumps on Hero/Inventory screens), and anchor chapter/mode crests cleanly in the upper zone so `>= 60–70%` (tuning start) of the full-bleed Hero breathes unobstructed.

**Why:** Piling a banner, title, subtitle, stat pill strip, wall-to-wall Play CTA, duplicate shortcut buttons, and a 4-tab bottom dock into the bottom 45% of a portrait phone crushes the Hero artwork, creates a heavy bottom-anchored "AI dashboard" silhouette, and forces players to parse redundant routes. Balancing top chapter framing against one focused Play CTA lets the painted character own the screen.

**Check:** Inspect the portrait Home render (`390×844`): count interactive control rows below the Hero (`<= 2`: Primary CTA + Dock), verify zero buttons duplicate destinations already in the bottom dock, confirm no multi-stat RPG breakdown sits on the Home stage, and verify vertical mass is balanced between the upper header/chapter anchor and lower Play CTA.

**Wrong → Right:** Seven stacked lower layers (act banner + large heading + subtitle + 4 RPG stat chips + full-width Play CTA + duplicate Armory/Grimoire button row + bottom dock) burying the Hero's lower half → compact top bar + upper chapter crest, 65–70% unobstructed full-body Hero, one focused sculpted Play CTA (with a single short enemy/floor caption), and one bottom dock.

**Source:** Game Developer (*6 Game UI You Should Study — Restrained Framing*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; ArtStation (*BMS & 70/30 Balance in Concept Design*): https://www.artstation.com/linodriegheart/blog/9AmX/design-principles-in-concept-art-and-design

---

## §12 Natural sculpted geometry, true Z-depth, single focus and diegetic creativity

**Rule:** Never force non-rectangular button shapes by clipping borders or shadows with raw polygon masks, never rely on shared gradient/fill definitions hosted inside hidden views (every sculpted frame must carry self-contained fill definitions so dark CTA ink never lands on a transparent surface on secondary tabs or modals), never mix conflicting corner shapes (square tabs inside rounded bars) on navigation rails, mute `>= 80%` (tuning start) of secondary chrome borders so bright luminance concentrates on **one unmistakable focal point per screen**, separate planes with real atmospheric Z-depth (foreground vignette, volumetric rim glow, deep cast shadows), and break generic mobile-app templates with genre-native diegetic forms (hanging pennants, curved armory arcs, bookmark tabs, circular wax-seal End-Turn coins).

**Why:** Chopped-off polygon borders look visibly broken and "forced", cross-view shared gradient references silently disappear when the host screen hides (leaving unreadable dark ink on dark panels), square boxes poking out of rounded tab bars read as layout bugs, and outlining every secondary element in the same bright gold flattens depth so every screen looks identically AI-generated. Real studio game UI uses self-contained intact sculpted vector/9-slice frames, quiet receding secondary chrome, deep atmospheric planes, and inventive world-native silhouettes.

**Check:** Inspect every screen (not just Home) AND every open confirmation modal: confirm zero broken/clipped borders or vanished gradient fills on shaped buttons, readable high-contrast button hierarchy in dialogs (clear neutral Cancel vs. bright sculpted primary confirmation), zero square-vs-rounded collisions inside tab rows, `<= 1` bright focal contrast anchor per screen while secondary edges recede quietly, visible foreground/midground/background depth separation, and genre-native framing instead of a generic app navbar + rounded-box stack.

**Wrong → Right:** A polygon-clipped yellow rectangle button with missing side borders above a square active tab sticking out of a rounded bar and identical bright gold borders on every panel → an intact sculpted gold crest button with continuous metallic rim and drop-shadow, a seamless carved-stone dock with a warm glowing hearth-light active indicator, muted dark-iron secondary edges, hanging heraldic quest pennant, curved armory sockets, and a circular hammered-gold End-Turn medallion.

**Source:** Game Developer (*6 Game UI You Should Study*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; ArtStation (*Design Principles in Concept Art and Design — Silhouette & Focus*): https://www.artstation.com/linodriegheart/blog/9AmX/design-principles-in-concept-art-and-design; Pixune (*Atmospheric Perspective & Visual Hierarchy*): https://pixune.com/blog/principles-of-game-art-design/

---

## §13 De-Webification pass: destroy SaaS controls, pill-badge spam and persistent navbar sandwiches

**Rule:** During the Stage A → Stage B transition, never merely paint dark gradients onto the Stage A greybox wireframe; explicitly **transmute every web-app control into game-world anatomy**: ban rounded pill-badge spam (`<= 4` pill shapes per screen, tuning start — encode rarity and currency via metallic filigree crests, wax seals, glow auras or engraved type), ban unstyled native dropdown menus and generic three-dot overflow circles in primary gameplay/meta screens, ban persistent web-app top header/footer navbars across combat, modal and ritual screens (replace with a minimal bottom key-legend strip and full-bleed theatrical framing), and replace flat pill progress bars with sculpted tapered or notched gauges with metallic end-caps.

**Why:** Even with dark textures and gold text, a screen built out of rounded `Epic` pills, native dropdown boxes, kebab `...` buttons, flat pill health bars and a persistent website header bar is recognized instantly by players as AI-generated web-app UI. Real studio games replace every utilitarian web widget with diegetic hardware belonging to the game's setting.

**Check:** Hide the background illustration and inspect the UI chrome alone: confirm zero unstyled native dropdowns, zero three-dot overflow circles, `<= 4` pill-shaped tags, zero persistent website header bar over modal/combat/altar screens, and sculpted end-caps on primary combat gauges.

**Wrong → Right:** A persistent top navbar (`GAME · LAB | Tabs | 342 Obols pill`), purple `Epic` rounded pills, native rarity dropdown, and flat rounded HP bar → a borderless theatrical sanctum with an engraved Greek pediment header, bare rarity small-caps + medallion glow, tapered 9-slice hammered-bronze HP/boss gauges, and a whisper-quiet bottom key-legend strip.

**Source:** Game Developer (*6 Game UI You Should Study*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; NN/g (*GenUI vs. Vibe*): https://nngroup.com/articles/genui-vs-vibe

---

## §14 Art-first cards, theatrical world continuity and visual state over engineer telemetry

**Rule:** Never populate playable cards, boons, tarot arcana or gear grids with empty dark boxes holding a tiny line icon and robotic status text (`Active`, `Inactive`, `Equipped`, `Fog Locked`, `9 ITEMS`, `4/6`); give every collectible slot rich full-bleed painted art occupying `>= 50%` (tuning start) of its surface, communicate active/dormant/locked state **visually** (illuminated border aura and full colour vs. darkened desaturated stone), and preserve atmospheric world continuity (dimmed live arena, engraved stone altar or torchlit vault) behind every meta, inventory and choice screen instead of dropping into a flat solid void.

**Why:** Printing `"Active"` / `"Inactive"` in plain sans-serif inside empty bordered rectangles turns fantasy rituals into database tables and immediately broadcasts machine-made mockups. Players read glowing illuminated art vs. dormant desaturated stone in under 100 ms with zero text clutter, and seeing the dimmed live world behind choice plaques keeps immersion unbroken.

**Check:** Inspect every card grid, boon modal and inventory screen: confirm zero robotic status captions (`Active`, `Inactive`, `Equipped`, `9 ITEMS`) where visual illumination/desaturation already conveys state, verify `>= 50%` painted illustration coverage on card/item tiles, and confirm atmospheric world depth behind every overlay screen.

**Wrong → Right:** Nine dark empty rounded rectangles each showing a 16 px monochrome moon/cup icon and `"Active"` / `"Fog Locked"` labels on a flat dark slate background → nine full-bleed hand-inked tarot paintings where active cards glow with emerald foil and dormant cards rest desaturated over a faint engraved celestial astrolabe stone floor.

**Source:** ArtStation (*Balatro / Hearthstone / Gwent Physical Card Craft*): https://www.artstation.com/blogs/retrostyle-games1/PQMKA/balatro-game-art-style-a-complete-visual-breakdown; Pixune (*Atmospheric Perspective & Visual Hierarchy*): https://pixune.com/blog/principles-of-game-art-design/

---

## §15 Mandatory frame-breaking silhouettes and sculpted 9-slice architectural carpentry

**Rule:** Replace plain thin-bordered rounded rectangles on primary plaques, modals, CTAs and icon frames with **real sculpted 9-slice architectural frames** (chamfered/stepped metallic moldings, corner studs/finials, beveled diamond or octagonal medallions, and tapered ornamental dividers—bakeable with `scripts/bake_ui_textures.py --chrome`), and stage at least one deliberate **container-breaking Z-pop silhouette** on every major choice, altar, hero or shop screen (speaker portrait overlapping a modal column, selected card pop-scaling `1.15×–1.45×` over neighbouring grid cells, or ornamental crest wings breaking cleanly outside a focal plaque) without ever occluding readable text or neighbouring click targets.

**Why:** Keeping every single portrait, icon, card and ornament politely caged inside flush `1 px` rectangular boxes creates sterile spreadsheet rigidity that screams "AI template." Real AAA game UI uses architectural 9-slice relief frames paired with bold foreground silhouette overlaps to create unmistakable theatrical depth.

**Check:** Inspect full-resolution renders of every major screen: verify primary panels/CTAs/medallions use true sculpted 9-slice or layered metallic frames (never bare `1 px` uniform rounded borders), confirm intentional container-breaking overlap on focal subjects/selected cards, and verify zero text or interactive hit-target occlusion from the overlap.

**Wrong → Right:** A speakerless 1 px rounded box holding flat icon rows and a rigid non-overlapping card grid → a full-scale hand-inked hero portrait whose radiant starburst breaks cleanly across the carved 9-slice Greek pediment column beside diamond metallic medallions, and a selected tarot card pop-scaling over its neighbours beside sculpted amethyst wings.

**Source:** Game Developer (*6 Game UI You Should Study — Framing Ornament vs. Clean Interiors*): https://www.gamedeveloper.com/design/6-game-ui-you-should-study; ArtStation (*Silhouette Heartbeat & Overlap Depth*): https://www.artstation.com/linodriegheart/blog/9AmX/design-principles-in-concept-art-and-design



