# Menus

Rules for out-of-play screens: main menu, pause, settings, inventory, skill tree, loadout, map and lists, plus navigation depth, back behaviour, detail panels and stat comparison.
Not covered here: how focus moves and looks, button and element states, text and digit styling, and the detail of each accessibility option. See the focus, states, typography and accessibility references.

## Contents

- §1 Play is first, focused and one input away
- §2 Settings cover the baseline set
- §3 Settings are saved
- §4 Settings are reachable before play
- §5 Each setting explains itself
- §6 Back closes one layer, everywhere
- §7 A way back is always shown, in the same place
- §8 Every screen says where the player is
- §9 Pause: Resume first, Quit last
- §10 Destructive actions need a confirm
- §11 Item stats live in a fixed detail panel, not a hover tooltip
- §12 Stat comparison: sign, arrow and colour together
- §13 Inventory is a grid with sort and filter
- §14 Skill tree shows links, four states, cost and prerequisite
- §15 Map has a legend, centre-on-player and a list
- §16 Crossing the screen takes about six presses at most
- §17 One focus stop per list or leaderboard row
- §18 Long lists reuse a small pool of rows

## §1 Play is first, focused and one input away
**Rule:** Make the action that starts or continues play the first item on the main menu, focused by default, and reachable with one input.
**Why:** Players should be able to start the game without navigating multiple menu levels. A buried or unfocused Play makes every launch slower.
**Check:** Read the menu definition: the first item is Play/Continue and it is the default focus. On screen: pressing confirm once after the splash starts or continues the game.
**Wrong → Right:** Play buried among equal-weight items with default focus on Settings → Continue first, focused, larger than the rest; 1 confirm press starts play.
**Source:** https://gameaccessibilityguidelines.com/basic/

## §2 Settings cover the baseline set
**Rule:** Ship a settings screen that contains at least: separate volume sliders (master, music, effects, voice), subtitles on/off with size and background, control remapping, sensitivity, text/UI scale, colour-blind or colour-choice options, a frame-rate cap or quality or battery-saver option where hardware varies, toggles for screen shake, camera motion and motion blur, a haptics toggle, and language.
**Why:** These are the options players expect and accessibility guidelines list as basic. A player who cannot turn off shake or raise text size may be unable to play at all.
**Check:** Tick each item in the list against the settings screen; every one is present and works.
**Wrong → Right:** Settings with only "Music: on/off" and "Sound: on/off" → 4 separate volume sliders plus every item in the list above.
**Source:** https://checklist.gg/templates/game-ui-ux-checklist ; https://gameaccessibilityguidelines.com/basic/ ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101

## §3 Settings are saved
**Rule:** Save every setting when it changes and restore it on the next launch.
**Why:** A player who has to redo volume, remapping and subtitles each session stops trusting the game.
**Check:** Read the code: each setting is written to persistent storage on change and read at start-up. On screen: change every setting, quit, relaunch; all values are kept.
**Wrong → Right:** Volume back to default after a restart → every setting restored exactly as left.
**Source:** https://gameaccessibilityguidelines.com/basic/

## §4 Settings are reachable before play
**Rule:** Make settings, including accessibility options, reachable from the main menu before gameplay or any unskippable sequence starts, as well as from pause.
**Why:** A player who needs subtitles or remapping must be able to set them before the first cinematic or the first fight.
**Check:** Fresh install: the path to settings does not pass through gameplay or an unskippable cutscene. Settings also open from the pause menu.
**Wrong → Right:** Settings only available from the in-game pause menu → Settings on the main menu and in pause, both opening the same screen.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §5 Each setting explains itself
**Rule:** Show a short description for the focused setting in a fixed description panel, and a live preview for any setting with a visible effect.
**Why:** A bare technical label tells the player nothing, so they either leave it alone or change it blind and go back into the game to see what happened.
**Check:** Read the settings data: every entry has a description string. On screen: focusing a setting updates the description panel; changing a visual setting (subtitle size, HUD preset) updates a preview at once.
**Wrong → Right:** A bare label "Bloom" with no explanation → label plus a one-line description, and a preview that changes as the value changes.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/104

