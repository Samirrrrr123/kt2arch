"""Ассоциация и композиция: человек владеет двумя пушками."""

from __future__ import annotations


class Gun:
    """Пушка с собственным магазином (отдельный объект со своим состоянием)."""

    def __init__(self, label: str) -> None:
        self._label = label
        self.reload()

    @property
    def ammo_count(self) -> int:
        return self._ammo_count

    def fire(self) -> None:
        if self._ammo_count <= 0:
            print(f"{self._label}: щёлк — патроны закончились!")
            return
        self._ammo_count -= 1
        print(f"{self._label}: выстрел! Осталось патронов: {self._ammo_count}")

    def reload(self) -> None:
        self._ammo_count = 10
        print(f"{self._label}: перезарядка, 10 патронов в магазине.")


class ArmedPerson:
    """Человек с двумя пушками — композиция (пушки создаются вместе с человеком)."""

    def __init__(self, name: str) -> None:
        self._name = name
        self._gun_left = Gun("Левая пушка")
        self._gun_right = Gun("Правая пушка")

    def fire_both(self) -> None:
        print(f"{self._name} открывает огонь из обеих пушек:")
        self._gun_left.fire()
        self._gun_right.fire()
