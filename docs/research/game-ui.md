# Game-specific UI/UX craft rules (research slice: game UI, not general web UI)

Researched 2026-11-26. 118 rules (104 full rules in sections 1 to 7, plus a 14-item rejection checklist in section 8). Format per rule: **Rule** / Why / Check / AI failure / Source.

## Evidence tags (read this first)

- **[V]** verified: I fetched the page this session and the claim is on it.
- **[S]** search-snippet: the claim appeared in a search-result summary of that URL; I did not read the page itself.
- **[U]** unverified: working-practitioner convention or recalled from a book/talk I could not fetch. Treat as a strong default, not a cited fact.

Sources I tried and could not read: Medium/bootcamp articles (403), pocketgamer.biz (403), darkpattern.games (403), Android TV layout page (404), Game UI Database and Interface In Game (image references, nothing citable as text), GDC Vault talks (video only), Hodent "The Gamer's Brain" and Swink "Game Feel" (books; recalled, tagged [U]). Console first-party certification documents (Sony TRC, Nintendo lotcheck, Xbox XR) are under NDA; anything about them is [U].

Core verified sources (abbreviations used below):

- XAG 101 text: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/101
- XAG 102 contrast: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102
- XAG 103 extra channels: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/103
- XAG 104 subtitles: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104
- XAG 112 UI navigation: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/112
- XAG 114 UI context: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/114
- XAG 117 motion: https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117
- Steam Deck: https://partner.steamgames.com/doc/steamdeck/compat
- MS TV: https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv (archived UWP page)
- Apple HIG games: https://developer.apple.com/design/human-interface-guidelines/designing-for-games
- Apple review: https://developer.apple.com/app-store/review/guidelines/
- GAG basic: https://gameaccessibilityguidelines.com/basic/
- Beyond the HUD (Fagerholt & Lorentzon 2009): https://publications.lib.chalmers.se/records/fulltext/111921.pdf
- Stonehouse: https://gamedeveloper.com/design/user-interface-design-in-video-games
- Tilford (peripheral HUD): https://gamedeveloper.com/design/perceiving-without-looking-designing-huds-for-peripheral-vision
- Unity UI opt: https://unity.com/how-to/unity-ui-optimization-tips
- W3C text size: https://www.w3.org/International/articles/article-text-size/index.en

---

## 1. HUD design

**1.1 Classify every HUD element on the two axes "in the fiction?" and "in the 3D space?" before drawing it.**
- Why: the thesis defines four cells: non-diegetic (overlay, neither), meta (fictional, not spatial; e.g. blood on screen, GTA IV phone), geometric/"spatial" (in 3D space, not fiction; outlines, waypoint beacons), diegetic (both). Each cell suits different information.
- Check: the design doc lists each element with its cell and a one-line reason.
- AI failure: everything is a flat overlay rectangle by default; no decision was made.
- Source: Beyond the HUD [V]; Stonehouse [V].

**1.2 Put spatial information (enemy position, objectives, interactables) in the world; put abstract status (currency, quest text) in overlay.**
- Why: the thesis states geometric elements are "especially suited for conveying environmental information, navigational information, and other information with spatial content".
- Check: no objective is communicated only by a text line when a world marker is possible.
- AI failure: a text list "Objective: go north" with no marker; or a world-space currency counter.
- Source: Beyond the HUD [V].

**1.3 Fall back to non-diegetic overlay whenever diegetic treatment hurts legibility.**
- Why: Stonehouse's advice is to prefer diegetic/spatial for immersion but use non-diegetic when other forms hurt legibility or consistency. Legibility wins.
- Check: any diegetic readout is still readable at gameplay camera distance and in the worst lighting.
- AI failure: "immersive" readout on a tiny in-world prop nobody can read.
- Source: Stonehouse [V].

**1.4 Match HUD density to how competitive the game is.**
- Why: the thesis concludes a game's level of competition should be reflected in the UI; narrative-led games should use the UI to reinforce fiction first, competitive games to deliver information first.
- Check: a competitive game exposes exact numbers; a narrative game hides them until needed.
- AI failure: one generic HUD template (health bar top-left, score top-right) regardless of genre.
- Source: Beyond the HUD [V].

**1.5 Make anything read in peripheral vision big and stark, and encode its value in brightness or fill, not small detail or hue.**
- Why: periphery (beyond about 2 degrees from fixation) handles motion, flashes and light/dark contrast well; it handles fine detail, form and colour poorly.
- Check: blur a screenshot heavily; the bar's state should still be readable.
- AI failure: thin 4 px bars and small numeric readouts in screen corners.
- Source: Tilford [V].

**1.6 Do not use strings of text or multi-digit numbers for values the player must track while looking elsewhere; use a bar or a single large character.**
- Why: text is nearly unreadable peripherally because letters crowd each other; Tilford's example is Smash Bros percentages versus a bar.
- Check: every "glance-while-fighting" value has a non-text representation.
- AI failure: "HP: 73/100" as the only health display.
- Source: Tilford [V].

**1.7 Separate neighbouring HUD elements by shape and spacing, not just colour.**
- Why: clutter and crowding make peripheral objects harder to recognise; Tilford's example is two bars that mirror each other's curve.
- Check: in greyscale, every HUD element is still distinguishable by silhouette and position.
- AI failure: three identical bars stacked, differing only in colour.
- Source: Tilford [V]; XAG 103 [V].

**1.8 Signal state changes with motion or a flash, and calibrate the intensity.**
- Why: motion and flashes capture covert attention; too subtle goes unnoticed, too strong pulls the eyes off the action.
- Check: low-health, ability-ready and objective-update each have a brief, distinct animation that can be disabled or reduced (see 7.9).
- AI failure: values change silently, or everything pulses constantly.
- Source: Tilford [V]; XAG 117 [V].

**1.9 Put persistent status at the screen edges and corners; put moment-critical feedback (hit confirm, reload, interact prompt, damage direction) near the reticle or character.**
- Why: the eye stays on the action; edge elements cost a saccade ("fractions of a second" per Tilford). Hoober's research also finds people look at the centre of the screen.
- Check: nothing the player needs within one second sits in a corner; nothing permanent sits in the centre third.
- AI failure: interact prompt in a bottom corner; permanent panels crowding the centre.
- Source: Tilford [V]; placement split itself is [U] practitioner convention.

**1.10 Every HUD glyph and text must survive the worst gameplay background: add an outline, drop shadow, or backing plate.**
- Why: XAG says contrast over a non-solid background is measured against the lowest-contrasting area. Its examples use white fill plus black outline (Immortals), and a double black-then-white outline that survives both dark and light scenes (For Honor).
- Check: composite the HUD over pure white, pure black, and the busiest in-game frame; text passes 4.5:1 (3:1 for large) in all three.
- AI failure: plain white text straight on the game scene; semi-transparent grey panels with grey text.
- Source: XAG 102 [V]; XAG 101 [V].

