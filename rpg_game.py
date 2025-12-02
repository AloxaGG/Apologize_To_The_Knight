from game.player import create_player_by_class, Player
from game.world import create_world
from game.battle import battle


def new_game():
    name = input("Введите имя персонажа: ").strip() or "Герой"
    print("Выберите класс: 1) Воин  2) Маг  3) Лучник")

    choice = input("Класс (1/2/3): ").strip()
    clazz_map = {"1": "Warrior", "2": "Mage", "3": "Archer"}
    clazz = clazz_map.get(choice)

    player = create_player_by_class(name, clazz)
    print(f"Создан персонаж {player.name} — {player.clazz}.")

    game_loop(player)


def game_loop(player: Player):
    world = create_world()
    loc_index = 0

    while True:
        loc = world[loc_index % len(world)]
        print(f"\nВы находитесь: {loc.name} — {loc.description}")

        print("Действия:")
        print("1) Идти дальше")
        print("2) Осмотреться")
        print("3) Инвентарь")
        print("4) Статус")
        print("5) Выход")

        choice = input("Выбор: ").strip()

        if choice == "1":
            monster = loc.maybe_encounter(player)
            if monster:
                alive = battle(player, monster)
                if not alive:
                    print("Вы погибли. Игра окончена.")
                    return
            else:
                print("Вы прошли без происшествий.")

            loc_index += 1

        elif choice == "2":
            print("Вы осматриваетесь вокруг... (в будущем можно добавить интерактив)")

        elif choice == "3":
            player.use_item()

        elif choice == "4":
            print(f"\nВаши HP: {player.hp}/{player.max_hp} | {player.resource_name}: {player.resource}/{player.max_resource}")

        elif choice == "5":
            print("Выход из игры...")
            return

        else:
            print("Неизвестная команда.")


def main_menu():
    print("=== Добро пожаловать в RPG ===")
    print("1) Новая игра")
    print("2) Выход")

    choice = input("Выбор: ").strip()
    if choice == "1":
        new_game()
    else:
        print("Выход...")


if __name__ == "__main__":
    main_menu()
