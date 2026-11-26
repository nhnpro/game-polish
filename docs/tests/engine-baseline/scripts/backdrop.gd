extends Node2D
## Dusk arena background, drawn in code and resized to the visible viewport.

var _size: Vector2 = Vector2(720, 1280)
var _ground_y: float = 760.0


func set_layout(view_size: Vector2, ground_y: float) -> void:
	_size = view_size
	_ground_y = ground_y
	queue_redraw()


func _draw() -> void:
	# Bleed past the edges so screen shake never reveals the clear colour.
	var m: float = 60.0
	var w: float = _size.x
	var h: float = _size.y
	var horizon: float = _ground_y - 40.0

	var top := Color("141a3c")
	var low := Color("4a3a78")
	draw_polygon(
		PackedVector2Array([Vector2(-m, -m), Vector2(w + m, -m), Vector2(w + m, horizon), Vector2(-m, horizon)]),
		PackedColorArray([top, top, low, low]))

	# Moon and a few stars (fixed fractions of the view, so they scale with it)
	draw_circle(Vector2(w * 0.78, h * 0.2), 54.0, Color("fff3c4"))
	draw_circle(Vector2(w * 0.78 - 18.0, h * 0.2 - 10.0), 46.0, Color(0.16, 0.14, 0.34, 0.35))
	var stars := [Vector2(0.12, 0.16), Vector2(0.3, 0.24), Vector2(0.45, 0.14), Vector2(0.6, 0.3),
		Vector2(0.9, 0.34), Vector2(0.2, 0.36), Vector2(0.52, 0.4), Vector2(0.08, 0.3)]
	for s in stars:
		draw_circle(Vector2(w * s.x, h * s.y), 3.0, Color(1, 1, 1, 0.7))

	# Hills
	draw_circle(Vector2(w * 0.15, horizon + 190.0), 300.0, Color("2a2a5a"))
	draw_circle(Vector2(w * 0.85, horizon + 230.0), 330.0, Color("25254f"))

	# Ground
	draw_rect(Rect2(-m, horizon, w + m * 2.0, h - horizon + m), Color("1f3a3d"))
	draw_rect(Rect2(-m, horizon, w + m * 2.0, 14.0), Color("3f7a5c"))
	draw_rect(Rect2(-m, _ground_y + 70.0, w + m * 2.0, h), Color("172b30"))
