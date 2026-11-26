class_name Icons
extends RefCounted
## The game's one icon family: line icons drawn in code on a 24-unit grid.
## One stroke width (4 design px at every size, so a resized icon keeps its
## stroke), round joins and round ends everywhere. Round shapes use a
## 20-unit keyline, square ones 18. No emoji, no text symbols.

const GRID := 24.0
const STROKE := 4.0


static func paint(ci: CanvasItem, id: String, center: Vector2, size: float,
		color: Color, stroke: float = STROKE) -> void:
	var c := center.round()
	var k := size / GRID
	match id:
		"heart":
			_stroke(ci, _heart(), true, c, k, color, stroke)
		"heart_cracked":
			_stroke(ci, _heart(), true, c, k, color, stroke)
			_stroke(ci, _pts([12, 8.5, 10.5, 11.5, 13.5, 13.5, 11.5, 17]), false, c, k, color, stroke)
		"coin":
			_stroke(ci, _circle(12, 12, 9), true, c, k, color, stroke)
			_stroke(ci, _pts([12, 8.5, 12, 15.5]), false, c, k, color, stroke)
		"clock":
			_stroke(ci, _circle(12, 12, 9), true, c, k, color, stroke)
			_stroke(ci, _pts([12, 7, 12, 12, 15.5, 14]), false, c, k, color, stroke)
		"hammer":
			_stroke(ci, _pts([4, 4, 18, 4, 18, 10, 4, 10]), true, c, k, color, stroke)
			_stroke(ci, _pts([11, 10, 11, 21]), false, c, k, color, stroke)
		"anvil":
			_stroke(ci, _pts([3, 6, 21, 6, 17, 11, 14, 11, 14, 15, 18, 20, 6, 20, 10, 15, 10, 11, 7, 11]), true, c, k, color, stroke)
		"close":
			_stroke(ci, _pts([6, 6, 18, 18]), false, c, k, color, stroke)
			_stroke(ci, _pts([18, 6, 6, 18]), false, c, k, color, stroke)
		"check":
			_stroke(ci, _pts([5, 12.5, 10, 17.5, 19, 7]), false, c, k, color, stroke)
		"lock":
			_stroke(ci, _pts([6, 11, 18, 11, 18, 20, 6, 20]), true, c, k, color, stroke)
			_stroke(ci, _arc(12, 11, 4, PI, TAU), false, c, k, color, stroke)
		"upgrade":
			_stroke(ci, _pts([6, 12, 12, 6, 18, 12]), false, c, k, color, stroke)
			_stroke(ci, _pts([6, 19, 12, 13, 18, 19]), false, c, k, color, stroke)
		"retry":
			_stroke(ci, _arc(12, 12, 8, PI / 6.0, PI * 11.0 / 6.0), false, c, k, color, stroke)
			_stroke(ci, _pts([14.1, 5.6, 18.9, 8, 19.3, 2.6]), false, c, k, color, stroke)
		"next":
			_stroke(ci, _pts([9, 5, 16, 12, 9, 19]), false, c, k, color, stroke)
		"options":
			_stroke(ci, _pts([4, 7, 20, 7]), false, c, k, color, stroke)
			_stroke(ci, _pts([4, 17, 20, 17]), false, c, k, color, stroke)
			_stroke(ci, _circle(9, 7, 2.5), true, c, k, color, stroke)
			_stroke(ci, _circle(15, 17, 2.5), true, c, k, color, stroke)
		"flag":
			_stroke(ci, _pts([7, 3, 7, 21]), false, c, k, color, stroke)
			_stroke(ci, _pts([7, 4, 19, 8, 7, 12]), false, c, k, color, stroke)
		"minus":
			_stroke(ci, _pts([6, 12, 18, 12]), false, c, k, color, stroke)
		"plus":
			_stroke(ci, _pts([6, 12, 18, 12]), false, c, k, color, stroke)
			_stroke(ci, _pts([12, 6, 12, 18]), false, c, k, color, stroke)
		"warn":
			_stroke(ci, _pts([12, 4, 12, 14]), false, c, k, color, stroke)
			_stroke(ci, _pts([12, 19.5, 12, 19.6]), false, c, k, color, stroke)
		_:
			pass


static func _pts(flat: Array) -> PackedVector2Array:
	var out := PackedVector2Array()
	var i := 0
	while i + 1 < flat.size():
		out.append(Vector2(float(flat[i]), float(flat[i + 1])))
		i += 2
	return out


static func _arc(cx: float, cy: float, r: float, a0: float, a1: float) -> PackedVector2Array:
	var out := PackedVector2Array()
	var steps := 18
	for i in steps + 1:
		var a := lerpf(a0, a1, float(i) / float(steps))
		out.append(Vector2(cx + cos(a) * r, cy + sin(a) * r))
	return out


static func _circle(cx: float, cy: float, r: float) -> PackedVector2Array:
	var out := PackedVector2Array()
	var steps := 24
	for i in steps:
		var a := TAU * float(i) / float(steps)
		out.append(Vector2(cx + cos(a) * r, cy + sin(a) * r))
	return out


static func _heart() -> PackedVector2Array:
	var out := PackedVector2Array()
	var steps := 28
	for i in steps:
		var t := TAU * float(i) / float(steps)
		var x := 16.0 * pow(sin(t), 3.0)
		var y := -(13.0 * cos(t) - 5.0 * cos(2.0 * t) - 2.0 * cos(3.0 * t) - cos(4.0 * t))
		out.append(Vector2(12.0 + x * 0.56, 11.0 + y * 0.56))
	return out


## Draws one stroke with round joins and round ends.
static func _stroke(ci: CanvasItem, grid_pts: PackedVector2Array, closed: bool,
		c: Vector2, k: float, color: Color, w: float) -> void:
	var half := Vector2(GRID, GRID) * 0.5
	var pts := PackedVector2Array()
	for p in grid_pts:
		pts.append(c + (p - half) * k)
	if closed and pts.size() > 2:
		pts.append(pts[0])
	if pts.size() >= 2:
		ci.draw_polyline(pts, color, w, true)
	for p in pts:
		ci.draw_circle(p, w * 0.5, color)