**1.11 Offer an optional solid/adjustable-opacity background behind on-screen text (subtitles, chat, objectives).**
- Why: XAG lists this as a primary approach to contrast; subtitles specifically need a background adjustable 0 to 100 percent.
- Check: a setting exists and is previewed live.
- AI failure: no option; or a fixed 20 percent scrim that fails on bright scenes.
- Source: XAG 102 [V]; XAG 104 [V].

**1.12 Fade or hide HUD elements that carry no current information; bring them back on change.**
- Why: screen space and attention are limited; Stonehouse notes spatial/contextual UI preserves immersion. XAG 114 also shows HUD presets (default/light/disabled) with previews.
- Check: full-health, out-of-combat exploration shows a reduced HUD; a HUD preset or opacity option exists.
- AI failure: every element at full opacity for the whole session.
- Source: Stonehouse [V]; XAG 114 [V]; contextual-fade as a rule is [U].

**1.13 Keep all text and interactive HUD inside the safe area; let only backgrounds bleed to the edge.**
- Why: TV guidance: draw only non-essential visuals within 5 percent of the edges (27 epx top/bottom, 48 epx left/right on a 960x540 canvas). Apple: accommodate rounded corners and camera housing and rely on platform safe areas.
- Check: overlay a 5 percent inset (TV) or the device safe-area rect (phone); nothing essential crosses it.
- AI failure: counters hard-anchored at (0,0); notch covering the currency bar.
- Source: MS TV [V]; Apple HIG games [V].

