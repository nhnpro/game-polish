extends RefCounted
## Builds the one shared UI theme in code (no binary or imported assets).

const TEXT := Color("f2f4ff")
const TEXT_DIM := Color("9aa3c7")
const PANEL := Color("1b2240")
const PANEL_EDGE := Color("3b4780")
const ROW := Color("262f57")
const GOLD := Color("ffc83d")
const BLUE := Color("3d6bff")
const GREEN := Color("35c46a")
const RED := Color("ff5a5a")
const ORANGE := Color("ff7a33")

static var _theme: Theme


static func make() -> Theme:
	if _theme != null:
		return _theme
	var t := Theme.new()
	t.default_font_size = 28

	# Labels
	t.set_color("font_color", "Label", TEXT)
	t.set_type_variation("TitleLabel", "Label")
	t.set_font_size("font_size", "TitleLabel", 52)
	t.set_color("font_color", "TitleLabel", TEXT)
	t.set_type_variation("DimLabel", "Label")
	t.set_font_size("font_size", "DimLabel", 24)
	t.set_color("font_color", "DimLabel", TEXT_DIM)
	t.set_type_variation("ValueLabel", "Label")
	t.set_font_size("font_size", "ValueLabel", 34)
	t.set_color("font_color", "ValueLabel", GOLD)

	# Panels
	var panel := box(PANEL, 28, 28.0, 28.0)
	panel.border_color = PANEL_EDGE
	panel.set_border_width_all(3)
	panel.shadow_color = Color(0, 0, 0, 0.45)
	panel.shadow_size = 18
	t.set_stylebox("panel", "PanelContainer", panel)
	t.set_type_variation("HudPanel", "PanelContainer")
	t.set_stylebox("panel", "HudPanel", box(Color(0.06, 0.08, 0.18, 0.78), 20, 14.0, 10.0))
	t.set_type_variation("RowPanel", "PanelContainer")
	t.set_stylebox("panel", "RowPanel", box(ROW, 20, 20.0, 16.0))

	# Buttons
	_style_button(t, "Button", BLUE, 30)
	t.set_type_variation("PrimaryButton", "Button")
	_style_button(t, "PrimaryButton", GREEN, 36)
	t.set_type_variation("BuyButton", "Button")
	_style_button(t, "BuyButton", Color("e09a12"), 32)

	# Health bar
	t.set_stylebox("background", "ProgressBar", box(Color(0, 0, 0, 0.55), 12))
	t.set_stylebox("fill", "ProgressBar", box(GREEN, 12))
	_theme = t
	return t


static func box(color: Color, radius: int, pad_h: float = 0.0, pad_v: float = 0.0) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = color
	sb.set_corner_radius_all(radius)
	sb.content_margin_left = pad_h
	sb.content_margin_right = pad_h
	sb.content_margin_top = pad_v
	sb.content_margin_bottom = pad_v
	sb.anti_aliasing = true
	return sb


static func _style_button(t: Theme, type: String, base: Color, font_size: int) -> void:
	var normal := box(base, 22, 24.0, 14.0)
	normal.border_color = base.darkened(0.4)
	normal.border_width_bottom = 7
	var hover := normal.duplicate() as StyleBoxFlat
	hover.bg_color = base.lightened(0.08)
	# Pressed: the "lip" moves from the bottom to the top so the face appears to sink.
	var pressed := box(base.darkened(0.18), 22, 24.0, 14.0)
	pressed.border_color = Color(0, 0, 0, 0)
	pressed.border_width_top = 7
	var disabled := box(Color("3a4060"), 22, 24.0, 14.0)
	disabled.border_color = Color("2a2f48")
	disabled.border_width_bottom = 7
	t.set_stylebox("normal", type, normal)
	t.set_stylebox("hover", type, hover)
	t.set_stylebox("pressed", type, pressed)
	t.set_stylebox("disabled", type, disabled)
	t.set_stylebox("focus", type, StyleBoxEmpty.new())
	t.set_font_size("font_size", type, font_size)
	t.set_color("font_color", type, Color.WHITE)
	t.set_color("font_hover_color", type, Color.WHITE)
	t.set_color("font_pressed_color", type, Color(1, 1, 1, 0.85))
	t.set_color("font_focus_color", type, Color.WHITE)
	t.set_color("font_disabled_color", type, Color("8088a8"))
