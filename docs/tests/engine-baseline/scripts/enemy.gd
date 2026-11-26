extends Node2D
## A slime that telegraphs, then lunges at the player on a timer.
## Origin is at the feet; faces left. All art is drawn in code.

signal died(enemy: Node2D)
signal attacked(damage: int)

const WINDUP := 0.5

var max_hp: int = 60
var hp: int = 60
var damage: int = 8
var attack_interval: float = 1.8
var body_color: Color = Color("b04dff")
var alive: bool = false

var _attack_timer: float = 1.2
var _lunging: bool = false
var _flash: float = 0.0
var _ox: float = 0.0
var _t: float = 0.0
var _squash_tween: Tween


func setup(p_hp: int, p_damage: int, p_interval: float, p_color: Color) -> void:
	max_hp = p_hp
	hp = p_hp
	damage = p_damage
	attack_interval = p_interval
	body_color = p_color


func spawn_in() -> void:
	alive = false
	_ox = 220.0
	modulate.a = 0.0
	var tw := create_tween()
	tw.set_parallel(true)
	tw.tween_property(self, "_ox", 0.0, 0.3).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	tw.tween_property(self, "modulate:a", 1.0, 0.2)
	tw.chain().tween_callback(_on_spawned)


func _on_spawned() -> void:
	alive = true
	_attack_timer = minf(1.2, attack_interval)


func stop() -> void:
	alive = false


func _process(delta: float) -> void:
	_t += delta
	_flash = maxf(0.0, _flash - delta * 6.0)
	if alive and not _lunging:
		_attack_timer -= delta
		if _attack_timer <= 0.0:
			_lunge()
	queue_redraw()


func _lunge() -> void:
	_lunging = true
	var tw := create_tween()
	tw.tween_property(self, "_ox", -90.0, 0.09)
	tw.tween_callback(_strike)
	tw.tween_property(self, "_ox", 0.0, 0.25).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_callback(_end_lunge)


func _strike() -> void:
	if alive:
		attacked.emit(damage)


func _end_lunge() -> void:
	_lunging = false
	_attack_timer = attack_interval


func take_damage(amount: int) -> void:
	if not alive:
		return
	hp = maxi(0, hp - amount)
	_flash = 1.0
	if _squash_tween != null and _squash_tween.is_valid():
		_squash_tween.kill()
	if hp <= 0:
		_die()
		return
	scale = Vector2(0.84, 1.16)
	_squash_tween = create_tween()
	_squash_tween.tween_property(self, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)


func _die() -> void:
	alive = false
	died.emit(self)
	var tw := create_tween()
	tw.set_parallel(true)
	tw.tween_property(self, "scale", Vector2(1.5, 0.1), 0.28).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	tw.tween_property(self, "modulate:a", 0.0, 0.28)
	tw.chain().tween_callback(queue_free)


func _draw() -> void:
	var telegraph: bool = alive and not _lunging and _attack_timer < WINDUP
	var wobble: float = sin(_t * 4.0) * 0.04
	var shake: float = sin(_t * 60.0) * 4.0 if telegraph else 0.0
	var col: Color = body_color
	if telegraph:
		col = col.lerp(Color("ff3b3b"), 0.45)
	col = col.lerp(Color.WHITE, _flash)

	# Shadow
	draw_set_transform(Vector2(_ox, 0.0), 0.0, Vector2(1.0, 0.28))
	draw_circle(Vector2.ZERO, 70.0, Color(0, 0, 0, 0.3))

	# Body (squashed circle sitting on the ground)
	var sy: float = 0.86 - wobble
	draw_set_transform(Vector2(_ox + shake, -66.0 * sy), 0.0, Vector2(1.0 + wobble, sy))
	draw_circle(Vector2.ZERO, 76.0, col.darkened(0.3))
	draw_circle(Vector2(0, -4), 68.0, col)
	draw_circle(Vector2(-24, -36), 14.0, Color(1, 1, 1, 0.3))
	# Face (looking left at the player)
	draw_circle(Vector2(-38, -8), 15.0, Color.WHITE)
	draw_circle(Vector2(6, -8), 15.0, Color.WHITE)
	draw_circle(Vector2(-42, -6), 7.0, Color("1b2240"))
	draw_circle(Vector2(2, -6), 7.0, Color("1b2240"))
	draw_line(Vector2(-58, -30), Vector2(-26, -20), Color("1b2240"), 6.0)
	draw_line(Vector2(26, -30), Vector2(-6, -20), Color("1b2240"), 6.0)
	draw_line(Vector2(-34, 26), Vector2(-2, 26), Color("1b2240"), 6.0)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

	# Attack warning
	if telegraph:
		var font: Font = ThemeDB.fallback_font
		if font != null:
			draw_string(font, Vector2(_ox - 60.0, -230.0), "!", HORIZONTAL_ALIGNMENT_CENTER, 120.0, 64, Color("ff3b3b"))

	# Health bar
	if hp > 0:
		var bar := Rect2(_ox - 70.0, -178.0, 140.0, 16.0)
		draw_rect(bar.grow(3.0), Color(0, 0, 0, 0.6))
		var ratio: float = float(hp) / float(maxi(max_hp, 1))
		draw_rect(Rect2(bar.position, Vector2(bar.size.x * ratio, bar.size.y)), Color("ff5a5a"))
