import random
from typing import List
from game.monster import Monster, create_monsters


class Location:
    def __init__(self, name: str, description: str, monsters: List[Monster], encounter_chance: float=0.4):
        self.name = name
        self.description = description
        self.monsters = monsters
        self.encounter_chance = encounter_chance

    @classmethod
    def create_world(cls):
        monsters = create_monsters()
        forest = Location("Лес", "Тёмный лес, повсюду тени и шорохи.", monsters=[monsters[1], monsters[2]],
                          encounter_chance=0.5)
        dungeon = Location("Подземелье", "Влажные коридоры и запах крови.", monsters=[monsters[0], monsters[1]],
                           encounter_chance=0.6)
        town = Location("Город", "Кропотливые улицы, лавки и дома. Здесь редко нападают.", monsters=[],
                        encounter_chance=0.05)
        return [forest, dungeon, town]

    def maybe_encounter(self, monster):
        if random.random() <= self.encounter_chance:
            m = random.choice(self.monsters)

            lvl_hp = int(m.max_hp * (1 + monster.level * 0.25))
            lvl_dmg = int(m.dmg * (1 + monster.level * 0.15))

            clone = Monster(
                m.name,
                m.level,
                lvl_hp,
                lvl_dmg,
                m.hit_chance,
                m.crit_chance,
                m.loot,
                m.abilities,
                m.description
            )
            return clone
        return None