#!/usr/bin/env python3


class Plant:
    class _Stats:
        def __init__(self) -> None:
            self.grow_calls = 0
            self.age_calls = 0
            self.show_calls = 0
            self.produce_shade_calls = 0   # specific to Tree child

    def __init__(self, name: str, height: float, age_days: int):
        self._stats = Plant._Stats()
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
        self._stats.show_calls += 1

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

    def set_height(self, user_input: int) -> None:
        if user_input >= 0:
            self._height = user_input
            print(f"Height updated: {self._height}")
        else:
            print(f"{self.name}: ❌ height can't be negative")
            print(f"{self.name}: Height update rejected\n")

    def grow(self, value: int = 1, factor: float = 1) -> None:
        for i in range(value):
            self._height += 1 * factor
        self._stats.grow_calls += 1

    def age(self, value: int = 1) -> None:
        for i in range(value):
            self._age_days += 1
        self._stats.age_calls += 1

    def display(self) -> None:
        print(f"[Statistics for {self.name}]")
        print(f"Stats: {self._stats.show_calls} show, ", end="")
        print(f"{self._stats.grow_calls} grow, ", end="")
        print(f"{self._stats.age_calls} age ")

    """ this also vlaid, however it is not mypy conform"""
    # def age_checker_too(value: int) -> bool:
    #     if (value > 356):
    #         return True
    #     else:
    #         return False

    @staticmethod
    def age_checker(value: int) -> bool:
        if (value > 356):
            return True
        else:
            return False

# the first argument could be anything,
# it does not have to be "cls", I chose another one for
# learinig puprose, however with flake8 --extend-select=N .
# it raises norm error

    @classmethod
    def anonymous(
        cls,
        name: str = "Unknown plant",
        age_days: int = 0,
        height: float = 0.0
    ) -> "Plant":
        print("=== Anonymous")
        return cls(
            name=name,
            age_days=age_days,
            height=height
        )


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
        print(f"{self._height}cm long and {self.trunk_diameter}cm wide.")
        self._stats.produce_shade_calls += 1

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")
        # self._stats.

    def grow(self, value: int = 1, factor: float = 2.5) -> None:
        super().grow(value=value, factor=factor)

    def display(self) -> None:
        super().display()
        print(f" {self._stats.produce_shade_calls} shade")


class Flower(Plant):
    def __init__(
        self, name: str,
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
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")

    def grow(self, value: int = 1, factor: float = 0.7) -> None:
        super().grow(value=value, factor=factor)


class Seed(Flower):
    def __init__(
        self, name: "str",
        height: float,
        age_days: int,
        bloomed: bool,
        color: str,
        seed_count: int = 0
    ):
        super().__init__(name, height, age_days, color=color, bloomed=bloomed)
        self.seed_count = seed_count

    def bloom(self) -> None:
        super().bloom()
        self.seed_count += 10

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seed_count}")


def ft_garden_analytics() -> None:
    print("=== Garden Plant Types ===")
    print("=== Check year-old")
    print(f"Is 50 more than a year -> {Plant.age_checker(50)}")
    print(f"Is 600 more than a year -> {Plant.age_checker(600)}")
    print("")
    flower1 = Flower("Pansy", 2, 10, "Red", False)
    print("=== Flower")
    flower1.show()
    flower1.display()
    print("[asking the pansy to grow and bloom]")
    flower1.bloom()
    flower1.grow(5)
    flower1.show()
    flower1.display()
    print("")
    tree1 = Tree("Oak", 300, 300, 33)
    print("=== Tree")
    tree1.show()
    tree1.display()
    print("[asking the oak to age and to produce shade]")
    tree1.produce_shade()
    tree1.age(100)
    tree1.show()
    tree1.display()
    print("")
    print("")
    seed1 = Seed("Sunflower", 0.01, 1, False, "red", 0)
    seed1.show()
    print("[make sunflower grow and bloom]")
    seed1.grow(5)
    seed1.bloom()
    seed1.show()
    seed1.display()
    print("")
    print("")
    anonymous_plant = Plant.anonymous("Patrially known", height=6)
    anonymous_plant.show()
    anonymous_plant.display()
    print("[asking the anonymous to grow]")
    anonymous_plant.grow()
    anonymous_plant.show()
    anonymous_plant.display()


if __name__ == "__main__":
    ft_garden_analytics()
