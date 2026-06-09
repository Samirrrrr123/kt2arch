"""Инкапсуляция: приватные поля и свойства (геттеры/сеттеры с валидацией)."""


class GameCharacter:
    def __init__(self, nickname: str, level: int = 1, health: int = 100) -> None:
        self.nickname = nickname
        self.level = level
        self.health = health

    @property
    def nickname(self) -> str:
        return self._nickname

    @nickname.setter
    def nickname(self, value: str) -> None:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Имя персонажа не может быть пустым.")
        self._nickname = cleaned

    @property
    def level(self) -> int:
        return self._level

    @level.setter
    def level(self, value: int) -> None:
        if value < 1 or value > 100:
            raise ValueError("Уровень должен быть от 1 до 100.")
        self._level = value

    @property
    def health(self) -> int:
        return self._health

    @health.setter
    def health(self, value: int) -> None:
        if value < 0 or value > 100:
            raise ValueError("Здоровье должно быть в диапазоне 0–100.")
        self._health = value

    def __str__(self) -> str:
        return (
            f"GameCharacter(name='{self.nickname}', "
            f"level={self.level}, health={self.health})"
        )
