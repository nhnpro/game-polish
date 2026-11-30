# Platform certification and handheld PC readiness

UI and input rules required by handheld PC verification (such as Steam Deck Verified) and
console certification (TRC, XR, Lotcheck). Load for ship-tier handheld PC or console targets.

## Contents

- §1 Meet handheld PC native resolution and text legibility floors
- §2 Match on-screen input glyphs strictly to the active controller
- §3 Support controller-driven text entry
- §4 Pause cleanly on controller disconnect
- §5 Show a non-blocking save indicator during writes
- §6 Handle suspend, resume and window focus loss cleanly
- §7 Recover gracefully from full storage or corrupt save data
- §8 Handle user profile or account sign-out safely
- §9 Never block controller-first entry with mouse-only launchers or modals

## §1 Meet handheld PC native resolution and text legibility floors
**Rule:** Support 1280 × 800 (16:10) natively without letterboxing critical UI, and keep the smallest rendered text character at least 9 px tall at 1280 × 800 (absolute floor) and 12 px or larger recommended.
**Why:** On 7–8 inch handheld screens held about 30 cm away, desktop monitor text shrinks into unreadable fuzz and fails Valve's Steam Deck Verified check.
**Check:** Run at 1280 × 800 and measure the smallest rendered UI character height; ≥ 9 px absolute, ≥ 12 px target, with no clipped 16:10 edges.
**Wrong → Right:** 1080p desktop UI scaled blindly to 800p leaving 6 px tooltip labels → responsive handheld scale keeping all readable labels ≥ 12 px at 1280 × 800.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat

## §2 Match on-screen input glyphs strictly to the active controller
**Rule:** Display controller glyphs matching the active physical device (Xbox, PlayStation, Nintendo or handheld layout) and never leave mouse or keyboard prompts visible while controller input is active.
**Why:** Showing "Press E" or a mouse icon when playing on a handheld or console fails platform verification and breaks player trust immediately.
**Check:** Drive every screen using only controller inputs from launch; inspect all prompts, tutorials and legends for any stray keyboard key or mouse icon.
**Wrong → Right:** Tutorial still says "Click or press Space" while playing with a gamepad → dynamic glyph binding showing only the active controller's face button.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/112

## §3 Support controller-driven text entry
**Rule:** Whenever the game asks for text input (profile name, save slot, room code, search), automatically open the platform's on-screen keyboard or provide a built-in controller-navigable character picker.
**Why:** Handheld and console players have no physical keyboard; a text field that requires typing traps them on the screen.
**Check:** Focus every text input field using only a controller and press confirm; an on-screen keyboard or built-in picker opens, enters text, and confirms or cancels cleanly.
**Wrong → Right:** Text input focuses a blinking cursor with no way to type on a controller → invoking platform text-entry API or an inline controller keyboard.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat

## §4 Pause cleanly on controller disconnect
**Rule:** When the active controller disconnects during gameplay, pause active simulation automatically and display a clear, non-destructive reconnect prompt that resumes cleanly once any controller reconnects.
**Why:** Failing to pause when a battery dies causes unfair deaths and is one of the top automatic console certification failures across PlayStation, Xbox and Nintendo.
**Check:** Read the controller-disconnect event listener: during live play it pauses simulation and shows a reconnect modal; reconnecting restores focus and resumes without losing progress.
**Wrong → Right:** Game keeps running while the player's character dies after Bluetooth drops → automatic pause modal ("Controller disconnected — reconnect to continue") that resumes cleanly.
**Source:** https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610 ; https://www.lynxbytegames.com/blog/bugs-that-fail-console-certification

## §5 Show a non-blocking save indicator during writes
**Rule:** Display a consistent, recognizable saving icon in a fixed safe-area corner whenever save or cloud-sync writes are in progress, explain the icon once at startup, and prevent exit-to-title from corrupting an in-flight write.
**Why:** Players who power off or force-quit mid-write lose hours of progress; console certification requires visible save status and safe write completion.
**Check:** Trigger manual and automatic saves; the saving indicator stays visible for a readable minimum duration (about 1–2 s, tuning start) and quit/exit waits for flush before closing.
**Wrong → Right:** Silent background save that corrupts the file if the player quits right after a checkpoint → visible corner save indicator with atomic write-and-swap and flush-before-exit.
**Source:** https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610 ; https://www.lynxbytegames.com/blog/bugs-that-fail-console-certification

## §6 Handle suspend, resume and window focus loss cleanly
**Rule:** When the OS suspends the app, opens the system overlay or steals window focus during live single-player gameplay, pause gameplay and timers automatically, mute or suspend audio cleanly, and restore the exact screen and focus on resume.
**Why:** Handheld sleep/wake and console quick-resume are constant everyday actions; waking up to a dead character or stuck input fails certification and ruins handheld ergonomics.
**Check:** Inspect focus-loss, visibility-change and suspend lifecycle hooks; active play pauses, held-key states reset on resume so buttons do not stick, and focus returns to a valid control.
**Wrong → Right:** Waking a handheld from sleep leaves the jump key stuck and the player dead → suspend pauses gameplay, clears held inputs and resumes cleanly on the pause overlay.
**Source:** https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610 ; https://www.lynxbytegames.com/blog/bugs-that-fail-console-certification

## §7 Recover gracefully from full storage or corrupt save data
**Rule:** Catch storage-full, permission-denied and corrupt-save errors, explain clearly what failed and whether play can continue without saving, and offer Retry, Delete/Reset (with confirm) or Continue without saving.
**Why:** Uncaught storage exceptions crash at launch or soft-lock progress on restricted profiles, full consoles and privacy-locked browsers.
**Check:** Simulate blocked/full storage and a malformed save file; the game never crashes, explains the state in plain language, and lets the player recover or play cleanly.
**Wrong → Right:** Blank screen or uncaught JSON parse crash on a corrupt save → plain-language recovery dialog offering backup load, reset (with confirm) or play without saving.
**Source:** https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610 ; https://www.lynxbytegames.com/blog/bugs-that-fail-console-certification

## §8 Handle user profile or account sign-out safely
**Rule:** If the active platform profile signs out or switches mid-session, save or cleanly discard active session state, notify the player once, and return to the title or profile-select screen without leaking another user's save data.
**Why:** Console multi-account households switch profiles routinely; keeping the previous user's save loaded violates platform privacy and certification rules.
**Check:** Inspect profile-change listeners (when platform accounts are used); sign-out clears session caches and routes cleanly to title with valid default focus.
**Wrong → Right:** Switching console profiles overwrites User A's save with User B's run → sign-out handler flushes/clears User A's session and returns cleanly to title.
**Source:** https://learn.microsoft.com/en-us/gaming/gdk/docs/store/policies/console/console-certification-requirements-and-tests?view=gdk-2610

## §9 Never block controller-first entry with mouse-only launchers or modals
**Rule:** Ensure every startup flow—splash screens, terms/EULA dialogs, update notices and first-time setup—is 100% operable by controller from the very first interactive frame without needing a mouse cursor.
**Why:** A single mouse-only "Accept" button or third-party launcher fails handheld verification and forces couch/handheld players to plug in a mouse.
**Check:** Launch fresh with no saved preferences using only a controller; reach gameplay without touching a mouse or touchscreen.
**Wrong → Right:** Startup EULA requires scrolling and clicking with a mouse → controller-scrollable agreement with focused Accept/Decline controls from frame one.
**Source:** https://partner.steamgames.com/doc/steamdeck/compat
