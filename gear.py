"""Интерфейсы (ABC) и принцип разделения интерфейсов (ISP)."""

from __future__ import annotations

from abc import ABC, abstractmethod


class IWeapon(ABC):
    @abstractmethod
    def fire(self) -> None:
        raise NotImplementedError


class PlasmaRifle(IWeapon):
    def fire(self) -> None:
        print("Плазменная винтовка: *бззз* — выстрел сгустком плазмы.")


class MissileSystem(IWeapon):
    def fire(self) -> None:
        print("Ракетный комплекс: пуск управляемой ракеты!")


class IMedicine(ABC):
    @abstractmethod
    def heal(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def bandaging(self) -> None:
        raise NotImplementedError


class Medkit(IMedicine):
    def heal(self) -> None:
        print("Медкомплект: вводим обезболивающее.")

    def bandaging(self) -> None:
        print("Медкомплект: накладываем стерильную повязку.")


class FieldBandage(IMedicine):
    def heal(self) -> None:
        print("Полевые бинты: останавливаем кровотечение.")

    def bandaging(self) -> None:
        print("Полевые бинты: фиксируем повязку.")


class IScanner(ABC):
    @abstractmethod
    def scan(self) -> None:
        raise NotImplementedError


class RadioRadar(IScanner):
    def scan(self) -> None:
        print("Радиолокатор: обнаруживаем цели на радаре.")


class OpticalLidar(IScanner):
    def scan(self) -> None:
        print("Оптический лидар: строим трёхмерную карту местности.")
