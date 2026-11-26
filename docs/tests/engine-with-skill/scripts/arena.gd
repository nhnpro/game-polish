class_name Arena
extends Control
## The fight. Draws the forge hall, the ember knight and the rime golem from
## shapes, runs the combat, and owns every gameplay feedback layer.
##
## Feel: heavy and crunchy. A hammer on ice.
##
## Intensity tiers (each tier up adds a layer, it does not turn one up):
##   tick      - coin arrival, timer tick, UI press: sound and a small pop.
##   light     - swing, light hit: pose, white flash, push, sparks, chips,
##               number, sound, 3-frame freeze, light haptic, trace of shake.
##   heavy     - combo finisher, stagger, golem kill, player hurt: adds a
##               shockwave ring, a longer freeze, real shake, lantern swing,
##               and (hurt only) the edge vignette.
##   climactic - last golem, player death: adds slow motion and the one
##               full-screen flash. Used nowhere else.
##
## All timings below are tuning starts, unverified: play and adjust.

signal started
signal time_changed(seconds_left: int)
signal player_health_changed(hp: int, max_hp: int)
signal coins_dropped(at: Vector2, count: int, ground_y: float)
signal wave_changed(felled: int, total: int)
signal level_won
signal level_lost(reason: String)

enum P { IDLE, STARTUP, ACTIVE, RECOVER, DEAD }
enum E { SPAWN, IDLE, WINDUP, ACTIVE, RECOVER, STAGGER, DEAD, NONE }

# --- Player attack ---
const ATTACK_BUFFER := 0.15      # a press this early still fires
const P_STARTUP := 0.05          # 3 frames
const P_STARTUP_HEAVY := 0.10    # 6 frames
const P_ACTIVE := 0.08
const P_RECOVER := 0.22          # longer than startup
const P_CANCEL := 0.10           # late recovery can be cancelled into the next swing
const COMBO_WINDOW := 0.9
const LUNGE := 28.0              # about 0.35 body width
const HIT_REACH := 300.0         # drawn reach is about 180; the hitbox is larger
const SPAWN_GRACE := 0.12        # a golem counts as hittable this long before it finishes rising
const SMEAR_FADE := 0.05         # 3 frames

# --- Golem attack ---
const E_SPAWN := 0.5
const E_WINDUP := 0.8            # signal
const E_ACTIVE := 0.12           # signal + active = 0.92 s (floor is 0.34 s)
const E_RECOVER := 0.6           # punish window (floor is 0.17 s)
const E_STAGGER := 0.9
const E_DEAD_WAIT := 0.8
const E_DAMAGE := 20
const DANGER_HALF := 90.0        # half width of the slam zone, drawn exactly here
const HURT_HALF := 28.0          # player hurtbox: 70% of the 80 px body
const INVULN := 0.8

# --- Feedback ---
const FREEZE_LIGHT := 0.05       # 3 frames
const FREEZE_KILL := 0.066       # 4 frames: the longest of the light tier
const FREEZE_HEAVY := 0.10       # 6 frames
const FREEZE_HURT := 0.10        # 6 frames
const FREEZE_DEATH := 0.2
const FLASH_TIME := 0.05         # 3 frames
const TRAUMA_LIGHT := 0.12
const TRAUMA_HEAVY := 0.35
const TRAUMA_HURT := 0.45
const TRAUMA_TOP := 0.6
const TRAUMA_DECAY := 1.4        # per second
const SHAKE_MAX := 0.03          # of the screen width, at trauma 1
const SLOWMO_TIME := 0.4
const SLOWMO_SCALE := 0.25
const WIN_DELAY := 0.7           # control is back in under 1 s
const LOSE_DELAY := 0.6
const VIGNETTE_TIME := 0.25
const NUMBER_LIFE := 0.7
const COINS_PER_GOLEM := 6
const MAX_DEBRIS := 30
const LOW_HEALTH := 0.3

var level: int = 1
var damage: int = 10
var total: int = 5
var felled: int = 0
var time_left: float = 45.0
var running: bool = false
var paused: bool = false
var ended: bool = false

var p_state: int = P.IDLE
var p_t: float = 0.0
var p_heavy: bool = false
var p_hp: int = 100
var p_max: int = 100
var p_flash: float = 0.0
var p_knock: float = 0.0
var p_invuln: float = 0.0
var p_dead: float = 0.0
var combo: int = 0
var combo_t: float = 0.0
var buffer_t: float = 0.0
var smear_t: float = 0.0

var e_state: int = E.NONE
var e_t: float = 0.0
var e_hp: int = 0
var e_max: int = 1
var e_cool: float = 0.0
var e_flash: float = 0.0
var e_knock: float = 0.0

var freeze: float = 0.0
var freeze_total: float = 0.001
var freeze_victim: int = 0       # 1 golem, 2 player
var slow_t: float = 0.0
var trauma: float = 0.0
var shake_dir := Vector2.RIGHT
var vignette: float = 0.0
var white: float = 0.0
var clock: float = 0.0
var lantern_ang: float = 0.0
var lantern_vel: float = 0.0
var win_delay: float = -1.0
var lose_delay: float = -1.0
var lose_reason: String = ""
var num_index: int = 0
var last_second: int = -1

