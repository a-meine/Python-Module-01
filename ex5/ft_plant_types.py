#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_days: int):
        self.name = name
        if (height >= 0):
            self._height = height
        else:
            print("❌ Invalid height, using defualt height: 10cm")
            self._height = 10
        if (age_days >= 0):
            self._age_days = age_days
        else:
            print("❌ Invalid age, using defualt age: 5 days")

    def show(self) -> None:
        print(f"{self.name}: ", end="")
        self.get_height()
        print(", ", end="")
        self.get_age()
        print("")

    def get_age(self) -> None:
        print(f"{self._age_days} days old", end="")

    def get_height(self) -> None:
        print(f"{self._height:.2f}cm", end="")

    def set_age(self, user_input: int) -> None:
        if user_input >= 0:
            self._age_days = user_input
            print(f"Age updated:    {self._age_days}")
        else:
            print(f"{self.name}: ❌ age can't be negative")
            print(f"{self.name}: Age update rejected\n")

    def set_height(self, user_input: float) -> None:
        if user_input >= 0:
            self._height = user_input
            print(f"Height updated: {self._height}")
        else:
            print(f"{self.name}: ❌ height can't be negative")
            print(f"{self.name}: Height update rejected\n")

    def grow(self, value: int = 1, factor: float = 1) -> None:
        for i in range(value):
            self._height += 1 * factor

    def age(self, value: int = 1) -> None:
        for i in range(value):
            self._age_days += 1


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        color: str, bloomed: bool
    ) -> None:
        super().__init__(name, height, age_days)
        self.color = color
        self.bloomed = bloomed

    def bloom(self) -> None:
        if not (self.bloomed):
            self.bloomed = True
        # else:
            # print(f"{self.name} has not bloomed yet")

    def show(self) -> None:
        super().show()
        print(f" Color : {self.color}")
        if (self.bloomed):
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

    def grow(self, value: int = 1, factor: float = 0.7) -> None:
        super().grow(value=value, factor=factor)


class Tree(Plant):
    def __init__(
        self, name: str,
        height: float,
        age_days: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age_days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print("Tree Oak now produces a shade of ", end="")
        print(f"{self._height}cm long and {self._age_days}cm wide.")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}")

    def grow(
        self, value: int = 1, factor: float = 2.5
    ) -> None:
        super().grow(value=value, factor=factor)


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        harvest_season: str,
        nutritional_value: int
    ) -> None:
        super().__init__(name, height, age_days)
        self.nutritional_value = nutritional_value
        self.harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow(self, value: int = 1, factor: float = 0.7) -> None:
        super().grow(value=value, factor=factor)
        # self.increase_nv(value)

    # def increase_nv(self, value):
    #     for i in range(value):
    #         self.nutritional_value += 1


def ft_plant_types() -> None:
    print("=== Garden Plant Types ===")
    flower1 = Flower("Cactus", 2, 10, "Red", False)
    print("=== Flower")
    flower1.show()
    print("[asking the rose to bloom]")
    flower1.bloom()
    flower1.show()
    print("")
    tree1 = Tree("Oak", 2, 10, 150)
    print("=== Tree")
    tree1.show()
    print("[asking the oak to produce shade]")
    tree1.produce_shade()
    print("")
    vegetable1 = Vegetable("Potato", 2, 10, "May", 0)
    print("=== Vegetable")
    vegetable1.show()
    print("[make tomato grow and age for 15 days]")
    for i in range(15):
        vegetable1.grow()
        vegetable1.age()
        vegetable1.nutritional_value += 1
    vegetable1.show()


if __name__ == "__main__":
    ft_plant_types()
