extends Node2D
## Game flow: spawns enemies, resolves attacks, runs the countdown and decides
## when the level is won or lost. Shop and result screens pause the tree.

const EnemyScene := preload("res://scenes/enemy.tscn")

const ATTACK_COOLDOWN := 0.35
const CRIT_CHANCE := 0.15
const SPAWN_DELAY := 0.45
const RESULT_DELAY := 0.7
const ENEMY_COLORS: Array[Color] = [
	Color("b04dff"), Color("35c46a"), Color("ff8a3d"), Color("3dc8ff"), Color("ff4d8d"),
]

enum State { PLAYING, ENDING, RESULT }

@onready var _world: Node2D = $World
@onready var _backdrop: Node2D = $World/Backdrop
@onready var _player: Node2D = $World/Player
@onready var _enemies: Node2D = $World/Enemies
@onready var _fx: Node2D = $World/Fx
@onready var _hud: CanvasLayer = $HUD
@onready var _result: CanvasLayer = $ResultScreen
@onready var _shop: CanvasLayer = $ShopPopup

var _state: State = State.PLAYING
var _won: bool = false
var _enemy: Node2D = null
var _spawn_count: int = 0
var _cooldown: float = 0.0
var _shake: float = 0.0
var _run_id: int = 0   # invalidates delayed callbacks from a previous level
var _player_pos: Vector2 = Vector2.ZERO
var _enemy_pos: Vector2 = Vector2.ZERO


func _ready() -> void:
	get_viewport().size_changed.connect(_layout)
	_hud.attack_pressed.connect(_on_attack)
	_hud.shop_pressed.connect(_on_hud_shop)
	_result.continue_pressed.connect(_on_continue)
	_result.shop_pressed.connect(_open_shop)
	_shop.closed.connect(_on_shop_closed)
	_layout()
	GameState.reset_run()
	_start_level()


func _layout() -> void:
	var view: Vector2 = get_viewport_rect().size
	var ground_y: float = view.y * 0.6
	var spread: float = minf(view.x * 0.24, 200.0)
	_player_pos = Vector2(view.x * 0.5 - spread, ground_y)
	_enemy_pos = Vector2(view.x * 0.5 + spread, ground_y)
	_player.position = _player_pos
	if is_instance_valid(_enemy):
		_enemy.position = _enemy_pos
	_backdrop.set_layout(view, ground_y)


func _process(delta: float) -> void:
	_cooldown = maxf(0.0, _cooldown - delta)
	_hud.set_attack_cooldown(_cooldown / ATTACK_COOLDOWN)

	if _shake > 0.0:
		_shake = maxf(0.0, _shake - delta * 45.0)
		_world.position = Vector2(randf_range(-1.0, 1.0), randf_range(-1.0, 1.0)) * _shake
	else:
		_world.position = Vector2.ZERO

	if _state == State.PLAYING:
		GameState.tick_time(delta)
		if GameState.time_left <= 0.0:
			_end_level(false, "TIME'S UP")


func _unhandled_input(event: InputEvent) -> void:
	# Desktop testing: Space attacks.
	if event is InputEventKey and event.pressed and not event.echo and event.keycode == KEY_SPACE:
		_on_attack()


# --- Level flow ---------------------------------------------------------------

func _start_level() -> void:
	_run_id += 1
	for child in _enemies.get_children():
		child.queue_free()
	for child in _fx.get_children():
		child.queue_free()
	_enemy = null
	_spawn_count = 0
	_cooldown = 0.0
	_shake = 0.0
	_player.reset_pose()
	_result.hide_screen()
	GameState.start_level()
	_state = State.PLAYING
	get_tree().paused = false
	_spawn_enemy()


func _spawn_enemy() -> void:
	var stats: Dictionary = GameState.enemy_stats()
	var color: Color = ENEMY_COLORS[_spawn_count % ENEMY_COLORS.size()]
	_spawn_count += 1
	var e: Node2D = EnemyScene.instantiate()
	e.setup(int(stats["hp"]), int(stats["damage"]), float(stats["interval"]), color)
	e.position = _enemy_pos
	_enemies.add_child(e)
	e.attacked.connect(_on_enemy_attacked)
	e.died.connect(_on_enemy_died)
	e.spawn_in()
	_enemy = e