var sparks: Array = []
var shards: Array = []
var debris: Array = []
var numbers: Array = []
var rings: Array = []

var enemy_bar: MeterBar
var _noise := FastNoiseLite.new()
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_noise.frequency = 1.0
	_rng.randomize()
	# The golem's health is spatial information, so it lives in the world,
	# above the golem. It is a plain child, so camera shake never moves it.
	enemy_bar = MeterBar.new()
	enemy_bar.fill_color = Pal.RIME_400
	enemy_bar.ghost_color = Pal.RIME_200
	enemy_bar.frame_color = Pal.RIME_700
	enemy_bar.segments = 4
	enemy_bar.visible = false
	add_child(enemy_bar)
	resized.connect(_layout)
	_layout()


func _layout() -> void:
	enemy_bar.position = Vector2(_ex() - 96.0, _gy() - 308.0)
	enemy_bar.size = Vector2(192.0, 24.0)
	queue_redraw()


func _gy() -> float:
	return roundf(size.y * 0.60)


func _px() -> float:
	return roundf(size.x * 0.5 - 130.0)


func _ex() -> float:
	return roundf(size.x * 0.5 + 130.0)


# --- Public API ---------------------------------------------------------------

func reset(new_level: int, new_damage: int) -> void:
	level = new_level
	damage = new_damage
	total = 5
	felled = 0
	time_left = 45.0
	last_second = -1
	running = false
	ended = false
	p_state = P.IDLE
	p_t = 0.0
	p_hp = p_max
	p_flash = 0.0
	p_knock = 0.0
	p_invuln = 0.0
	p_dead = 0.0
	combo = 0
	combo_t = 0.0
	buffer_t = 0.0
	smear_t = 0.0
	freeze = 0.0
	slow_t = 0.0
	trauma = 0.0
	vignette = 0.0
	white = 0.0
	win_delay = -1.0
	lose_delay = -1.0
	sparks.clear()
	shards.clear()
	debris.clear()
	numbers.clear()
	rings.clear()
	player_health_changed.emit(p_hp, p_max)
	wave_changed.emit(felled, total)
	time_changed.emit(int(ceilf(time_left)))
	_spawn_enemy(true)
	queue_redraw()


func set_paused(value: bool) -> void:
	paused = value


func set_damage(value: int) -> void:
	damage = value


func seconds_left() -> int:
	return int(ceilf(maxf(time_left, 0.0)))


## The attack verb. Answers on this tick: the wind-up pose and the whoosh
## start now, the hitbox follows after the startup frames. A press during a
## freeze or late in recovery is buffered for ATTACK_BUFFER seconds.
func press_attack() -> void:
	if ended or paused or p_state == P.DEAD:
		return
	if not running:
		running = true
		started.emit()
	buffer_t = ATTACK_BUFFER
	if freeze <= 0.0:
		_try_start_swing()


## All shake goes through this one decaying value.
func add_trauma(amount: float, dir: Vector2 = Vector2.ZERO) -> void:
	trauma = minf(1.0, trauma + amount)
	if dir != Vector2.ZERO:
		shake_dir = dir.normalized()


func pulse_vignette() -> void:
	vignette = 1.0


# --- Loop ---------------------------------------------------------------------

func _process(delta: float) -> void:
	clock += delta
	# Real-time layers: these keep running through pause and hit-stop.
	trauma = maxf(0.0, trauma - TRAUMA_DECAY * delta)
	vignette = maxf(0.0, vignette - delta / VIGNETTE_TIME)
	if paused:
		queue_redraw()
		return
	white = maxf(0.0, white - delta / 0.3)
	p_flash = maxf(0.0, p_flash - delta)
	e_flash = maxf(0.0, e_flash - delta)
	var fx_dt := delta
	if slow_t > 0.0:
		slow_t -= delta
		fx_dt = delta * SLOWMO_SCALE
	_update_fx(fx_dt)
	if win_delay >= 0.0:
		win_delay -= delta
		if win_delay < 0.0:
			level_won.emit()
	if lose_delay >= 0.0:
		lose_delay -= delta
		if lose_delay < 0.0:
			level_lost.emit(lose_reason)
	# Hit-stop: only the fighters' simulation waits. Drawing, sound,
	# particles and the input buffer carry on.
	if freeze > 0.0:
		freeze -= delta
	else:
		_sim(fx_dt)
	queue_redraw()


