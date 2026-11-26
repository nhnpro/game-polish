# No overlap, no clipping

Use when: always, for any screen. Overlap shows up at the extremes, so each check is run there.

- [ ] [value] No two sibling elements' rectangles intersect, unless the overlap is drawn on purpose. (layout-overlap §1)
- [ ] [value] The overlap check was repeated at the narrowest and widest target aspect ratios. (layout-overlap §2)
- [ ] [value] The overlap check was repeated at 200% text and the largest UI scale. (layout-overlap §3)
- [ ] [value] The overlap check was repeated with every short string doubled in length. (layout-overlap §4)
- [ ] [value] Containers are sized from their content, and neighbours are positioned relative to them, not at fixed coordinates. (layout-overlap §5)
- [ ] [value] Hit areas of neighbouring controls do not intersect, including invisible padding. (layout-overlap §6)
- [ ] [value] No text is drawn outside its container or cut off by it. (layout-overlap §7)
- [ ] [value] Stacked marks and descenders are not clipped by tight line boxes. (typography-numbers §21)
- [ ] [value] Changing numbers have a reserved width, so growth does not push into a neighbour. (typography-numbers §2)
- [ ] [value] UI layers have a declared order, and each element names its layer. (layout-overlap §8)
- [ ] [value] Tooltips and popovers stay fully on screen and do not cover their trigger. (layout-overlap §9)
- [ ] [value] Nothing covers the focused element. (layout-overlap §10)
- [ ] [value] Only one modal shows at a time; the rest queue. (layout-overlap §11)
- [ ] [value] Toasts and notices stack in a reserved region away from controls. (layout-overlap §12)
- [ ] [value] World-anchored labels and damage numbers are offset so they do not pile up, and off-screen markers clamp to the edge. (layout-overlap §13)
- [ ] [value] Particles, glows and full-screen effects do not cover text or controls the player must read. (layout-overlap §14)
- [ ] [value] Nothing sits under a notch, cutout, home indicator or rounded corner. (touch-responsive §4)
- [ ] [value] On touch devices nothing critical sits under the thumbs. (hud §10)
- [ ] [value] The HUD does not cover the character, the reticle or incoming threats. (hud §4)
