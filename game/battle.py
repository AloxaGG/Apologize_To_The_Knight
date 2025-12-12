import random
from game.player import Entity
from game.monster import Monster

def battle(player: Entity, monster: Monster):
    print("\n--- БОЙ НАЧАЛСЯ ---")
    print(f"{monster.name} (уровень {monster.level}): {monster.description}")
    player.defending = False
    enemy_skip_next = False
    player_buffs = {"buff_next_attack": False, "buff_next_hit": False}
    while player.is_alive() and monster.is_alive():
        print(f"\nВаши HP: {player.hp}/{player.max_hp} | {player.resource_name}: {player.resource}/{player.max_resource}")
        print(f"{monster.name} HP: {monster.hp}/{monster.max_hp}")
        print("Действия: 1) Атаковать  2) Способность  3) Защититься  4) Пропустить")
        choice = input("Выберите действие: ")

        player.defending = False

        if choice == "1":
            dmg, hit, crit = player.attack(monster)

        elif choice == "2":
            res = player.use_ability(monster)
            if res == "enemy_skip":
                enemy_skip_next = True
            elif res == "buff_next_attack":
                player_buffs["buff_next_attack"] = True
            elif res == "buff_next_hit":
                player_buffs["buff_next_hit"] = True

        elif choice == "3":
            player.defending = True
            print("Вы защищаетесь.")

        elif choice == "4":
            print("Вы пропустили ход.")

        else:
            print("Неизвестная команда — ход пропущен.")

        if not monster.is_alive():
            print(f"{monster.name} повержен!")
            loot = monster.drop_loot()
            if loot:
                print("С монстра выпало:")
                for it in loot:
                    print(f" - {it.name}")
                    player.inventory.append(it)
            exp_gain = monster.level * 50
            player.gain_exp(exp_gain, player)
            break

        if enemy_skip_next:
            print(f"{monster.name} пропускает ход (испуг).")
            enemy_skip_next = False
        else:
            used = False
            if monster.abilities and random.random() < 0.2:
                used = monster.use_ability(player)
            if not used:
                monster.attack(player)

            if not player.is_alive():
                cprint("Вы были убиты... Конец игры.")
                return False

    return True