func _sim(dt: float) -> void:
	# Clock.
	if running and not ended:
		time_left -= dt
		var sec := seconds_left()
		if sec != last_second:
			last_second = sec
			time_changed.emit(sec)
			if sec <= 10 and sec > 0:
				Sfx.play("tick", 1.0, -6.0, 0.0)
		if time_left <= 0.0:
			_time_out()

	# Player.
	combo_t = maxf(0.0, combo_t - dt)
	p_invuln = maxf(0.0, p_invuln - dt)
	p_knock = lerpf(p_knock, 0.0, 1.0 - exp(-12.0 * dt))
	e_knock = lerpf(e_knock, 0.0, 1.0 - exp(-10.0 * dt))
	smear_t = maxf(0.0, smear_t - dt)
	if buffer_t > 0.0:
		_try_start_swing()
		buffer_t -= dt
	match p_state:
		P.STARTUP:
			p_t -= dt
			if p_t <= 0.0:
				p_state = P.ACTIVE
				p_t = P_ACTIVE
				smear_t = P_ACTIVE + SMEAR_FADE
				_resolve_swing()
		P.ACTIVE:
			p_t -= dt
			if p_t <= 0.0:
				p_state = P.RECOVER
				p_t = P_RECOVER
		P.RECOVER:
			p_t -= dt
			if p_t <= 0.0:
				p_state = P.IDLE
		P.DEAD:
			p_dead = minf(1.0, p_dead + dt / 0.4)

	# Golem.
	match e_state:
		E.SPAWN:
			e_t -= dt
			if e_t <= 0.0:
				e_state = E.IDLE
				e_cool = _rng.randf_range(1.6, 2.6)
		E.IDLE:
			if running and not ended:
				e_cool -= dt
				if e_cool <= 0.0:
					e_state = E.WINDUP
					e_t = E_WINDUP
					Sfx.play("warn", 1.0, -3.0)
		E.WINDUP:
			e_t -= dt
			if ended:
				e_state = E.IDLE
			elif e_t <= 0.0:
				e_state = E.ACTIVE
				e_t = E_ACTIVE
		E.ACTIVE:
			e_t -= dt
			if e_t <= 0.0:
				# Damage lands at the end of the active frames, so a finisher
				# that connects any time before contact still cancels it.
				_enemy_strike()
				e_state = E.RECOVER
				e_t = E_RECOVER
		E.RECOVER, E.STAGGER:
			e_t -= dt
			if e_t <= 0.0:
				e_state = E.IDLE
				e_cool = _rng.randf_range(2.0, 3.0)
		E.DEAD:
			e_t -= dt
			if e_t <= 0.0:
				if ended:
					e_state = E.NONE
				else:
					_spawn_enemy(false)


func _try_start_swing() -> void:
	if buffer_t <= 0.0 or ended:
		return
	var can := p_state == P.IDLE or (p_state == P.RECOVER and p_t <= P_CANCEL)
	if not can:
		return
	buffer_t = 0.0
	if combo_t <= 0.0:
		combo = 0
	p_heavy = combo == 2
	p_state = P.STARTUP
	p_t = P_STARTUP_HEAVY if p_heavy else P_STARTUP
	# Tick 1 of the press: wind-up pose (drawn from p_state) and whoosh.
	Sfx.play("swing", 0.8 if p_heavy else 1.0, -5.0, 0.08)
	queue_redraw()


func _resolve_swing() -> void:
	var heavy := p_heavy
	combo = (combo + 1) % 3
	combo_t = COMBO_WINDOW
	var hittable := e_state == E.IDLE or e_state == E.WINDUP or e_state == E.ACTIVE \
			or e_state == E.RECOVER or e_state == E.STAGGER \
			or (e_state == E.SPAWN and e_t <= SPAWN_GRACE)
	var in_reach := absf(_ex() - _px()) <= HIT_REACH
	if not (hittable and in_reach):
		# Whiff: the swing and its whoosh play out. No freeze, no shake,
		# no impact sound.
		return
	_hit_enemy(heavy)


func _hit_enemy(heavy: bool) -> void:
	var dmg := damage * (2 if heavy else 1)
	e_hp = maxi(0, e_hp - dmg)
	enemy_bar.set_ratio(float(e_hp) / float(e_max))
	var contact := Vector2(_ex() - 74.0, _gy() - 150.0)
	var killed := e_hp <= 0
	var last := killed and felled + 1 >= total

	# Every impact layer starts here, on the contact frame.
	var stop := FREEZE_HEAVY if heavy else FREEZE_LIGHT
	if killed:
		stop = maxf(stop, FREEZE_KILL)
	_freeze(stop, 1)
	e_flash = FLASH_TIME
	e_knock = 24.0 if heavy else 10.0
	_spawn_sparks(contact, Vector2.RIGHT, 14 if heavy else 8, Pal.EMBER_300)
	_spawn_shards(contact, 2, 7.0, Vector2(120.0, -160.0))
	_spawn_number(contact, str(dmg), heavy)
	Sfx.play("hit_heavy" if heavy else "hit", 1.0, 0.0 if heavy else -3.0, 0.08)
	add_trauma(TRAUMA_HEAVY if heavy else TRAUMA_LIGHT, Vector2.RIGHT)
	Settings.vibrate(40 if heavy else 15)
	lantern_vel += 2.4 if heavy else 0.7
	if heavy:
		rings.append({"p": contact, "t": 0.0})

	if killed:
		_kill_enemy(last)
	elif heavy and (e_state == E.WINDUP or e_state == E.ACTIVE):
		e_state = E.STAGGER
		e_t = E_STAGGER
		Sfx.play("stagger", 1.0, -2.0)
		_spawn_number(Vector2(_ex(), _gy() - 330.0), tr("Staggered"), true)


