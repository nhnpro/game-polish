class_name CoinFx
extends Control
## Coins from a felled golem: they burst out in an arc and bounce, wait, then
## home in on the coin counter one after another. The value was already
## granted; this is only the picture of it arriving.

signal arrived(index: int)

const SCATTER := 0.28    # magnet waits this long (reference: 150-300 ms)
const STAGGER := 0.05    # between arrivals
const HOME := 0.38
const GRAVITY := 1900.0

var _coins: Array = []
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_rng.randomize()
	set_process(false)


func burst(at_global: Vector2, count: int, ground_y_global: float, target_global: Vector2) -> void:
	var origin := at_global - global_position
	for i in count:
		var ang := _rng.randf_range(-PI * 0.85, -PI * 0.15)
		_coins.append({
			"i": i,
			"p": origin,
			"v": Vector2(cos(ang), sin(ang)) * _rng.randf_range(320.0, 560.0),
			"t": 0.0,
			"wait": SCATTER + STAGGER * float(i),
			"from": origin,
			"ground": ground_y_global - global_position.y,
			"target": target_global - global_position,
		})
	set_process(true)


func clear() -> void:
	_coins.clear()
	set_process(false)
	queue_redraw()


func _process(delta: float) -> void:
	for idx in range(_coins.size() - 1, -1, -1):
		var c: Dictionary = _coins[idx]
		var t := float(c["t"]) + delta
		c["t"] = t
		var wait := float(c["wait"])
		if t < wait:
			var v: Vector2 = c["v"]
			var p: Vector2 = c["p"]
			v.y += GRAVITY * delta
			p += v * delta
			var ground := float(c["ground"])
			if p.y > ground and v.y > 0.0:
				p.y = ground
				v.y *= -0.45
				v.x *= 0.7
			c["v"] = v
			c["p"] = p
			c["from"] = p
		else:
			var k := clampf((t - wait) / HOME, 0.0, 1.0)
			c["p"] = (c["from"] as Vector2).lerp(c["target"] as Vector2, k * k)
			if k >= 1.0:
				arrived.emit(int(c["i"]))
				_coins.remove_at(idx)
	if _coins.is_empty():
		set_process(false)
	queue_redraw()


func _draw() -> void:
	for c in _coins:
		var p: Vector2 = c["p"]
		draw_circle(p, 12.0, Pal.BRASS_600)
		draw_circle(p, 8.0, Pal.BRASS_400)
