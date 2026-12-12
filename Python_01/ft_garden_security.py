#!/usr/bin/env python3

class Plant:
    _name: str
    _height: float
    _days: int

    def __init__(self, name: str, height: float = 0.0, days: int = 0) -> None:
        self._name = name
        if height >= 0:
            self.set_height(height)
        else:
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0.0
        if days >= 0:
            self.set_age(days)
        else:
            print(f"{self._name}: Error, age can't be negative")
            self._days = 0

    def set_height(self, new: float) -> None:
        if new < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = new

    def get_height(self) -> float:
        return self._height

    def set_age(self, new: int) -> None:
        if new < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._days = new

    def get_age(self) -> int:
        return self._days

    def show(self) -> None:
        print(f"{self._name}: {round(self.get_height(), 1)}cm, "
              f"{self.get_age()} days old")

    def grow(self) -> None:
        self._height = self._height + 0.8

    def age(self) -> None:
        self._days = self._days + 1


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print("")
    rose.set_height(25.0)
    rose.set_age(30)
    print(f"Height updated: {round(rose.get_height())}cm")
    print(f"Age updated: {rose.get_age()} days")
    print("")
    rose.set_height(-25)
    rose.set_age(-30)
    print("")
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