func _kill_enemy(last: bool) -> void:
	felled += 1
	e_state = E.DEAD
	e_t = E_DEAD_WAIT
	enemy_bar.visible = false
	var chest := Vector2(_ex(), _gy() - 120.0)
	_spawn_shards(chest, 14, 16.0, Vector2(260.0, -320.0))
	Sfx.play("enemy_die", 1.0, 0.0, 0.05)
	# The coins are granted by the listener on this signal, before any coin
	# is seen to move.
	coins_dropped.emit(global_position + chest, COINS_PER_GOLEM, global_position.y + _gy())
	wave_changed.emit(felled, total)
	if last:
		# Climactic tier: the only place slow motion and the full-screen
		# flash are used on a win.
		ended = true
		slow_t = SLOWMO_TIME
		white = 1.0
		add_trauma(TRAUMA_TOP, Vector2.RIGHT)
		Settings.vibrate(120)
		_spawn_shards(chest, 10, 20.0, Vector2(340.0, -420.0))
		win_delay = WIN_DELAY


func _spawn_enemy(instant: bool) -> void:
	e_max = int(round(120.0 * pow(1.3, level - 1)))
	e_hp = e_max
	e_knock = 0.0
	e_flash = 0.0
	enemy_bar.set_ratio(1.0, true)
	enemy_bar.visible = true
	if instant:
		e_state = E.IDLE
		e_cool = _rng.randf_range(1.6, 2.6)
	else:
		e_state = E.SPAWN
		e_t = E_SPAWN
		Sfx.play("spawn", 1.0, -6.0)


func _enemy_strike() -> void:
	Sfx.play("slam", 1.0, -2.0)
	add_trauma(TRAUMA_LIGHT, Vector2.LEFT)
	_spawn_sparks(Vector2(_px() + 40.0, _gy() - 6.0), Vector2.UP, 6, Pal.RIME_300)
	# The slam zone is centred on the player's spot and is the same rectangle
	# the danger marker draws.
	var zone_hit := absf(_px() - _px()) <= DANGER_HALF + HURT_HALF
	if not zone_hit or p_invuln > 0.0 or p_state == P.DEAD or ended:
		return
	var was_low := float(p_hp) / float(p_max) <= LOW_HEALTH
	p_hp = maxi(0, p_hp - E_DAMAGE)
	player_health_changed.emit(p_hp, p_max)
	_freeze(FREEZE_HURT, 2)
	p_flash = FLASH_TIME
	p_knock = 26.0
	p_invuln = INVULN
	combo = 0
	vignette = 1.0
	add_trauma(TRAUMA_HURT, Vector2.LEFT)
	Settings.vibrate(80)
	Sfx.play("hurt", 1.0, 0.0)
	if p_hp <= 0:
		_player_dies()
	elif not was_low and float(p_hp) / float(p_max) <= LOW_HEALTH:
		Sfx.play("low_health", 1.0, -2.0, 0.0)


func _player_dies() -> void:
	ended = true
	p_state = P.DEAD
	p_dead = 0.0
	_freeze(FREEZE_DEATH, 2)
	add_trauma(TRAUMA_TOP, Vector2.LEFT)
	Settings.vibrate(150)
	Sfx.play("player_die", 1.0, 0.0, 0.0)
	_spawn_sparks(Vector2(_px(), _gy() - 100.0), Vector2.LEFT, 12, Pal.EMBER_300)
	enemy_bar.visible = false
	lose_reason = "health"
	lose_delay = LOSE_DELAY


func _time_out() -> void:
	ended = true
	time_left = 0.0
	Sfx.play("timeout", 1.0, -2.0, 0.0)
	lose_reason = "time"
	lose_delay = 0.3


## Several freezes on one frame take the longest, never the sum.
func _freeze(seconds: float, victim: int) -> void:
	if seconds > freeze:
		freeze = seconds
		freeze_total = seconds
		freeze_victim = victim


# --- Effects ------------------------------------------------------------------

func _spawn_sparks(at: Vector2, dir: Vector2, count: int, color: Color) -> void:
	for i in count:
		var ang := dir.angle() + _rng.randf_range(-0.7, 0.7)
		var speed := _rng.randf_range(260.0, 620.0)
		sparks.append({
			"p": at,
			"v": Vector2(cos(ang), sin(ang)) * speed,
			"t": 0.0,
			"life": _rng.randf_range(0.15, 0.4),
			"c": color,
		})


func _spawn_shards(at: Vector2, count: int, shard_size: float, push: Vector2) -> void:
	for i in count:
		shards.append({
			"p": at + Vector2(_rng.randf_range(-40.0, 40.0), _rng.randf_range(-60.0, 60.0)),
			"v": Vector2(push.x * _rng.randf_range(0.2, 1.0), push.y * _rng.randf_range(0.3, 1.0)),
			"r": _rng.randf_range(0.0, TAU),
			"w": _rng.randf_range(-9.0, 9.0),
			"s": shard_size * _rng.randf_range(0.6, 1.2),
		})


