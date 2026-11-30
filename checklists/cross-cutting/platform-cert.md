# Platform certification and handheld PC

Use when: ship-tier builds targeting handheld PCs (Steam Deck) or consoles.

- [ ] [value] Handheld PC targets run natively at 1280 × 800 (16:10) with smallest text at least 9 px (12 px recommended). (platform-cert §1)
- [ ] [value] On-screen glyphs match the active controller strictly, with zero stale mouse or keyboard prompts during controller play. (platform-cert §2)
- [ ] [value] Every text-entry field opens the platform on-screen keyboard or a controller-navigable picker when activated by controller. (platform-cert §3)
- [ ] [value] Controller disconnect during live play pauses simulation automatically and shows a non-destructive reconnect prompt. (platform-cert §4)
- [ ] [value] A consistent non-blocking saving indicator appears during save writes (about 1–2 s min, tuning start) and exit flushes safely. (platform-cert §5)
- [ ] [value] OS suspend, overlay open or focus loss pauses single-player gameplay, clears held inputs and restores focus on resume. (platform-cert §6)
- [ ] [value] Full storage, blocked storage and corrupt save files recover with plain-language choices instead of crashing. (platform-cert §7)
- [ ] [value] Account or profile sign-out clears session state cleanly and returns to title without leaking save data. (platform-cert §8)
- [ ] [value] Startup flows, EULAs and update notices are 100% operable by controller from the first frame with no mouse-only launcher. (platform-cert §9)
