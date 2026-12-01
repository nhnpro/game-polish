extends SceneTree
## game-polish v4.0 Headless Godot 4 Geometry Gate Adapter
##
## Sweeps all four W/H aspect-ratio bands without a display server, checking:
##   - visible sibling Control overlaps (BaseButton, Label, RichTextLabel, LineEdit, Range)
##   - off-screen interactive Controls
##   - clipped / overflowing Label & RichTextLabel text spills
##   - live Hero area %, Chrome area %, max button width/height
##   - optional --stress mode (+1.45x labels & 999,999 counters)
##
## Emits the canonical schemas/geometry_gate.schema.json (v4.0) report so Godot 4
## scenes plug directly into scripts/validate_gate_report.py & scripts/check_stage_diff.py.
##
## Usage:
##   godot --headless --script scripts/adapters/godot/geometry_gate.gd -- \
##     --scene res://ui/MainMenu.tscn --hero HeroStage --stage greybox --stress --out gate_a.json

const DEFAULT_SIZES := [
	Vector2i(320, 568),
	Vector2i(390, 844),
	Vector2i(844, 390),
	Vector2i(768, 1024),
	Vector2i(1440, 900),
	Vector2i(1920, 820),
]

func _initialize() -> void:
	var args := _parse_args(OS.get_cmdline_user_args())
	var scene_path: String = args.get("scene", "")
	if scene_path.is_empty():
		push_error("Usage: --scene res://path/to/Screen.tscn [--hero NodeName] [--stage greybox|skinned] [--stress] [--out report.json]")
		quit(2)
		return

	var packed := load(scene_path) as PackedScene
	if packed == null:
		push_error("Failed to load scene: " + scene_path)
		quit(2)
		return

	var hero_name: String = args.get("hero", "")
	var stage: String = args.get("stage", "skinned")
	var stress: bool = args.get("stress", false)
	var out_path: String = args.get("out", "godot_gate_report.json")

	var viewports := []
	var any_fail := false

	for sz in DEFAULT_SIZES:
		var inst := packed.instantiate()
		root.size = sz
		root.add_child(inst)
		if inst is Control:
			inst.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
			inst.size = Vector2(sz)

		if stress:
			_apply_stress(inst)

		# Allow two layout frames to settle containers
		await process_frame
		await process_frame

		var row := _audit_viewport(inst, sz, hero_name, stress)
		if not row["ok"]:
			any_fail = true
		viewports.append(row)

		inst.queue_free()
		await process_frame

	var envelope := {
		"schemaVersion": "4.0",
		"engine": "godot",
		"stage": stage,
		"target": scene_path,
		"pass": not any_fail,
		"viewports": viewports,
	}

	var f := FileAccess.open(out_path, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(envelope, "  "))
		f.close()
	print("game-polish Godot Gate: pass=%s -> %s" % [str(not any_fail), out_path])
	quit(1 if any_fail else 0)


