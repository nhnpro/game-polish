class_name ForgeButton
extends BaseButton
## The game's one button: a forged block with a base edge, a face that sinks
## when pressed, and a top highlight. Draws every state itself.
##
## States: rest, hover (lighter face), pressed (face sinks 6 px, darkens,
## 0.97 scale), focused (cream ring outside the shape), selected (toggle:
## sunk face plus a tick), locked (the "disabled with a reason" state: iron
## face plus a lock icon; a press is answered with `denied`, a deny sound and
## a shake, and the owner shows the reason next to it).
## Loading is not defined: nothing in this prototype waits on anything.

signal activated
signal denied

enum Level { PRIMARY, SECONDARY, TERTIARY }

const EDGE := 8.0         # Pal.S8: visible base under the face
const PRESS_DROP := 6.0
const PRESS_SCALE := 0.97
const PAD_TEXT := 32.0    # Pal.S32
const PAD_ICON := 24.0    # Pal.S24: icon side gets less padding than text side
const GAP := 12.0         # Pal.S12
const RING_GAP := 4.0     # Pal.S4
const RING_W := 6.0
const PRICE_ICON := 36.0

## Presses before this moment are ignored. Set when a screen opens, so the
## press that opened it (or ended the level) cannot activate anything on it.
static var guard_until_ms: int = 0

var label: String = "":
	set(v):
		label = v
		_changed()

var icon_id: String = "":
	set(v):
		icon_id = v
		_changed()

var level: int = Level.SECONDARY:
	set(v):
		level = v
		queue_redraw()

## A price shown on the button itself, with the coin icon. -1 hides it.
var price: int = -1:
	set(v):
		price = v
		_changed()

var locked: bool = false:
	set(v):
		locked = v
		_changed()

var circle: bool = false
var diameter: float = Pal.TOUCH_GAMEPLAY
var stacked: bool = false
var silent: bool = false
var font_size: int = Pal.T_LABEL
var min_width: float = 0.0
## Minimum time between two activations, so a double press fires once.
var repeat_guard_ms: int = 250

var _last_fire_ms: int = -100000
var _deny: float = 0.0
var _deny_tween: Tween
var _box := StyleBoxFlat.new()
var _ring := StyleBoxFlat.new()


func _init() -> void:
	focus_mode = Control.FOCUS_ALL
	_box.anti_aliasing = true
	_ring.anti_aliasing = true
	_ring.draw_center = false
	_ring.border_color = Pal.FOCUS_RING
	_ring.set_border_width_all(int(RING_W))


func _ready() -> void:
	pressed.connect(_on_pressed)
	button_down.connect(_on_down)
	button_up.connect(queue_redraw)
	focus_entered.connect(_on_focus)
	focus_exited.connect(queue_redraw)
	mouse_entered.connect(queue_redraw)
	mouse_exited.connect(queue_redraw)
	Settings.input_mode_changed.connect(queue_redraw)


static func make(text: String, icon: String = "", lvl: int = Level.SECONDARY) -> ForgeButton:
	var b := ForgeButton.new()
	b.label = text
	b.icon_id = icon
	b.level = lvl
	return b


func _on_focus() -> void:
	queue_redraw()
	# Focus moves have their own quiet sound, only for keys and controllers.
	if Settings.keyboard_mode and not silent:
		Sfx.play("ui_focus", 1.0, -10.0)


func _changed() -> void:
	update_minimum_size()
	queue_redraw()


func _on_down() -> void:
	queue_redraw()
	if Time.get_ticks_msec() < guard_until_ms:
		return
	if not silent:
		Sfx.play("ui_down", 1.0, -6.0)
		Settings.haptic_tick()