func _spawn_number(at: Vector2, text: String, heavy: bool) -> void:
	# Consecutive numbers step sideways so they never pile on one spot.
	var offsets := [-30.0, 0.0, 30.0]
	var off: float = offsets[num_index % 3]
	numbers.append({
		"p": at + Vector2(off, -70.0 - 16.0 * float(num_index % 2)),
		"text": text,
		"t": 0.0,
		"heavy": heavy,
	})
	num_index += 1


func _update_fx(dt: float) -> void:
	var gy := _gy()
	for i in range(sparks.size() - 1, -1, -1):
		var s: Dictionary = sparks[i]
		s["t"] = float(s["t"]) + dt
		var v: Vector2 = s["v"]
		v.y += 900.0 * dt
		s["v"] = v
		s["p"] = (s["p"] as Vector2) + v * dt
		if float(s["t"]) >= float(s["life"]):
			sparks.remove_at(i)
	for i in range(shards.size() - 1, -1, -1):
		var sh: Dictionary = shards[i]
		var sv: Vector2 = sh["v"]
		sv.y += 1500.0 * dt
		var sp: Vector2 = (sh["p"] as Vector2) + sv * dt
		sh["v"] = sv
		sh["p"] = sp
		sh["r"] = float(sh["r"]) + float(sh["w"]) * dt
		if sp.y >= gy + 6.0:
			# Landed: it stays on the floor as a trace of the fight.
			sp.y = gy + 6.0 + _rng.randf_range(0.0, 14.0)
			sh["p"] = sp
			debris.append(sh)
			shards.remove_at(i)
			if debris.size() > MAX_DEBRIS:
				debris.remove_at(0)
	for i in range(numbers.size() - 1, -1, -1):
		var n: Dictionary = numbers[i]
		n["t"] = float(n["t"]) + dt
		if float(n["t"]) >= NUMBER_LIFE:
			numbers.remove_at(i)
	for i in range(rings.size() - 1, -1, -1):
		var r: Dictionary = rings[i]
		r["t"] = float(r["t"]) + dt
		if float(r["t"]) >= 0.2:
			rings.remove_at(i)
	# The lantern is the nearby object that reacts: hits set it swinging.
	lantern_vel += (-40.0 * lantern_ang - 2.2 * lantern_vel) * dt
	lantern_ang += lantern_vel * dt


func _shake_offset() -> Vector2:
	if trauma <= 0.0 or Settings.shake <= 0.0:
		return Vector2.ZERO
	# Offset on top of a fixed base view: trauma squared, smooth noise,
	# mostly along the hit, no roll. Zero trauma is exactly zero offset.
	var amp := size.x * SHAKE_MAX * trauma * trauma * Settings.shake
	var along := _noise.get_noise_1d(clock * 28.0)
	var across := _noise.get_noise_1d(clock * 28.0 + 100.0)
	var perp := Vector2(-shake_dir.y, shake_dir.x)
	return (shake_dir * along + perp * across * 0.35) * amp


func _jitter(victim: int) -> Vector2:
	# During the freeze only the victim's drawn body shakes, shrinking to
	# nothing. Its position in the simulation does not change.
	if freeze <= 0.0 or freeze_victim != victim or Settings.reduced_motion:
		return Vector2.ZERO
	var k := 6.0 * clampf(freeze / freeze_total, 0.0, 1.0)
	return Vector2(_rng.randf_range(-k, k), _rng.randf_range(-k, k))


# --- Drawing ------------------------------------------------------------------

func _tone(c: Color, flashing: bool, alpha: float) -> Color:
	var out := Pal.FLASH if flashing else c
	out.a *= alpha
	return out


