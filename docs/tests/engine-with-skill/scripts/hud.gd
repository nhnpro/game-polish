class_name Hud
extends Control
## The in-play overlay. Status sits in iron plates along the top edge; the
## two things the thumbs use sit at the bottom. Everything is laid out by
## containers inside the safe area, so nothing has a fixed position.
##
## Layer order (declared in main.tscn): world 0 < HUD 10 < modal 20.

signal attack_pressed
signal shop_pressed
signal options_pressed

const LOW_HEALTH := 0.3
const LOW_TIME := 10
const DRAIN_TIME := 0.4   # count-ups and drains always take this long

@onready var top_row: HBoxContainer = $Safe/Layout/TopRow
@onready var second_row: HBoxContainer = $Safe/Layout/SecondRow
@onready var hint_row: CenterContainer = $Safe/Layout/HintRow
@onready var bottom_row: HBoxContainer = $Safe/Layout/BottomRow
@onready var layout: VBoxContainer = $Safe/Layout
@onready var coin_fx: CoinFx = $CoinFx

var attack_button: ForgeButton
var shop_button: ForgeButton
var options_button: ForgeButton

var _heart: IconView
var _health_bar: MeterBar
var _health_num: FixedNumber
var _coin_icon: IconView
var _coin_num: FixedNumber
var _clock_icon: IconView
var _time_num: FixedNumber
var _pips: WavePips
var _hint: PanelContainer

var _coins: int = 0
var _shown_coins: int = 0
var _was_low_health: bool = false
var _was_low_time: bool = false
var _count_tween: Tween


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	layout.add_theme_constant_override("separation", Pal.S12)
	top_row.add_theme_constant_override("separation", Pal.S16)
	second_row.add_theme_constant_override("separation", Pal.S16)
	bottom_row.add_theme_constant_override("separation", Pal.S24)
	_build_top()
	_build_second()
	_build_bottom()
	coin_fx.arrived.connect(_on_coin_arrived)


func _plate() -> PanelContainer:
	var p := PanelContainer.new()
	p.mouse_filter = Control.MOUSE_FILTER_IGNORE
	p.add_theme_stylebox_override("panel", Pal.flat(Pal.PLATE, Pal.R_L, 2, Pal.IRON_600, Pal.S12, Pal.S8))
	return p


func _row(sep: int) -> HBoxContainer:
	var h := HBoxContainer.new()
	h.mouse_filter = Control.MOUSE_FILTER_IGNORE
	h.add_theme_constant_override("separation", sep)
	return h


func _build_top() -> void:
	# Health: icon, bar, number. The bar is read at a glance; the number
	# backs it up in a slot wide enough for the largest value.
	var plate := _plate()
	plate.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	plate.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	var row := _row(Pal.S12)
	plate.add_child(row)
	_heart = IconView.new()
	_heart.icon_id = "heart"
	_heart.icon_size = 48.0
	_heart.color = Pal.BLOOD_400
	row.add_child(_heart)
	_health_bar = MeterBar.new()
	_health_bar.custom_minimum_size = Vector2(200.0, 32.0)
	_health_bar.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_health_bar.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	row.add_child(_health_bar)
	_health_num = FixedNumber.new()
	_health_num.slot = "100"
	_health_num.font_size = Pal.T_LABEL
	row.add_child(_health_num)
	top_row.add_child(plate)

	options_button = ForgeButton.make("", "options", ForgeButton.Level.TERTIARY)
	options_button.tooltip_text = tr("Options")
	options_button.activated.connect(func() -> void: options_pressed.emit())
	top_row.add_child(options_button)


