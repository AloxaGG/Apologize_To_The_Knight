class Item:
    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description

    def to_dict(self):
        return {"type": "Item", "name": self.name, "description": self.description}

    @classmethod
    def from_dict(cls, d):
        return Item(d["name"], d.get("description", ""))

class Weapon(Item):
    def __init__(self, name: str, dmg: int, hit_bonus: int, crit_bonus: int, description: str = ""):
        super().__init__(name, description)
        self.dmg = dmg
        self.hit_bonus = hit_bonus
        self.crit_bonus = crit_bonus

    def to_dict(self):
        return {"type": "Weapon", "name": self.name, "dmg": self.dmg, "hit_bonus": self.hit_bonus, "crit_bonus": self.crit_bonus}

    @classmethod
    def from_dict(cls, d):
        return Weapon(d["name"], d["dmg"], d["hit_bonus"], d["crit_bonus"])


class Consumable(Item):
    def __init__(self, name: str, restore_type: str, amount: int, description: str = ""):
        super().__init__(name, description)
        self.restore_type = restore_type
        self.amount = amount

    def to_dict(self):
        return {"type": "Consumable", "name": self.name, "restore_type": self.restore_type, "amount": self.amount}

    @classmethod
    def from_dict(cls, d):
        return Consumable(d["name"], d["restore_type"], d["amount"])