func _draw() -> void:
	var o := _shake_offset()
	var w := size.x
	var h := size.y
	var gy := _gy()
	var cx := w * 0.5

	# Hall. Drawn larger than the screen so shake never shows an edge.
	draw_set_transform(o, 0.0, Vector2.ONE)
	draw_rect(Rect2(-40.0, -40.0, w + 80.0, h + 80.0), Pal.IRON_900)
	draw_rect(Rect2(-40.0, -40.0, w + 80.0, h * 0.22 + 40.0), Pal.IRON_950)
	# Furnace mouth: a dull glow, not an interactive ember.
	draw_circle(Vector2(cx, gy), 190.0, Pal.IRON_800)
	draw_circle(Vector2(cx, gy), 150.0, Pal.IRON_700)
	draw_circle(Vector2(cx, gy), 96.0, Color(Pal.EMBER_700, 0.55))
	# Pillars.
	draw_rect(Rect2(w * 0.06, h * 0.20, 56.0, gy - h * 0.20), Pal.IRON_800)
	draw_rect(Rect2(w * 0.94 - 56.0, h * 0.20, 56.0, gy - h * 0.20), Pal.IRON_800)
	draw_rect(Rect2(w * 0.06 - 8.0, h * 0.20, 72.0, 16.0), Pal.IRON_700)
	draw_rect(Rect2(w * 0.94 - 64.0, h * 0.20, 72.0, 16.0), Pal.IRON_700)
	# Lantern on a chain.
	var anchor := Vector2(cx, h * 0.22)
	var hang := anchor + Vector2(sin(lantern_ang), cos(lantern_ang)) * 120.0
	draw_line(anchor, hang, Pal.IRON_500, 4.0, true)
	draw_circle(hang, 30.0, Color(Pal.EMBER_300, 0.14))
	draw_rect(Rect2(hang.x - 12.0, hang.y - 4.0, 24.0, 32.0), Pal.IRON_600)
	draw_rect(Rect2(hang.x - 6.0, hang.y + 4.0, 12.0, 16.0), Pal.EMBER_300)
	# Floor.
	draw_rect(Rect2(-40.0, gy, w + 80.0, h - gy + 40.0), Pal.IRON_800)
	draw_rect(Rect2(-40.0, gy, w + 80.0, 6.0), Pal.IRON_600)
	var slab := fmod(cx, 120.0) - 120.0
	while slab < w + 40.0:
		draw_line(Vector2(slab, gy + 6.0), Vector2(slab - 60.0, h + 40.0), Pal.IRON_700, 3.0)
		slab += 120.0

	# Debris under the fighters.
	for d in debris:
		_draw_shard(o, d, 0.75)
	draw_set_transform(o, 0.0, Vector2.ONE)

	_draw_danger(gy)
	_draw_enemy(o, gy)
	_draw_player(o, gy)
	draw_set_transform(o, 0.0, Vector2.ONE)

	# Local effects sit around the fighters, never over the danger marker.
	for sh in shards:
		_draw_shard(o, sh, 1.0)
	draw_set_transform(o, 0.0, Vector2.ONE)
	for s in sparks:
		var sp: Vector2 = s["p"]
		var sv: Vector2 = s["v"]
		var k := 1.0 - float(s["t"]) / float(s["life"])
		draw_line(sp, sp - sv * 0.035, Color(s["c"] as Color, k), 4.0, true)
	for r in rings:
		var rk := float(r["t"]) / 0.2
		draw_arc(r["p"] as Vector2, lerpf(24.0, 96.0, rk), 0.0, TAU, 32, Color(Pal.FLASH, 1.0 - rk), 6.0, true)
	for n in numbers:
		_draw_number(n)

	# Screen-space layers: not shaken, and under the HUD's own layer.
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	_draw_vignette(w, h)
	if white > 0.0 and Settings.flash > 0.0:
		draw_rect(Rect2(0.0, 0.0, w, h), Color(Pal.FLASH, white * 0.3 * Settings.flash))


func _draw_shard(o: Vector2, d: Dictionary, alpha: float) -> void:
	var s := float(d["s"])
	draw_set_transform(o + (d["p"] as Vector2), float(d["r"]), Vector2.ONE)
	draw_colored_polygon(PackedVector2Array([
		Vector2(-s, -s * 0.4), Vector2(s * 0.6, -s * 0.7), Vector2(s, s * 0.5), Vector2(-s * 0.5, s * 0.6)]),
		Color(Pal.RIME_400, alpha))


func _draw_danger(gy: float) -> void:
	if e_state != E.WINDUP and e_state != E.ACTIVE:
		return
	# Drawn at exactly the rectangle that deals damage. Colour is backed by
	# hatching, a filling bar and a warning icon.
	var k := 1.0
	if e_state == E.WINDUP:
		k = 1.0 - e_t / E_WINDUP
	var px := _px()
	var zone := Rect2(px - DANGER_HALF, gy - 4.0, DANGER_HALF * 2.0, 24.0)
	draw_rect(zone, Color(Pal.BLOOD_700, 0.75))
	var fill_w := zone.size.x * k
	draw_rect(Rect2(px - fill_w * 0.5, zone.position.y, fill_w, zone.size.y), Pal.BLOOD_500)
	var x := zone.position.x + 12.0
	while x < zone.end.x:
		draw_line(Vector2(x, zone.position.y), Vector2(x - 10.0, zone.end.y), Pal.IRON_950, 3.0)
		x += 20.0
	draw_rect(zone, Pal.BLOOD_300, false, 3.0)
	var mark := Vector2(px, gy - 236.0)
	draw_circle(mark, 28.0, Pal.IRON_950)
	draw_arc(mark, 28.0, -PI * 0.5, -PI * 0.5 + TAU * k, 32, Pal.BLOOD_400, 4.0, true)
	Icons.paint(self, "warn", mark, 36.0, Pal.BLOOD_300)