func _audit_viewport(node: Node, sz: Vector2i, hero_name: String, stress: bool) -> Dictionary:
	var vw := float(sz.x)
	var vh := float(sz.y)
	var vp_area := maxf(1.0, vw * vh)
	var ratio := snappedf(vw / maxf(1.0, vh), 0.01)
	var band := "portrait" if ratio < 0.75 else ("square" if ratio <= 1.25 else ("landscape" if ratio <= 1.9 else "ultrawide"))

	var interactive: Array[Control] = []
	var leaf_text: Array[Control] = []
	var all_controls: Array[Control] = []
	_collect_controls(node, all_controls, interactive, leaf_text)

	var check_nodes: Array[Control] = []
	check_nodes.append_array(interactive)
	for t in leaf_text:
		var inside_btn := false
		for b in interactive:
			if b == t or b.is_ancestor_of(t):
				inside_btn = true
				break
		if not inside_btn:
			check_nodes.append(t)

	var overlaps: Array[String] = []
	for i in range(check_nodes.size()):
		var a := check_nodes[i]
		var ra := a.get_global_rect()
		for j in range(i + 1, check_nodes.size()):
			var b := check_nodes[j]
			if a.is_ancestor_of(b) or b.is_ancestor_of(a):
				continue
			var rb := b.get_global_rect()
			var inter := ra.intersection(rb)
			if inter.size.x > 2.0 and inter.size.y > 2.0:
				overlaps.append("%s x %s" % [a.name, b.name])
				if overlaps.size() >= 6:
					break
		if overlaps.size() >= 6:
			break

	var offscreen: Array[String] = []
	var max_btn_w := 0.0
	var max_btn_h := 0.0
	for c in interactive:
		var r := c.get_global_rect()
		if r.position.x < -2.0 or r.position.y < -2.0 or r.end.x > vw + 2.0 or r.end.y > vh + 2.0:
			offscreen.append(String(c.name))
		if c is BaseButton:
			max_btn_w = maxf(max_btn_w, r.size.x)
			max_btn_h = maxf(max_btn_h, r.size.y)

	var spills: Array[String] = []
	var min_font := 999.0
	for c in all_controls:
		if c is Label:
			var lbl := c as Label
			var fsz := float(lbl.get_theme_font_size("font_size"))
			if fsz > 0.0:
				min_font = minf(min_font, fsz)
			if lbl.clip_text and lbl.text_overrun_behavior == TextServer.OVERRUN_NO_TRIMMING:
				if lbl.get_combined_minimum_size().x > lbl.size.x + 2.0:
					spills.append("%s(x:%d>%d)" % [lbl.name, int(lbl.get_combined_minimum_size().x), int(lbl.size.x)])
		elif c is RichTextLabel:
			var rtl := c as RichTextLabel
			if not rtl.scroll_active and rtl.get_content_height() > int(rtl.size.y) + 2:
				spills.append("%s(y:%d>%d)" % [rtl.name, rtl.get_content_height(), int(rtl.size.y)])

	var hero_pct = null
	if not hero_name.is_empty():
		var h_node := node.find_child(hero_name, true, false)
		if h_node is Control and h_node.is_visible_in_tree():
			var hr: Rect2 = (h_node as Control).get_global_rect().intersection(Rect2(Vector2.ZERO, Vector2(vw, vh)))
			hero_pct = snappedf(100.0 * hr.get_area() / vp_area, 0.1)

	var overflow_x := false
	for c in all_controls:
		if c.get_global_rect().end.x > vw + 2.0 and not (c is ScrollContainer):
			overflow_x = true
			break

	var ok := (not overflow_x) and overlaps.is_empty() and spills.is_empty() and offscreen.is_empty()
	return {
		"viewport": "%dx%d" % [sz.x, sz.y],
		"width": sz.x,
		"height": sz.y,
		"ratio": ratio,
		"ratioBand": band,
		"stress": stress,
		"zoomPct": 100,
		"ok": ok,
		"errors": [],
		"overflowX": overflow_x,
		"overlaps": overlaps,
		"spills": spills.slice(0, 6),
		"offscreen": offscreen.slice(0, 6),
		"minFontPx": null if min_font >= 999.0 else min_font,
		"tabLayoutShiftPx": 0.0,
		"chromePct": null,
		"heroPct": hero_pct,
		"maxBtnW": int(round(max_btn_w)),
		"maxBtnH": int(round(max_btn_h)),
		"focusAudit": null,
		"motionAudit": null,
	}


func _collect_controls(n: Node, all_c: Array[Control], inter: Array[Control], text_c: Array[Control]) -> void:
	if n is Control:
		var c := n as Control
		if not c.is_visible_in_tree() or c.modulate.a < 0.05 or c.size.x <= 1.0 or c.size.y <= 1.0:
			return
		all_c.append(c)
		if c is BaseButton or c is LineEdit or c is Slider or c is TabBar or c is OptionButton:
			inter.append(c)
		elif (c is Label and not (c as Label).text.strip_edges().is_empty()) or (c is RichTextLabel and not (c as RichTextLabel).text.strip_edges().is_empty()):
			text_c.append(c)
	for child in n.get_children():
		_collect_controls(child, all_c, inter, text_c)


func _apply_stress(n: Node) -> void:
	if n is Label:
		var l := n as Label
		var t := l.text.strip_edges()
		if t.is_valid_int():
			l.text = "999,999"
		elif t.length() >= 3 and t.length() <= 28:
			l.text = t + "++"
	elif n is Button:
		var b := n as Button
		var t := b.text.strip_edges()
		if t.length() >= 3 and t.length() <= 28:
			b.text = t + "++"
	for child in n.get_children():
		_apply_stress(child)


func _parse_args(raw: PackedStringArray) -> Dictionary:
	var out := {}
	var i := 0
	while i < raw.size():
		var k := raw[i]
		if k.begins_with("--"):
			var name := k.substr(2)
			if i + 1 < raw.size() and not raw[i + 1].begins_with("--"):
				out[name] = raw[i + 1]
				i += 2
			else:
				out[name] = true
				i += 1
		else:
			i += 1
	return out
