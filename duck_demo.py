"""Утиная типизация: важны методы, а не класс объекта."""


class ImprovisedWeapon:
    """Не наследует IWeapon, но умеет fire() — для солдата это «оружие»."""

    def fire(self) -> None:
        print("Самодельное оружие: стреляет так же, как настоящая пушка.")


class AnyWeaponSoldier:
    def __init__(self, weapon: object) -> None:
        self._weapon = weapon

    def shoot(self) -> None:
        self._weapon.fire()


def run_duck_demo() -> None:
    soldier = AnyWeaponSoldier(ImprovisedWeapon())
    soldier.shoot()
