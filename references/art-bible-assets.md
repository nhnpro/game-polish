# From-Scratch UI Art Bible, Component Kit & Game-Art Asset Craft

Practical rules for building a game's visual identity from zero — 60-30-10 value/saturation discipline, paired 3-role typography, Component-Kit-First production, multi-layer game icons, ornamental 9-slice framing, UI shaders/VFX, and asset pipeline cleanup so screens look like a crafted game rather than a flat web form.

## Contents

- §1 Lock a 60-30-10 surface, value and saturation budget before picking accent colours
- §2 Pair a 3-role game typography matrix (Display, Body, Tabular Numeric)
- §3 Build and verify the 8-part Reusable Component Kit before assembling Screen #1
- §4 Craft multi-layer illustrated game icons and emblems, never flat 1 px wireframes
- §5 Frame major panels with ornamental 9-slice silhouettes and subtle surface texture
- §6 Layer restrained procedural UI shaders and micro-VFX on signature beats
- §7 Enforce strict asset-pipeline hygiene on generated or commissioned UI sprites

## §1 Lock a 60-30-10 surface, value and saturation budget before picking accent colours

**Rule:** Structure every game palette on a disciplined **60-30-10 visual budget** (convention): **60%** low-saturation, recessed background/canvas tones so gameplay and characters dominate; **30%** structured mid-value containers and chrome with clear surface separation; and **10%** high-chroma focal accents reserved strictly for the primary CTA, earned rewards, and active urgent alerts—all pre-verified for WCAG/APCA contrast and Machado CVD separability.

**Why:** Splashing high-saturation gradients across backgrounds, borders and every secondary panel leaves nowhere for the eye to rest and makes the Hero and primary CTA vanish into visual noise.

**Check:** Export or inspect the palette tokens (`scripts/check_contrast.py` and `scripts/check_visual_a11y.py --tokens`): backdrop/surface chroma stays restrained while the single CTA hue and semantic roles pop clearly (`[value]`).

**Wrong → Right:** Neon cyan borders, glowing magenta cards and bright purple backgrounds competing at 100% saturation → dark low-chroma piano-glass backdrop (60%), steel-slate containers (30%), and one glowing violet/amber primary CTA + semantic status accents (10%).

**Source:** https://uipeeps.com/resources/game-ui-style-guide-template ; https://www.wayline.io/blog/mastering-art-direction-video-games-tutorial

## §2 Pair a 3-role game typography matrix (Display, Body, Tabular Numeric)

**Rule:** Define exactly **three font roles** in the Art Bible before styling screens: (1) an expressive **Display** face (comic italic, carved serif, chunky arcade or geometric stencil) reserved for screen titles, victory banners and major CTAs; (2) a crisp, high-x-height **Body** sans-serif (`>= 12–14 px`) for descriptions, tooltips and settings; and (3) a heavy **Tabular Numeric** treatment (`tabular-nums`, crisp dark outline or high-contrast backing) for HP, damage, timers and currencies.

**Why:** Using one generic system sans everywhere makes a game look like enterprise software, while setting 3-line tooltips in an ornate display font destroys legibility on phones.

**Check:** Inspect the Art Bible and rendered screens: display headings carry game personality, body copy stays effortless to scan at small sizes, and every live counter holds fixed digit widths (`[look]`).

**Wrong → Right:** Setting every title, damage number and paragraph in plain default sans-serif (or setting dense descriptions in a cramped decorative font) → bold italic comic Display titles + clean readable Body sans + outlined tabular numbers.

**Source:** https://uipeeps.com/resources/game-ui-style-guide-template ; https://practicaltypography.com/summary-of-key-rules.html

## §3 Build and verify the 8-part Reusable Component Kit before assembling Screen #1

**Rule:** Before skinning individual screens, author one shared **Component Kit** (prefabs/templates) covering the eight recurring building blocks with every interactive state (`rest`, `hover`, `pressed`, `focused`, `selected`, `disabled`, `loading`): **Buttons** (Primary / Secondary / Destructive / Icon), **9-Slice Panels** (Base / Elevated / Recessed Well / Modal), **Tabs**, **Progress & HP Bars**, **Currency Pills**, **Item / Card Slots**, **Notification Badges**, and **Tooltips**.

**Why:** Styling screens ad-hoc causes button heights, corner chamfers, shadows and focus rings to drift from Lobby to Shop to Settings, multiplying maintenance work and making the game look stitched together by strangers.

**Check:** Inspect the component library or token definitions: every screen composes from the same shared component definitions with zero one-off conflicting button or panel styles (`[value]`).

**Wrong → Right:** Hand-coding different button heights, bevels and focus outlines separately on Lobby, Shop and Pause → composing all three screens from one shared 8-part Component Kit backed by DTCG tokens.

**Source:** https://uipeeps.com/resources/game-ui-style-guide-template ; https://blog.makko.ai/2d-game-ui-kit-checklist/

