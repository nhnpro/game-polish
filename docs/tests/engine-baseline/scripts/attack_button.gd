extends Control
## Big round thumb button, drawn in code. Fires on touch-down for snappy feel
## and shows the attack cooldown as a sweeping overlay.

signal pressed

var cooldown_ratio: float = 0.0:
	set(value):
		var v: float = clampf(value, 0.0, 1.0)
		if not is_equal_approx(v, cooldown_ratio):
			cooldown_ratio = v
			queue_redraw()

var _down: bool = false


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_STOP
	focus_mode = Control.FOCUS_NONE


func _gui_input(event: InputEvent) -> void:
	if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
		if event.pressed:
			_down = true
			pressed.emit()
		else:
			_down = false
		queue_redraw()
		accept_event()


func _notification(what: int) -> void:
	# Never stay visually stuck if the release is lost (pause, focus loss).
	if what == NOTIFICATION_MOUSE_EXIT or what == NOTIFICATION_VISIBILITY_CHANGED:
		if _down:
			_down = false
			queue_redraw()


func _draw() -> void:
	var c: Vector2 = size * 0.5
	var r: float = minf(size.x, size.y) * 0.5 - 6.0
	var sink: float = 6.0 if _down else 0.0
	var face := Color("ff7a33")
	if _down:
		face = face.darkened(0.15)

	# Shadow, lip, face
	draw_circle(c + Vector2(0, 10), r, Color(0, 0, 0, 0.35))
	draw_circle(c + Vector2(0, 8), r, Color("a83c0a"))
	var fc: Vector2 = c + Vector2(0, sink)
	draw_circle(fc, r, face)
	draw_arc(fc, r - 8.0, 0.0, TAU, 64, Color(1, 1, 1, 0.28), 4.0, true)

	# Sword glyph (blade pointing up-right)
	draw_set_transform(fc + Vector2(-4, -8), deg_to_rad(40.0), Vector2.ONE)
	draw_line(Vector2(0, 34), Vector2(0, -52), Color.WHITE, 14.0, true)
	draw_colored_polygon(PackedVector2Array([Vector2(-7, -52), Vector2(7, -52), Vector2(0, -68)]), Color.WHITE)
	draw_line(Vector2(-26, 34), Vector2(26, 34), Color("ffe08a"), 10.0, true)
	draw_line(Vector2(0, 38), Vector2(0, 60), Color("ffe08a"), 10.0, true)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

	# Label
	var font: Font = get_theme_default_font()
	if font != null:
		draw_string(font, Vector2(0.0, fc.y + r * 0.74), "ATTACK", HORIZONTAL_ALIGNMENT_CENTER, size.x, 26, Color.WHITE)

	# Cooldown sweep: a thick arc of radius r/2 and width r fills a pie slice.
	if cooldown_ratio > 0.02:
		var start: float = -PI * 0.5
		draw_arc(fc, r * 0.5, start, start + TAU * cooldown_ratio, 48, Color(0, 0, 0, 0.4), r)
