extends Node
## Autoload "Sfx". Every sound is synthesised at start-up into PCM, because
## the project ships no binary assets. Sounds that repeat have several takes
## and are pitch-varied and rate-limited on play.

const RATE := 16000
const POOL_SIZE := 10
const MIN_REPEAT_MS := 45

const SINE := 0
const SOFT_SQUARE := 1
const SAW := 2

var _streams: Dictionary = {}
var _players: Array[AudioStreamPlayer] = []
var _next: int = 0
var _last_ms: Dictionary = {}
var _rng := RandomNumberGenerator.new()


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for i in POOL_SIZE:
		var p := AudioStreamPlayer.new()
		add_child(p)
		_players.append(p)
	_build()


## id: sound name. pitch: multiplier (1.06 = one semitone up).
## vary: random pitch spread, as a fraction.
func play(id: String, pitch: float = 1.0, gain_db: float = 0.0, vary: float = 0.04) -> void:
	if Settings.volume <= 0.0 or not _streams.has(id):
		return
	var now := Time.get_ticks_msec()
	var last: int = _last_ms.get(id, -100000)
	if now - last < MIN_REPEAT_MS:
		return
	_last_ms[id] = now
	var takes: Array = _streams[id]
	var p := _players[_next]
	_next = (_next + 1) % POOL_SIZE
	p.stream = takes[_rng.randi() % takes.size()]
	p.pitch_scale = maxf(0.1, pitch * (1.0 + _rng.randf_range(-vary, vary)))
	p.volume_db = gain_db + linear_to_db(Settings.volume)
	p.play()


func _build() -> void:
	# Gameplay
	_streams["swing"] = [
		_wav(_gen(0.14, 700.0, 2600.0, SINE, 1.0, 0.40, 2.5, 11)),
		_wav(_gen(0.13, 800.0, 3000.0, SINE, 1.0, 0.40, 2.5, 12)),
		_wav(_gen(0.15, 600.0, 2400.0, SINE, 1.0, 0.40, 2.5, 13)),
	]
	_streams["hit"] = [
		_wav(_mix(_gen(0.05, 3200.0, 1800.0, SINE, 1.0, 0.70, 7.0, 21), _gen(0.14, 190.0, 95.0, SINE, 0.0, 0.80, 5.0, 0))),
		_wav(_mix(_gen(0.05, 3600.0, 2000.0, SINE, 1.0, 0.70, 7.0, 22), _gen(0.14, 205.0, 100.0, SINE, 0.0, 0.80, 5.0, 0))),
		_wav(_mix(_gen(0.06, 2900.0, 1600.0, SINE, 1.0, 0.70, 7.0, 23), _gen(0.15, 178.0, 90.0, SINE, 0.0, 0.80, 5.0, 0))),
	]
	_streams["hit_heavy"] = [
		_wav(_mix(_gen(0.09, 2600.0, 900.0, SINE, 1.0, 0.80, 6.0, 31), _gen(0.28, 125.0, 52.0, SINE, 0.0, 0.95, 4.0, 0))),
		_wav(_mix(_gen(0.09, 2300.0, 800.0, SINE, 1.0, 0.80, 6.0, 32), _gen(0.30, 115.0, 48.0, SINE, 0.0, 0.95, 4.0, 0))),
	]
	_streams["enemy_die"] = [
		_wav(_mix(_gen(0.42, 1500.0, 260.0, SINE, 1.0, 0.55, 3.5, 41), _gen(0.48, 92.0, 38.0, SINE, 0.0, 0.95, 3.0, 0))),
	]
	_streams["stagger"] = [
		_wav(_mix(_gen(0.18, 760.0, 300.0, SOFT_SQUARE, 0.0, 0.35, 4.0, 0), _gen(0.10, 2000.0, 900.0, SINE, 1.0, 0.35, 6.0, 51))),
	]
	_streams["warn"] = [_wav(_gen(0.32, 300.0, 540.0, SOFT_SQUARE, 0.0, 0.26, 0.8, 0))]
	_streams["slam"] = [
		_wav(_mix(_gen(0.10, 1400.0, 500.0, SINE, 1.0, 0.60, 6.0, 61), _gen(0.22, 100.0, 50.0, SINE, 0.0, 0.85, 4.5, 0))),
	]
	_streams["hurt"] = [
		_wav(_mix(_gen(0.26, 330.0, 130.0, SAW, 0.0, 0.34, 3.5, 0), _gen(0.08, 1800.0, 700.0, SINE, 1.0, 0.45, 6.0, 71))),
	]
	_streams["player_die"] = [
		_wav(_mix(_gen(0.55, 210.0, 48.0, SAW, 0.0, 0.36, 2.5, 0), _gen(0.40, 900.0, 200.0, SINE, 1.0, 0.40, 3.5, 81))),
	]
	_streams["low_health"] = [
		_wav(_cat([_gen(0.16, 220.0, 220.0, SINE, 0.0, 0.50, 4.0, 0), _silence(0.08), _gen(0.20, 196.0, 196.0, SINE, 0.0, 0.50, 4.0, 0)])),
	]
	_streams["spawn"] = [_wav(_gen(0.24, 180.0, 420.0, SINE, 0.25, 0.35, 2.0, 91))]
	_streams["coin"] = [
		_wav(_cat([_gen(0.045, 1320.0, 1320.0, SINE, 0.0, 0.45, 3.0, 0), _gen(0.09, 1760.0, 1760.0, SINE, 0.0, 0.45, 6.0, 0)])),
	]
	_streams["tick"] = [_wav(_gen(0.035, 1000.0, 1000.0, SINE, 0.0, 0.40, 5.0, 0))]
	_streams["timeout"] = [_wav(_gen(0.40, 300.0, 150.0, SOFT_SQUARE, 0.0, 0.30, 2.5, 0))]
	# Interface: one sound per class of event.
	_streams["ui_down"] = [_wav(_gen(0.040, 520.0, 420.0, SINE, 0.15, 0.40, 6.0, 101))]
	_streams["ui_up"] = [_wav(_gen(0.060, 640.0, 780.0, SINE, 0.0, 0.40, 5.0, 0))]
	_streams["ui_deny"] = [
		_wav(_cat([_gen(0.07, 160.0, 150.0, SOFT_SQUARE, 0.0, 0.30, 2.0, 0), _silence(0.04), _gen(0.09, 140.0, 130.0, SOFT_SQUARE, 0.0, 0.30, 2.0, 0)])),
	]
	_streams["ui_focus"] = [_wav(_gen(0.030, 420.0, 460.0, SINE, 0.0, 0.30, 6.0, 0))]
	_streams["step"] = [_wav(_gen(0.035, 880.0, 880.0, SINE, 0.0, 0.35, 5.0, 0))]
	_streams["open"] = [_wav(_gen(0.12, 400.0, 1400.0, SINE, 1.0, 0.22, 2.0, 111))]
	_streams["close"] = [_wav(_gen(0.09, 1400.0, 400.0, SINE, 1.0, 0.22, 2.5, 112))]
	_streams["buy"] = [
		_wav(_mix(
			_cat([_note(660.0, 0.07), _note(880.0, 0.07), _note(1320.0, 0.20)]),
			_gen(0.10, 2400.0, 1200.0, SINE, 1.0, 0.30, 7.0, 121))),
	]
	_streams["count"] = [_wav(_gen(0.025, 900.0, 900.0, SINE, 0.0, 0.25, 5.0, 0))]
	_streams["win"] = [
		_wav(_cat([_note(523.0, 0.11), _note(659.0, 0.11), _note(784.0, 0.11), _note(1047.0, 0.42)])),
	]
	_streams["lose"] = [
		_wav(_cat([_note(392.0, 0.16), _note(330.0, 0.16), _note(262.0, 0.36)])),
	]


