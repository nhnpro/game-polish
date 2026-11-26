class_name ShopPopup
extends Modal
## The Forge: coins buy a heavier hammer head. One item, one primary action.

signal buy_requested

const DRAIN_TIME := 0.4

var buy_button: ForgeButton
var resume_button: ForgeButton

var _coin_num: FixedNumber
var _item_icon: IconView
var _level_label: Label
var _status_icon: IconView
var _status: Label
var _maxed_row: HBoxContainer
var _shown_coins: int = 0
var _count_tween: Tween


func _build() -> void:
	var head := add_header(tr("The Forge"))
	# The same currency, icon first, as on the HUD.
	var plate := PanelContainer.new()
	plate.add_theme_stylebox_override("panel", Pal.flat(Pal.IRON_900, Pal.R_L, 2, Pal.IRON_600, Pal.S12, Pal.S8))
	plate.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	var coin_row := HBoxContainer.new()
	coin_row.add_theme_constant_override("separation", Pal.S8)
	plate.add_child(coin_row)
	var coin := IconView.new()
	coin.icon_id = "coin"
	coin.icon_size = 44.0
	coin.color = Pal.BRASS_400
	coin_row.add_child(coin)
	_coin_num = FixedNumber.new()
	_coin_num.slot = "99999+"
	coin_row.add_child(_coin_num)
	head.add_child(plate)
	head.move_child(plate, 1)

	# The item. Grouped by spacing, not by another card.
	var item := HBoxContainer.new()
	item.add_theme_constant_override("separation", Pal.S16)
	_item_icon = IconView.new()
	_item_icon.icon_id = "hammer"
	_item_icon.icon_size = 72.0
	_item_icon.color = Pal.EMBER_300
	item.add_child(_item_icon)
	var col := VBoxContainer.new()
	col.add_theme_constant_override("separation", Pal.S4)
	col.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	col.add_child(Pal.make_label(tr("Heavier hammer head"), Pal.T_LABEL, Pal.TEXT, true, true))
	_level_label = Pal.make_label("", Pal.T_CAPTION, Pal.TEXT_MUTED)
	col.add_child(_level_label)
	item.add_child(col)
	body.add_child(item)

	# What the purchase does, why it is locked, or what just happened.
	# Two lines are reserved so the buttons below never jump.
	var status_row := HBoxContainer.new()
	status_row.add_theme_constant_override("separation", Pal.S12)
	status_row.custom_minimum_size = Vector2(0.0, 84.0)
	_status_icon = IconView.new()
	_status_icon.icon_size = 36.0
	status_row.add_child(_status_icon)
	_status = Pal.make_label("", Pal.T_CAPTION, Pal.TEXT_MUTED, false, true)
	_status.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	_status.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	status_row.add_child(_status)
	body.add_child(status_row)

	# The price is on the button itself, with the coin icon.
	buy_button = ForgeButton.make("Upgrade", "upgrade", ForgeButton.Level.PRIMARY)
	buy_button.activated.connect(_on_buy)
	buy_button.denied.connect(_on_denied)
	body.add_child(buy_button)

	_maxed_row = HBoxContainer.new()
	_maxed_row.alignment = BoxContainer.ALIGNMENT_CENTER
	_maxed_row.add_theme_constant_override("separation", Pal.S12)
	_maxed_row.custom_minimum_size = Vector2(0.0, Pal.BUTTON_H)
	var tick := IconView.new()
	tick.icon_id = "check"
	tick.icon_size = 36.0
	_maxed_row.add_child(tick)
	_maxed_row.add_child(Pal.make_label(tr("Fully forged"), Pal.T_LABEL, Pal.TEXT, true))
	_maxed_row.visible = false
	body.add_child(_maxed_row)

	# Extra space keeps the way out apart from the button that spends.
	var gap := Control.new()
	gap.custom_minimum_size = Vector2(0.0, Pal.S8)
	gap.mouse_filter = Control.MOUSE_FILTER_IGNORE
	body.add_child(gap)

	resume_button = ForgeButton.make("Back to the fight", "", ForgeButton.Level.SECONDARY)
	resume_button.activated.connect(close)
	body.add_child(resume_button)


## Shows the current offer. `bought` is true right after a purchase: the
## upgrade is already applied, and this plays its confirmation.
func refresh(coins: int, upgrade: int, max_upgrade: int, cost: int,
		damage_now: int, damage_next: int, bought: bool = false) -> void:
	var maxed := upgrade >= max_upgrade
	_level_label.text = tr("Level %d of %d") % [upgrade + 1, max_upgrade + 1]

	if bought and not Settings.reduced_motion:
		# The coins visibly drain from the counter in a fixed short time.
		if _count_tween != null and _count_tween.is_valid():
			_count_tween.kill()
		_count_tween = create_tween()
		_count_tween.tween_method(_set_shown, _shown_coins, coins, DRAIN_TIME).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
		_count_tween.tween_callback(_set_shown.bind(coins))
		_item_icon.play_pop(1.3)
	else:
		if _count_tween != null and _count_tween.is_valid():
			_count_tween.kill()
		_set_shown(coins)

	var had_focus := buy_button.has_focus()
	buy_button.visible = not maxed
	_maxed_row.visible = maxed
	if maxed:
		_status_icon.icon_id = "check"
		_status_icon.color = Pal.TEXT
		_status.text = tr("Forged. Each swing deals %d.") % damage_now if bought \
				else tr("Each swing deals %d.") % damage_now
	else:
		buy_button.price = cost
		var missing := cost - coins
		buy_button.locked = missing > 0
		if bought:
			_status_icon.icon_id = "check"
			_status_icon.color = Pal.TEXT
			_status.text = tr("Forged. Each swing now deals %d.") % damage_now
		elif missing > 0:
			# Says what is missing and where to get it.
			_status_icon.icon_id = "lock"
			_status_icon.color = Pal.BLOOD_300
			_status.text = tr_n("%d more coin needed. Fell golems to earn it.",
					"%d more coins needed. Fell golems to earn them.", missing) % missing
		else:
			_status_icon.icon_id = "upgrade"
			_status_icon.color = Pal.TEXT_MUTED
			_status.text = tr("Each swing will deal %d instead of %d.") % [damage_next, damage_now]

	# The list is rebuilt whenever the buy button comes or goes, and focus
	# moves to a defined neighbour instead of vanishing with it.
	set_focus_list([close_button, buy_button, resume_button], resume_button if maxed else buy_button)
	if maxed and had_focus:
		resume_button.grab_focus()


func _set_shown(v: float) -> void:
	_shown_coins = int(round(v))
	_coin_num.text = Pal.fmt_coins(_shown_coins)


func _on_buy() -> void:
	if is_open:
		buy_requested.emit()


func _on_denied() -> void:
	_status_icon.play_pop(1.4)
