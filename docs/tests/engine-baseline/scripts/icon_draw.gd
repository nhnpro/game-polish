extends Control
## Small vector icon drawn in code. kind: "heart", "coin" or "clock".

@export var kind: String = "heart":
	set(value):
		kind = value
		queue_redraw()


func _draw() -> void:
	var c: Vector2 = size * 0.5
	var r: float = minf(size.x, size.y) * 0.5
	match kind:
		"heart":
			var col := Color("ff4d6a")
			var lobe: float = r * 0.52
			draw_circle(c + Vector2(-lobe * 0.9, -r * 0.28), lobe, col)
			draw_circle(c + Vector2(lobe * 0.9, -r * 0.28), lobe, col)
			draw_colored_polygon(PackedVector2Array([
				c + Vector2(-r * 0.93, r * 0.02),
				c + Vector2(0.0, -r * 0.2),
				c + Vector2(r * 0.93, r * 0.02),
				c + Vector2(0.0, r * 0.95),
			]), col)
			draw_circle(c + Vector2(-lobe * 1.05, -r * 0.42), lobe * 0.28, Color(1, 1, 1, 0.55))
		"coin":
			draw_circle(c, r * 0.95, Color("b87a00"))
			draw_circle(c, r * 0.8, Color("ffc83d"))
			draw_circle(c, r * 0.5, Color("ffe08a"))
			draw_circle(c, r * 0.36, Color("ffc83d"))
		"clock":
			draw_circle(c, r * 0.95, Color("dfe6ff"))
			draw_circle(c, r * 0.74, Color("1b2240"))
			draw_line(c, c + Vector2(0.0, -r * 0.52), Color("dfe6ff"), maxf(2.0, r * 0.16))
			draw_line(c, c + Vector2(r * 0.36, 0.0), Color("dfe6ff"), maxf(2.0, r * 0.16))
