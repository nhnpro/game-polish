extends Node
## Autoload "Pal". The single source for colour, spacing, radius, type and
## number formatting. No other script may hold a raw colour or size literal
## for UI. Units are design pixels on a 720-wide portrait canvas
## (about 2 design px per dp / pt on a phone).

# --- Colour ramps -----------------------------------------------------------
# Darker steps lean cool, lighter steps lean warm.

# Iron: neutrals, tinted toward ember. Surfaces, frames, text.
const IRON_950 := Color("131018")
const IRON_900 := Color("1c1820")
const IRON_800 := Color("2a242b")
const IRON_700 := Color("3a3237")
const IRON_600 := Color("4f4546")
const IRON_500 := Color("6b5e5a")
const IRON_400 := Color("8f8076")
const IRON_300 := Color("b5a797")
const IRON_200 := Color("d6cbb9")
const IRON_100 := Color("efe6d6")

# Ember: the player, and the one thing to press. Nothing else.
const EMBER_700 := Color("9a3a0e")
const EMBER_600 := Color("c2500f")
const EMBER_500 := Color("e8721a")
const EMBER_400 := Color("f59238")
const EMBER_300 := Color("ffb866")
const EMBER_200 := Color("ffd9a0")

# Brass: coins and prices. Nothing else.
const BRASS_700 := Color("7a5a12")
const BRASS_600 := Color("a67c1a")
const BRASS_500 := Color("d4a52a")
const BRASS_400 := Color("ecc448")
const BRASS_300 := Color("f7dc7a")

# Blood: the player's health and incoming danger. Nothing else.
const BLOOD_700 := Color("7d1626")
const BLOOD_600 := Color("a81f30")
const BLOOD_500 := Color("d43a3f")
const BLOOD_400 := Color("ee6a5f")
const BLOOD_300 := Color("f8a090")

# Rime: the enemy and its health. Nothing else.
const RIME_700 := Color("1b4a70")
const RIME_600 := Color("2670a0")
const RIME_500 := Color("3b9bd0")
const RIME_400 := Color("6cc0ea")
const RIME_300 := Color("a8e0f8")
const RIME_200 := Color("d6f2fc")

# One-frame hit flash (warm white, never pure white).
const FLASH := Color("fff6e6")

# --- Roles ------------------------------------------------------------------
const TEXT := IRON_100
const TEXT_MUTED := IRON_300
const TEXT_ON_EMBER := IRON_950
const FOCUS_RING := IRON_100
const PLATE := Color(0.110, 0.094, 0.125, 0.90)   # IRON_900 at 90%
const SCRIM := Color(0.075, 0.063, 0.094, 0.78)   # IRON_950 at 78%
const SHADOW := Color(0.075, 0.063, 0.094, 0.60)  # IRON_950, tinted, not black

# --- Spacing scale (design px) ----------------------------------------------
const S4 := 4
const S8 := 8
const S12 := 12
const S16 := 16
const S24 := 24
const S32 := 32
const S48 := 48
const S64 := 64

# --- Radius scale: 4 steps plus fully round ---------------------------------
const R_S := 4    # bar fill
const R_M := 8    # bar track, small tags
const R_L := 16   # buttons, HUD plates
const R_XL := 32  # dialog frame (R_XL - S16 padding = R_L, concentric)

# --- Type scale (design px; 2 px = 1 pt on the reference phone) -------------
const T_CAPTION := 28  # 14 pt, the smallest text in the game
const T_BODY := 34     # 17 pt
const T_LABEL := 36    # button labels
const T_VALUE := 44    # HUD numbers
const T_TITLE := 56    # screen titles

# --- Touch (design px) ------------------------------------------------------
const TOUCH_MIN := 96      # 48 dp
const TOUCH_GAMEPLAY := 192  # about 18 mm on a 68 mm wide phone
const BUTTON_H := 104

var font_display: SystemFont
var font_body: SystemFont

var _cap_cache: Dictionary = {}


func _init() -> void:
	# No binary assets are allowed, so faces are requested from the device by
	# name, most wanted first. Display: a heavy condensed grotesque, the look
	# of stamped foundry lettering. Body: a plain humanist sans.
	font_display = SystemFont.new()
	font_display.font_names = PackedStringArray([
		"Avenir Next Condensed", "Roboto Condensed", "Bahnschrift",
		"DIN Condensed", "Arial Narrow", "sans-serif"])
	font_display.font_weight = 700
	font_display.allow_system_fallback = true
	font_body = SystemFont.new()
	font_body.font_names = PackedStringArray([
		"Avenir Next", "Roboto", "Segoe UI", "Noto Sans", "sans-serif"])
	font_body.font_weight = 500
	font_body.allow_system_fallback = true


