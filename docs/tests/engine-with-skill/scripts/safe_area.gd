class_name SafeArea
extends MarginContainer
## Insets its children by the platform's reported safe area (notch, cutout,
## rounded corners, home indicator), read at run time. Backgrounds are drawn
## by nodes outside this container, so they still reach the screen edges.
## On very wide screens it also caps the content to a central column.

const MIN_SIDE := 24          # Pal.S24: floor when the device reports no inset
const MIN_BOTTOM := 48        # Pal.S48: keeps controls above the home-gesture strip
const MAX_CONTENT_WIDTH := 880.0


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	get_viewport().size_changed.connect(_apply)
	_apply()


func _apply() -> void:
	var vp := get_viewport_rect().size
	var left := 0.0
	var top := 0.0
	var right := 0.0
	var bottom := 0.0
	if OS.has_feature("mobile"):
		var screen := DisplayServer.screen_get_size()
		var safe := DisplayServer.get_display_safe_area()
		if screen.x > 0 and screen.y > 0 and safe.size.x > 0 and safe.size.y > 0:
			var sx := vp.x / float(screen.x)
			var sy := vp.y / float(screen.y)
			left = maxf(0.0, safe.position.x * sx)
			top = maxf(0.0, safe.position.y * sy)
			right = maxf(0.0, (screen.x - safe.end.x) * sx)
			bottom = maxf(0.0, (screen.y - safe.end.y) * sy)
	left = maxf(left, MIN_SIDE)
	right = maxf(right, MIN_SIDE)
	top = maxf(top, MIN_SIDE)
	bottom = maxf(bottom + Pal.S16, MIN_BOTTOM)
	var extra := maxf(0.0, (vp.x - left - right - MAX_CONTENT_WIDTH) * 0.5)
	add_theme_constant_override("margin_left", int(left + extra))
	add_theme_constant_override("margin_right", int(right + extra))
	add_theme_constant_override("margin_top", int(top))
	add_theme_constant_override("margin_bottom", int(bottom))
