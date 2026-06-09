"""Наследование, полиморфизм и абстрактный базовый класс."""

from __future__ import annotations

from abc import ABC, abstractmethod


class Fighter(ABC):
    """Базовый боец — общее поведение для всех типов солдат."""

    def __init__(self, name: str) -> None:
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    def run(self) -> None:
        print(f"{self._name} ускоряется и бежит на позицию.")

    @abstractmethod
    def attack(self) -> None:
        """Каждый подкласс реализует атаку по-своему (полиморфизм)."""


class Airborne(Fighter):
    """Десантник — бой в воздухе."""

    def attack(self) -> None:
        print(f"{self.name} [десантник] наносит удар с неба плутониевыми боеголовками.")


class NavySoldier(Fighter):
    """Морпех — бой на воде."""

    def attack(self) -> None:
        print(f"{self.name} [морпех] обстреливает цель плазменной пушкой с катера.")


def engage_combat(unit: Fighter) -> None:
    """Код «игры» не знает конкретный класс — только интерфейс Fighter."""
    print(f"--- Бой: {unit.name} ---")
    unit.run()
    unit.attack()
    print()
