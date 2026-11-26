extends Node
## Autoload "Settings". Player-controlled multipliers for every feedback
## channel, saved on change. Also tracks which input device is active so the
## focus ring shows only for keys and controllers.

signal changed
signal input_mode_changed

const PATH := "user://settings.cfg"
const DEFAULTS := {
	"shake": 1.0,
	"flash": 1.0,
	"haptics": 1.0,
	"volume": 0.75,
	"reduced_motion": false,
}

var shake: float = 1.0
var flash: float = 1.0
var haptics: float = 1.0
var volume: float = 0.75
var reduced_motion: bool = false

## True while the last input came from a keyboard or controller.
var keyboard_mode: bool = false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	keyboard_mode = not DisplayServer.is_touchscreen_available()
	load_settings()


func _input(event: InputEvent) -> void:
	var kb := keyboard_mode
	if event is InputEventKey or event is InputEventJoypadButton:
		kb = true
	elif event is InputEventJoypadMotion:
		if absf((event as InputEventJoypadMotion).axis_value) > 0.5:
			kb = true
	elif event is InputEventScreenTouch or event is InputEventMouseButton:
		kb = false
	if kb != keyboard_mode:
		keyboard_mode = kb
		input_mode_changed.emit()


func load_settings() -> void:
	var cfg := ConfigFile.new()
	if cfg.load(PATH) != OK:
		return
	shake = clampf(float(cfg.get_value("feel", "shake", shake)), 0.0, 1.0)
	flash = clampf(float(cfg.get_value("feel", "flash", flash)), 0.0, 1.0)
	haptics = clampf(float(cfg.get_value("feel", "haptics", haptics)), 0.0, 1.0)
	volume = clampf(float(cfg.get_value("audio", "volume", volume)), 0.0, 1.0)
	reduced_motion = bool(cfg.get_value("feel", "reduced_motion", reduced_motion))


func save_settings() -> void:
	var cfg := ConfigFile.new()
	cfg.set_value("feel", "shake", shake)
	cfg.set_value("feel", "flash", flash)
	cfg.set_value("feel", "haptics", haptics)
	cfg.set_value("feel", "reduced_motion", reduced_motion)
	cfg.set_value("audio", "volume", volume)
	cfg.save(PATH)


## Called after any value is written. Saves at once, so there is never an
## unsaved state to guard.
func commit() -> void:
	save_settings()
	changed.emit()


func reset_to_defaults() -> void:
	shake = DEFAULTS["shake"]
	flash = DEFAULTS["flash"]
	haptics = DEFAULTS["haptics"]
	volume = DEFAULTS["volume"]
	reduced_motion = DEFAULTS["reduced_motion"]
	commit()


# The three interface haptic patterns. Each has one meaning everywhere.
const TICK_MS := 8      # light tick: a press goes down, a step, a coin lands
const THUMP_MS := 30    # medium thump: a confirm that changed something
const PULSE_MS := 20    # sharp double pulse: rejected or locked
const PULSE_GAP := 0.07


func haptic_tick() -> void:
	vibrate(TICK_MS)


func haptic_thump() -> void:
	vibrate(THUMP_MS)


func haptic_reject() -> void:
	if haptics <= 0.0:
		return
	vibrate(PULSE_MS)
	get_tree().create_timer(PULSE_GAP).timeout.connect(vibrate.bind(PULSE_MS))


## Haptic pulse, scaled by the player's setting. Zero means off. Gameplay
## impacts call this directly with a length that follows their tier.
func vibrate(ms: int) -> void:
	if haptics <= 0.0:
		return
	Input.vibrate_handheld(maxi(1, int(ms * haptics)))
