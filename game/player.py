from typing import List
import random
from xml.dom.minidom import Entity

from game.items import Item, Consumable, Weapon


class Player:
    def __init__(self, name: str, clazz: str):
        self.name = name
        self.clazz = clazz
        self.level = 1
        self.exp = 0
        self.exp_to_next = 100
        self.inventory: List[Item] = []
        self.weapon: Weapon = None
        self.defending = False

        self.max_hp = 50
        self.hp = self.max_hp
        self.resource_name = "Resource"
        self.max_resource = 10
        self.resource = self.max_resource
        self.base_dmg = 5
        self.hit_chance = 80
        self.crit_chance = 10

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount: int):
        reduced = amount
        if self.defending:
            multiplier = self.defend_multiplier()
            reduced = max(0, int(amount * multiplier))
        self.hp = max(0, self.hp - reduced)
        return reduced

    def defend_multiplier(self):
        return 1.0

    def attack(self, target):
        hit_roll = random.randint(1,100)
        total_hit = self.hit_chance + (self.weapon.hit_bonus if self.weapon else 0)
        if hit_roll > total_hit:
            print(f"{self.name} промахнулся!")
            return 0, False, False
        crit = random.randint(1,100) <= (self.crit_chance + (self.weapon.crit_bonus if self.weapon else 0))
        dmg = (self.weapon.dmg if self.weapon else self.base_dmg)
        dmg = dmg * (2 if crit else 1)
        target.take_damage(dmg)
        print(f"{self.name} нанес {dmg} урона{ ' (КРИТ!)' if crit else ''}.")
        return dmg, True, crit

    def use_item(self):
        if not self.inventory:
            print("Инвентарь пуст.")
            return False
        print("Инвентарь:")
        for i, it in enumerate(self.inventory, 1):
            if isinstance(it, Consumable):
                print(f"{i}. {it.name} (+{it.amount} {('HP' if it.restore_type=='hp' else self.resource_name)})")
            else:
                print(f"{i}. {it.name}")
        choice = input("Выбери номер предмета для использования (или Enter чтобы отменить): ")
        if not choice.strip():
            return False
        try:
            idx = int(choice) - 1
            item = self.inventory[idx]
        except Exception:
            print("Неверный выбор.")
            return False
        if isinstance(item, Consumable):
            if item.restore_type == "hp":
                old = self.hp
                self.hp = min(self.max_hp, self.hp + item.amount)
                print(f"Восстановлено {self.hp - old} HP.")
            else:
                old = self.resource
                self.resource = min(self.max_resource, self.resource + item.amount)
                print(f"Восстановлено {self.resource - old} {self.resource_name}.")
            self.inventory.pop(idx)
            return True
        else:
            print("Этот предмет нельзя использовать прямо сейчас.")
            return False

    def gain_exp(self, amount, player):
        self.exp += amount
        print(f"Получено {amount} опыта.")
        while self.exp >= self.exp_to_next:
            self.exp -= self.exp_to_next
            self.level_up(player)

    def level_up(self, player):
        self.level += 1
        inc_hp = 10 + self.level * 2
        self.max_hp += inc_hp
        self.hp = self.max_hp
        self.max_resource += 5
        self.resource = self.max_resource
        print(f"Поздравляем! {self.name} достиг уровня {self.level}. HP +{inc_hp}, {player.resource_name} +5.")


    def create_player_by_class(name: str, clazz: str):
        if clazz == "Warrior":
            return Warrior(name)
        elif clazz == "Mage":
            return Mage(name)
        elif clazz == "Archer":
            return Archer(name)
        else:
            raise ValueError("Unknown class")


