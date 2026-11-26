class_name IconView
extends Control
## Shows one icon from the Icons family at a fixed size.

var icon_id: String = "":
	set(v):
		icon_id = v
		queue_redraw()

var icon_size: float = 44.0:
	set(v):
		icon_size = v
		update_minimum_size()
		queue_redraw()

var color: Color = Pal.TEXT:
	set(v):
		color = v
		queue_redraw()

## Draw-time scale used for the "pop" reaction. Not a layout scale, so
## containers cannot reset it.
var pop: float = 1.0:
	set(v):
		pop = v
		queue_redraw()

var _tween: Tween


func _init() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	size_flags_vertical = Control.SIZE_SHRINK_CENTER


func _get_minimum_size() -> Vector2:
	return Vector2(icon_size, icon_size)


func _draw() -> void:
	Icons.paint(self, icon_id, size * 0.5, icon_size * pop, color)


## A quick overshoot and settle. With reduced motion the icon does not move.
func play_pop(peak: float = 1.25) -> void:
	if Settings.reduced_motion:
		return
	if _tween != null and _tween.is_valid():
		_tween.kill()
	pop = peak
	_tween = create_tween()
	_tween.tween_property(self, "pop", 1.0, 0.22).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
