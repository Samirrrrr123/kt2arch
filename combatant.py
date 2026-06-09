"""Композиция, агрегация и работа через интерфейсы."""

from __future__ import annotations

from typing import Optional

from gear import IWeapon, IMedicine, IScanner, PlasmaRifle, Medkit, RadioRadar


class Combatant:
    """Солдат со слотами под сменное оборудование (агрегация)."""

    def __init__(self) -> None:
        self._weapon: Optional[IWeapon] = None
        self._medicine: Optional[IMedicine] = None
        self._scanner: Optional[IScanner] = None

    def equip_weapon(self, weapon: IWeapon) -> None:
        self._weapon = weapon
        print(f"Установлено оружие: {type(weapon).__name__}")

    def equip_medicine(self, medicine: IMedicine) -> None:
        self._medicine = medicine
        print(f"Установлена аптечка: {type(medicine).__name__}")

    def equip_scanner(self, scanner: IScanner) -> None:
        self._scanner = scanner
        print(f"Установлен сканер: {type(scanner).__name__}")

    def fire_weapon(self) -> None:
        if self._weapon is None:
            print("Слот оружия пуст.")
            return
        self._weapon.fire()

    def apply_medicine(self) -> None:
        if self._medicine is None:
            print("Слот медицины пуст.")
            return
        self._medicine.heal()
        self._medicine.bandaging()

    def run_scan(self) -> None:
        if self._scanner is None:
            print("Слот сканера пуст.")
            return
        self._scanner.scan()


class CombatantFactory:
    """Фабрика — собирает бойца с готовым набором снаряжения."""

    @staticmethod
    def create_default() -> Combatant:
        soldier = Combatant()
        soldier.equip_weapon(PlasmaRifle())
        soldier.equip_medicine(Medkit())
        soldier.equip_scanner(RadioRadar())
        return soldier