func _note(freq: float, dur: float) -> PackedFloat32Array:
	return _mix(
		_gen(dur, freq, freq, SINE, 0.0, 0.42, 2.5, 0),
		_gen(dur, freq * 2.0, freq * 2.0, SOFT_SQUARE, 0.0, 0.10, 4.0, 0))


func _silence(dur: float) -> PackedFloat32Array:
	var out := PackedFloat32Array()
	out.resize(int(dur * RATE))
	out.fill(0.0)
	return out


## One voice: a pitch glide from f0 to f1, blended with low-passed noise
## (noise 0..1), under a fast attack and an exponential decay.
func _gen(dur: float, f0: float, f1: float, shape: int, noise: float,
		amp: float, decay: float, seed_v: int) -> PackedFloat32Array:
	var n: int = maxi(1, int(dur * RATE))
	var out := PackedFloat32Array()
	out.resize(n)
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_v + 1
	var phase := 0.0
	var lp := 0.0
	var attack := 0.004 * RATE
	var release := 0.006 * RATE
	for i in n:
		var t := float(i) / float(n)
		var f := lerpf(f0, f1, t)
		phase += f / RATE
		var s := 0.0
		match shape:
			SINE:
				s = sin(phase * TAU)
			SOFT_SQUARE:
				s = sin(phase * TAU) + 0.33 * sin(phase * TAU * 3.0) + 0.2 * sin(phase * TAU * 5.0)
			SAW:
				s = fmod(phase, 1.0) * 2.0 - 1.0
		if noise > 0.0:
			lp = lerpf(lp, rng.randf_range(-1.0, 1.0), clampf(f / 5000.0, 0.02, 1.0))
			s = lerpf(s, lp * 2.0, noise)
		var env := minf(1.0, float(i) / attack) * exp(-decay * t)
		env *= minf(1.0, float(n - 1 - i) / release)
		out[i] = s * env * amp
	return out


func _mix(a: PackedFloat32Array, b: PackedFloat32Array) -> PackedFloat32Array:
	var n: int = maxi(a.size(), b.size())
	var out := PackedFloat32Array()
	out.resize(n)
	for i in n:
		var v := 0.0
		if i < a.size():
			v += a[i]
		if i < b.size():
			v += b[i]
		out[i] = v
	return out


func _cat(parts: Array) -> PackedFloat32Array:
	var out := PackedFloat32Array()
	for part in parts:
		var p: PackedFloat32Array = part
		out.append_array(p)
	return out


func _wav(samples: PackedFloat32Array) -> AudioStreamWAV:
	var data := PackedByteArray()
	data.resize(samples.size() * 2)
	for i in samples.size():
		data.encode_s16(i * 2, int(clampf(samples[i], -1.0, 1.0) * 32000.0))
	var w := AudioStreamWAV.new()
	w.format = AudioStreamWAV.FORMAT_16_BITS
	w.mix_rate = RATE
	w.stereo = false
	w.data = data
	return w