func _on_pressed() -> void:
	var now := Time.get_ticks_msec()
	if now < guard_until_ms:
		return
	if repeat_guard_ms > 0 and now - _last_fire_ms < repeat_guard_ms:
		return
	_last_fire_ms = now
	if locked:
		Sfx.play("ui_deny", 1.0, -4.0)
		Settings.haptic_reject()
		_play_deny()
		denied.emit()
		return
	if not silent:
		Sfx.play("ui_up", 1.0, -6.0)
	activated.emit()


func _play_deny() -> void:
	if Settings.reduced_motion:
		return
	if _deny_tween != null and _deny_tween.is_valid():
		_deny_tween.kill()
	_deny_tween = create_tween()
	_deny_tween.tween_method(_set_deny, 1.0, 0.0, 0.25)


func _set_deny(v: float) -> void:
	_deny = v
	queue_redraw()


func _icon_px() -> float:
	if stacked:
		return 64.0
	if label == "" and price < 0:
		return 48.0
	# Inline: about 1.4 times the label's capital height.
	return roundf(Pal.cap_height(Pal.font_display, font_size) * 1.4)


func _content_width() -> float:
	var font := Pal.font_display
	var w := 0.0
	var txt := tr(label) if label != "" else ""
	if icon_id != "":
		w += _icon_px()
		if txt != "":
			w += GAP
	if txt != "":
		w += Pal.text_width(font, txt, font_size)
	if price >= 0:
		w += Pal.S24
		if locked:
			w += PRICE_ICON + Pal.S8
		w += PRICE_ICON + Pal.S8 + Pal.text_width(font, str(price), font_size)
	return w


func _pad_left() -> float:
	return PAD_ICON if icon_id != "" else PAD_TEXT


func _pad_right() -> float:
	return PAD_TEXT if (label != "" or price >= 0) else PAD_ICON


func _get_minimum_size() -> Vector2:
	if circle:
		return Vector2(diameter, diameter)
	if stacked:
		var sw := maxf(_icon_px(), Pal.text_width(Pal.font_display, tr(label), font_size))
		return Vector2(maxf(min_width, sw + PAD_ICON * 2.0), 64.0 + Pal.S8 + font_size + PAD_ICON * 2.0)
	if label == "" and price < 0:
		return Vector2(Pal.TOUCH_MIN, Pal.TOUCH_MIN)
	# Sized from content, so a longer translation widens the button.
	return Vector2(maxf(min_width, _content_width() + _pad_left() + _pad_right()), Pal.BUTTON_H)


