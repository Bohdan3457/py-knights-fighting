from characters import Knight
from fight import fight


def main() -> None:
    lancelot = Knight(
        name="Lancelot",
        hp=100,
        power=35,
        armour=[],
        weapon={"name": "Metal Sword", "power": 50},
        potion=None
    )
    mordred = Knight(
        name="Mordred",
        hp=90,
        power=30,
        armour=[
            {"part": "breastplate", "protection": 15},
            {"part": "boots", "protection": 10}
        ],
        weapon={"name": "Poisoned Sword", "power": 60},
        potion={
            "name": "Berserk",
            "effect": {"power": +15, "hp": -5, "protection": +10}
        }
    )

    result = fight(lancelot, mordred)
    print(result)


if __name__ == "__main__":
    main()
