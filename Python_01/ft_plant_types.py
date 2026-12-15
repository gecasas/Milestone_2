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


class Flower(Plant):
    bloomed: bool
    bloomed = False
    color: str

    def __init__(self, name: str, height: float,
                 days: int, color: str) -> None:
        super().__init__(name, height, days)
        self.color = color

    def bloom(self) -> None:
        if self.bloomed is False:
            self.bloomed = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.bloomed is True:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")


class Tree(Plant):
    trunk_diameter: float

    def __init__(self, name: str, height: float,
                 days: int, diameter: float) -> None:
        super().__init__(name, height, days)
        self.trunk_diameter = diameter

    def produce_shade(self) -> None:
        print(f" Tree {self._name} now produces a shade"
              f"of {round(self._height, 1)}cm long"
              f"and {round(self.trunk_diameter, 1)}cm wide")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self.trunk_diameter, 1)}cm")


class Vegetable(Plant):
    harvest_season: str
    nutritional_value: int

    def __init__(self, name: str, height: float,
                 days: int, season: str, value: int) -> None:
        super().__init__(name, height, days)
        self.harvest_season = season
        self.nutritional_value = value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        self._height = self._height + 2.1

    def age(self) -> None:
        super().age()
        self.nutritional_value = self.nutritional_value + 1


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print("")
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("")
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        tomato.grow()
        tomato.age()
    tomato.show()


if __name__ == "__main__":
    main()
