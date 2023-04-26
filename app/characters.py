
class Knight:
    def __init__(
            self, name: str,
            hp: int,
            power: int,
            armour: list,
            weapon: dict,
            potion: dict | None) -> None:
        self.name = name
        self.hp = hp
        self.power = power
        self.armour = armour
        self.weapon = weapon
        self.potion = potion
        self.protection = 0

    def prepare(self) -> None:
        for part in self.armour:
            self.protection += part["protection"]

        self.power += self.weapon["power"]

        if self.potion:
            effects = self.potion["effect"]
            self.hp += effects.get("hp", 0)
            self.power += effects.get("power", 0)
            self.protection += effects.get("protection", 0)