## Height of a capital letter for this font and size. Measured from the
## rendered "H" where the text server allows it, else 0.70 of the size.
func cap_height(font: Font, size: int) -> float:
	var key := "%d:%d" % [font.get_instance_id(), size]
	if _cap_cache.has(key):
		return _cap_cache[key]
	var h := float(size) * 0.70
	var rids := font.get_rids()
	if rids.size() > 0:
		var ts := TextServerManager.get_primary_interface()
		var rid: RID = rids[0]
		var glyph: int = ts.font_get_glyph_index(rid, size, "H".unicode_at(0), 0)
		if glyph != 0:
			var gsize := Vector2i(size, 0)
			ts.font_render_glyph(rid, gsize, glyph)
			var measured: Vector2 = ts.font_get_glyph_size(rid, gsize, glyph)
			if measured.y > float(size) * 0.55 and measured.y < float(size) * 0.85:
				h = measured.y
	_cap_cache[key] = h
	return h


func text_width(font: Font, text: String, size: int) -> float:
	return font.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, size).x


## Draws one line starting at left_x, with its capital height centred on
## center_y (gap above the caps = gap below the baseline). Returns the width.
func draw_text_left(ci: CanvasItem, font: Font, text: String, left_x: float,
		center_y: float, size: int, color: Color, outline: int = 0,
		outline_color: Color = IRON_950) -> float:
	var pos := Vector2(left_x, center_y + cap_height(font, size) * 0.5).round()
	if outline > 0:
		ci.draw_string_outline(font, pos, text, HORIZONTAL_ALIGNMENT_LEFT, -1,
				size, outline, outline_color)
	ci.draw_string(font, pos, text, HORIZONTAL_ALIGNMENT_LEFT, -1, size, color)
	return text_width(font, text, size)


func draw_text_centered(ci: CanvasItem, font: Font, text: String,
		center: Vector2, size: int, color: Color, outline: int = 0,
		outline_color: Color = IRON_950) -> void:
	var w := text_width(font, text, size)
	draw_text_left(ci, font, text, center.x - w * 0.5, center.y, size, color,
			outline, outline_color)


func flat(bg: Color, radius: int, border: int = 0,
		border_color: Color = IRON_600, pad_h: int = 0, pad_v: int = 0) -> StyleBoxFlat:
	var sb := StyleBoxFlat.new()
	sb.bg_color = bg
	sb.set_corner_radius_all(radius)
	sb.set_border_width_all(border)
	sb.border_color = border_color
	sb.content_margin_left = pad_h
	sb.content_margin_right = pad_h
	sb.content_margin_top = pad_v
	sb.content_margin_bottom = pad_v
	sb.anti_aliasing = true
	return sb


## The dialog frame: a heavy iron plate with one shadow level, lit from above.
func panel_box() -> StyleBoxFlat:
	var sb := flat(IRON_800, R_XL, 4, IRON_500, S16, S16)
	sb.shadow_color = SHADOW
	sb.shadow_size = S24
	sb.shadow_offset = Vector2(0, S12)
	return sb


func make_label(text: String, size: int, color: Color, display: bool = false,
		wrap: bool = false) -> Label:
	var l := Label.new()
	l.text = text
	l.add_theme_font_override("font", font_display if display else font_body)
	l.add_theme_font_size_override("font_size", size)
	l.add_theme_color_override("font_color", color)
	l.mouse_filter = Control.MOUSE_FILTER_IGNORE
	if wrap:
		# Overflow policy for prose: wrap. Extra leading brings multi-line
		# text to about 1.5 and keeps stacked marks (Vietnamese) unclipped.
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		l.add_theme_constant_override("line_spacing", int(size * 0.28))
	return l


## Zero-padded MM:SS. Past 99:59 the display holds at 99:59.
func fmt_time(seconds: int) -> String:
	var s: int = clampi(seconds, 0, 5999)
	return "%02d:%02d" % [s / 60, s % 60]


const COIN_CAP := 99999

## Balance display. Past the cap it reads "99999+" (rounded down, never up).
func fmt_coins(v: int) -> String:
	if v > COIN_CAP:
		return "%d+" % COIN_CAP
	return str(maxi(v, 0))
