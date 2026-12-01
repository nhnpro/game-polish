# Visual QA, perceptual hierarchy, CVD and runtime regression

Use when: in ship profile and before signing off Stage B visual polish.

- [ ] [look] Eight-pixel blur squint-test contact sheet confirms the Hero and primary action remain the strongest luminance landmarks (squint focal contrast ≥ 18, tuning start). (visual-qa-protocol §1)
- [ ] [value] Greyscale value-hierarchy check confirms distinct surface tiers without hue and a 5th-to-95th percentile luminance spread of at least 35 units (tuning start). (visual-qa-protocol §2)
- [ ] [value] Semantic and rarity palettes pass Machado deuteranopia, protanopia and tritanopia simulation with ΔE ≥ 12 (tuning start) or a verified non-colour cue, and ≥ 0.75 deuteranopia luminance retention. (visual-qa-protocol §3)
- [ ] [value] Every primary screen passes the runtime geometry gate at 200% text scaling with zero overflow, overlaps, clipped spills or off-screen controls. (visual-qa-protocol §4)
- [ ] [value] Programmatic focus-graph walk proves zero keyboard/directional focus traps, 100% reachability of visible controls and zero obscured focused elements. (visual-qa-protocol §5)
- [ ] [value] Runtime motion telemetry holds cumulative layout shift CLS ≤ 0.05 with ≤ 1 px displacement across input switches and overlays. (visual-qa-protocol §6)
- [ ] [look] Every passed [look] checklist item cites a directly inspected render, contact sheet or live playtest; uninspected [look] items are listed honestly as unverified. (visual-qa-protocol §7)
- [ ] [value] Stage B skinned geometry gate diffs cleanly against Stage A greybox with zero new defects, Hero area drift ≤ 3.0 percentage points (tuning start) and intact button ceilings. (visual-qa-protocol §8)