func _build_second() -> void:
	# Coins: icon, fixed gap, amount. The icon never moves; the amount is
	# right-aligned in a slot sized for "99999+".
	var coin_plate := _plate()
	var coin_row := _row(Pal.S8)
	coin_plate.add_child(coin_row)
	_coin_icon = IconView.new()
	_coin_icon.icon_id = "coin"
	_coin_icon.icon_size = 44.0
	_coin_icon.color = Pal.BRASS_400
	coin_row.add_child(_coin_icon)
	_coin_num = FixedNumber.new()
	_coin_num.slot = "99999+"
	_coin_num.font_size = Pal.T_VALUE
	coin_row.add_child(_coin_num)
	second_row.add_child(coin_plate)

	_pips = WavePips.new()
	_pips.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	second_row.add_child(_pips)

	var time_plate := _plate()
	var time_row := _row(Pal.S8)
	time_plate.add_child(time_row)
	_clock_icon = IconView.new()
	_clock_icon.icon_id = "clock"
	_clock_icon.icon_size = 44.0
	_clock_icon.color = Pal.IRON_200
	time_row.add_child(_clock_icon)
	_time_num = FixedNumber.new()
	_time_num.slot = "00:00"
	_time_num.font_size = Pal.T_VALUE
	time_row.add_child(_time_num)
	second_row.add_child(time_plate)


func _build_bottom() -> void:
	_hint = _plate()
	_hint.add_child(Pal.make_label(tr("Strike to begin"), Pal.T_BODY, Pal.TEXT))
	hint_row.add_child(_hint)

	shop_button = ForgeButton.make("Forge", "anvil", ForgeButton.Level.SECONDARY)
	shop_button.size_flags_vertical = Control.SIZE_SHRINK_END
	shop_button.activated.connect(func() -> void: shop_pressed.emit())
	bottom_row.add_child(shop_button)

	var gap := Control.new()
	gap.mouse_filter = Control.MOUSE_FILTER_IGNORE
	gap.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	bottom_row.add_child(gap)

	# The gameplay button: fires on touch-down, has no repeat guard, and
	# leaves its sound to the swing itself.
	attack_button = ForgeButton.make("Strike", "hammer", ForgeButton.Level.PRIMARY)
	attack_button.circle = true
	attack_button.stacked = true
	attack_button.silent = true
	attack_button.repeat_guard_ms = 0
	attack_button.action_mode = BaseButton.ACTION_MODE_BUTTON_PRESS
	attack_button.size_flags_vertical = Control.SIZE_SHRINK_END
	attack_button.activated.connect(func() -> void: attack_pressed.emit())
	bottom_row.add_child(attack_button)

	# Explicit links: the layout is not a grid.
	attack_button.focus_neighbor_left = attack_button.get_path_to(shop_button)
	attack_button.focus_neighbor_top = attack_button.get_path_to(options_button)
	attack_button.focus_neighbor_right = attack_button.get_path_to(attack_button)
	attack_button.focus_neighbor_bottom = attack_button.get_path_to(attack_button)
	shop_button.focus_neighbor_right = shop_button.get_path_to(attack_button)
	shop_button.focus_neighbor_top = shop_button.get_path_to(options_button)
	shop_button.focus_neighbor_left = shop_button.get_path_to(shop_button)
	shop_button.focus_neighbor_bottom = shop_button.get_path_to(shop_button)
	options_button.focus_neighbor_bottom = options_button.get_path_to(attack_button)
	options_button.focus_neighbor_left = options_button.get_path_to(shop_button)
	options_button.focus_neighbor_right = options_button.get_path_to(options_button)
	options_button.focus_neighbor_top = options_button.get_path_to(options_button)
	shop_button.focus_next = shop_button.get_path_to(attack_button)
	attack_button.focus_next = attack_button.get_path_to(options_button)
	options_button.focus_next = options_button.get_path_to(shop_button)
	shop_button.focus_previous = shop_button.get_path_to(options_button)
	attack_button.focus_previous = attack_button.get_path_to(shop_button)
	options_button.focus_previous = options_button.get_path_to(attack_button)


# --- State from the game -----------------------------------------------------

## While a modal is open the HUD cannot hold focus, so focus stays inside
## the modal.
func set_interactive(value: bool) -> void:
	for b: ForgeButton in [attack_button, shop_button, options_button]:
		if not value and b.has_focus():
			b.release_focus()
		b.focus_mode = Control.FOCUS_ALL if value else Control.FOCUS_NONE