func _draw_player(o: Vector2, gy: float) -> void:
	var flashing := p_flash > 0.0 and Settings.flash > 0.0
	var alpha := 1.0
	if p_invuln > 0.0:
		alpha = 0.55   # steady translucency, no blinking
	var ang := -1.2
	var lunge := 0.0
	var lean := 0.0
	var bob := 0.0
	var rot := 0.0
	match p_state:
		P.IDLE:
			if not Settings.reduced_motion:
				bob = sin(clock * 2.4) * 2.0
		P.STARTUP:
			ang = -2.6 if p_heavy else -2.2
			lean = -6.0
		P.ACTIVE:
			var ka := 1.0 - clampf(p_t / P_ACTIVE, 0.0, 1.0)
			ang = lerpf(-2.2, 0.3, ka)
			lunge = LUNGE * ka
			lean = 8.0
		P.RECOVER:
			var kr := 1.0 - clampf(p_t / P_RECOVER, 0.0, 1.0)
			var eased := 1.0 - pow(1.0 - kr, 3.0)
			ang = lerpf(0.3, -1.2, eased)
			lunge = LUNGE * (1.0 - eased)
		P.DEAD:
			var kd := 1.0 - pow(1.0 - p_dead, 2.0)
			rot = -PI * 0.5 * kd
			alpha = 1.0 - 0.4 * kd
			ang = 0.6
	if p_knock > 3.0:
		lean = -12.0   # hurt pose: thrown back from the blow
	var feet := Vector2(_px() + lunge - p_knock, gy + bob) + _jitter(2)
	draw_set_transform(o + feet, rot, Vector2.ONE)

	draw_rect(Rect2(-45.0, -4.0, 90.0, 8.0), Color(Pal.IRON_950, 0.5 * alpha))
	draw_rect(Rect2(-24.0, -44.0, 18.0, 44.0), _tone(Pal.IRON_500, flashing, alpha))
	draw_rect(Rect2(6.0, -44.0, 18.0, 44.0), _tone(Pal.IRON_500, flashing, alpha))
	draw_rect(Rect2(-40.0 + lean * 0.5, -124.0, 80.0, 84.0), _tone(Pal.EMBER_600, flashing, alpha))
	draw_rect(Rect2(-40.0 + lean * 0.5, -124.0, 80.0, 16.0), _tone(Pal.EMBER_400, flashing, alpha))
	draw_circle(Vector2(lean, -150.0), 26.0, _tone(Pal.IRON_300, flashing, alpha))
	draw_rect(Rect2(lean + 2.0, -158.0, 22.0, 8.0), _tone(Pal.IRON_950, flashing, alpha))

	var shoulder := Vector2(16.0 + lean * 0.7, -108.0)
	# Swing smear: an arc along the hammer's path for the active frames,
	# fading over SMEAR_FADE. Thin and translucent, so the golem stays readable.
	if smear_t > 0.0 and p_state != P.DEAD and not Settings.reduced_motion:
		var fade := clampf(smear_t / SMEAR_FADE, 0.0, 1.0)
		draw_arc(shoulder, 124.0, -2.2, ang, 20, Color(Pal.EMBER_200, 0.55 * fade * alpha), 14.0, true)
	var dir := Vector2(cos(ang), sin(ang))
	draw_line(shoulder, shoulder + dir * 112.0, _tone(Pal.IRON_400, flashing, alpha), 10.0, true)
	draw_set_transform(o + feet + (shoulder + dir * 124.0).rotated(rot), rot + ang, Vector2.ONE)
	draw_rect(Rect2(-22.0, -32.0, 44.0, 64.0), _tone(Pal.IRON_200, flashing, alpha))
	draw_rect(Rect2(10.0, -32.0, 12.0, 64.0), _tone(Pal.IRON_400, flashing, alpha))