class Warrior(Player):
    def __init__(self, name):
        super().__init__(name, "Warrior")
        self.max_hp = 100
        self.hp = self.max_hp
        self.resource_name = "Ярость"
        self.max_resource = 50
        self.resource = self.max_resource
        self.base_dmg = 25
        self.hit_chance = 85
        self.crit_chance = 15
        self.weapon = Weapon("Меч", dmg=25, hit_bonus=0, crit_bonus=0)
        self.inventory = [Consumable("Малое зелье HP", "hp", 30)]

    def defend_multiplier(self):
        return 1/3

    def use_ability(self, target):
        print("Вы используете Боевой клич:")
        print("1) Увеличить урон на 50% в следующем ходе (стоит 10 ярости)")
        print("2) Пугнуть — враг пропускает ход (стоит 15 ярости)")
        choice = input("Выбор (1/2): ")
        if choice == "1":
            cost = 10
            if self.resource < cost:
                print("Недостаточно ярости.")
                return False
            self.resource -= cost
            self.weapon.dmg = int(self.weapon.dmg * 1.5)
            print("Ваш урон повышен на 50% для следующей атаки.")
            return "buff_next_attack"
        elif choice == "2":
            cost = 15
            if self.resource < cost:
                print("Недостаточно ярости.")
                return False
            self.resource -= cost
            print("Враг напуган и пропускает ход.")
            return "enemy_skip"
        else:
            print("Отмена.")
            return False

class Mage(Player):
    def __init__(self, name):
        super().__init__(name, "Mage")
        self.max_hp = 50
        self.hp = self.max_hp
        self.resource_name = "Мана"
        self.max_resource = 100
        self.resource = self.max_resource
        self.base_dmg = 20
        self.hit_chance = 75
        self.crit_chance = 15
        self.weapon = Weapon("Посох", dmg=20, hit_bonus=0, crit_bonus=0)
        self.inventory = [Consumable("Малое зелье HP", "hp", 25), Consumable("Малое зелье Маны", "resource", 30)]

    def defend_multiplier(self):
        return 0.25

    def use_ability(self, target):
        print("Вы используете способность Мага:")
        print("1) Огненный шар (наносит урон, стоит 20 маны)")
        print("2) Лечение (восстанавливает HP, стоит 25 маны)")
        choice = input("Выбор (1/2): ")
        if choice == "1":
            cost = 20
            if self.resource < cost:
                print("Недостаточно маны.")
                return False
            self.resource -= cost
            dmg = 40 + self.level * 5
            target.take_damage(dmg)
            print(f"Огненный шар нанес {dmg} урона.")
            return True
        elif choice == "2":
            cost = 25
            if self.resource < cost:
                print("Недостаточно маны.")
                return False
            self.resource -= cost
            heal = 35 + self.level * 3
            old = self.hp
            self.hp = min(self.max_hp, self.hp + heal)
            print(f"Вы исцелены на {self.hp - old} HP.")
            return True
        else:
            print("Отмена.")
            return False

class Archer(Player):
    def __init__(self, name):
        super().__init__(name, "Archer")
        self.max_hp = 75
        self.hp = self.max_hp
        self.resource_name = "Концентрация"
        self.max_resource = 40
        self.resource = self.max_resource
        self.base_dmg = 15
        self.hit_chance = 85
        self.crit_chance = 50
        self.weapon = Weapon("Лук", dmg=15, hit_bonus=0, crit_bonus=0)
        self.inventory = [Consumable("Малое зелье HP", "hp", 20)]

    def defend_multiplier(self):
        return 0.5

    def use_ability(self, target):
        print("Вы используете способность Лучника:")
        print("1) Меткий выстрел (увеличивает шанс попадания на 30% для следующей атаки, стоит 10 концентрации)")
        print("2) Выстрел в голову (моментальное убийство, стоит 30 концентрации, шанс успеха 30%)")
        choice = input("Выбор (1/2): ")
        if choice == "1":
            cost = 10
            if self.resource < cost:
                print("Недостаточно концентрации.")
                return False
            self.resource -= cost
            self.hit_chance += 30
            print("Шанс попадания увеличен для следующей атаки.")
            return "buff_next_hit"
        elif choice == "2":
            cost = 30
            if self.resource < cost:
                print("Недостаточно концентрации.")
                return False
            self.resource -= cost
            print("Попытка выстрела в голову...")
            if random.randint(1,100) <= 30:
                target.take_damage(target.hp)
                print("Моментальное убийство успешно!")
            else:
                print("Вы промахнулись при попытке убить.")
            return True
        else:
            print("Отмена.")
            return False

