# Loading, empty, error and offline

Use when: any screen fetches, saves, or can have no content.

Also run: any-screen.

- [ ] [value] Every screen state is designed before the ideal one. (states §9)
- [ ] [value] There are three kinds of empty (first use, no results, cleared), each with its own next action. (states §10)
- [ ] [value] The empty message never shows while loading. (states §11)
- [ ] [value] The loading indicator matches the wait: nothing under 0.1 s, only the delayed indicator from 0.1 to 1 s, spinner or skeleton from 1 to 10 s, progress over 10 s. (states §12)
- [ ] [value] The loading indicator is delayed 150–300 ms, then held 300–500 ms. (states §13)
- [ ] [value] Skeletons mirror the final layout. (states §14)
- [ ] [value] Errors say what happened, why, and how to fix it, with a recovery action. (states §15)
- [ ] [value] Partial data renders what arrived. (states §16)
- [ ] [value] Offline is a designed state. (states §17)
- [ ] [value] Too much data is a designed state. (states §18)
- [ ] [value] Zero, maximum-length and overflow values were tried. (states §19)
- [ ] [value] A loading button keeps its label and width. (states §7)
- [ ] [value] An optimistic change is reverted visibly if it fails. (states §8)
- [ ] [value] The screen does not jump when content arrives. (states §20)
- [ ] [value] Error is not signalled by red alone. (states §3)
- [ ] [value] Loading and error states keep a working way back. (menus §7)
