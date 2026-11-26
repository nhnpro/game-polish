class_name OptionsPopup
extends Modal
## Options, which is also the pause screen. It can be opened before the
## first strike, so every feedback setting is reachable before play starts.
## Each change is applied, previewed and saved at once.

signal preview(kind: String)

const PERCENT := ["Off", "25%", "50%", "75%", "100%"]

var resume_button: ForgeButton
var reset_button: ForgeButton

var _shake: StepperRow
var _flash: StepperRow
var _haptics: StepperRow
var _volume: StepperRow
var _motion: StepperRow


func _build() -> void:
	add_header(tr("Options"))

	var rows := VBoxContainer.new()
	rows.add_theme_constant_override("separation", Pal.S16)
	_shake = _add_row(rows, tr("Screen shake"), tr("How hard a hit rattles the view."), _percent_labels(), _to_index(Settings.shake))
	_flash = _add_row(rows, tr("Flashes"), tr("Hit flashes and the red edge glow."), _percent_labels(), _to_index(Settings.flash))
	_haptics = _add_row(rows, tr("Vibration"), tr("How strongly the phone buzzes on hits."), _percent_labels(), _to_index(Settings.haptics))
	_volume = _add_row(rows, tr("Sound"), tr("Volume of every sound effect."), _percent_labels(), _to_index(Settings.volume))
	_motion = _add_row(rows, tr("Reduced motion"), tr("Fades replace slides, pops and flying coins."), [tr("Off"), tr("On")], 1 if Settings.reduced_motion else 0)
	body.add_child(rows)

	_shake.value_changed.connect(func(i: int) -> void:
		Settings.shake = _to_value(i)
		_commit("shake"))
	_flash.value_changed.connect(func(i: int) -> void:
		Settings.flash = _to_value(i)
		_commit("flash"))
	_haptics.value_changed.connect(func(i: int) -> void:
		Settings.haptics = _to_value(i)
		_commit("haptics"))
	_volume.value_changed.connect(func(i: int) -> void:
		Settings.volume = _to_value(i)
		_commit("volume"))
	_motion.value_changed.connect(func(i: int) -> void:
		Settings.reduced_motion = i == 1
		_commit("motion"))

	resume_button = ForgeButton.make("Back to the fight", "", ForgeButton.Level.PRIMARY)
	resume_button.activated.connect(close)
	body.add_child(resume_button)
	reset_button = ForgeButton.make("Restore defaults", "", ForgeButton.Level.TERTIARY)
	reset_button.activated.connect(_on_reset)
	body.add_child(reset_button)

	set_focus_list([close_button, _shake, _flash, _haptics, _volume, _motion, resume_button, reset_button], resume_button)


func _percent_labels() -> Array:
	var out: Array = []
	for s: String in PERCENT:
		out.append(tr(s))
	return out


func _add_row(parent: Container, title: String, description: String, labels: Array, start: int) -> StepperRow:
	var row := StepperRow.new()
	row.setup(title, description, labels, start)
	parent.add_child(row)
	return row


func _to_index(v: float) -> int:
	return clampi(int(round(v * 4.0)), 0, 4)


func _to_value(i: int) -> float:
	return float(i) / 4.0


func _commit(kind: String) -> void:
	Settings.commit()
	preview.emit(kind)


func _on_reset() -> void:
	if not is_open:
		return
	Settings.reset_to_defaults()
	_shake.set_index(_to_index(Settings.shake))
	_flash.set_index(_to_index(Settings.flash))
	_haptics.set_index(_to_index(Settings.haptics))
	_volume.set_index(_to_index(Settings.volume))
	_motion.set_index(1 if Settings.reduced_motion else 0)
	preview.emit("volume")