**1.14 On touch, keep critical readouts out from under the thumbs and out of the lower corners where virtual sticks and buttons live.**
- Why: the hand occludes what it touches; one-handed use is anchored in a lower corner (49 percent one-handed, 67 percent of those right thumb in Hoober's observations).
- Check: screenshot with two thumb-sized circles over the control zones; no status element is hidden.
- AI failure: health bar directly above the virtual joystick; tooltip appearing under the finger.
- Source: https://gamedeveloper.com/design/how-to-design-for-thumbs-in-the-era-of-huge-screens [V] for grip data; occlusion rule [U].

**1.15 Limit HUD to information that changes a decision in the next few seconds.**
- Why: Hodent's "minimum workload" pillar and attention limits; every HUD element competes for attention.
- Check: for each element, name the decision it informs; remove any without one.
- AI failure: FPS counter, level, XP, coordinates, three currencies all permanently visible.
- Source: Hodent, The Gamer's Brain [U, recalled]; https://bugnet.io/blog/how-to-design-a-readable-hud [S].

---

## 2. Mobile game UI

**2.1 Size touch targets to at least 44x44 pt (iOS default); never below 28x28 pt.**
- Why: Apple's game guidance gives 44x44 default and 28x28 minimum for iOS/iPadOS. GAG basic: interactive elements large and well spaced on touch screens.
- Check: measure every tappable rect in points, including the close "X".
- AI failure: 24 px close buttons; tiny "i" info icons with no padded hit area.
- Source: Apple HIG games [V]; GAG basic [V].

**2.2 In portrait, put primary and frequent actions in the lower half; reserve the top for read-only status.**
- Why: thumbs do not grow with screens; larger phones add unreachable area at the top.
- Check: the main CTA (Play, Claim, Continue) sits in the bottom third; nothing tapped every session sits in a top corner.
- AI failure: web-style top navbar with the main action top-right.
- Source: thumbs article above [V]; "bottom third CTA" [U] convention.

**2.3 Use a bottom tab bar of about five destinations with the core loop (Home/Battle/Play) in the centre and emphasised.**
- Why: genre convention across Clash Royale-style and match-3 metagames; players transfer the mental model between games.
- Check: 3 to 5 tabs, icons plus labels, current tab clearly raised or enlarged, tab order stable.
- AI failure: hamburger menu or sidebar; seven equal-weight text tabs.
- Source: [U] convention observed across Game UI Database references (https://www.gameuidatabase.com); no text source verified.

**2.4 Show currencies in a persistent top bar as icon + amount + "plus" button, in the same order on every screen.**
- Why: convention; XAG 112 requires repeated components to appear in the same relative order across screens.
- Check: the bar is identical on home, shop and upgrade screens; the plus opens the relevant shop section.
- AI failure: "Coins: 1200" as plain text in different places per screen.
- Source: XAG 112 [V] for consistency; layout convention [U].

**2.5 When the player lacks currency for a purchase, state the shortfall and offer a direct route to get it; do not just show "Not enough".**
- Why: a monetisation critique of South Park: Phone Destroyer notes the game only said the player lacked currency with no route to buy more; purchase intent should be met with an easy path.
- Check: tapping an unaffordable item shows the missing amount and one button to the source.
- AI failure: a dead disabled button with no explanation, or a browser-style alert.
- Source: https://gamedeveloper.com/business/south-park-phone-destroyer-s-missed-monetization-optimization [S].

**2.6 A red dot must always resolve to something claimable or genuinely new, and must clear when the player has seen it.**
- Why: an always-on dot stops signalling anything ("if it's always there, it might as well not be there"); the in-app content has to deliver what the badge promised.
- Check: follow every badge from the tab to the leaf item; each ends at an action; the dot disappears afterwards. No badge points at a store offer that costs money.
- AI failure: static red dots drawn on every tab as decoration.
- Source: https://www.braze.com/resources/articles/beware-red-dot-badging [S]; https://reteno.com/blog/what-are-app-icon-badges-definition-tips-for-mobile-marketing [S].

**2.7 Propagate badges up the hierarchy (item, section, tab) and use a number only when the count matters.**
- Why: the player needs a trail to the source; high counts cause notification fatigue.
- Check: one data-driven badge system, not hand-placed dots.
- AI failure: dot on the tab but nothing marked inside.
- Source: Braze/Reteno above [S]; propagation pattern [U].

**2.8 Queue popups: one modal at a time, ordered by priority, with a cap on how many appear at login.**
- Why: long chains of popups overwhelm players (Electric Square UX designer, PGC talk); stacked modals also break back behaviour.
- Check: trigger daily reward + offer + event news together; they appear sequentially, each dismissible, and offers do not precede rewards.
- AI failure: three overlapping dialogs, each with its own scrim, darkening the screen to black.
- Source: https://www.pocketgamer.biz/pgc-digital-how-to-enhance-the-first-time-user-experience [S, page 403]; queue mechanics [U].

**2.9 Do not ask for ratings, permissions or purchases during onboarding; ask at the moment of need or after a win.**
- Why: Apple: request permissions at the point they are needed; ask for ratings only after players have spent quality time. The PGC talk says rating popups in onboarding drive players away.
- Check: first session contains no rating prompt and no permission prompt unrelated to the current action.
- AI failure: notification-permission dialog on first launch before any gameplay.
- Source: Apple HIG games [V]; PGC article [S].

**2.10 Teach by playing: make the tutorial a playable sequence and keep written instructions as reference, not a gate.**
- Why: Apple: integrate onboarding into a playable tutorial; offer any written tutorial as a reference, not a prerequisite. GAG basic: include interactive tutorials; let players progress through text prompts at their own pace.
- Check: the first input happens within seconds; no screen of text must be read before playing; text prompts wait for the player.
- AI failure: a "How to Play" wall of text or five carousel slides before the game.
- Source: Apple HIG games [V]; GAG basic [V].

**2.11 Introduce each mechanic in context, when it first matters, one at a time.**
- Why: Hodent: working memory and attention are limited; learning by doing in context beats front-loaded instruction.
- Check: the tutorial plan maps each mechanic to the level where it first appears.
- AI failure: all controls explained on one overlay at start.
- Source: Hodent [U, recalled]; PGC article [S].

**2.12 For forced tutorial steps: dim everything except the target, point with an animated hand, block other input, and still allow the step to complete by doing the real action.**
- Why: genre convention for casual/midcore FTUE; the spotlight removes ambiguity about what is tappable.
- Check: the hand is anchored to the live widget (not hard-coded coordinates) across aspect ratios; returning players can skip.
- AI failure: an arrow image at fixed pixel coordinates that misses the button on other devices.
- Source: [U] convention.

**2.13 Daily reward screens show the whole cycle, mark today, and make the best day visibly special.**
- Why: Grosso: show the full reward cycle so players can see what is coming; put strong rewards early (days 2 to 5) so resets feel survivable.
- Check: all days visible at once; states claimed / today / future are distinct by more than colour; one tap claims.
- AI failure: a single "Claim daily reward" button with no calendar.
- Source: https://www.gamedeveloper.com/business/the-science-craft-of-designing-daily-rewards-and-why-ftp-games-need-them [V]. The "7-day row with big day 7" layout is [U] convention; the article cites 5-day cycles.

**2.14 Prefer cumulative or forgiving streaks; if a streak resets, say so before it happens.**
- Why: consecutive-day streaks that reset are experienced as punishment; cumulative totals (Puzzle & Dragons) do not reset.
- Check: missed-day behaviour is stated on the screen.
- AI failure: silent reset to day 1.
- Source: Grosso article above [V].

**2.15 Battle pass: horizontal level track with free and premium rows aligned per level, current progress marker, and premium rewards visible but locked with a lock icon.**
- Why: convention since Fortnite; locked state needs a second signifier beyond greying (XAG 103).
- Check: scrolling keeps the row labels pinned; claimable nodes are badged; "Claim all" exists.
- AI failure: a vertical plain list of "Level 3: 100 coins".
- Source: XAG 103 [V] for locked-state rule; layout [U] convention.

**2.16 Level-complete screens lead with the result, then rewards, then one dominant "Next" button; fail screens lead with a retry.**
- Why: one primary action per screen; the player's next intent is almost always continue or retry.
- Check: exactly one visually dominant button; secondary actions (home, share) are smaller; the fail screen never makes a purchase the dominant button.
- AI failure: three equal buttons in a row; "Game Over" text and nothing else.
- Source: [U] convention; ethics part see 2.20.

**2.17 Show energy as current/max with the time to the next unit; show the full-refill time on tap.**
- Why: timers the player cannot see feel arbitrary; a visible countdown lets them plan.
- Check: timer uses tabular digits (4.4), keeps running correctly across app resume, and never shows negative or "00:00" stuck.
- AI failure: "Energy: 3" with no timer.
- Source: [U] convention.

**2.18 Shop: group by purpose, show the price on the button itself, mark best value with a ribbon, and show real currency in the player's locale.**
- Why: the buy button is the price tag in every major F2P shop; ambiguity at purchase time is where regulators look (2.20).
- Check: every purchasable has a price on its button; bonus percentages are computed against a stated baseline; a confirmation step exists for hard-currency spends.
- AI failure: web e-commerce cards with "Add to cart".
- Source: [U] convention.

**2.19 Disclose odds before any randomised purchase, one tap away at most.**
- Why: Apple 3.1.1: apps offering loot boxes "must disclose the odds of receiving each type of item to customers prior to purchase". Google Play has required the same since 2019.
- Check: an odds/info button on the gacha screen itself.
- AI failure: a "Summon x10" button with no odds link.
- Source: Apple review [V]; https://support.google.com/googleplay/android-developer/answer/9858738 [S].

**2.20 Never design a purchase that can fire by accident: require explicit confirmation, keep button positions stable, and do not swap confirm/cancel.**
- Why: the FTC's Epic case: 245 million USD in refunds over interfaces that tricked players into unintended purchases; the order requires explicit consent before charging.
- Check: no single tap from a non-shop screen spends hard currency; purchase buttons do not appear where a "continue" button just was.
- AI failure: "Revive for 50 gems" placed exactly where "Retry" sits on the previous screen.
- Source: https://www.npr.org/2022/12/19/1144119348/fortnite-epic-games-ftc-child-privacy-dark-patterns-deceptive-design [S].

**2.21 Avoid these dark patterns outright: fake countdown timers, hidden or delayed close buttons, shaming decline text, expiring purchased currency, promotional pushes without opt-in.**
- Why: Apple: purchased currencies "may not expire"; interstitials "must not manipulate or trick users into tapping"; push for promotions needs explicit opt-in and an opt-out.
- Check: every offer timer is backed by server data; close button is visible immediately and at least 44 pt; decline copy is neutral.
- AI failure: generated offer popups with "No thanks, I hate saving money" and a timer that restarts each visit.
- Source: Apple review [V]; taxonomy at https://www.darkpattern.games [U, 403].

**2.22 Time-limited starter offers: show them after the player understands the game, not on first launch.**
- Why: Kongregate/Google Play guidance: starter pack within roughly 3 to 5 sessions, available 3 to 5 days. A competing view cites most IAP happening in the first 24 hours. Both say after the player has got to grips.
- Check: no offer popup before the first completed level.
- AI failure: offer modal as the first screen.
- Source: https://android-developers.googleblog.com/2016/08/5-tips-to-help-you-improve-game-as-a-service-monetization.html [S]; https://www.pocketgamer.biz/best-practices-starter-bundles/ [S]. Contested, see end.

---

## 3. Menus

**3.1 Main menu: the action that starts or continues play is first, focused by default, and reachable in one input.**
- Why: GAG basic: allow the game to be started without navigating multiple menu levels.
- Check: pressing confirm on launch (after splash) starts or continues the game.
- AI failure: Play buried among equal-weight items, or default focus on Settings.
- Source: GAG basic [V].

**3.2 Every screen is fully operable with digital input alone (D-pad/arrow keys + confirm + back).**
- Why: XAG 112: "The UI is fully navigable by keyboard and controller digital input alone." Steam Deck: default controller configuration must access all content.
- Check: unplug the mouse; reach and activate every control.
- AI failure: mouse-only menus; sliders that need dragging; no initial focus.
- Source: XAG 112 [V]; Steam Deck [V].

**3.3 Focus movement follows the visual layout: pressing a direction moves to the visually adjacent item.**
- Why: XAG 112: focus order must align with meaning or with the visual flow; if layout changes with scaling, the navigation order must update.
- Check: walk the grid in all four directions; no jumps to non-adjacent items; no focus traps.
- AI failure: tab-order navigation (DOM order) in a 2D grid.
- Source: XAG 112 [V].

**3.4 Linear lists wrap from last to first; 2D grids do not.**
- Why: stated explicitly in XAG 112, with a recommendation to make looping optional.
- Check: test the last item of a vertical list and the edge of a grid.
- AI failure: no wrap anywhere, or wrap in grids that teleports focus.
- Source: XAG 112 [V].

**3.5 One back input, one meaning, everywhere; show the prompt in the same place on every screen.**
- Why: XAG 112: interaction methods must be consistent (A select, B back, bumpers for tabs, triggers for pages) and prompts appear in the same location; provide a persistent way back to the previous screen/main menu.
- Check: B/Esc closes the topmost layer only; the button-prompt bar is in the same corner on all screens.
- AI failure: back sometimes closes the whole menu stack; an on-screen "X" that only a mouse can reach.
- Source: XAG 112 [V].

**3.6 Use bumpers (LB/RB, L1/R1) for tabs and keep that mapping across all tabbed screens.**
- Why: XAG 114 cites consistent LB/RB tab switching as reused-component consistency.
- Check: every tab strip shows bumper glyphs at its ends.
- AI failure: tabs reachable only by moving focus up into them.
- Source: XAG 114 [V]; XAG 112 [V].

**3.7 Always show where the player is in the hierarchy (screen title, highlighted tab, breadcrumb).**
- Why: XAG 114: all screens should give enough context to know where you are in the UI hierarchy.
- Check: a screenshot of any screen alone tells you which screen it is.
- AI failure: untitled panels.
- Source: XAG 114 [V].

**3.8 Settings minimum set: separate volume sliders (master, music, SFX, voice), subtitles on/off + size + background, control remapping, sensitivity, text/UI scale, colour-blind or colour-choice options, screen shake / camera motion / motion blur toggles, haptics toggle, language.**
- Why: GAG basic lists separate volume controls, remapping, sensitivity, haptics toggle, readable font size, saved settings. XAG 117: avoid camera shake, bob, motion blur or provide an option to turn them off. XAG 101: text scalable to 200 percent.
- Check: tick each item against the settings screen; settings persist between sessions (GAG: "Ensure that all settings are saved/remembered").
- AI failure: settings with only "Music: on/off" and "Sound: on/off".
- Source: GAG basic [V]; XAG 117 [V]; XAG 101 [V].

**3.9 Each setting shows a short description and, where visual, a live preview.**
- Why: XAG 114 asks for context-sensitive help per element and a visual simulation of what a setting changes; XAG 104 asks for a subtitle preview.
- Check: focusing a setting updates a description panel.
- AI failure: bare labels like "Bloom" with no explanation.
- Source: XAG 114 [V]; XAG 104 [V].

**3.10 Destructive or irreversible actions (delete save, salvage, spend premium currency, quit without saving) require a confirm dialog whose default focus is the safe option.**
- Why: Hodent's error-prevention pillar; XAG 101 shows Grounded's delete-save dialog as the pattern.
- Check: mashing confirm never destroys anything.
- AI failure: instant delete on tap; or a confirm on every trivial action.
- Source: XAG 101 example [V]; default-focus rule [U] (Hodent recalled).

**3.11 Inventory grids: fixed-size cells, selected item drives a detail panel in a fixed location, with sort and filter.**
- Why: XAG 112: complex sets (inventories, quest logs) need more than one way to locate content (filter tabs, search). MS TV: avoid hover tooltips on controller/TV because focus-triggered tooltips distract.
- Check: detail panel does not move or cover the grid; controller focus on a cell populates it instantly; empty cells are drawn.
- AI failure: mouse-hover tooltips as the only way to read item stats; a scrolling text list instead of a grid.
- Source: XAG 112 [V]; MS TV [V].

**3.12 Stat comparison shows the delta with sign, arrow and colour together (e.g. up-arrow +12 green, down-arrow -5 red).**
- Why: XAG 103: anything conveyed by colour needs a second signifier (shape, icon, text); GAG basic: no essential information by a fixed colour alone.
- Check: view in greyscale; better/worse is still unambiguous.
- AI failure: red or green numbers only.
- Source: XAG 103 [V]; GAG basic [V].

**3.13 Skill trees: draw connections, distinguish locked / available / purchased / maxed by shape or icon as well as colour, and show cost and prerequisite on focus.**
- Why: same colour-independence rule; unavailable state must use a method beyond greying (XAG 103: Sea of Thieves lock symbol, Forza "Not available" text).
- Check: four states distinguishable in greyscale; spatial D-pad navigation follows the links.
- AI failure: a list of checkboxes called "Skills".
- Source: XAG 103 [V].

**3.14 Maps provide a legend, a "centre on player" input, and a list alternative to panning.**
- Why: XAG 112: when a map is scaled, provide an alternative that does not require scrolling, such as a list of points of interest (Halo Infinite Tacmap). XAG 102: map icons need solid fill plus outline for contrast.
- Check: selecting a list entry moves the cursor to it.
- AI failure: static image with unlabelled dots.
- Source: XAG 112 [V]; XAG 102 [V].

**3.15 Pause menu order: Resume first and default; quit last; pausing actually stops gameplay and audio ducking is applied.**
- Why: error prevention; resume is the most frequent action.
- Check: confirm-mash resumes; back also resumes.
- AI failure: "Quit" as the first or default item.
- Source: [U] convention.

**3.16 Keep menu depth shallow: on a TV/controller, crossing the screen should take no more than about six presses.**
- Why: MS TV: navigating from one edge of the screen to the other should take no more than six clicks; information density on TV should be comparable to a phone, not a desktop.
- Check: count presses across the widest row.
- AI failure: twelve-column grids on console.
- Source: MS TV [V].

---

## 4. Typography and numbers

**4.1 Meet platform minimum text height at default settings: console 26 px at 1080p; PC 18 px at 1080p; handheld PC 9 px absolute minimum at 1280x800 (12 px recommended); iOS 11 pt minimum (17 pt default); tvOS 23 pt minimum (29 pt default).**
- Why: these are the published numbers. XAG measures ascender-to-descender body height.
- Check: screenshot at target resolution, measure the smallest text.
- AI failure: 12 to 14 px web-default body text shipped on a TV or handheld.
- Source: XAG 101 [V]; Steam Deck [V]; Apple HIG games [V].

**4.2 Support text scaling to 200 percent without clipping or two-axis scrolling.**
- Why: XAG 101 and 112.
- Check: set scale to max; every screen still readable, headers still distinct from body.
- AI failure: fixed-height containers that truncate.
- Source: XAG 101 [V]; XAG 112 [V].

**4.3 Pair one characterful display face (titles, big numbers) with one plain, highly legible body face; offer or default to a sans serif for body.**
- Why: XAG 101: include at least one sans serif option; if stylised fonts are used, provide a non-stylised option.
- Check: no decorative font below header size; at most two families plus a numeric face.
- AI failure: one system font for everything (reads as web app), or a blackletter font for paragraph text.
- Source: XAG 101 [V]; genre pairing choices [U].

**4.4 Any number that changes in place (timers, scores, currency, damage) uses tabular (fixed-width) digits.**
- Why: with proportional digits a changing timer shifts horizontally because each digit has a different width.
- Check: watch a countdown from 11 to 09; the colon and following digits do not move. In TextMeshPro use a font with tabular figures or the `<mspace>` tag; in CSS `font-variant-numeric: tabular-nums` (which cannot invent tabular glyphs the font lacks).
- AI failure: jittering timers; right-aligned counters whose icon shifts.
- Source: https://dev.to/alanwest/tabular-numbers-in-css-font-variant-numeric-vs-monospace-hacks-25cn [S]; TMP `<mspace>` [U].

**4.5 Abbreviate large numbers with a consistent scheme (1.2K, 3.4M, 5.6B) at a fixed significant-figure count; in idle games continue with a documented suffix scheme and offer scientific notation as a setting.**
- Why: InnoGames chose letter suffixes (K, M, B, T, AA, AB...) because they are the idle-genre norm; players report lettered tiers get hard to track and prefer a scientific toggle.
- Check: one formatting function used everywhere; no value ever overflows its container at max digits; the suffix legend is discoverable.
- AI failure: raw 1234567890 overflowing a button; mixed "1.2k" and "1,200" on one screen.
- Source: https://blog.innogames.com/dealing-with-huge-numbers-in-idle-games/ [S]; https://gamedeveloper.com/design/names-of-large-numbers-for-idle-games [S].

**4.6 Currency displays: icon left of amount, vertically centred on the digits' cap height, fixed gap, amount right-aligned or anchored so the icon never moves.**
- Why: consistency of repeated components (XAG 112/114).
- Check: change the amount from 9 to 99,999; icon position is unchanged.
- AI failure: icon baseline-aligned below the number; emoji coin.
- Source: XAG 114 [V] for consistency; alignment specifics [U].

**4.7 Damage numbers: short-lived, outlined, size and colour encode type/crit, spawn with slight positional spread, and never obscure the target's telegraphs.**
- Why: floating text sits over arbitrary backgrounds (1.10) and competes with gameplay reading.
- Check: fire 20 hits in one second; numbers remain separable and enemies' wind-up animations stay visible; an option to disable exists.
- AI failure: plain red text that stacks on one spot.
- Source: [U] convention; contrast basis XAG 102 [V].

**4.8 Avoid full-caps and centred or justified alignment for anything longer than a short label.**
- Why: XAG 101: provide sentence case for lines of text (one or two word labels exempt); text should be left/right aligned per language, not centred or fully justified. XAG 104: mixed case for subtitles.
- Check: no all-caps paragraph; multi-line descriptions are start-aligned.
- AI failure: centred all-caps item descriptions.
- Source: XAG 101 [V]; XAG 104 [V].

**4.9 Body text blocks: at most about 80 characters per line (40 for CJK), line spacing at least 1.5.**
- Why: XAG 101 minimums when the player cannot configure spacing.
- Check: count characters on the longest line of the lore/tooltip panel.
- AI failure: full-width paragraphs across a 1920 px panel.
- Source: XAG 101 [V].

**4.10 Subtitles: on by default or choosable before the first cutscene; speaker named; at most 2 lines and about 40 characters per line; optional background.**
- Why: XAG 104.
- Check: fresh install; the intro is subtitled or the option is offered first.
- AI failure: no subtitle system; subtitles as tiny unbacked white text.
- Source: XAG 104 [V].

**4.11 Budget layout for translation growth: short strings can expand 200 to 300 percent; CJK and Thai need more line height.**
- Why: IBM table via W3C: up to 10 English characters expand 200 to 300 percent; 11 to 20 expand 180 to 200 percent; over 70 about 130 percent. Thai example needs about 150 percent of the vertical space.
- Check: pseudo-localise (double all short strings) and view every button; nothing clips.
- AI failure: buttons sized exactly to "Play"; fixed-width tab labels.
- Source: W3C text size [V].

**4.12 Never put text inside sprites/images (logos excepted).**
- Why: XAG 102: images should not contain text; it cannot be recoloured, scaled, narrated or translated.
- Check: grep the art folder for baked-label buttons.
- AI failure: AI-generated button images with baked (often misspelled) text.
- Source: XAG 102 [V].

**4.13 Ensure every font used covers every supported language; configure fallback chains for CJK, Thai, Vietnamese, Arabic.**
- Why: XAG 101: fonts must include complete character sets for all supported languages. TMP searches the primary font's fallbacks, then global fallbacks, then shows the missing-glyph character.
- Check: render a test string per language (Vietnamese stacked diacritics such as "ễ", Thai tone marks, Arabic joined RTL); no squares; fallback weight and x-height visually match the primary face.
- AI failure: squares for diacritics; Latin display font falling back to a mismatched system font mid-word.
- Source: XAG 101 [V]; https://docs.unity3d.com/Packages/com.unity.textmeshpro@3.2/manual/FontAssetsFallback.html [V].

**4.14 TextMeshPro: use static atlases for known character sets and a dynamic multi-atlas asset as fallback for unknown input.**
- Why: Unity staff guidance in forums: primary static assets for known characters, dynamic asset for the rest; dynamic fonts cost more at runtime.
- Check: font assets for shipped languages are static; "Clear Dynamic Data on Build" is set for dynamic ones.
- AI failure: one dynamic asset for everything, or a static Latin-only atlas with no fallback.
- Source: https://discussions.unity.com/t/correct-way-to-create-a-general-purpose-textmesh-pro-asset-for-non-english-languages/822769 [S].

**4.15 Do not enable TMP Auto Size on every label; compute one size per text style and apply it to all siblings.**
- Why: auto-sizing runs multiple layout passes with "significant performance overhead", compounds with layout groups, and yields different font sizes on neighbouring buttons.
- Check: sibling buttons report identical font size; Auto Size appears only on genuinely variable single labels with a tight min/max.
- AI failure: Auto Size on everything with min 1 / max 300, giving a row of buttons in five sizes.
- Source: https://discussions.unity.com/t/tmp-textmeshpro-massive-cpu-time-for-tmp-generatetext-on-android/859192 [S]; https://discussions.unity.com/t/font-size-in-auto-sized-tmp-text-delayed/859894 [S].

**4.16 Build text outlines and shadows with the SDF material (outline, underlay), with enough atlas padding for the effect, and share material presets across labels.**
- Why: SDF effects stay crisp at any scale and do not add draw geometry; too little padding clips the outline; per-label material instances break batching.
- Check: thick outline at largest size shows no clipping at glyph edges; a small set of named material presets exists (e.g. Body, Header-Outline, Damage).
- AI failure: legacy Outline/Shadow components duplicating the mesh; one-off materials per label.
- Source: [U] (TMP documentation not fetched for this point).

---

## 5. Visual language

**5.1 Derive UI materials, shapes and palette from the game world; state the UI's fictional "substance" in one sentence.**
- Why: Stonehouse: even non-diegetic HUD should match the game's visual style (Mass Effect 3). Edd Coates (Game UI Database): unattractive UI will "make your product look cheap and poorly-made".
- Check: put the UI next to key art; shared hues, edge treatment and texture are identifiable.
- AI failure: Material/Bootstrap-style rounded cards and a blue primary button over a fantasy game.
- Source: Stonehouse [V]; Coates quote https://www.pocketgamer.biz/pg-connects-london-the-untapped-artistry-of-ui [S, page 403].

**5.2 Follow the genre's material vocabulary unless you have a reason to break it.**
- Why: genre conventions set player expectations and transfer learning. Typical vocabularies: fantasy RPG = parchment, carved wood/stone, gilt metal, serif or uncial display; sci-fi = thin lines, angled cuts, holographic translucency, condensed sans, monospace accents; cozy = soft rounded shapes, pastel, hand-drawn line, paper/cloth; horror = minimal, desaturated, diegetic, distressed type, large negative space; casual match = thick outlines, saturated candy colours, glossy bevels, chunky rounded display type.
- Check: three reference games from the same genre were consulted and named.
- AI failure: the same dark-mode glassmorphism for every genre.
- Source: [U] synthesis from Game UI Database browsing (https://www.gameuidatabase.com); no text source.

**5.3 Assign each colour exactly one meaning across the whole game.**
- Why: if green means confirm in one menu and rarity in another, players cannot form expectations.
- Check: a colour-semantics table exists (e.g. gold = premium currency, green = positive/affordable, red = danger/unaffordable); no exceptions on any screen.
- AI failure: accent colours chosen per screen.
- Source: https://abratabia.com/game-ui-design/game-ui-mistakes.php [S, attribution from search summary].

**5.4 Use the established rarity ladder: grey (poor), white (common), green (uncommon), blue (rare), purple (epic), orange/gold (legendary); add a non-colour cue per tier.**
- Why: Diablo popularised colour-coded loot and World of Warcraft (2004) fixed this order; most later games follow it. Colour alone fails XAG 103; where colour is primary the player should be able to change it.
- Check: tier is also shown by frame shape, pip count, or label.
- AI failure: invented tier colours (red = common), or tier by colour only.
- Source: https://en.wikipedia.org/wiki/Loot_(video_games) [S]; https://www.gamespot.com/articles/how-color-coded-loot-conquered-gaming/1100-6473027/ [S]; XAG 103 [V].

**5.5 Build panels as 9-slice sprites: corners never scale, edges stretch or tile along one axis, centre fills.**
- Why: resizing a non-sliced sprite distorts corner radius and border thickness.
- Check: resize a panel to 2x width and 0.5x height; corners are identical. Panel is never smaller than the sum of its borders. Border art has no detail that will smear when stretched (use tiling for patterned edges).
- AI failure: one PNG stretched non-uniformly, giving oval corners and fat borders.
- Source: https://docs.unity3d.com/Manual/sprite/9-slice/9-slicing.html [U, redirect not followed; standard engine behaviour].

**5.6 Game buttons have anatomy: base fill, darker bottom lip (depth), top highlight, outline, drop shadow, label with its own outline/shadow, and an icon slot.**
- Why: volume makes a button read as pressable against a busy scene; flat rectangles read as web UI.
- Check: the button is identifiable as a button in greyscale thumbnail.
- AI failure: flat rounded rectangle with centred white text.
- Source: https://construct.net/en/tutorials/design-professional-looking-911 [S]; anatomy list [U].

**5.7 Pressed state physically moves: the face shifts down by the lip height, the lip/shadow shrinks, the face darkens slightly; release overshoots back.**
- Why: classic UI convention reverses highlight and shadow on press; motion gives touch feedback where there is no hover.
- Check: all of normal, focused/hover, pressed, disabled, and (for toggles) selected states exist and differ by more than colour.
- AI failure: only an opacity change on press; no focused state for controller.
- Source: https://thoughtbot.com/blog/how-to-make-really-nice-buttons [S]; https://cfringerwtcc.itch.io/hexbreaker/devlog/554888/hexbreaker-button-sprite-swaps [S].

**5.8 Use one light direction for every bevelled asset (conventionally top or top-left light, shadow bottom/bottom-right).**
- Why: classic Windows guidelines put highlight top-left and shadow bottom-right for raised elements and reverse it for sunken ones; mixed directions read as mismatched asset packs.
- Check: lay all buttons, frames and icons on one sheet; highlights are all on the same side.
- AI failure: icons from different generations or packs lit from different sides.
- Source: Microsoft visual design guidelines (search summary) [S]; as a cross-asset rule [U].

**5.9 Icons must read by silhouette at their smallest shipped size (32 to 64 px): one idea per icon, thick shapes, one consistent outline weight and corner style.**
- Why: periphery and small sizes kill internal detail (Tilford); XAG 114 requires reused components to use consistent iconography.
- Check: fill each icon solid black at final size; each is still identifiable and distinct from its neighbours.
- AI failure: detailed painted icons that become mud at 48 px; mixed line, flat and 3D styles in one bar.
- Source: Tilford [V]; XAG 114 [V]; silhouette test [U].

**5.10 Do not use emoji or Unicode symbols as icons.**
- Why: XAG 103: do not use Unicode glyphs with the desired appearance but different meaning (screen readers read "Bust in silhouette"); emoji also render differently per OS and ignore the art direction.
- Check: search source for emoji code points in UI strings.
- AI failure: coin, heart, gear and sword emoji as the icon set (the single most common AI tell).
- Source: XAG 103 [V].

**5.11 Limit the palette: one dominant neutral for panels, one or two accents, plus the fixed semantic colours; saturation is reserved for interactive and reward elements.**
- Why: MS TV: colours vary between TVs, so do not rely on subtle differences; saturated extremes bloom and band (historical safe range RGB 16 to 235).
- Check: count distinct hues on a screen; the most saturated element is the primary action or a reward.
- AI failure: rainbow gradients on every panel; background as saturated as the buttons.
- Source: MS TV [V]; budget numbers [U].

**5.12 Every item/button state is distinguishable without colour: unaffordable (price in warning colour + icon), locked (lock icon + dim), new (badge), equipped (check or "E" tag + frame), selected (frame + scale), cooldown (radial wipe + remaining seconds).**
- Why: XAG 103: greyed-out alone is insufficient for unavailable; add a lock or "Not available" text. XAG 102: inactive text still needs 3:1 contrast.
- Check: greyscale screenshot; every state is still identifiable. Disabled text measures at least 3:1.
- AI failure: 30 percent opacity as the only "disabled" treatment; cooldown shown only as a number.
- Source: XAG 103 [V]; XAG 102 [V].

**5.13 Focus/selection highlight is unmissable: a frame or glow plus scale or motion, visible over any content.**
- Why: MS TV: "Make the focus clear and unmistakable." On controller there is no cursor, so focus is the cursor.
- Check: from three metres or at thumbnail size, the focused item is found in under a second.
- AI failure: a 1 px outline or a slightly lighter tint.
- Source: MS TV [V].

**5.14 Render UI art at integer or consistent scales; never upscale small sprites or non-uniformly scale icons.**
- Why: blurry or stretched sprites are the classic programmer-art tell; pixel art needs integer scaling.
- Check: every Image has preserve-aspect on (or correct 9-slice); no sprite displayed above its native resolution at the reference resolution.
- AI failure: square icon stretched into a rectangular slot; 64 px icon shown at 256 px.
- Source: [U].

---

## 6. Feedback and reward

**6.1 Every input gets feedback within one frame on at least two channels (visual + audio; haptic where available).**
- Why: Swink: game feel is real-time control plus polish; Hodent: every action needs a sign/feedback. XAG 103: express cues through more than one sense; haptics only alongside another cue.
- Check: tap every button with sound on; each has press animation and sound. Haptics has a toggle (GAG basic).
- AI failure: silent, static buttons.
- Source: XAG 103 [V]; GAG basic [V]; Swink/Hodent [U, recalled].

**6.2 Rewards travel: spawn at the source, fly to the matching counter, and the counter ticks up and pulses on arrival.**
- Why: the animation teaches where the currency lives and what caused the gain.
- Check: the fly-to target is the live counter position on all aspect ratios; the displayed value equals the true value when the animation ends; the true value was granted at the start (a crash mid-animation loses nothing).
- AI failure: the number just changes; or particles fly to a hard-coded position.
- Source: [U] convention (no text source found; search returned nothing specific).

**6.3 Count-ups finish in a fixed short time regardless of amount, and a tap completes them instantly.**
- Why: long count-ups block the next action; the player's time is the scarce resource.
- Check: award 10 and 10,000,000; both finish in about the same time; tapping skips to the final state with nothing lost.
- AI failure: per-unit increments that take 20 seconds; unskippable chest animations.
- Source: [U] convention.

**6.4 Sequence celebrations in beats: result, then rewards one by one (rarest last), then the call to action; the CTA accepts input as soon as it appears.**
- Why: staging gives each element attention; simultaneous reveals are unreadable.
- Check: a timeline exists; nothing appears in the same frame as something else important; total time before input is short and skippable.
- AI failure: everything pops at once, or a 6-second lockout.
- Source: [U] convention.

**6.5 Never lock input longer than the animation that justifies it; transitions do not eat presses.**
- Why: dropped inputs feel like lag; XAG 112 requires predictable focus.
- Check: mash confirm through a menu chain; no press is lost or double-fires a purchase.
- AI failure: buttons clickable during fade-out, firing twice.
- Source: [U]; double-purchase risk ties to 2.20.

**6.6 Use hit-stop and screen shake as feedback proportional to the event, decaying quickly, with a strength setting including off.**
- Why: Vlambeer's "Art of Screenshake" demonstrates feel coming from many small feedback tweaks (kickback, shake that degrades quickly, permanence). XAG 117: avoid camera shake or provide an option to turn it off; Halo Infinite exposes 0 to 100 percent sliders.
- Check: a screen-shake slider exists; UI elements needed for reading are not shaken with the camera.
- AI failure: constant shake on every hit; shaking the HUD canvas so text is unreadable.
- Source: https://gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games [S]; XAG 117 [V].

**6.7 Sync sound to the visual contact frame, not the animation start; pitch-vary repeated sounds.**
- Why: audio-visual mismatch reads as lag; repeated identical sounds fatigue.
- Check: step through frame by frame; the coin "ding" lands when the coin hits the counter; rapid pickups rise in pitch.
- AI failure: sound on tap while the visual lands 400 ms later.
- Source: [U] convention ("Juice it or lose it" talk, not fetched).

**6.8 Animate UI with tweens driven by events, not always-on animators; keep moving elements on their own canvas.**
- Why: Unity: animators dirty elements every frame; a change to one element rebuilds its whole canvas; split static from dynamic.
- Check: profiler shows no canvas rebuilds while idle on a menu.
- AI failure: one giant canvas with a looping animator on every button.
- Source: Unity UI opt [V].

**6.9 Provide a way to reduce or disable non-essential UI motion (pulsing, animated backgrounds, flashing).**
- Why: XAG 117: for moving, blinking, scrolling or flashing content on screens with text, provide a mechanism to disable or pause it. GAG basic: avoid flickering images and repetitive patterns.
- Check: a "reduce motion" or "animate background" setting exists and works.
- AI failure: perpetual shimmer on every CTA with no off switch.
- Source: XAG 117 [V]; GAG basic [V].

---

## 7. Platform requirements

**7.1 Button glyphs match the device in the player's hands and switch live when the input device changes.**
- Why: Steam Deck Verified: "On-screen glyphs must match the inputs being used"; using Deck controls must not show non-controller (keyboard) glyphs.
- Check: plug in Xbox, PlayStation and Switch pads and keyboard in turn; every prompt updates, including tutorial text.
- AI failure: hard-coded "Press E" or "Press A" strings.
- Source: Steam Deck [V]. Console cert equivalents [U, NDA].

**7.2 Controller works with zero configuration.**
- Why: Steam Deck: players must not need to adjust any in-game settings to enable controller support.
- Check: fresh install, controller only, from launch to gameplay to quit.
- AI failure: a "use gamepad" toggle that needs a mouse to reach.
- Source: Steam Deck [V].

**7.3 Text entry opens the platform on-screen keyboard when on controller.**
- Why: Steam Deck requires a Steamworks text-entry API or a controller-operable built-in method.
- Check: focus a name field with a controller.
- AI failure: an input field that silently needs a physical keyboard.
- Source: Steam Deck [V].

**7.4 Handheld PC: smallest character at least 9 px high at 1280x800, aim for 12 px; readable at 30 cm.**
- Why: Steam Deck Verified text rule.
- Check: run at 1280x800 and measure.
- AI failure: desktop-scaled UI that shrinks linearly to 6 px text.
- Source: Steam Deck [V].

**7.5 TV/console: design at 10-foot scale. Default text at least 26 px at 1080p (XAG) and no essential UI within 5 percent of the edges.**
- Why: XAG 101; MS TV safe area. MS's own UWP figures (15 epx body at 200 percent scale = 30 px) agree.
- Check: view at 1080p from three metres; apply a 5 percent inset overlay.
- AI failure: PC layout reused on TV.
- Source: XAG 101 [V]; MS TV [V].

**7.6 Do not rely on hover tooltips on TV/controller; use a persistent description panel.**
- Why: MS TV: tooltips on focus appear and disappear and distract; "Try to avoid using Tooltip when designing for TV."
- Check: all tooltip content is reachable without a pointer.
- AI failure: critical stats only in `title`/hover tooltips.
- Source: MS TV [V].

**7.7 Mobile: respect the device safe area and test extreme aspect ratios.**
- Why: Apple: accommodate rounded corners and camera housing, rely on platform safe areas, test 16:10, 19.5:9 and 4:3; use relative constraints rather than fixed layouts.
- Check: run on tablet (4:3) and tall phone (19.5:9 or taller); nothing clipped, HUD anchored to corners not stretched.
- AI failure: layout authored for one resolution with absolute positions.
- Source: Apple HIG games [V].

**7.8 Pick defaults from the device: resolution, paired controller, system accessibility settings (text size, high contrast, reduce motion, captions).**
- Why: Apple: choose defaults from device information including accessibility settings. XAG 102/104: read platform contrast and caption settings where available.
- Check: with OS captions on, first launch has subtitles on.
- AI failure: ignoring OS settings entirely.
- Source: Apple HIG games [V]; XAG 102 [V]; XAG 104 [V].

**7.9 Contrast: 4.5:1 for standard text and important elements, 3:1 for large text and inactive elements, 7:1 in a high-contrast mode.**
- Why: XAG 102 summary table. Large = 52 px console / 36 px PC at 1080p.
- Check: measure with a contrast tool against the worst background pixel.
- AI failure: grey-on-dark-grey secondary text; disabled text at 1.5:1.
- Source: XAG 102 [V].

**7.10 Accessibility options are reachable before gameplay starts.**
- Why: XAG 112: prompt accessibility settings on first launch, or meet the guidelines by default; XAG 104: subtitles on before the first cinematic.
- Check: fresh install; the path to accessibility settings does not pass through an unskippable cutscene.
- AI failure: settings only available from the in-game pause menu.
- Source: XAG 112 [V]; XAG 104 [V].

**7.11 Unreal CommonUI: do not expect simultaneous mouse and keyboard-as-gamepad navigation; reserve activatable widgets for layers that own input (menus, modals).**
- Why: Epic: CommonUI "does not directly support simultaneous keyboard and mouse navigation"; activatable widgets are for input routing on/off; it does not work with world-space WidgetComponents.
- Check: each modal layer is an activatable widget with a defined back handler and default focus target.
- AI failure: plain UMG widgets stacked with manual visibility toggles, losing focus when a popup closes.
- Source: https://dev.epicgames.com/documentation/unreal-engine/design-guidelines-for-using-commonui-in-unreal-engine [V]; "default focus target/back handler" detail [U].

**7.12 Unity uGUI: disable Raycast Target on non-interactive graphics, split static and dynamic canvases, hide by disabling the Canvas component, pool list items.**
- Why: Unity's own optimisation guidance.
- Check: only interactive elements have Raycast Target on; scrolling lists reuse a small pool.
- AI failure: every Image/Text raycastable so labels swallow clicks; 500 instantiated list rows.
- Source: Unity UI opt [V].

---

## 8. Failure modes of AI-generated / programmer-art game UI (use as a rejection checklist)

Evidence note: I found little published 2024 to 2026 writing by game UI designers that critiques AI-generated *game* UI specifically. What exists is general "AI UI looks generic" commentary plus long-standing "programmer art UI" critique. Items below are therefore mostly [U] practitioner checklist items, each mapped to a verified rule above where one exists.

**8.1 Reject any game screen that would pass as a SaaS dashboard: cards, thin borders, system font, a single blue/purple accent, generous white space.** Map: 5.1, 5.2. Source: generic-AI-look commentary https://dev.to/olehvolos/users-can-tell-when-your-ui-was-ai-generated-and-they-dont-like-it-33kn [S]; https://nngroup.com/articles/genui-vs-vibe [S].

**8.2 Reject emoji icons and mixed icon styles.** Map: 5.9, 5.10. Source: XAG 103 [V].

**8.3 Reject flat default buttons with no pressed/focused/disabled states.** Map: 5.6, 5.7, 5.12.

**8.4 Reject menus with no controller focus path, no default focus, or no visible focus highlight.** Map: 3.2 to 3.5, 5.13. Source: "missing keyboard and gamepad navigation" listed among most common game UI mistakes [S, abratabia.com].

**8.5 Reject HUD text without outline/shadow/plate over gameplay.** Map: 1.10.

**8.6 Reject stretched sprites and non-sliced panels.** Map: 5.5, 5.14.

**8.7 Reject "everything centred, everything the same size": each screen needs one primary action, clear size steps (roughly three levels), and edge-anchored HUD.** Map: 1.9, 2.16. Check: squint test; the eye lands on the primary action first.

**8.8 Reject hard-coded pixel positions and single-resolution layouts.** Map: 1.13, 7.7. Source: "hardcoded pixel positioning that breaks on different screen sizes" [S, abratabia.com].

**8.9 Reject UI with no sound, no motion and no reward staging.** Map: 6.1 to 6.4.

**8.10 Reject AI-generated UI images used as final assets: baked or garbled text, inconsistent bevel lighting, non-tileable borders, no separate states.** Map: 4.12, 5.5, 5.8.

**8.11 Reject placeholder tells: "Lorem ipsum", default engine grey buttons, default Arial/LiberationSans, untinted default white sprites, uniform 100 percent opaque black panels.**

**8.12 Reject colour-only state and comparison.** Map: 3.12, 5.12. Source: XAG 103 [V].

**8.13 Reject tutorials that are text walls and settings screens with two toggles.** Map: 2.10, 3.8.

**8.14 Reject testing on one screen only: view on the smallest target device, the largest, and at arm's length/three metres as appropriate.** Source: "testing only on the developer's own hardware" as the most common testing failure [S, abratabia.com]; Steam Deck 30 cm rule [V].

---

## Surprising or contested points

- **Xbox mobile text minimum is defined in DPI, not px**: 18 px at 100 DPI scaling linearly (72 px at 400 DPI). Apple's game minimum is 11 pt. These are not the same physical size; pick the stricter for cross-platform.
- **Steam Deck's hard minimum (9 px at 1280x800) is far below XAG's PC minimum (18 px at 1080p).** Passing Verified does not mean readable; Valve itself recommends 12 px.
- **Thumb-zone maps are contested.** Hoober's 49 percent one-handed figure is from 2013; he has since said the classic thumb-zone diagram is outdated, and stresses that people look at and touch the centre most accurately. Use "frequent actions low, status high" as a default, not a fixed heat map.
- **Starter-offer timing is contested**: 3 to 5 sessions after install (Kongregate via Google) versus "most IAP happens in the first 24 hours" (Amazon data via PocketGamer). Both agree: not before the player understands the game.
- **Daily reward "7-day with big day 7" is convention, not something the cited design article prescribes**; it argues for visible cycles, strong early rewards and cumulative over streak.
- **XAG says list menus should wrap but 2D grids should not**, which many shipped games get wrong in both directions.
- **XAG discourages centred text for multi-line content** and requires sentence case to be available, which conflicts with a lot of stylised game UI.
- **TV-safe colour range (16 to 235) is now handled by the Xbox OS**, so it is historical; the 5 percent safe area is still live guidance.
- **Diegetic UI is not automatically better.** The thesis ties the choice to competitiveness; the Game Developer summary says to fall back to overlay whenever legibility suffers.
- **Evidence gap**: fly-to-counter, count-up, skip behaviour, button anatomy, bottom-nav and currency-bar layouts are universal in shipped games but I found no authoritative written source; they are tagged [U]. Verify against Game UI Database screenshots of three genre peers before encoding them as hard rules.
