class_name WavePips
extends Control
## Level progress as a row of pips: a felled golem is a solid diamond, the
## current one an outlined diamond with a dot, the rest small outlines.
## Shape carries the state; colour only repeats it.

const PIP := 28.0
const GAP := 8.0   # Pal.S8

var total: int = 5
var felled: int = 0


func _init() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	size_flags_vertical = Control.SIZE_SHRINK_CENTER


func set_progress(done: int, of: int) -> void:
	felled = done
	if of != total:
		total = of
		update_minimum_size()
	queue_redraw()


func _get_minimum_size() -> Vector2:
	return Vector2(total * PIP + (total - 1) * GAP, PIP)


func _diamond(c: Vector2, r: float) -> PackedVector2Array:
	return PackedVector2Array([c + Vector2(0, -r), c + Vector2(r, 0), c + Vector2(0, r), c + Vector2(-r, 0)])


func _draw() -> void:
	var x0 := (size.x - _get_minimum_size().x) * 0.5
	for i in total:
		var c := Vector2(x0 + PIP * 0.5 + i * (PIP + GAP), size.y * 0.5).round()
		if i < felled:
			draw_colored_polygon(_diamond(c, 12.0), Pal.IRON_100)
		elif i == felled:
			var d := _diamond(c, 12.0)
			d.append(d[0])
			draw_polyline(d, Pal.IRON_100, 3.0, true)
			draw_circle(c, 3.0, Pal.IRON_100)
		else:
			var d2 := _diamond(c, 8.0)
			d2.append(d2[0])
			draw_polyline(d2, Pal.IRON_400, 3.0, true)
