import random
from typing import List, Dict
from game.items import Weapon, Consumable


class Monster:
    def __init__(self, name: str, level: int, hp: int, dmg: int, hit_chance: int, crit_chance: int, loot: List[Dict]=None, abilities: List[Dict]=None, description: str = ""):
        self.name = name
        self.level = level
        self.max_hp = hp
        self.hp = hp
        self.dmg = dmg
        self.hit_chance = hit_chance
        self.crit_chance = crit_chance
        self.loot = loot or []
        self.abilities = abilities or []
        self.description = description

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount: int):
        self.hp = max(0, self.hp - amount)
        return amount

    def attack(self, target):
        roll = random.randint(1, 100)
        if roll > self.hit_chance:
            print(f"{self.name} промахнулся!")
            return 0, False, False
        crit = random.randint(1,100) <= self.crit_chance
        damage = self.dmg * (2 if crit else 1)
        target.take_damage(damage)
        print(f"{self.name} ударил {target.name} и нанес {damage} урона{' (КРИТ!)' if crit else ''}.")
        return damage, True, crit

    def use_ability(self, target):
        if not self.abilities:
            return False
        ability = self.abilities[0]
        name = ability.get("name", "Способность")
        if ability["type"] == "insta_kill":
            chance = ability.get("chance", 20)
            print(f"{self.name} пытается использовать {name}...")
            if random.randint(1,100) <= chance:
                print(f"{self.name} применил {name}! Это мгновенная смерть!")
                target.take_damage(target.hp)
                return True
            else:
                print(f"{name} провалился.")
                return False
        elif ability["type"] == "multi_hit":
            hits = ability.get("hits", 3)
            dmg_each = max(1, self.dmg // 2)
            print(f"{self.name} использует {name} и пытается нанести {hits} ударов по {target.name}.")
            for i in range(hits):
                if random.randint(1,100) <= ability.get("hit_chance", 50):
                    crit = random.randint(1,100) <= self.crit_chance
                    dmg = dmg_each * (2 if crit else 1)
                    target.take_damage(dmg)
                    print(f"  удар {i+1}: {dmg} урона{' (КРИТ)' if crit else ''}.")
            return True
        return False

    def drop_loot(self):
        dropped = []
        for entry in self.loot:
            item = entry["item"]
            chance = entry.get("chance", 0.5)
            if random.random() <= chance:
                dropped.append(item)
        return dropped

def sample_items():
    sword = Weapon("Обречённый меч", dmg=30, hit_bonus=0, crit_bonus=5)
    staff = Weapon("Потрёпанный посох", dmg=22, hit_bonus=0, crit_bonus=3)
    bow = Weapon("Старый лук", dmg=18, hit_bonus=0, crit_bonus=10)
    hp_potion = Consumable("Зелье HP", "hp", 50)
    mana_potion = Consumable("Зелье маны", "resource", 50)
    return {"sword": sword, "staff": staff, "bow": bow, "hp": hp_potion, "mana": mana_potion}

def create_monsters():
    items = sample_items()
    ogre = Monster(
        name="Огр",
        level=3,
        hp=250,
        dmg=150,
        hit_chance=30,
        crit_chance=0,
        loot=[{"item": items["sword"], "chance": 0.2}, {"item": items["hp"], "chance": 0.5}],
        abilities=[{"name": "Сломать череп", "type": "insta_kill", "chance": 10}],
        description="Гора мышц с дубиной."
    )
    zombie = Monster(
        name="Зомби",
        level=1,
        hp=100,
        dmg=15,
        hit_chance=75,
        crit_chance=5,
        loot=[{"item": items["hp"], "chance": 0.6}],
        abilities=[{"name": "Ярость мертвеца", "type": "multi_hit", "hits": 3, "hit_chance": 40}],
        description="Разложившееся тело, двигающееся медленно."
    )
    lich = Monster(
        name="Лич",
        level=4,
        hp=100,
        dmg=5,
        hit_chance=100,
        crit_chance=0,
        loot=[{"item": items["staff"], "chance": 0.15}, {"item": items["mana"], "chance": 0.6}],
        abilities=[{"name": "Бессмертие", "type": "insta_kill", "chance": 1}],
        description="Скелет в одежде волшебника."
    )
    return [ogre, zombie, lich]