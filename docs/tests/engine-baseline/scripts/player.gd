extends Node2D
## The hero. Origin is at the feet; faces right. All art is drawn in code.

var _t: float = 0.0
var _swing: float = 0.0   # 0 = sword raised, 1 = fully swung
var _ox: float = 0.0      # lunge offset
var _swing_tween: Tween
var _hurt_tween: Tween


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func swing() -> void:
	if _swing_tween != null and _swing_tween.is_valid():
		_swing_tween.kill()
	_swing_tween = create_tween()
	_swing_tween.set_parallel(true)
	_swing_tween.tween_property(self, "_swing", 1.0, 0.06)
	_swing_tween.tween_property(self, "_ox", 46.0, 0.06)
	_swing_tween.chain().tween_property(self, "_swing", 0.0, 0.22).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	_swing_tween.parallel().tween_property(self, "_ox", 0.0, 0.22).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)


func hurt() -> void:
	if _hurt_tween != null and _hurt_tween.is_valid():
		_hurt_tween.kill()
	modulate = Color(1.0, 0.35, 0.35)
	_hurt_tween = create_tween()
	_hurt_tween.tween_property(self, "modulate", Color.WHITE, 0.3)


func reset_pose() -> void:
	modulate = Color.WHITE
	_swing = 0.0
	_ox = 0.0


func _draw() -> void:
	var bob: float = sin(_t * 3.0) * 3.0
	var o := Vector2(_ox, bob)

	# Shadow
	draw_set_transform(Vector2(_ox, 0.0), 0.0, Vector2(1.0, 0.28))
	draw_circle(Vector2.ZERO, 58.0, Color(0, 0, 0, 0.3))
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

	# Legs
	draw_rect(Rect2(o + Vector2(-26, -44), Vector2(20, 44 - bob)), Color("2b3566"))
	draw_rect(Rect2(o + Vector2(6, -44), Vector2(20, 44 - bob)), Color("2b3566"))
	# Body
	draw_circle(o + Vector2(0, -108), 34.0, Color("3d6bff"))
	draw_rect(Rect2(o + Vector2(-34, -108), Vector2(68, 68)), Color("3d6bff"))
	draw_rect(Rect2(o + Vector2(-34, -62), Vector2(68, 12)), Color("ffc83d"))
	# Head and helmet
	draw_circle(o + Vector2(0, -158), 34.0, Color("c9d2f0"))
	draw_circle(o + Vector2(6, -150), 24.0, Color("ffd9b0"))
	draw_circle(o + Vector2(16, -154), 4.0, Color("1b2240"))
	draw_rect(Rect2(o + Vector2(-6, -202), Vector2(12, 18)), Color("ff5a5a"))

	# Sword arm: positive rotation is clockwise on screen, i.e. toward the enemy.
	var angle: float = lerpf(-0.5, 1.9, _swing)
	draw_set_transform(o + Vector2(28, -100), angle, Vector2.ONE)
	draw_line(Vector2(0, 0), Vector2(0, -18), Color("ffd9b0"), 14.0)
	draw_line(Vector2(-18, -22), Vector2(18, -22), Color("ffc83d"), 8.0)
	draw_line(Vector2(0, -24), Vector2(0, -104), Color("f2f4ff"), 10.0)
	draw_colored_polygon(PackedVector2Array([Vector2(-5, -104), Vector2(5, -104), Vector2(0, -118)]), Color("f2f4ff"))
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

	# Swing trail
	if _swing > 0.3:
		draw_arc(o + Vector2(28, -100), 108.0, -1.2, 0.5, 20, Color(1, 1, 1, 0.5 * _swing), 10.0)
