extends CanvasLayer
## Modal shop. Runs while the tree is paused (process_mode = Always in the scene).

signal closed

const IconDraw := preload("res://scripts/icon_draw.gd")

const UITheme := preload("res://scripts/ui_theme.gd")
@onready var _root: Control = %Root
@onready var _dim: ColorRect = %Dim
@onready var _panel: PanelContainer = %Panel
@onready var _coin_label: Label = %CoinLabel
@onready var _items: VBoxContainer = %Items
@onready var _close_button: Button = %CloseButton

var _rows: Dictionary = {}
var _fade: Tween


func _ready() -> void:
	_root.theme = UITheme.make()
	_build_rows()
	_close_button.pressed.connect(close)
	_dim.gui_input.connect(_on_dim_input)
	_panel.resized.connect(func() -> void: _panel.pivot_offset = _panel.size * 0.5)
	GameState.coins_changed.connect(func(_amount: int) -> void: _refresh())
	GameState.health_changed.connect(func(_c: int, _m: int) -> void: _refresh())
	GameState.upgrades_changed.connect(_refresh)


func open() -> void:
	_refresh()
	visible = true
	if _fade != null and _fade.is_valid():
		_fade.kill()
	_root.modulate.a = 0.0
	_panel.pivot_offset = _panel.size * 0.5
	_panel.scale = Vector2(0.9, 0.9)
	_fade = create_tween()
	_fade.set_parallel(true)
	_fade.tween_property(_root, "modulate:a", 1.0, 0.15)
	_fade.tween_property(_panel, "scale", Vector2.ONE, 0.2).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)


func close() -> void:
	if not visible:
		return
	visible = false
	closed.emit()


func _on_dim_input(event: InputEvent) -> void:
	# Tapping outside the panel dismisses the shop.
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		close()


func _build_rows() -> void:
	for item in GameState.SHOP_ITEMS:
		var id: String = item["id"]
		var row := PanelContainer.new()
		row.theme_type_variation = &"RowPanel"

		var hbox := HBoxContainer.new()
		hbox.add_theme_constant_override("separation", 16)
		row.add_child(hbox)

		var texts := VBoxContainer.new()
		texts.size_flags_horizontal = Control.SIZE_EXPAND_FILL
		texts.alignment = BoxContainer.ALIGNMENT_CENTER
		hbox.add_child(texts)

		var name_label := Label.new()
		texts.add_child(name_label)
		var desc_label := Label.new()
		desc_label.theme_type_variation = &"DimLabel"
		texts.add_child(desc_label)

		var buy := Button.new()
		buy.theme_type_variation = &"BuyButton"
		buy.custom_minimum_size = Vector2(176, 92)
		buy.size_flags_vertical = Control.SIZE_SHRINK_CENTER
		buy.focus_mode = Control.FOCUS_NONE
		buy.alignment = HORIZONTAL_ALIGNMENT_RIGHT
		buy.pressed.connect(_on_buy.bind(id))
		hbox.add_child(buy)

		var coin := IconDraw.new()
		coin.kind = "coin"
		coin.mouse_filter = Control.MOUSE_FILTER_IGNORE
		coin.position = Vector2(20, 25)
		coin.size = Vector2(36, 36)
		buy.add_child(coin)

		_items.add_child(row)
		_rows[id] = {"row": row, "name": name_label, "desc": desc_label, "buy": buy, "coin": coin}


func _refresh() -> void:
	if _rows.is_empty():
		return
	_coin_label.text = str(GameState.coins)
	for item in GameState.SHOP_ITEMS:
		var id: String = item["id"]
		var row: Dictionary = _rows[id]
		var name_label: Label = row["name"]
		var desc_label: Label = row["desc"]
		var buy: Button = row["buy"]
		var coin: Control = row["coin"]

		var title: String = item["name"]
		if item["levels"]:
			title += "  Lv %d" % (int(GameState.upgrade_levels.get(id, 0)) + 1)
		name_label.text = title

		var desc: String = item["desc"]
		if id == "blade":
			desc += "  (now %d)" % GameState.attack_damage
		elif id == "armor":
			desc += "  (now %d)" % GameState.max_health
		desc_label.text = desc

		var useful: bool = GameState.is_useful(id)
		coin.visible = useful
		buy.alignment = HORIZONTAL_ALIGNMENT_RIGHT if useful else HORIZONTAL_ALIGNMENT_CENTER
		buy.text = str(GameState.cost_of(id)) if useful else "FULL"
		buy.disabled = not GameState.can_buy(id)
		coin.modulate.a = 0.45 if buy.disabled else 1.0


func _on_buy(id: String) -> void:
	if not GameState.buy(id):
		return
	var row: Control = _rows[id]["row"]
	row.modulate = Color(1.6, 2.0, 1.6)
	var tw := create_tween()
	tw.tween_property(row, "modulate", Color.WHITE, 0.3)
