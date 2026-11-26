extends Control
## Game flow: owns the progress (level, coins, upgrade), wires the arena to
## the HUD, and shows one modal at a time.

const COSTS: Array[int] = [20, 45, 80]
const BASE_DAMAGE := 10
const DAMAGE_STEP := 5

@onready var arena: Arena = $Arena
@onready var hud: Hud = $HudLayer/Hud
@onready var shop: ShopPopup = $ModalLayer/Shop
@onready var options: OptionsPopup = $ModalLayer/Options
@onready var result: ResultScreen = $ModalLayer/Result

var level: int = 1
var coins: int = 0
var upgrade: int = 0
var coins_at_start: int = 0

var _modal: Modal
var _queue: Array = []
var _ended: bool = false


func _ready() -> void:
	_setup_input()

	hud.attack_pressed.connect(_on_attack)
	hud.shop_pressed.connect(func() -> void: _open_shop(hud.shop_button))
	hud.options_pressed.connect(func() -> void: _open(options, hud.options_button))

	arena.started.connect(func() -> void: hud.set_hint_visible(false))
	arena.time_changed.connect(hud.set_time)
	arena.player_health_changed.connect(func(hp: int, max_hp: int) -> void: hud.set_health(hp, max_hp))
	arena.wave_changed.connect(hud.set_wave)
	arena.coins_dropped.connect(_on_coins_dropped)
	arena.level_won.connect(_on_won)
	arena.level_lost.connect(_on_lost)

	shop.buy_requested.connect(_on_buy)
	options.preview.connect(_on_preview)
	result.next_requested.connect(_on_next)
	result.retry_requested.connect(_on_retry)
	result.shop_requested.connect(_on_result_shop)
	for m: Modal in [shop, options, result]:
		m.closed.connect(_on_modal_closed)

	_begin_level()
	hud.focus_default.call_deferred()


func _setup_input() -> void:
	# The attack verb for keys and controllers. Confirm (ui_accept) and back
	# (ui_cancel) keep the engine's default mappings on every screen.
	if InputMap.has_action("attack"):
		return
	InputMap.add_action("attack")
	var key_j := InputEventKey.new()
	key_j.physical_keycode = KEY_J
	InputMap.action_add_event("attack", key_j)
	var key_x := InputEventKey.new()
	key_x.physical_keycode = KEY_X
	InputMap.action_add_event("attack", key_x)
	var pad := InputEventJoypadButton.new()
	pad.button_index = JOY_BUTTON_X
	InputMap.action_add_event("attack", pad)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("attack"):
		if _modal == null:
			_on_attack()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("ui_cancel"):
		_back()
		get_viewport().set_input_as_handled()


func _notification(what: int) -> void:
	if what == NOTIFICATION_WM_GO_BACK_REQUEST:
		_back()
	elif what == NOTIFICATION_APPLICATION_PAUSED:
		# Leaving the app mid-fight pauses it on the options screen.
		if is_node_ready() and _modal == null and arena.running and not _ended:
			_open(options, hud.options_button)


## Back closes exactly one layer. With nothing open it opens Options, which
## pauses the fight. On the result screen there is no layer to go back to.
func _back() -> void:
	if _modal != null:
		if _modal.back_closes and _modal.is_open:
			_modal.close()
	else:
		_open(options, hud.options_button)


func _damage() -> int:
	return BASE_DAMAGE + DAMAGE_STEP * upgrade


func _begin_level() -> void:
	_ended = false
	coins_at_start = coins
	arena.reset(level, _damage())
	hud.set_health(arena.p_hp, arena.p_max, true)
	hud.set_coins(coins)
	hud.set_hint_visible(true)


func _on_attack() -> void:
	if _modal != null:
		return
	Settings.haptic_tick()
	arena.press_attack()


func _on_coins_dropped(at: Vector2, count: int, ground_y: float) -> void:
	# Granted first; the coins flying to the counter only show it.
	coins += count
	hud.earn_coins(coins, count, at, ground_y)


# --- Modals: one at a time, the rest queue -----------------------------------

func _open(m: Modal, opener: Control = null, guard_ms: int = 300) -> void:
	if _modal == m:
		return
	if _modal != null:
		_queue.append({"m": m, "opener": opener, "guard": guard_ms})
		return
	_modal = m
	arena.set_paused(true)
	hud.set_interactive(false)
	m.open(opener, guard_ms)


func _on_modal_closed(m: Modal) -> void:
	if _modal == m:
		_modal = null
	if not _queue.is_empty():
		var q: Dictionary = _queue.pop_front()
		_open(q["m"] as Modal, q["opener"] as Control, int(q["guard"]))
		return
	if _ended and m != result:
		# Back from the forge after a finished level: the result returns,
		# already complete (its sequence plays once).
		_open(result)
		return
	hud.set_interactive(true)
	arena.set_paused(false)
	# The modal gives focus back to its opener after this; with no opener
	# the HUD's default takes it, so focus is never nowhere.
	hud.focus_default()


func _refresh_shop(bought: bool = false) -> void:
	var maxed := upgrade >= COSTS.size()
	var cost := 0 if maxed else COSTS[upgrade]
	shop.refresh(coins, upgrade, COSTS.size(), cost, _damage(), _damage() + DAMAGE_STEP, bought)


func _open_shop(opener: Control) -> void:
	hud.set_coins(coins)   # snap the counter: the shop shows the true balance
	_refresh_shop()
	_open(shop, opener)


func _on_buy() -> void:
	if upgrade >= COSTS.size():
		return
	var cost := COSTS[upgrade]
	if coins < cost:
		return
	# The upgrade is granted before any of its feedback plays.
	coins -= cost
	upgrade += 1
	arena.set_damage(_damage())
	hud.drain_coins_to(coins)
	Sfx.play("buy", 1.0, -2.0, 0.0)
	Settings.haptic_thump()
	_refresh_shop(true)


func _on_preview(kind: String) -> void:
	match kind:
		"shake":
			arena.add_trauma(0.5, Vector2.RIGHT)
		"flash":
			arena.pulse_vignette()
		"haptics":
			Settings.vibrate(60)
		"volume":
			Sfx.play("coin", 1.0, -6.0, 0.0)


# --- Level end ----------------------------------------------------------------

func _on_won() -> void:
	_ended = true
	hud.set_coins(coins)
	result.show_win(level, arena.seconds_left(), coins - coins_at_start)
	# A longer guard: the press that landed the last blow must not press
	# "Next level".
	_open(result, null, 400)


func _on_lost(reason: String) -> void:
	_ended = true
	hud.set_coins(coins)
	result.show_lose(reason, level, arena.felled, arena.total, coins - coins_at_start)
	_open(result, null, 400)


func _on_next() -> void:
	level += 1
	_begin_level()
	result.close()


func _on_retry() -> void:
	_begin_level()
	result.close()


func _on_result_shop() -> void:
	hud.set_coins(coins)
	_refresh_shop()
	_queue.append({"m": shop, "opener": null, "guard": 300})
	result.close()