## §4 Craft multi-layer illustrated game icons and emblems, never flat 1 px wireframes

**Rule:** Draw gameplay-facing icons (currencies, weapons, skills, chests, badges, status emblems) as **layered game art** — a crisp dark outer silhouette contour (`2–3 px`, tuning start), subtle inner highlight stroke, 2–3 stop material gradient fill, directional specular glint matching the scene light, and grounded drop shadow — reserving minimal monochrome glyphs strictly for low-tier utility controls (close cross, gear, volume, back arrow).

**Why:** Thin 1 px monochrome vector outlines feel clinical and invisible against rich game art; bold outlined, shaded emblems read instantly at 24–48 px on mobile screens and immediately signal "real game".

**Check:** Compare gameplay item/skill/currency icons against utility icons across Lobby, HUD and Cards: gameplay emblems have strong silhouettes, multi-tone depth and crisp dark contours (`[look]`).

**Wrong → Right:** Using thin grey stroke-only wireframe icons inside shiny skill cards and currency pills → chunky multi-colour illustrated emblems with dark outer strokes and top-left highlights.

**Source:** https://www.behance.net/gallery/255154601/Spinner-Evolution-Game-UI-Component-System ; https://blog.makko.ai/2d-game-ui-kit-checklist/

## §5 Frame major panels with ornamental 9-slice silhouettes and subtle surface texture

**Rule:** Give primary containers, dialogs and banners tactile world presence through **9-slice framing** — intentional corner chamfers or brackets, a crisp inner top rim, a darker hue-tinted bottom bevel lip, and subtle low-contrast surface texture (such as paper grain, brushed alloy or comic halftone dots at `<= 15%` opacity, tuning start) — keeping fixed slice margins wide enough to protect corners from stretching across aspect ratios.

**Why:** Plain single-colour boxes with `1 px` borders immediately betray a hastily coded app prototype; subtle texture and proper 9-slice corner craft ground every menu inside the game's physical world without hurting text contrast.

**Check:** Resize panels from narrow portrait (`320 px`) to desktop (`1440 px`): corners stay razor-sharp with zero distortion, textures stay subordinate to text legibility, and every panel shares one light angle (`[look]`).

**Wrong → Right:** Flat `#1e293b` rectangles with `1 px` grey strokes stretched across every screen → chamfered 9-slice alloy frames with top rim highlight, recessed inner wells and subtle comic halftone depth.

**Source:** https://docs.unity3d.com/Manual/sprite/9-slice/9-slicing.html ; https://www.tiffanysmart.com/work/marvel-snap

## §6 Layer restrained procedural UI shaders and micro-VFX on signature beats

**Rule:** Enhance high-value UI elements — primary Play/Claim CTAs, rarity/upgrade reveals, active energy/XP fills and victory banners — with lightweight, world-matched **UI micro-VFX** (diagonal specular sheen sweep, animated liquid/energy fill edge, radial victory starburst, holographic card foil shift, or crisp claim ring burst) driven by GPU-friendly compositor/shader parameters and cleanly paused under reduced motion.

**Why:** Restraint on routine chrome paired with lush material shaders on hero moments creates AAA polish at tiny asset size without bloating texture memory.

**Check:** Trigger CTA idle, bar fill, card upgrade and victory states: hero VFX run smoothly without frame drops or layout shifts (`CLS <= 0.05`) and respect reduced motion (`[look]`).

**Wrong → Right:** Completely static flat bars and silent victory text (or noisy particles firing on every minor hover) → calm menus with a periodic CTA sheen, living energy bar shimmer and an explosive victory starburst.

**Source:** https://www.madvfx.com/blogs/vfx-art-style-guide ; https://www.tiffanysmart.com/work/marvel-snap

## §7 Enforce strict asset-pipeline hygiene on generated or commissioned UI sprites

**Rule:** Whenever integrating externally painted or AI-generated UI assets (icons, portraits, card frames, badges), enforce a clean ingestion gate before shipping: **clean alpha transparency** with zero white/grey edge fringe halos, **consistent light direction** (convention: top-left), **matched outline thickness** within each icon family, proper **resolution / atlas packing** with bleed padding, and zero unedited garbled text or artifacts.

**Why:** Mixing assets with clashing light angles, jagged alpha fringes, or uneven stroke weights shatters visual cohesion faster than simple clean vector art ever would.

**Check:** Inspect every imported sprite over both dark and light test backgrounds at `1×` and `2×` zoom: zero edge fringes, consistent lighting and stroke weights, and crisp legibility at final rendered size (`[look]`).

**Wrong → Right:** Dropping raw rectangular AI-generated icons with mismatched lighting and fuzzy white cutout edges straight into dark game slots → cleaned transparent sprites matching top-left light, unified stroke weight and crisp 1 px inner frame separation.

**Source:** https://www.ixiegaming.com/blog/high-performance-game-art-pipelines-from-style-guide-to-engine-ready/ ; https://blog.makko.ai/2d-game-ui-kit-checklist/
