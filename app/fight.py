from app.characters import Knight


def fight(knight1: Knight, knight2: Knight) -> dict[str, int]:
    knight1.prepare()
    knight2.prepare()

    damage_to_knight2 = max(0, knight1.power - knight2.protection)
    damage_to_knight1 = max(0, knight2.power - knight1.protection)

    knight1.hp = max(0, knight1.hp - damage_to_knight1)
    knight2.hp = max(0, knight2.hp - damage_to_knight2)

    return {
        knight1.name: knight1.hp,
        knight2.name: knight2.hp
    }
