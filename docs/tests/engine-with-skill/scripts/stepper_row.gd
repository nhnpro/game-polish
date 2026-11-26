class_name StepperRow
extends VBoxContainer
## One settings row: name, a one-line description, and a stepped value with
## minus and plus buttons. The whole row is a single focus stop: left and
## right change the value (a held key repeats), up and down leave the row.
## The value is always written out ("Off", "50%", "On"), never colour only.

signal value_changed(index: int)

const VALUE_WIDTH := 128.0
const RING_W := 6.0
const RING_OUT := 8.0   # Pal.S8

var index: int = 0
var _labels: Array = []
var _value: Label
var _minus: ForgeButton
var _plus: ForgeButton
var _ring := StyleBoxFlat.new()


func _init() -> void:
	focus_mode = Control.FOCUS_ALL
	add_theme_constant_override("separation", Pal.S4)
	_ring.draw_center = false
	_ring.anti_aliasing = true
	_ring.border_color = Pal.FOCUS_RING
	_ring.set_border_width_all(int(RING_W))
	_ring.set_corner_radius_all(Pal.R_L + int(RING_OUT))


func setup(title: String, description: String, labels: Array, start: int) -> void:
	_labels = labels
	var line := HBoxContainer.new()
	line.add_theme_constant_override("separation", Pal.S8)
	var name_label := Pal.make_label(title, Pal.T_BODY, Pal.TEXT, false, true)
	name_label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	name_label.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	line.add_child(name_label)
	_minus = _step_button("minus", -1)
	line.add_child(_minus)
	_value = Pal.make_label("", Pal.T_LABEL, Pal.TEXT, true)
	_value.custom_minimum_size = Vector2(VALUE_WIDTH, 0.0)
	_value.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_value.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	line.add_child(_value)
	_plus = _step_button("plus", 1)
	line.add_child(_plus)
	add_child(line)
	add_child(Pal.make_label(description, Pal.T_CAPTION, Pal.TEXT_MUTED, false, true))
	set_index(start)
	focus_entered.connect(_on_focus)
	focus_exited.connect(queue_redraw)
	Settings.input_mode_changed.connect(queue_redraw)


func _on_focus() -> void:
	queue_redraw()
	if Settings.keyboard_mode:
		Sfx.play("ui_focus", 1.0, -10.0)


func _step_button(icon: String, dir: int) -> ForgeButton:
	var b := ForgeButton.make("", icon, ForgeButton.Level.SECONDARY)
	b.focus_mode = Control.FOCUS_NONE
	b.silent = true
	b.repeat_guard_ms = 60
	b.activated.connect(step.bind(dir))
	b.denied.connect(grab_focus)
	return b


func set_index(i: int) -> void:
	index = clampi(i, 0, _labels.size() - 1)
	_value.text = str(_labels[index])
	# At an end of the range the button reads as unavailable and answers a
	# press with the deny sound; the value beside it says why.
	_minus.locked = index <= 0
	_plus.locked = index >= _labels.size() - 1


func step(dir: int) -> void:
	grab_focus()
	var next := clampi(index + dir, 0, _labels.size() - 1)
	if next == index:
		Sfx.play("ui_deny", 1.0, -6.0)
		return
	set_index(next)
	Sfx.play("step", 1.0 + 0.04 * float(index), -6.0, 0.0)
	Settings.haptic_tick()
	value_changed.emit(index)


func _gui_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_left", true):
		step(-1)
		accept_event()
	elif event.is_action_pressed("ui_right", true):
		step(1)
		accept_event()


func _draw() -> void:
	if has_focus() and Settings.keyboard_mode:
		draw_style_box(_ring, Rect2(Vector2.ZERO, size).grow(RING_OUT))
