extends CanvasLayer
## End-of-level screen: "Level complete" with stars and stats, or the fail state.
## Runs while the tree is paused (process_mode = Always in the scene).

signal continue_pressed
signal shop_pressed

const UITheme := preload("res://scripts/ui_theme.gd")
@onready var _root: Control = %Root
@onready var _panel: PanelContainer = %Panel
@onready var _subtitle: Label = %Subtitle
@onready var _title: Label = %Title
@onready var _stars: Control = %Stars
@onready var _kills_value: Label = %KillsValue
@onready var _time_value: Label = %TimeValue
@onready var _bonus_value: Label = %BonusValue
@onready var _coins_value: Label = %CoinsValue
@onready var _continue_button: Button = %ContinueButton
@onready var _shop_button: Button = %ShopButton

var _anim: Tween


func _ready() -> void:
	_root.theme = UITheme.make()
	_continue_button.pressed.connect(func() -> void: continue_pressed.emit())
	_shop_button.pressed.connect(func() -> void: shop_pressed.emit())
	_panel.resized.connect(func() -> void: _panel.pivot_offset = _panel.size * 0.5)
	# Coins can change while this is open (shop purchases).
	GameState.coins_changed.connect(func(amount: int) -> void: _coins_value.text = str(amount))


## data keys: won, title, level, kills, target, time_left, bonus, stars
func show_result(data: Dictionary) -> void:
	var won: bool = data["won"]
	_subtitle.text = "LEVEL %d" % int(data["level"])
	_title.text = str(data["title"])
	_title.add_theme_color_override("font_color", UITheme.GOLD if won else UITheme.RED)
	_kills_value.text = "%d / %d" % [int(data["kills"]), int(data["target"])]
	_time_value.text = GameState.format_time(float(data["time_left"]))
	_bonus_value.text = "+%d coins" % int(data["bonus"])
	_coins_value.text = str(GameState.coins)
	_continue_button.text = "NEXT LEVEL" if won else "TRY AGAIN"

	_stars.filled = int(data["stars"])
	_stars.progress = 0.0

	visible = true
	if _anim != null and _anim.is_valid():
		_anim.kill()
	_root.modulate.a = 0.0
	_panel.pivot_offset = _panel.size * 0.5
	_panel.scale = Vector2(0.88, 0.88)
	_anim = create_tween()
	_anim.set_parallel(true)
	_anim.tween_property(_root, "modulate:a", 1.0, 0.2)
	_anim.tween_property(_panel, "scale", Vector2.ONE, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	_anim.tween_property(_stars, "progress", 3.0, 0.9).set_delay(0.3)


func hide_screen() -> void:
	if _anim != null and _anim.is_valid():
		_anim.kill()
	visible = false
