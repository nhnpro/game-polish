# Any screen (baseline)

Use when: always. Every screen must pass this before its own checklist.

Also run: the component checklists for what the screen contains, every file in `cross-cutting/`.

- [ ] [value] The screen has exactly one primary action, and it is the most prominent element. (hierarchy-actions §1)
- [ ] [look] Top bar, main view and bottom bar are different surfaces with a separator line between each. (visual-language §17)
- [ ] [look] Lists of three or more rows and blocks of label-value pairs have dividers or alternating fills. (visual-language §17)
- [ ] [value] Every screen state is designed: loading, empty, partial, error, offline, and the ideal one. (states §9)
- [ ] [value] Every interactive element has every state that applies on the declared devices. (states §1)
- [ ] [value] Back closes one layer, and the way back is shown in the same place as on other screens. (menus §7)
- [ ] [value] The screen says where the player is (title, breadcrumb or highlighted tab). (menus §8)
- [ ] [value] Every changing number uses fixed-width digits in a reserved slot. (typography-numbers §1)
- [ ] [value] All radii and spacing come from the scales, and nested corners are concentric. (radius-spacing §1)
- [ ] [value] Spacing shows grouping: tighter inside groups than between them. (radius-spacing §2)
- [ ] [look] Every element is aligned to something intentional, with few distinct left edges. (optical-alignment §12)
- [ ] [value] Icons are one family, one style, no emoji. (icons §2)
- [ ] [value] Every action that can fail ends in a visible result. (states §8)
- [ ] [value] Destructive or irreversible actions have a confirm or an undo. (hierarchy-actions §5)
- [ ] [look] The UI is derived from the game's world and genre. (visual-language §1)
- [ ] [value] Design for zero, maximum-length and overflow values was checked. (states §19)
- [ ] [value] Every sentence about the player's items, currency, lives, moves or progress is built from current values and reads true at 0, 1 and many. (states §21)
- [ ] [look] Visual hierarchy separates levels using weight and colour before relying on size alone. (hierarchy-actions §13)
- [ ] [value] A heading and the subtitle directly beneath it do not repeat the same words or meaning. (hierarchy-actions §15)
