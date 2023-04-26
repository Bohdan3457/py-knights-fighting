from characters import Knight


def print_knight(knight: Knight) -> None:
    print(f"⚔️ {knight.name}")
    print(f"   HP: {knight.hp}")
    print(f"   Power: {knight.power}")
    print(f"   Protection: {knight.protection}")
    print("")


def print_battle_result(result: dict) -> None:

    print("=== Result ===")
    for name, hp in result.items():
        status = "☠️ lose" if hp == 0 else f"❤️ HP: {hp}"
        print(f"{name}: {status}")
    print("=====================")
