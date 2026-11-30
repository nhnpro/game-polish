# Network and multiplayer UI

Connection health indicators, matchmaking queues, reconnect overlays, lobby ergonomics and
accessible multiplayer communications. Load for online, co-op or competitive games.

## Contents

- §1 Show thresholded latency and packet-loss indicators
- §2 Preserve state inside a non-destructive reconnecting overlay
- §3 Keep matchmaking queues transparent and always cancellable
- §4 Explain disconnects, kicks and desyncs with next steps
- §5 Keep local feedback honest during client-side prediction
- §6 Scale lobby rosters cleanly with truncation-safe names and moderation controls
- §7 Provide accessible non-verbal and text/voice communication alternatives
- §8 Guard server-confirmed transactions against duplicate submission
- §9 Surface region, crossplay and join codes clearly before queueing

## §1 Show thresholded latency and packet-loss indicators
**Rule:** Surface network degradation using distinct, thresholded icons (high latency, jitter, packet loss) paired with colour and a text or tier cue—quiet when healthy, visible when degraded—and keep detailed numeric ping as an optional fixed-width readout.
**Why:** A constantly flickering raw millisecond counter distracts during healthy play, while hiding packet loss entirely leaves players blaming broken controls instead of their connection.
**Check:** Inspect network HUD indicators: healthy connections stay unobtrusive; degraded states trigger distinct icons plus label/tier cues (not colour alone) with fixed-width digits when shown.
**Wrong → Right:** No network warning during 12% packet loss, or a jittering proportional "47ms" bouncing in the corner → quiet when healthy, clear packet-loss/high-ping icon on degradation, optional tabular-digit telemetry.
**Source:** https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.5/manual/latency-performance.html ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/103

## §2 Preserve state inside a non-destructive reconnecting overlay
**Rule:** When a connection drops mid-session, display a clear reconnecting status with elapsed time or retry count and a Cancel/Exit option while preserving unsent local UI state (chat draft, loadout edits, pending turn) wherever possible.
**Why:** Instantly kicking a player to the title screen on a 3-second Wi-Fi hiccup wastes progress and feels hostile, while an infinite silent freeze looks like a crash.
**Check:** Simulate a 5-second network drop during lobby and match states; a reconnecting indicator appears within 1 s, exposes Cancel/Exit, and restores state cleanly if the link returns.
**Wrong → Right:** Silent freeze for 30 seconds followed by an unexplained boot to title → immediate reconnecting banner with retry progress, Cancel button, and seamless state recovery.
**Source:** https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.5/manual/latency-performance.html

## §3 Keep matchmaking queues transparent and always cancellable
**Rule:** While searching for a match, display the current queue stage (Searching, Connecting, Loading), a fixed-width elapsed timer (plus estimate if known), and an always-reachable Cancel action that stays responsive until the match locks in.
**Why:** Unbounded "Searching..." spinners without elapsed time or cancel controls make players think matchmaking is stuck and force-quit the game.
**Check:** Enter matchmaking; verify stage label, tabular elapsed timer, and a working Cancel button reachable by pointer and controller throughout search.
**Wrong → Right:** Bare "Finding match…" spinner with no timer and no cancel button → stage text, `00:24` fixed-width timer, and focused/shortcut Cancel action.
**Source:** https://www.nngroup.com/articles/progress-indicators/

## §4 Explain disconnects, kicks and desyncs with next steps
**Rule:** On an unrecoverable disconnect, server error or version mismatch, tell the player in plain language what happened, whether match progress or penalties apply, and provide Retry / Rejoin and Return to Menu actions.
**Why:** Bare numeric error codes (`Error 4002`) force players to search forums and leave them unsure whether their loot or rank was lost.
**Check:** Inspect network error dialogs; every error maps to plain-language cause, consequence and actionable buttons (with any raw diagnostic code secondary and copyable).
**Wrong → Right:** "Connection error (code 0x8004)" with only "OK" → "Lost connection to match server. Your unlocked rewards were saved." with "Rejoin" and "Main menu" plus small code reference.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114

