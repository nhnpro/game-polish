# Panel, card and popup frame

Use when: you build any container: panel, card, tile, tooltip, dialog frame.

- [ ] [value] No child is rounder than its parent. (radius-spacing §3)
- [ ] [value] Every radius comes from a named scale of 3–5 steps. (radius-spacing §4)
- [ ] [value] Every spacing value comes from one scale. (radius-spacing §5)
- [ ] [value] A ring or outline drawn k px outside an element has the element's radius + k. (radius-spacing §7)
- [ ] [value] No card sits inside a card; grouping uses spacing or a divider first. (radius-spacing §9)
- [ ] [value] All shadows share one light direction, from above. (radius-spacing §10)
- [ ] [value] Elevation uses 3–5 fixed shadow levels. (radius-spacing §11)
- [ ] [value] Stretchable panel art is sliced so corners never stretch, and is never sized below its borders. (visual-language §13)
- [ ] [value] Patterned edges tile instead of stretching. (visual-language §14)
- [ ] [value] The same panel art is shown at one scale everywhere. (visual-language §16)
- [ ] [look] Bevels and highlights on every asset are lit from the same direction. (visual-language §6)
- [ ] [look] Text and icons inside align to one shared visual edge. (optical-alignment §11)
- [ ] [value] Sibling shapes of different outline are matched by area (a circle is about 1.13 times a square's side). (optical-alignment §9)
- [ ] [value] Images and avatars have a 1 px inner outline at about 10% opacity. (radius-spacing §18)
- [ ] [value] Padding beside a close cross, caret or chevron is measured from the glyph's ink within 2 px of the text side. (optical-alignment §8)
- [ ] [look] Drop shadows combine a tight contact layer and a soft ambient layer (or baked art) rather than one flat blur. (radius-spacing §12)
- [ ] [look] Sunken elements (inputs, bar tracks, slots, pressed buttons) reverse shading: dark top edge, light bottom edge. (visual-language §7)
- [ ] [value] Each 9-slice fixed border is at least as large as the corner radius plus stroke and baked shadow. (visual-language §15)
- [ ] [look] Hero cards and collectible tiles separate artwork into multi-plane fake-3D parallax layers (recessed backdrop + foil, beveled frame, unclipped frame-break subject with live offset shadow, floating title and stat badges) driven by hover tilt (±10°–16°, tuning start) and drag velocity (±14°–22°, tuning start), flat under reduced motion. (tactile-ui-feel §15)
