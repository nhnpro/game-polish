# Panel, card and popup frame

Use when: you build any container: panel, card, tile, tooltip, dialog frame.

- [ ] [value] A rounded element nested in a rounded container has radius = container radius − gap, never below 0. (radius-spacing §1)
- [ ] [value] No child is rounder than its parent. (radius-spacing §3)
- [ ] [value] Every radius comes from a named scale of 3–5 steps. (radius-spacing §4)
- [ ] [value] Every spacing value comes from one scale. (radius-spacing §5)
- [ ] [value] Space inside a group is smaller than space between groups. (radius-spacing §2)
- [ ] [value] A ring or outline drawn k px outside an element has the element's radius + k. (radius-spacing §7)
- [ ] [value] No card sits inside a card; grouping uses spacing or a divider first. (radius-spacing §9)
- [ ] [value] All shadows share one light direction, from above. (radius-spacing §10)
- [ ] [value] Elevation uses 3–5 fixed shadow levels. (radius-spacing §11)
- [ ] [value] Shadows are tinted toward the surface colour, not neutral black. (radius-spacing §13)
- [ ] [value] Stretchable panel art is sliced so corners never stretch, and is never sized below its borders. (visual-language §13)
- [ ] [value] Patterned edges tile instead of stretching. (visual-language §14)
- [ ] [value] The same panel art is shown at one scale everywhere. (visual-language §16)
- [ ] [look] Bevels and highlights on every asset are lit from the same direction. (visual-language §6)
- [ ] [look] Text and icons inside align to one shared visual edge. (optical-alignment §11)
- [ ] [value] Sibling shapes of different outline are matched by area (a circle is about 1.13 times a square's side). (optical-alignment §9)
- [ ] [look] The panel's material and shape come from the game's world, not from a generic app. (visual-language §1)
- [ ] [value] Secondary text on a coloured panel is a tint of the panel's hue, not neutral grey. (colour-contrast §13)
- [ ] [value] Images and avatars have a 1 px inner outline at about 10% opacity. (radius-spacing §18)
- [ ] [value] The panel is not one of three or more identical cards in a uniform grid. (slop-tells §9)