## §5 Keep local feedback honest during client-side prediction
**Rule:** Acknowledge local inputs visually immediately, and when server reconciliation disagrees (rejected purchase, rolled-back move, denied ability), animate or signal the correction smoothly without silently stealing UI focus or leaving stale gauges behind.
**Why:** Waiting a full 150 ms round-trip before a button reacts feels broken, yet sudden silent state snaps confuse players into repeating actions.
**Check:** Simulate 200 ms latency and a server rejection on an action; local press feedback is immediate, rejection reverts state cleanly with a brief reason, and focus remains valid.
**Wrong → Right:** Clicking "Ready" freezes for 300 ms, or a rejected buy leaves the coin counter wrong until reload → instant pending state, authoritative sync on reply, clear revert message on rejection.
**Source:** https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper-draft.pdf ; https://docs.unity3d.com/Packages/com.unity.netcode.gameobjects@2.5/manual/latency-performance.html

## §6 Scale lobby rosters cleanly with truncation-safe names and moderation controls
**Rule:** Design lobby and scoreboard rows to handle maximum player counts, long usernames (with safe truncation and preserved badges), clear ready/loading states (shape + text, not colour alone), and quick Mute/Block/Report access per player.
**Why:** Real usernames vary wildly in length and script, and players need fast access to mute disruptive teammates without digging through nested screens.
**Check:** Populate a full lobby with 24-character names and mixed scripts; no row overflows or hides ready badges, and Mute/Report is reachable within 2 presses for any player.
**Wrong → Right:** 20-character player names pushing the Ready dot off screen with no mute option → flexible name column with ellipsis, fixed ready/status icon column, and per-row Mute/Report action.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/120

## §7 Provide accessible non-verbal and text/voice communication alternatives
**Rule:** Where multiplayer play relies on team communication, offer at least one accessible alternative to live microphone voice—such as a contextual ping wheel, quick-chat presets, text chat, or platform TTS/STT—configurable in settings.
**Why:** Many players cannot or choose not to use a microphone due to disability, environment or safety; voice-only teamwork locks them out of core play.
**Check:** Verify a player with microphone muted/absent can still signal objectives, callouts or ready status via pings, quick chat or text, and can read incoming comms comfortably.
**Wrong → Right:** Co-op mechanics that assume voice chat with zero ping or quick-chat support → contextual ping wheel and configurable text/TTS chat options.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/120

## §8 Guard server-confirmed transactions against duplicate submission
**Rule:** Attach an idempotency key or in-flight lock to every networked purchase, craft, claim or trade button so rapid clicks or slow replies never submit duplicates, and display a clear pending state until the server confirms.
**Why:** Under mobile packet loss or high latency, players instinctively double-tap; unguarded network actions cause double charges or inventory corruption.
**Check:** Simulate 2-second server latency and tap Buy/Claim 5 times; exactly one request fires, the button shows a pending spinner at stable width, and balances update cleanly once confirmed.
**Wrong → Right:** Five taps during lag deduct currency five times → in-flight lock + idempotency token, stable-width pending state, single authoritative confirmation.
**Source:** https://www.nngroup.com/articles/response-times-3-important-limits/

## §9 Surface region, crossplay and join codes clearly before queueing
**Rule:** Show the active server region (or latency tier), crossplay status and any room/party code visibly on the lobby screen before matchmaking starts, using unambiguous code typography (`0`/`O`, `1`/`l`/`I` distinct) and a one-press copy/hide toggle for streamers.
**Why:** Discovering you queued into the wrong region or accidentally leaking a private lobby code on stream creates avoidable friction.
**Check:** Inspect the pre-match lobby screen; region/crossplay state is visible, party codes use unambiguous glyphs with Copy and Hide/Show controls.
**Wrong → Right:** Hidden auto-region and a room code `O0lI1` with no copy or hide button → visible region badge, unambiguous monospace code font, one-click Copy and Streamer Hide toggle.
**Source:** https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/120 ; https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/114
