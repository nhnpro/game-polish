extends Control
## Three rating stars. `progress` animates 0..3; star i pops in as progress passes i.

var filled: int = 0:
	set(value):
		filled = value
		queue_redraw()

var progress: float = 0.0:
	set(value):
		progress = value
		queue_redraw()


func _draw() -> void:
	var c: Vector2 = size * 0.5
	var spacing: float = minf(size.x / 3.4, 150.0)
	for i in 3:
		var big: bool = i == 1
		var radius: float = 58.0 if big else 46.0
		var pos: Vector2 = c + Vector2(float(i - 1) * spacing, -8.0 if big else 8.0)
		_star(pos, radius, Color("2f3862"))
		if i < filled:
			var k: float = clampf(progress - float(i), 0.0, 1.0)
			if k > 0.0:
				# Overshoot then settle.
				var s: float = 1.0 + 0.35 * sin(k * PI)
				_star(pos, radius * k * s, Color("ffc83d"))
				_star(pos + Vector2(0, -radius * 0.06) * k, radius * 0.55 * k * s, Color("ffe08a"))


func _star(center: Vector2, radius: float, color: Color) -> void:
	if radius < 1.0:
		return
	var pts := PackedVector2Array()
	for j in 10:
		var rr: float = radius if j % 2 == 0 else radius * 0.46
		var a: float = -PI * 0.5 + float(j) * TAU / 10.0
		pts.append(center + Vector2(cos(a), sin(a)) * rr)
	draw_colored_polygon(pts, color)
