class_name ResultScreen
extends Modal
## Level complete, or lost. One dominant next step, focused by default.
## The summary plays in beats (title, then each line counting up in a fixed
## 0.5 s); any press completes it, and the buttons work throughout.

signal next_requested
signal retry_requested
signal shop_requested

const COUNT_TIME := 0.5
const BEAT := 0.25

var primary_button: ForgeButton
var forge_button: ForgeButton

var _icon: IconView
var _title: Label
var _sub: Label
var _row1: HBoxContainer
var _row1_label: Label
var _row1_value: FixedNumber
var _row2: HBoxContainer
var _row2_value: FixedNumber
var _won: bool = false
var _v1: int = 0
var _v2: int = 0
var _fmt1: String = "time"
var _total: int = 5
var _seq: Tween
var _seq_running: bool = false


func _build() -> void:
	back_closes = false   # there is no layer under a finished level

	var head := VBoxContainer.new()
	head.add_theme_constant_override("separation", Pal.S8)
	_icon = IconView.new()
	_icon.icon_size = 72.0
	_icon.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	head.add_child(_icon)
	# Overflow policy for the heading: wrap, with tight heading leading.
	_title = Pal.make_label("", Pal.T_TITLE, Pal.TEXT, true, true)
	_title.add_theme_constant_override("line_spacing", 0)
	_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	head.add_child(_title)
	_sub = Pal.make_label("", Pal.T_CAPTION, Pal.TEXT_MUTED)
	_sub.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	head.add_child(_sub)
	body.add_child(head)

	var rows := VBoxContainer.new()
	rows.add_theme_constant_override("separation", Pal.S12)
	_row1 = _make_row("", "")
	_row1_label = _row1.get_child(0) as Label
	_row1_value = _row1.get_child(_row1.get_child_count() - 1) as FixedNumber
	_row1_value.slot = "00:00"
	rows.add_child(_row1)
	_row2 = _make_row(tr("Coins earned"), "coin")
	_row2_value = _row2.get_child(_row2.get_child_count() - 1) as FixedNumber
	_row2_value.slot = "99999+"
	rows.add_child(_row2)
	body.add_child(rows)

	primary_button = ForgeButton.make("Next level", "next", ForgeButton.Level.PRIMARY)
	primary_button.activated.connect(_on_primary)
	body.add_child(primary_button)
	forge_button = ForgeButton.make("Visit the forge", "anvil", ForgeButton.Level.SECONDARY)
	forge_button.activated.connect(_on_forge)
	body.add_child(forge_button)
	set_focus_list([primary_button, forge_button], primary_button)


## A stat line: the label is quieter than the value it names, and the value
## is right-aligned in a reserved slot.
func _make_row(label_text: String, icon: String) -> HBoxContainer:
	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", Pal.S8)
	var label := Pal.make_label(label_text, Pal.T_BODY, Pal.TEXT_MUTED)
	label.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	row.add_child(label)
	if icon != "":
		var iv := IconView.new()
		iv.icon_id = icon
		iv.icon_size = 44.0
		iv.color = Pal.BRASS_400
		row.add_child(iv)
	var value := FixedNumber.new()
	value.font_size = Pal.T_VALUE
	row.add_child(value)
	return row


func show_win(level: int, seconds_left: int, earned: int) -> void:
	_won = true
	_icon.icon_id = "flag"
	_icon.color = Pal.EMBER_300
	_title.text = tr("Hall cleared")
	_sub.text = tr("Level %d") % level
	_row1_label.text = tr("Time left")
	_fmt1 = "time"
	_row1_value.slot = "00:00"
	_v1 = seconds_left
	_v2 = earned
	primary_button.label = "Next level"
	primary_button.icon_id = "next"
	Sfx.play("win", 1.0, 0.0, 0.0)
	_start_sequence()


## Losing is shorter and softer: a different title, icon and sound, and the
## first thing offered is another try.
func show_lose(reason: String, level: int, felled: int, total: int, earned: int) -> void:
	_won = false
	_icon.icon_id = "heart_cracked" if reason == "health" else "clock"
	_icon.color = Pal.IRON_200
	_title.text = tr("You fell") if reason == "health" else tr("Out of time")
	_sub.text = tr("Level %d") % level
	_row1_label.text = tr("Golems felled")
	_fmt1 = "count"
	_total = total
	_row1_value.slot = "%d/%d" % [total, total]
	_v1 = felled
	_v2 = earned
	primary_button.label = "Try again"
	primary_button.icon_id = "retry"
	Sfx.play("lose", 1.0, -3.0, 0.0)
	# No count-up on a loss: nothing stands between the player and Retry.
	_finish_sequence()


func _start_sequence() -> void:
	_stop_sequence()
	if Settings.reduced_motion:
		_finish_sequence()
		return
	_seq_running = true
	_set_v1(0)
	_set_v2(0)
	_row1.modulate.a = 0.0
	_row2.modulate.a = 0.0
	_seq = create_tween()
	_seq.tween_interval(BEAT)
	_seq.tween_property(_row1, "modulate:a", 1.0, 0.12)
	_seq.parallel().tween_method(_set_v1, 0, _v1, COUNT_TIME).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	_seq.tween_property(_row2, "modulate:a", 1.0, 0.12)
	_seq.parallel().tween_method(_set_v2, 0, _v2, COUNT_TIME).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	_seq.tween_callback(_finish_sequence)


func _stop_sequence() -> void:
	if _seq != null and _seq.is_valid():
		_seq.kill()
	_seq_running = false


## Jumps to the end state with the exact final values.
func _finish_sequence() -> void:
	_stop_sequence()
	_row1.modulate.a = 1.0
	_row2.modulate.a = 1.0
	_show_v1(_v1)
	_row2_value.text = Pal.fmt_coins(_v2)


func _set_v1(v: float) -> void:
	_show_v1(int(round(v)))
	Sfx.play("count", 1.0, -10.0, 0.0)


func _set_v2(v: float) -> void:
	_row2_value.text = Pal.fmt_coins(int(round(v)))
	Sfx.play("count", 1.1, -10.0, 0.0)


func _show_v1(v: int) -> void:
	if _fmt1 == "time":
		_row1_value.text = Pal.fmt_time(v)
	else:
		_row1_value.text = "%d/%d" % [v, _total]


func _input(event: InputEvent) -> void:
	# Any press completes the summary. The event is not consumed, so a press
	# on a button also does what the button says.
	if not is_open or not _seq_running:
		return
	if Time.get_ticks_msec() < ForgeButton.guard_until_ms:
		return
	var is_press := false
	if event is InputEventScreenTouch or event is InputEventMouseButton \
			or event is InputEventKey or event is InputEventJoypadButton:
		is_press = event.is_pressed() and not event.is_echo()
	if is_press:
		_finish_sequence()


func _on_primary() -> void:
	if not is_open:
		return
	_finish_sequence()
	if _won:
		next_requested.emit()
	else:
		retry_requested.emit()


func _on_forge() -> void:
	if not is_open:
		return
	_finish_sequence()
	shop_requested.emit()