func focus_default() -> void:
	attack_button.grab_focus()


func set_hint_visible(value: bool) -> void:
	# The hint carries nothing once the fight has started, so it goes.
	# modulate, not visible: the row keeps its height and nothing shifts.
	_hint.modulate.a = 1.0 if value else 0.0


func set_health(hp: int, max_hp: int, instant: bool = false) -> void:
	var ratio := float(hp) / float(maxi(max_hp, 1))
	_health_bar.set_ratio(ratio, instant)
	_health_num.text = str(clampi(hp, 0, 999))
	var is_low := ratio <= LOW_HEALTH
	_health_bar.low = is_low
	# Low health: the icon changes shape and the bar gains stripes. The
	# change is announced once, on entering the state.
	_heart.icon_id = "heart_cracked" if is_low else "heart"
	if is_low and not _was_low_health:
		_heart.play_pop(1.35)
	_was_low_health = is_low


func set_time(seconds: int) -> void:
	_time_num.text = Pal.fmt_time(seconds)
	var is_low := seconds <= LOW_TIME
	# Low time: the icon changes to the warning mark as well as the colour.
	_clock_icon.icon_id = "warn" if is_low else "clock"
	_clock_icon.color = Pal.BLOOD_300 if is_low else Pal.IRON_200
	_time_num.color = Pal.BLOOD_300 if is_low else Pal.TEXT
	if is_low and not _was_low_time:
		_clock_icon.play_pop(1.35)
	_was_low_time = is_low


func set_wave(felled: int, total: int) -> void:
	_pips.set_progress(felled, total)


## Sets the true balance. With animate false the display snaps to it.
func set_coins(value: int, animate: bool = false) -> void:
	_coins = value
	if not animate:
		_stop_count()
		coin_fx.clear()
		_shown_coins = value
		_coin_num.text = Pal.fmt_coins(_shown_coins)


## Coins leave the counter: a count down over a fixed short time, ending on
## the exact value.
func drain_coins_to(value: int) -> void:
	_coins = value
	_stop_count()
	coin_fx.clear()
	if Settings.reduced_motion:
		_shown_coins = value
		_coin_num.text = Pal.fmt_coins(value)
		return
	_count_tween = create_tween()
	_count_tween.tween_method(_set_shown, _shown_coins, value, DRAIN_TIME).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	_count_tween.tween_callback(_set_shown.bind(value))


## Coins were earned at a point in the world. `value` is the new balance,
## already granted.
func earn_coins(value: int, count: int, at: Vector2, ground_y: float) -> void:
	_coins = value
	if Settings.reduced_motion:
		# No flying coins: the counter updates and the icon is tinted once.
		_shown_coins = value
		_coin_num.text = Pal.fmt_coins(value)
		_coin_icon.color = Pal.BRASS_300
		Sfx.play("coin", 1.0, -6.0, 0.0)
		get_tree().create_timer(0.3).timeout.connect(func() -> void: _coin_icon.color = Pal.BRASS_400)
		return
	var target := _coin_icon.global_position + _coin_icon.size * 0.5
	coin_fx.burst(at, count, ground_y, target)


func _on_coin_arrived(index: int) -> void:
	# The counter reacts when a coin arrives, not when it dropped. Each
	# arrival ticks one semitone higher, capped at eight steps.
	_shown_coins = mini(_shown_coins + 1, _coins)
	_coin_num.text = Pal.fmt_coins(_shown_coins)
	_coin_icon.play_pop(1.2)
	Sfx.play("coin", pow(1.06, float(mini(index, 8))), -6.0, 0.0)
	Settings.haptic_tick()


func _set_shown(v: float) -> void:
	_shown_coins = int(round(v))
	_coin_num.text = Pal.fmt_coins(_shown_coins)


func _stop_count() -> void:
	if _count_tween != null and _count_tween.is_valid():
		_count_tween.kill()