func _draw_enemy(o: Vector2, gy: float) -> void:
	if e_state == E.DEAD or e_state == E.NONE:
		return
	var flashing := e_flash > 0.0 and Settings.flash > 0.0
	var alpha := 1.0
	var scale_k := 1.0
	var rise := 0.0
	var lean := 0.0
	var arm := 1.9          # hanging
	var eye := Pal.RIME_200
	var bob := 0.0
	match e_state:
		E.SPAWN:
			# Spawn-in: fades up from 0.93 scale, never from nothing.
			var ks := 1.0 - clampf(e_t / E_SPAWN, 0.0, 1.0)
			var es := 1.0 - pow(1.0 - ks, 3.0)
			alpha = es
			scale_k = lerpf(0.93, 1.0, es)
			rise = (1.0 - es) * 20.0
		E.IDLE:
			if not Settings.reduced_motion:
				bob = sin(clock * 1.7 + 1.0) * 2.0
		E.WINDUP:
			# Anticipation eases in: the arm climbs slowly, then faster.
			var kw := 1.0 - clampf(e_t / E_WINDUP, 0.0, 1.0)
			var ew := kw * kw
			arm = lerpf(1.9, 4.3, minf(1.0, ew * 1.6))
			lean = 16.0 * minf(1.0, kw * 2.0)
			eye = Pal.BLOOD_400
		E.ACTIVE:
			var kact := 1.0 - clampf(e_t / E_ACTIVE, 0.0, 1.0)
			arm = lerpf(4.3, 2.8, kact)
			lean = lerpf(16.0, -14.0, kact)
			eye = Pal.BLOOD_400
		E.RECOVER:
			var krec := 1.0 - clampf(e_t / E_RECOVER, 0.0, 1.0)
			var erec := 1.0 - pow(1.0 - krec, 2.0)
			arm = lerpf(2.8, 1.9, erec)
			lean = lerpf(-14.0, 0.0, erec)
		E.STAGGER:
			lean = 22.0
			arm = 1.5
			eye = Pal.RIME_600
			if not Settings.reduced_motion:
				bob = sin(clock * 20.0) * 2.0 * clampf(e_t / E_STAGGER, 0.0, 1.0)
	if e_knock > 3.0:
		lean = maxf(lean, 12.0)   # flinch pose
	var feet := Vector2(_ex() + e_knock + bob, gy + rise) + _jitter(1)
	draw_set_transform(o + feet, 0.0, Vector2(scale_k, scale_k))

	draw_rect(Rect2(-90.0, -4.0, 180.0, 8.0), Color(Pal.IRON_950, 0.5 * alpha))
	draw_rect(Rect2(-70.0, -50.0, 50.0, 50.0), _tone(Pal.RIME_700, flashing, alpha))
	draw_rect(Rect2(20.0, -50.0, 50.0, 50.0), _tone(Pal.RIME_700, flashing, alpha))
	draw_colored_polygon(PackedVector2Array([
		Vector2(-85.0, -50.0), Vector2(85.0, -50.0),
		Vector2(70.0 + lean, -190.0), Vector2(-60.0 + lean, -200.0)]),
		_tone(Pal.RIME_600, flashing, alpha))
	draw_colored_polygon(PackedVector2Array([
		Vector2(-85.0, -50.0), Vector2(-20.0, -50.0),
		Vector2(-36.0 + lean, -198.0), Vector2(-60.0 + lean, -200.0)]),
		_tone(Pal.RIME_500, flashing, alpha))
	draw_rect(Rect2(-52.0 + lean, -252.0, 92.0, 56.0), _tone(Pal.RIME_500, flashing, alpha))
	draw_rect(Rect2(-44.0 + lean, -230.0, 42.0, 10.0), _tone(eye, flashing, alpha))
	var shoulder := Vector2(-70.0 + lean, -172.0)
	var hand := shoulder + Vector2(cos(arm), sin(arm)) * 112.0
	var arm_col := _tone(Pal.RIME_600, flashing, alpha)
	draw_line(shoulder, hand, arm_col, 34.0, true)
	draw_circle(shoulder, 17.0, arm_col)
	draw_circle(hand, 28.0, _tone(Pal.RIME_400, flashing, alpha))


func _draw_number(n: Dictionary) -> void:
	var t := float(n["t"])
	var heavy: bool = n["heavy"]
	var pos: Vector2 = n["p"]
	var base := 52 if heavy else 40
	var pop := 1.0
	var rise := 0.0
	if not Settings.reduced_motion:
		# Pops past its size, settles, then drifts up and fades.
		pop = 1.0 + 0.35 * sin(minf(t / 0.16, 1.0) * PI)
		rise = 64.0 * (1.0 - pow(1.0 - t / NUMBER_LIFE, 2.0))
	var alpha := clampf((NUMBER_LIFE - t) / (NUMBER_LIFE * 0.4), 0.0, 1.0)
	var col := Pal.EMBER_200 if heavy else Pal.IRON_100
	Pal.draw_text_centered(self, Pal.font_display, n["text"] as String,
			pos + Vector2(0.0, -rise), int(base * pop), Color(col, alpha), 8,
			Color(Pal.IRON_950, alpha))


func _draw_vignette(w: float, h: float) -> void:
	var strength := vignette * 0.55
	if float(p_hp) / float(p_max) <= LOW_HEALTH and p_hp > 0 and not ended:
		# Low health: a calm edge glow breathing once a second. Steady with
		# reduced motion. The HUD carries the same state by icon and stripes.
		var breathe := 0.2
		if not Settings.reduced_motion:
			breathe = 0.16 + 0.08 * sin(clock * TAU * 1.0)
		strength = maxf(strength, breathe)
	strength *= Settings.flash
	if strength <= 0.01:
		return
	var edge := Color(Pal.BLOOD_600, strength)
	var clear := Color(Pal.BLOOD_600, 0.0)
	var t := 150.0
	draw_polygon(PackedVector2Array([Vector2(0, 0), Vector2(t, 0), Vector2(t, h), Vector2(0, h)]),
			PackedColorArray([edge, clear, clear, edge]))
	draw_polygon(PackedVector2Array([Vector2(w, 0), Vector2(w - t, 0), Vector2(w - t, h), Vector2(w, h)]),
			PackedColorArray([edge, clear, clear, edge]))
	draw_polygon(PackedVector2Array([Vector2(0, 0), Vector2(w, 0), Vector2(w, t), Vector2(0, t)]),
			PackedColorArray([edge, edge, clear, clear]))
	draw_polygon(PackedVector2Array([Vector2(0, h), Vector2(w, h), Vector2(w, h - t), Vector2(0, h - t)]),
			PackedColorArray([edge, edge, clear, clear]))
