extends CanvasLayer
## In-game HUD: health, timer, coins, level progress, attack and shop buttons.

signal attack_pressed
signal shop_pressed

const BASE_MARGIN := 24.0
const BOTTOM_MARGIN := 32.0
const LOW_TIME := 10.0

const UITheme := preload("res://scripts/ui_theme.gd")
@onready var _root: Control = %Root
@onready var _safe: MarginContainer = %Safe
@onready var _health_bar: ProgressBar = %HealthBar
@onready var _health_label: Label = %HealthLabel
@onready var _timer_label: Label = %TimerLabel
@onready var _coin_label: Label = %CoinLabel
@onready var _level_label: Label = %LevelLabel
@onready var _kills_label: Label = %KillsLabel
@onready var _attack_button: Control = %AttackButton
@onready var _shop_button: Button = %ShopButton

var _health_fill: StyleBoxFlat
var _shown_coins: int = -1
var _shown_seconds: int = -1
var _coin_tween: Tween


func _ready() -> void:
	_root.theme = UITheme.make()
	_health_fill = UITheme.box(UITheme.GREEN, 12)
	_health_bar.add_theme_stylebox_override("fill", _health_fill)

	_attack_button.pressed.connect(func() -> void: attack_pressed.emit())
	_shop_button.pressed.connect(func() -> void: shop_pressed.emit())

	GameState.health_changed.connect(_on_health_changed)
	GameState.coins_changed.connect(_on_coins_changed)
	GameState.time_changed.connect(_on_time_changed)
	GameState.kills_changed.connect(_on_kills_changed)
	GameState.level_changed.connect(_on_level_changed)

	get_viewport().size_changed.connect(_apply_safe_area)
	_apply_safe_area()


func set_attack_cooldown(ratio: float) -> void:
	_attack_button.cooldown_ratio = ratio


## Keeps the HUD clear of notches, rounded corners and the home indicator.
func _apply_safe_area() -> void:
	var left: float = BASE_MARGIN
	var top: float = BASE_MARGIN
	var right: float = BASE_MARGIN
	var bottom: float = BOTTOM_MARGIN
	if OS.has_feature("mobile"):
		var win: Vector2 = Vector2(DisplayServer.window_get_size())
		var safe: Rect2 = Rect2(DisplayServer.get_display_safe_area())
		var view: Vector2 = get_viewport().get_visible_rect().size
		if win.x > 0.0 and win.y > 0.0 and safe.size.x > 0.0 and safe.size.y > 0.0:
			var k: Vector2 = view / win
			left += maxf(0.0, safe.position.x) * k.x
			top += maxf(0.0, safe.position.y) * k.y
			right += maxf(0.0, win.x - safe.end.x) * k.x
			bottom += maxf(0.0, win.y - safe.end.y) * k.y
	_safe.add_theme_constant_override("margin_left", int(round(left)))
	_safe.add_theme_constant_override("margin_top", int(round(top)))
	_safe.add_theme_constant_override("margin_right", int(round(right)))
	_safe.add_theme_constant_override("margin_bottom", int(round(bottom)))


func _on_health_changed(current: int, maximum: int) -> void:
	_health_bar.max_value = float(maximum)
	_health_bar.value = float(current)
	_health_label.text = "%d / %d" % [current, maximum]
	var ratio: float = float(current) / float(maxi(maximum, 1))
	if ratio > 0.5:
		_health_fill.bg_color = UITheme.GREEN
	elif ratio > 0.25:
		_health_fill.bg_color = UITheme.GOLD
	else:
		_health_fill.bg_color = UITheme.RED


func _on_coins_changed(amount: int) -> void:
	if amount == _shown_coins:
		return
	var gained: bool = _shown_coins >= 0 and amount > _shown_coins
	_shown_coins = amount
	_coin_label.text = str(amount)
	if gained:
		if _coin_tween != null and _coin_tween.is_valid():
			_coin_tween.kill()
		_coin_label.modulate = Color(2.0, 2.0, 2.0)
		_coin_tween = create_tween()
		_coin_tween.tween_property(_coin_label, "modulate", Color.WHITE, 0.35)


func _on_time_changed(seconds_left: float) -> void:
	var secs: int = int(ceil(seconds_left))
	if secs == _shown_seconds:
		return
	_shown_seconds = secs
	_timer_label.text = GameState.format_time(seconds_left)
	if seconds_left <= LOW_TIME:
		_timer_label.add_theme_color_override("font_color", UITheme.RED)
	else:
		_timer_label.remove_theme_color_override("font_color")


func _on_kills_changed(kills: int, target: int) -> void:
	_kills_label.text = "ENEMIES %d / %d" % [kills, target]


func _on_level_changed(level: int) -> void:
	_level_label.text = "LEVEL %d" % level
