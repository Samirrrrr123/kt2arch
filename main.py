from __future__ import annotations

from association import ArmedPerson
from character import GameCharacter
from combatant import Combatant, CombatantFactory
from duck_demo import run_duck_demo
from gear import MissileSystem, FieldBandage
from units import Airborne, NavySoldier, engage_combat


def demo_inheritance() -> None:
    print("=== Наследование и полиморфизм (units.py) ===")
    kirill = Airborne("Кирилл")
    ivan = NavySoldier("Иван")
    engage_combat(kirill)
    engage_combat(ivan)


def demo_association() -> None:
    print("=== Ассоциация и композиция (association.py) ===")
    person = ArmedPerson("Олег")
    person.fire_both()
    person.fire_both()
    print()


def demo_interfaces() -> None:
    print("=== Интерфейсы, композиция, агрегация (combatant.py, gear.py) ===")
    soldier = CombatantFactory.create_default()
    print("\nСолдат использует снаряжение:")
    soldier.fire_weapon()
    soldier.apply_medicine()
    soldier.run_scan()

    print("\nМеняем оружие на лету (агрегация):")
    soldier.equip_weapon(MissileSystem())
    soldier.equip_medicine(FieldBandage())
    soldier.fire_weapon()
    soldier.apply_medicine()
    print()


def demo_encapsulation() -> None:
    print("=== Инкапсуляция и аксессоры (character.py) ===")
    hero = GameCharacter("  Стрелок  ", level=3, health=80)
    print("Создан персонаж:", hero)

    hero.level = 15
    hero.health = 95
    print("После прокачки:", hero)

    print("Попытка задать неверный уровень (150)...")
    try:
        hero.level = 150
    except ValueError as err:
        print("Ожидаемая ошибка:", err)
    print()


def demo_duck_typing() -> None:
    print("=== Утиная типизация (duck_demo.py) ===")
    run_duck_demo()
    print()


def main() -> None:
    demo_inheritance()
    demo_association()
    demo_interfaces()
    demo_encapsulation()
    demo_duck_typing()


if __name__ == "__main__":
    main()
