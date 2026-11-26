class_name MeterBar
extends Control
## A bar that tells the truth at once. On a loss the fill snaps to the new
## value, a lighter "ghost" chunk holds for HOLD seconds and then drains over
## DRAIN seconds, and the bar jolts. Low state adds diagonal stripes, so it
## is never signalled by colour alone.

const HOLD := 0.4     # tuning start, unverified (reference: 0.3-0.6 s)
const DRAIN := 0.4    # tuning start, unverified (reference: 0.3-0.5 s)
const JOLT := 0.2
const INSET := 4.0    # Pal.S4: track radius R_M minus this gap = fill radius R_S

var fill_color: Color = Pal.BLOOD_500
var ghost_color: Color = Pal.BLOOD_300
var track_color: Color = Pal.IRON_950
var frame_color: Color = Pal.IRON_500
## Notches that split the bar into this many parts (0 = plain bar).
var segments: int = 0

var low: bool = false:
	set(v):
		low = v
		queue_redraw()

var _ratio: float = 1.0
var _ghost: float = 1.0
var _ghost_from: float = 1.0
var _hold: float = 0.0
var _drain: float = 0.0
var _jolt: float = 0.0
var _track := StyleBoxFlat.new()
var _fill := StyleBoxFlat.new()


func _init() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	_track.anti_aliasing = true
	_fill.anti_aliasing = true
	_track.set_corner_radius_all(Pal.R_M)
	_track.set_border_width_all(2)
	_fill.set_corner_radius_all(Pal.R_S)
	set_process(false)


func set_ratio(r: float, instant: bool = false) -> void:
	r = clampf(r, 0.0, 1.0)
	if instant or r >= _ratio:
		_ratio = r
		_ghost = r
		_hold = 0.0
		_drain = 0.0
		_jolt = 0.0
	else:
		_ghost = maxf(_ghost, _ratio)
		_ghost_from = _ghost
		_ratio = r
		_hold = HOLD
		_drain = 0.0
		_jolt = 1.0
		set_process(true)
	queue_redraw()


func _process(delta: float) -> void:
	var busy := false
	if _jolt > 0.0:
		_jolt = maxf(0.0, _jolt - delta / JOLT)
		busy = true
	if _hold > 0.0:
		_hold -= delta
		busy = true
	elif _ghost > _ratio:
		_drain = minf(1.0, _drain + delta / DRAIN)
		_ghost = lerpf(_ghost_from, _ratio, _drain)
		if _drain >= 1.0:
			_ghost = _ratio
		busy = true
	queue_redraw()
	if not busy:
		set_process(false)


func _draw() -> void:
	var jolt_y := 0.0
	if not Settings.reduced_motion:
		jolt_y = sin(_jolt * PI * 3.0) * 4.0 * _jolt
	draw_set_transform(Vector2(0.0, jolt_y), 0.0, Vector2.ONE)
	var outer := Rect2(Vector2.ZERO, size)
	_track.bg_color = track_color
	_track.border_color = frame_color
	draw_style_box(_track, outer)
	var inner := outer.grow(-INSET)
	if _ghost > _ratio and inner.size.x * _ghost >= 2.0:
		_fill.bg_color = ghost_color
		draw_style_box(_fill, Rect2(inner.position, Vector2(inner.size.x * _ghost, inner.size.y)))
	var fw := inner.size.x * _ratio
	if fw >= 2.0:
		_fill.bg_color = fill_color
		draw_style_box(_fill, Rect2(inner.position, Vector2(fw, inner.size.y)))
		if low:
			var stripe := Color(track_color, 0.5)
			var x := inner.position.x + 12.0
			while x <= inner.position.x + fw:
				draw_line(Vector2(x, inner.position.y), Vector2(x - 8.0, inner.end.y), stripe, 4.0, true)
				x += 14.0
	if segments > 1:
		for i in range(1, segments):
			var sx := roundf(inner.position.x + inner.size.x * float(i) / float(segments))
			draw_line(Vector2(sx, inner.position.y), Vector2(sx, inner.end.y), track_color, 3.0)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