func _spawn_next(run_id: int) -> void:
	if run_id != _run_id or _state != State.PLAYING:
		return
	_spawn_enemy()


func _end_level(won: bool, title: String) -> void:
	if _state != State.PLAYING:
		return
	_state = State.ENDING
	_won = won
	if is_instance_valid(_enemy):
		_enemy.stop()
	var bonus: int = int(GameState.time_left) / 2 if won else 0
	var stars: int = 0
	if won:
		var ratio: float = float(GameState.health) / float(maxi(GameState.max_health, 1))
		stars = 3 if ratio >= 0.7 else (2 if ratio >= 0.35 else 1)
	var data: Dictionary = {
		"won": won,
		"title": title,
		"level": GameState.level,
		"kills": GameState.kills,
		"target": GameState.kills_target,
		"time_left": GameState.time_left,
		"bonus": bonus,
		"stars": stars,
	}
	# Let the last hit read before the screen covers it.
	var run_id: int = _run_id
	get_tree().create_timer(RESULT_DELAY, false).timeout.connect(_show_result.bind(run_id, data))


func _show_result(run_id: int, data: Dictionary) -> void:
	if run_id != _run_id or _state != State.ENDING:
		return
	_state = State.RESULT
	GameState.add_coins(int(data["bonus"]))
	get_tree().paused = true
	_result.show_result(data)


func _on_continue() -> void:
	if _state != State.RESULT:
		return
	if _won:
		GameState.next_level()
	_start_level()


# --- Shop ---------------------------------------------------------------------

func _on_hud_shop() -> void:
	if _state == State.PLAYING:
		_open_shop()


func _open_shop() -> void:
	get_tree().paused = true
	_shop.open()


func _on_shop_closed() -> void:
	# Stay paused if the shop was opened from the result screen.
	get_tree().paused = _state == State.RESULT


# --- Combat -------------------------------------------------------------------

func _on_attack() -> void:
	if _state != State.PLAYING or _cooldown > 0.0:
		return
	_cooldown = ATTACK_COOLDOWN
	_player.swing()
	if not is_instance_valid(_enemy) or not _enemy.alive:
		return
	var crit: bool = randf() < CRIT_CHANCE
	var dmg: int = GameState.attack_damage * (2 if crit else 1)
	var hit_pos: Vector2 = _enemy_pos + Vector2(0, -200)
	_enemy.take_damage(dmg)
	if crit:
		_spawn_text("CRIT %d" % dmg, hit_pos, Color("ffc83d"), 52)
		_shake = 16.0
	else:
		_spawn_text(str(dmg), hit_pos, Color.WHITE, 42)
		_shake = 7.0


func _on_enemy_died(_dead: Node2D) -> void:
	var reward: int = GameState.kill_reward()
	GameState.add_coins(reward)
	_spawn_text("+%d coins" % reward, _enemy_pos + Vector2(0, -110), Color("ffc83d"), 36)
	_enemy = null
	GameState.add_kill()
	if GameState.kills >= GameState.kills_target:
		_end_level(true, "LEVEL COMPLETE")
	else:
		get_tree().create_timer(SPAWN_DELAY, false).timeout.connect(_spawn_next.bind(_run_id))


func _on_enemy_attacked(damage: int) -> void:
	if _state != State.PLAYING:
		return
	GameState.damage_player(damage)
	_player.hurt()
	_shake = 12.0
	_spawn_text("-%d" % damage, _player_pos + Vector2(0, -230), Color("ff5a5a"), 42)
	if GameState.health <= 0:
		_end_level(false, "DEFEATED")


func _spawn_text(text: String, at: Vector2, color: Color, font_size: int) -> void:
	var label := Label.new()
	label.text = text
	label.add_theme_font_size_override("font_size", font_size)
	label.add_theme_color_override("font_color", color)
	label.add_theme_color_override("font_outline_color", Color(0, 0, 0, 0.85))
	label.add_theme_constant_override("outline_size", 10)
	_fx.add_child(label)
	label.position = at + Vector2(randf_range(-30.0, 30.0), 0.0) - label.get_minimum_size() * 0.5
	var tw := label.create_tween()
	tw.set_parallel(true)
	tw.tween_property(label, "position:y", label.position.y - 90.0, 0.7).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	tw.tween_property(label, "modulate:a", 0.0, 0.3).set_delay(0.4)
	tw.chain().tween_callback(label.queue_free)