## §6 Back closes one layer, everywhere
**Rule:** Give the back input one meaning on every screen: it closes the topmost layer only and returns to the previous screen. Exception: on a modal whose dismissal forfeits progress (such as an out-of-moves continue offer), the first back press moves focus to the "Give up" / forfeit action without immediately forfeiting, and a second explicit confirm (or second back press) triggers the forfeit.
**Why:** If back sometimes closes a popup and sometimes the whole menu stack, the player loses their place and stops trusting the button; conversely, letting one accidental Esc forfeit a 10-minute run feels punitive.
**Check:** Read the back handler: it pops exactly one entry from the screen stack, and on forfeit modals requires a two-step focus-then-confirm guard. On screen: open menu, sub-screen and popup; three back presses close them one at a time in reverse order.
**Wrong → Right:** Back closes the whole menu stack from a sub-screen, or one Esc instantly forfeits an out-of-moves offer → back pops one layer at a time, and on a forfeit offer the first Back focuses "Give up" while a second press confirms.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §7 A way back is always shown, in the same place
**Rule:** Show a persistent way back on every screen, with its prompt in the same location on all screens and usable by every input device.
**Why:** Prompts that move between screens must be found again each time, and a close control only a pointer can reach traps controller and keyboard players.
**Check:** Compare the prompt bar's anchor across all screens: identical. Every screen can be left with the back input alone, without a pointer.
**Wrong → Right:** An on-screen "X" that only a mouse can reach, in a different corner per screen → a back prompt in the same corner on every screen, triggered by the back input.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §8 Every screen says where the player is
**Rule:** Show the player's place in the hierarchy on every screen with a screen title, a highlighted tab or a breadcrumb.
**Why:** Without it the player cannot tell which screen they are on or how they got there, especially after a popup closes.
**Check:** Read each screen: it has a title or an active-tab marker. On screen: a screenshot of any single screen, alone, tells you which screen it is.
**Wrong → Right:** Untitled panels → every screen with a title, and the active tab visibly highlighted.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §9 Pause: Resume first, Quit last
**Rule:** Order the pause menu with Resume first and focused by default and Quit last, make the back input resume too, and make pausing actually stop gameplay and duck the audio (convention, unverified).
**Why:** Resume is the most frequent action. If Quit is first or default, a player mashing confirm leaves the game and loses progress.
**Check:** Read the menu order and default focus. On screen: pause and mash confirm, the game resumes; pause and press back, the game resumes; the simulation does not advance while paused.
**Wrong → Right:** "Quit" as the first or default item → Resume first and focused, Quit last; confirm or back returns to play.
**Source:** No written source; practitioner convention (unverified)

## §10 Destructive actions need a confirm
**Rule:** Put a confirm dialog with default focus on the safe option in front of destructive or irreversible actions (delete save, salvage, spend premium currency, quit without saving), and in front of nothing else.
**Why:** One mashed press should never destroy anything, and a confirm on every trivial action teaches players to dismiss confirms without reading. The default-focus rule is convention (unverified).
**Check:** Read each destructive handler: it opens a confirm whose default focus is Cancel. Mash confirm through the flow; nothing is destroyed.
**Wrong → Right:** Instant delete on tap, or a confirm on every trivial action → a confirm only on the 4 kinds of action above, focus starting on Cancel.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/101 (default-focus rule unverified)

## §11 Item stats live in a fixed detail panel, not a hover tooltip
**Rule:** Show the selected item's details in a persistent panel at a fixed location, filled the moment selection or focus lands on the item, and never make a pointer-hover tooltip the only way to read them.
**Why:** Hover does not exist on controller or touch, and tooltips that appear and disappear on focus distract and cover neighbouring items.
**Check:** Read the panel's position: fixed, outside the grid or list. On screen: moving focus with a controller fills the panel at once; the panel never moves or covers the grid; all tooltip content is reachable without a pointer.
**Wrong → Right:** Mouse-hover tooltips as the only way to read item stats → a detail panel beside the grid that updates on every focus move.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §12 Stat comparison: sign, arrow and colour together
**Rule:** Wherever two items are compared (inventory, loadout, shop), show each stat difference with a sign, an arrow and a colour together.
**Why:** Anything conveyed by colour needs a second signifier. With red and green alone, a colour-blind player cannot tell an upgrade from a downgrade.
**Check:** Read the comparison row: it outputs a signed number and an arrow glyph as well as a colour. On screen: in greyscale, better and worse are still unambiguous.
**Wrong → Right:** Red or green numbers only → up-arrow +12 in green, down-arrow -5 in red.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103 ; https://gameaccessibilityguidelines.com/basic/

