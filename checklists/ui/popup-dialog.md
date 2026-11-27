# Popup and dialog

Use when: you build any modal: confirm, alert, offer, info popup.

Also run: any-screen, panel-card, button.

- [ ] [value] The dialog takes focus, keeps it inside and blocks input behind it. (focus-navigation §5)
- [ ] [value] Closing returns focus to the element that opened it. (focus-navigation §6)
- [ ] [value] A destructive dialog opens with focus on the safe option. (focus-navigation §7)
- [ ] [value] There is one primary action, and the destructive option is not styled as primary. (hierarchy-actions §3)
- [ ] [value] Destructive and safe buttons are spatially separated. (hierarchy-actions §4)
- [ ] [value] Confirm and cancel sit in the same order as in every other dialog. (hierarchy-actions §11)
- [ ] [value] The confirm copy names the object and the consequence; buttons are verbs, not "OK". (hierarchy-actions §7)
- [ ] [value] Cheap actions use undo instead of a confirm dialog. (hierarchy-actions §6)
- [ ] [value] Only one popup shows at a time; others queue by priority. (mobile-patterns §4)
- [ ] [value] The close control is visible at once and the decline text is neutral. (mobile-patterns §16)
- [ ] [value] The dialog scales in from about 0.93 with ease-out in 200–300 ms, and exits faster. (motion-feedback §4)
- [ ] [value] The press that opened the dialog cannot activate a button on it. (hierarchy-actions §10)
- [ ] [value] A confirm cannot be submitted twice. (hierarchy-actions §9)
- [ ] [value] Back closes the dialog and nothing else. (menus §6)
- [ ] [value] The frame's inner corners are concentric with the outer. (radius-spacing §1)
- [ ] [look] A 2–3 line message breaks into near-equal lines. (typography-numbers §27)
- [ ] [value] The scrim behind the dialog keeps the dialog text at full contrast. (colour-contrast §2)
- [ ] [value] An error dialog says what happened, why, and how to fix it, with a recovery action. (states §15)
- [ ] [value] A level-start popup shows the goal first, then boosters, then Play, with no event or offer banner. (hierarchy-actions §18)
- [ ] [value] A paid continue names its gain and price, shows the after-state of declining, runs no timer, and has a text decline in thumb reach. (mobile-patterns §27)
- [ ] [value] A popup that opens on its own ignores presses for its first 300–500 ms (tuning start) and key repeats, and its default focus is on no spend or give-up choice. (hierarchy-actions §19)
- [ ] [look] The dim layer behind the popup reaches all four screen edges. (layout-overlap §16)
