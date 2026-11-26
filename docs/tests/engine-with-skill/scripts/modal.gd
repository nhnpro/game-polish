class_name Modal
extends Control
## Base for every dialog. One frame, one behaviour:
## - a scrim that blocks all input to what is behind;
## - takes focus on open, keeps it inside (explicit wrapped links), and
##   gives it back to the opener on close;
## - enters from 0.93 scale with ease-out in 0.22 s, leaves in 0.14 s, and
##   never blocks input while it moves;
## - an input guard, so the press that opened it cannot press anything on it.
## Subclasses fill `body` in _build().

signal closed(modal: Modal)

const OPEN_TIME := 0.22
const CLOSE_TIME := 0.14
const START_SCALE := 0.93
const PANEL_WIDTH := 640.0

@onready var scrim: ColorRect = $Scrim
@onready var holder: Control = $Holder
@onready var panel: PanelContainer = $Holder/Safe/Center/Panel
@onready var body: VBoxContainer = $Holder/Safe/Center/Panel/Body

var is_open: bool = false
## Whether Back (Esc, B, Android back) closes this dialog.
var back_closes: bool = true
var close_button: ForgeButton

var _opener: Control
var _default_focus: Control
var _tween: Tween


func _ready() -> void:
	visible = false
	scrim.color = Pal.SCRIM
	scrim.mouse_filter = Control.MOUSE_FILTER_STOP
	holder.mouse_filter = Control.MOUSE_FILTER_IGNORE
	panel.custom_minimum_size = Vector2(PANEL_WIDTH, 0.0)
	panel.add_theme_stylebox_override("panel", Pal.panel_box())
	body.add_theme_constant_override("separation", Pal.S24)
	_build()


## Override: add the dialog's content to `body`.
func _build() -> void:
	pass


## Title on the left, close control on the right: the same place in every
## closable dialog.
func add_header(title: String) -> HBoxContainer:
	var head := HBoxContainer.new()
	head.add_theme_constant_override("separation", Pal.S16)
	var label := Pal.make_label(title, Pal.T_TITLE, Pal.TEXT, true, true)
	label.add_theme_constant_override("line_spacing", 0)
	label.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	head.add_child(label)
	close_button = ForgeButton.make("", "close", ForgeButton.Level.TERTIARY)
	close_button.tooltip_text = tr("Close")
	close_button.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	close_button.activated.connect(close)
	head.add_child(close_button)
	body.add_child(head)
	return head


## Links the controls into one wrapping vertical list, in visual order, so
## focus can never leave the dialog.
func set_focus_list(list: Array, default_focus: Control) -> void:
	var live: Array[Control] = []
	for item in list:
		var c: Control = item
		if c != null and c.visible:
			live.append(c)
	var n := live.size()
	for i in n:
		var c := live[i]
		var prev := live[(i - 1 + n) % n]
		var next := live[(i + 1) % n]
		c.focus_neighbor_top = c.get_path_to(prev)
		c.focus_neighbor_bottom = c.get_path_to(next)
		c.focus_neighbor_left = c.get_path_to(c)
		c.focus_neighbor_right = c.get_path_to(c)
		c.focus_previous = c.get_path_to(prev)
		c.focus_next = c.get_path_to(next)
	_default_focus = default_focus


func open(opener: Control = null, guard_ms: int = 300) -> void:
	_opener = opener
	is_open = true
	visible = true
	ForgeButton.guard_until_ms = Time.get_ticks_msec() + guard_ms
	Sfx.play("open", 1.0, -8.0)
	_kill_tween()
	holder.pivot_offset = get_viewport_rect().size * 0.5
	scrim.modulate.a = 0.0
	holder.modulate.a = 0.0
	holder.scale = Vector2.ONE if Settings.reduced_motion else Vector2(START_SCALE, START_SCALE)
	_tween = create_tween().set_parallel(true).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	_tween.tween_property(scrim, "modulate:a", 1.0, OPEN_TIME)
	_tween.tween_property(holder, "modulate:a", 1.0, OPEN_TIME)
	_tween.tween_property(holder, "scale", Vector2.ONE, OPEN_TIME)
	focus_default.call_deferred()


func focus_default() -> void:
	if is_open and is_instance_valid(_default_focus) and _default_focus.is_visible_in_tree():
		_default_focus.grab_focus()


func close() -> void:
	if not is_open:
		return
	is_open = false
	Sfx.play("close", 1.0, -8.0)
	_kill_tween()
	_tween = create_tween().set_parallel(true).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_CUBIC)
	_tween.tween_property(scrim, "modulate:a", 0.0, CLOSE_TIME)
	_tween.tween_property(holder, "modulate:a", 0.0, CLOSE_TIME)
	_tween.chain().tween_callback(_finish_close)


func _finish_close() -> void:
	visible = false
	var opener := _opener
	_opener = null
	closed.emit(self)
	if is_instance_valid(opener) and opener.is_visible_in_tree() and opener.focus_mode != Control.FOCUS_NONE:
		opener.grab_focus()


func _kill_tween() -> void:
	if _tween != null and _tween.is_valid():
		_tween.kill()