## §13 Inventory is a grid with sort and filter
**Rule:** Build inventories as a grid of fixed-size cells with empty cells drawn, and give every large set (inventory, quest log) more than one way to find content, such as sort, filter tabs or search.
**Why:** Fixed cells and visible empty slots show capacity and keep items where the player left them. In a large set, scrolling is not enough to find one item.
**Check:** Read the grid: one cell size, empty slots rendered. The screen offers sort and at least one filter or search.
**Wrong → Right:** A scrolling text list of item names → a fixed-cell grid with empty slots visible, sort and filter tabs above it.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §14 Skill tree shows links, four states, cost and prerequisite
**Rule:** Draw the connections between skill nodes, distinguish locked, available, purchased and maxed by shape or icon as well as colour, and show cost and prerequisite when a node is focused.
**Why:** The links are what make it a tree, and an unavailable state needs a sign beyond greying, such as a lock symbol or "Not available" text. Without cost and prerequisite the player cannot plan.
**Check:** Read the node states: 4, each with its own icon or shape. On screen: all 4 are distinguishable in greyscale; focusing a node shows its cost and what it requires; directional input follows the links.
**Wrong → Right:** A list of checkboxes called "Skills" → nodes joined by lines, a lock icon on locked nodes, cost and prerequisite shown on focus.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §15 Map has a legend, centre-on-player and a list
**Rule:** Give the map a legend, an input that centres on the player, and a list of points of interest where selecting an entry moves the cursor to it.
**Why:** Panning a large or zoomed map with a stick is slow, and unlabelled markers mean nothing. A list is the alternative that needs no scrolling.
**Check:** Read the map screen: legend, centre input and list all exist. On screen: selecting a list entry moves the map cursor to that point.
**Wrong → Right:** A static image with unlabelled dots → a map with a legend, a centre-on-player input and a selectable list of points of interest.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §16 Crossing the screen takes about six presses at most
**Rule:** On a television or controller layout, size rows and grids so that moving from one edge of the screen to the other takes no more than about 6 presses, with information density comparable to a phone, not a desktop.
**Why:** Every extra column is another press with a D-pad. A dense desktop-style grid is tiring to cross and hard to read from the sofa.
**Check:** Count the presses needed to cross the widest row on each screen: about 6 or fewer.
**Wrong → Right:** A 12-column grid on console → a row that crosses in about 6 presses, with paging or filter tabs for the rest.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv

## §17 One focus stop per list or leaderboard row
**Rule:** Make each list or leaderboard row a single focus stop, and move its secondary actions to a context menu or shortcut inputs instead of small buttons inside the row.
**Why:** Focusable elements nested inside a focusable row are awkward to reach with directional navigation; the player has to step through every row's inner buttons to move down the list.
**Check:** Read the row: it contains one focusable element unless navigation inside it is explicit. On screen: one press down moves exactly one row.
**Wrong → Right:** List rows with 3 small inline buttons → 1 focus stop per row; the row's actions open from a context menu.
**Source:** https://learn.microsoft.com/en-us/windows/apps/design/devices/designing-for-tv

## §18 Long lists reuse a small pool of rows
**Rule:** Build long scrolling lists from a small pool of row elements that are reused as the list scrolls, not one element per entry.
**Why:** Creating every row up front makes the screen slow to open and scrolling stutter on a long leaderboard or inventory.
**Check:** Read the list code: the number of live row elements depends on the visible area, not on the entry count. On screen: a list of hundreds of entries opens and scrolls without a hitch.
**Wrong → Right:** 500 instantiated list rows → only the visible rows plus a small buffer, recycled while scrolling.
**Source:** https://unity.com/how-to/unity-ui-optimization-tips