func _draw() -> void:
	var mode := get_draw_mode()
	var down := mode == DRAW_PRESSED or mode == DRAW_HOVER_PRESSED
	var hover := mode == DRAW_HOVER
	var radius: int = int(minf(size.x, size.y) * 0.5) if circle else Pal.R_L

	var face_col := Pal.IRON_600
	var edge_col := Pal.IRON_900
	var hi_col := Pal.IRON_400
	var text_col := Pal.TEXT
	var border := 0
	var border_col := Pal.IRON_400   # 3:1 or better against every surface a button sits on
	if locked:
		border = 2
		border_col = Pal.IRON_500
		face_col = Pal.IRON_700
		edge_col = Pal.IRON_950
		hi_col = Pal.IRON_600
		text_col = Pal.IRON_300
		if down:
			face_col = Pal.IRON_800
	else:
		match level:
			Level.PRIMARY:
				face_col = Pal.EMBER_500
				edge_col = Pal.EMBER_700
				hi_col = Pal.EMBER_200
				text_col = Pal.TEXT_ON_EMBER
				if hover:
					face_col = Pal.EMBER_400
				if down:
					face_col = Pal.EMBER_600
			Level.SECONDARY:
				border = 2
				if hover:
					face_col = Pal.IRON_500
				if down:
					face_col = Pal.IRON_700
			Level.TERTIARY:
				face_col = Pal.IRON_800
				edge_col = Pal.IRON_950
				hi_col = Pal.IRON_600
				text_col = Pal.IRON_200
				border = 2
				if hover:
					face_col = Pal.IRON_700
				if down:
					face_col = Pal.IRON_900

	var s := PRESS_SCALE if (down and not Settings.reduced_motion) else 1.0
	var shake_x := sin(_deny * PI * 4.0) * 6.0 * _deny
	draw_set_transform(size * 0.5 * (1.0 - s) + Vector2(shake_x, 0.0), 0.0, Vector2(s, s))

	# Base edge: the part of the block the face sinks into.
	_box.set_corner_radius_all(radius)
	_box.set_border_width_all(0)
	_box.bg_color = edge_col
	draw_style_box(_box, Rect2(Vector2.ZERO, size))

	# Face.
	var drop := PRESS_DROP if down else 0.0
	var face := Rect2(0.0, drop, size.x, size.y - EDGE)
	_box.bg_color = face_col
	_box.set_border_width_all(border)
	_box.border_color = border_col
	draw_style_box(_box, face)

	# Highlight along the top of the face: light comes from above.
	if circle:
		var fc := face.position + face.size * 0.5
		draw_arc(fc, minf(face.size.x, face.size.y) * 0.5 - 8.0, PI * 1.2, PI * 1.8, 16, hi_col, 3.0, true)
	else:
		var hy := face.position.y + 6.0
		draw_line(Vector2(radius, hy), Vector2(size.x - radius, hy), hi_col, 3.0, true)

	_draw_content(face, text_col)

	# Selected (toggle buttons): a tick in the corner as the second cue.
	if toggle_mode and button_pressed:
		Icons.paint(self, "check", Vector2(size.x - 28.0, face.position.y + 28.0), 24.0, text_col)

	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

	# Focus ring: RING_GAP outside the shape, so its radius is the shape's
	# radius plus the distance out. Shown only for keys and controllers.
	if has_focus() and Settings.keyboard_mode:
		var out := RING_GAP + RING_W
		_ring.set_corner_radius_all(radius + int(out))
		draw_style_box(_ring, Rect2(Vector2.ZERO, size).grow(out))


func _draw_content(face: Rect2, col: Color) -> void:
	var font := Pal.font_display
	var txt := tr(label) if label != "" else ""
	var cx := face.position.x + face.size.x * 0.5
	var cy := face.position.y + face.size.y * 0.5
	var icon_px := _icon_px()

	if stacked:
		var cap := Pal.cap_height(font, font_size)
		var block := icon_px + Pal.S8 + cap
		var top := cy - block * 0.5
		Icons.paint(self, icon_id, Vector2(cx, top + icon_px * 0.5), icon_px, col)
		Pal.draw_text_centered(self, font, txt, Vector2(cx, top + icon_px + Pal.S8 + cap * 0.5), font_size, col)
		return

	var pad_l := _pad_left()
	var pad_r := _pad_right()
	var x := face.position.x + pad_l + (face.size.x - pad_l - pad_r - _content_width()) * 0.5
	if icon_id != "":
		# The icon's centre sits on the label's capital-height centre (cy).
		Icons.paint(self, icon_id, Vector2(x + icon_px * 0.5, cy), icon_px, col)
		x += icon_px
		if txt != "":
			x += GAP
	if txt != "":
		x += Pal.draw_text_left(self, font, txt, x, cy, font_size, col)
	if price >= 0:
		x += Pal.S24
		var price_col := col
		var coin_col := col
		if locked:
			# Unaffordable: a lock icon and a colour change, never colour alone.
			Icons.paint(self, "lock", Vector2(x + PRICE_ICON * 0.5, cy), PRICE_ICON, Pal.BLOOD_300)
			x += PRICE_ICON + Pal.S8
			price_col = Pal.BLOOD_300
			coin_col = Pal.BRASS_400
		Icons.paint(self, "coin", Vector2(x + PRICE_ICON * 0.5, cy), PRICE_ICON, coin_col)
		x += PRICE_ICON + Pal.S8
		Pal.draw_text_left(self, font, str(price), x, cy, font_size, price_col)
