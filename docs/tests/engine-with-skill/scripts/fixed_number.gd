class_name FixedNumber
extends Control
## A number that changes in place without moving. Every digit is drawn in a
## cell as wide as the widest digit of the font, so the result is tabular
## whatever face the device supplies. The control reserves the width of
## `slot`, the widest value it will ever show, and right-aligns inside it.

var text: String = "0":
	set(v):
		if v != text:
			text = v
			queue_redraw()

## The widest string this number can show, e.g. "99999+" or "00:00".
var slot: String = "000":
	set(v):
		slot = v
		_cell = -1.0
		update_minimum_size()
		queue_redraw()

var font_size: int = Pal.T_VALUE:
	set(v):
		font_size = v
		_cell = -1.0
		update_minimum_size()
		queue_redraw()

var color: Color = Pal.TEXT:
	set(v):
		color = v
		queue_redraw()

var align_right: bool = true
var outline: int = 0

var _cell: float = -1.0


func _init() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	size_flags_vertical = Control.SIZE_SHRINK_CENTER


func _digit_cell() -> float:
	if _cell < 0.0:
		var w := 0.0
		for d in "0123456789":
			w = maxf(w, Pal.text_width(Pal.font_display, d, font_size))
		_cell = ceilf(w)
	return _cell


func _char_cell(ch: String) -> float:
	if ch >= "0" and ch <= "9":
		return _digit_cell()
	# Separators (":", "/", "+", "%", " ") get one fixed narrower cell.
	return ceilf(_digit_cell() * 0.6)


func _string_cells(s: String) -> float:
	var w := 0.0
	for ch in s:
		w += _char_cell(ch)
	return w


func _get_minimum_size() -> Vector2:
	return Vector2(_string_cells(slot), ceilf(font_size * 1.2))


func _draw() -> void:
	var font := Pal.font_display
	var total := _string_cells(text)
	var x := size.x - total if align_right else 0.0
	var cy := size.y * 0.5
	for ch in text:
		var cell := _char_cell(ch)
		var gw := Pal.text_width(font, ch, font_size)
		Pal.draw_text_left(self, font, ch, x + (cell - gw) * 0.5, cy, font_size, color, outline)
		x += cell
