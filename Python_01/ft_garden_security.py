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
            print ("Error, height can't be negative")
            self._height = 0
        if days >= 0:
            self.set_age(days)
        else:
            ("Error, age can't be negative")
            self._days = 0

    def set_height(self, new: float) -> None:
        if new < 0:
            print ("Error, height can't be negative")
            return
        self._height = new

    def get_height(self) -> float:
        return self._height
    
    def set_age(self, new: int) -> None:
        if new < 0:
            print ("Error, age can't be negative")
            return
        self._days = new

    def get_age(self) -> int:
        return self._days

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, {self._days} days old")

    def grow(self) -> None:
        self._height = self._height + 0.8

    def age(self) -> None:
        self._days = self._days + 1


def main() -> None:
    rose = Plant("Rose")
    print(f"{rose.get_age()} days, {rose.get_height()}cm")
    rose.set_age(20)
    rose.set_height(70.5)
    print(f"{rose.get_age()} days, {rose.get_height()}cm")


if __name__ == "__main__":
    main()