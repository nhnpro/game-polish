# Motion and timing

Use when: anything on a UI screen moves, fades, counts or plays a sound.

- [ ] [value] Durations follow the type table: about 100 ms for press feedback, 200–300 ms for dialogs and panels, 500 ms as the ceiling. (motion-feedback §1)
- [ ] [value] Every animation can be interrupted, and none blocks input. (motion-feedback §2)
- [ ] [value] Every input gets visible or audible feedback within 100 ms. (motion-feedback §3)
- [ ] [value] Nothing animates in from zero scale; entrances start at about 0.93 or larger with opacity. (motion-feedback §4)
- [ ] [value] Entrances and responses to input use ease-out. (motion-feedback §5)
- [ ] [value] Exits are faster than entrances. (motion-feedback §6)
- [ ] [value] High-frequency actions (typing, list scrolling, rapid tab switching) are not animated. (motion-feedback §7)
- [ ] [value] Popovers and menus grow from the control that opened them. (motion-feedback §8)
- [ ] [value] Stagger is brief and plays once, not on every revisit. (motion-feedback §11)
- [ ] [value] Only position, scale, rotation and opacity are animated. (motion-feedback §12)
- [ ] [value] Overshoot is small, squash preserves volume, and one thing moves at a time. (motion-feedback §18)
- [ ] [value] Each class of UI event has its own sound and, where supported, haptic. (motion-feedback §14)
- [ ] [value] Repeated sounds are rate-limited and varied. (motion-feedback §15)
- [ ] [value] A sound lands on the frame of visual contact. (motion-feedback §16)
- [ ] [value] Feedback strength follows the importance of the event. (motion-feedback §17)
- [ ] [value] Motion never hides state or moves a target the player is about to press. (motion-feedback §23)
- [ ] [value] At most one idle loop animates per screen. (motion-feedback §24)
- [ ] [value] The screen does not change by itself while the player is reading or aiming at it. (states §20)
- [ ] [value] The loading indicator is delayed (150–300 ms), then held (300–500 ms), so it never flashes. (states §13)
- [ ] [value] With reduced motion on, each animation has a non-moving replacement. (accessibility §1)
