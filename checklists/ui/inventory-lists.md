# Inventory, grids, skill tree, map, leaderboard

Use when: you build item grids, lists, trees, maps or ranked tables.

Also run: any-screen, controls, icon, panel-card.

- [ ] [value] A list, grid or map that continues past its edge shows a cue (scrollbar, edge fade or part-cut row), gone at the end. (layout-overlap §17)
- [ ] [value] Inventory is a grid with sort and filter. (menus §13)
- [ ] [value] Item stats live in a fixed detail panel that updates on focus, not in a hover tooltip. (menus §11)
- [ ] [value] Stat comparison shows sign, arrow and colour together. (menus §12)
- [ ] [value] Grids do not wrap; lists do. (focus-navigation §12)
- [ ] [value] When an item is removed, focus moves to a defined neighbour. (focus-navigation §4)
- [ ] [value] The grid remembers its last focused cell. (focus-navigation §13)
- [ ] [value] Rarity follows the established colour order with a second cue. (colour-contrast §5)
- [ ] [value] Locked items show a lock, not dimming alone. (visual-language §9)
- [ ] [value] New and equipped items are tagged. (visual-language §11)
- [ ] [look] Item icons read by silhouette at the cell size. (icons §4)
- [ ] [value] Stack counts use fixed-width digits and are anchored in the cell corner. (typography-numbers §2)
- [ ] [value] An empty inventory or empty filter result says why and offers a next action. (states §10)
- [ ] [value] A skill tree shows links, four node states, cost and prerequisite. (menus §14)
- [ ] [value] A map has a legend, a centre-on-player action and a list alternative. (menus §15)
- [ ] [value] A leaderboard row is one focus stop. (menus §17)
- [ ] [value] Ranks and scores are right-aligned in fixed-width digits; names are left-aligned. (typography-numbers §9)
- [ ] [value] Long lists reuse a small pool of rows. (menus §18)
- [ ] [value] Too much data is handled by sort, filter or paging. (states §18)
- [ ] [value] The list was tried with 0, 1 and 500+ items: empty prompt, single row, and no frame drop. (states §19)
- [ ] [value] Drag and drop lifts the item, marks valid slots, snaps on valid release and springs back on invalid. (motion-feedback §28)
- [ ] [value] Cells are not a uniform wall of identical cards: state, rarity and selection vary them. (slop-tells §9)
