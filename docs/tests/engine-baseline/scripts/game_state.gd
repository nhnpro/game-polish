extends Node
## Autoload: run-wide state (health, coins, timer, upgrades) and tuning numbers.
## UI listens to the signals; gameplay calls the methods.

signal health_changed(current: int, maximum: int)
signal coins_changed(amount: int)
signal time_changed(seconds_left: float)
signal kills_changed(kills: int, target: int)
signal level_changed(level: int)
signal upgrades_changed

const BASE_MAX_HEALTH := 100
const BASE_DAMAGE := 10
const DAMAGE_PER_BLADE := 5
const HEALTH_PER_ARMOR := 25
const POTION_HEAL := 40

## "growth" multiplies the price per owned level; 1.0 means a flat price.
const SHOP_ITEMS: Array[Dictionary] = [
	{"id": "blade", "name": "Sharpen Blade", "desc": "+5 attack damage", "base_cost": 20, "growth": 1.5, "levels": true},
	{"id": "armor", "name": "Tough Armor", "desc": "+25 max health", "base_cost": 25, "growth": 1.5, "levels": true},
	{"id": "potion", "name": "Health Potion", "desc": "Restore 40 health", "base_cost": 15, "growth": 1.0, "levels": false},
]

var level: int = 1
var coins: int = 0
var health: int = BASE_MAX_HEALTH
var kills: int = 0
var kills_target: int = 5
var time_left: float = 30.0
var time_total: float = 30.0
var upgrade_levels: Dictionary = {"blade": 0, "armor": 0}

var attack_damage: int:
	get:
		return BASE_DAMAGE + DAMAGE_PER_BLADE * int(upgrade_levels["blade"])

var max_health: int:
	get:
		return BASE_MAX_HEALTH + HEALTH_PER_ARMOR * int(upgrade_levels["armor"])


func reset_run() -> void:
	level = 1
	coins = 0
	upgrade_levels = {"blade": 0, "armor": 0}
	upgrades_changed.emit()
	coins_changed.emit(coins)


func start_level() -> void:
	kills = 0
	kills_target = mini(4 + level, 10)
	time_total = 30.0 + 3.0 * float(level - 1)
	time_left = time_total
	health = max_health
	level_changed.emit(level)
	kills_changed.emit(kills, kills_target)
	time_changed.emit(time_left)
	health_changed.emit(health, max_health)
	coins_changed.emit(coins)


func next_level() -> void:
	level += 1


func enemy_stats() -> Dictionary:
	return {
		"hp": 60 + 30 * (level - 1),
		"damage": 8 + 2 * (level - 1),
		"interval": maxf(1.1, 1.8 - 0.1 * float(level - 1)),
	}


func kill_reward() -> int:
	return 8 + 2 * level


func tick_time(delta: float) -> void:
	time_left = maxf(0.0, time_left - delta)
	time_changed.emit(time_left)


func add_coins(amount: int) -> void:
	coins = maxi(0, coins + amount)
	coins_changed.emit(coins)


func add_kill() -> void:
	kills += 1
	kills_changed.emit(kills, kills_target)


func damage_player(amount: int) -> void:
	health = clampi(health - amount, 0, max_health)
	health_changed.emit(health, max_health)


func heal_player(amount: int) -> void:
	health = clampi(health + amount, 0, max_health)
	health_changed.emit(health, max_health)


func find_item(id: String) -> Dictionary:
	for item in SHOP_ITEMS:
		if item["id"] == id:
			return item
	return {}


func cost_of(id: String) -> int:
	var item: Dictionary = find_item(id)
	if item.is_empty():
		return 0
	var owned: int = int(upgrade_levels.get(id, 0))
	return int(round(float(item["base_cost"]) * pow(float(item["growth"]), float(owned))))


func is_useful(id: String) -> bool:
	if id == "potion":
		return health < max_health
	return true


func can_buy(id: String) -> bool:
	return coins >= cost_of(id) and is_useful(id)


func buy(id: String) -> bool:
	if not can_buy(id):
		return false
	add_coins(-cost_of(id))
	match id:
		"blade":
			upgrade_levels["blade"] = int(upgrade_levels["blade"]) + 1
		"armor":
			upgrade_levels["armor"] = int(upgrade_levels["armor"]) + 1
			# Armor also grants the health it adds, so the bar does not look emptier.
			heal_player(HEALTH_PER_ARMOR)
		"potion":
			heal_player(POTION_HEAL)
	upgrades_changed.emit()
	return true


static func format_time(seconds: float) -> String:
	var total: int = int(ceil(maxf(seconds, 0.0)))
	return "%d:%02d" % [total / 60, total % 60]
