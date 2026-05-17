#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_in_days: float):
        self.name = name
        self.height = height
        self.age_in_days = age_in_days

    def show(self) -> None:
        print(f"{self.name}", end="")
        print(f" {self.age_in_days} days old", end="")
        print(f", Height: {self.height:.2f}cm")

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.age_in_days += 0.3


def ft_plant_factory() -> None:
    plant_data = [
        ("Rose", 30.0, 1),
        ("Tulip", 25.5, 2),
        ("Oak", 250.0, 10),
        ("Lily", 40.2, 3),
        ("Pine", 300.0, 15),
    ]
    plants = []
    for name, height, age in plant_data:
        plant = Plant(name, height, age)
        plants.append(plant)

    for plant in plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    ft_plant_factory()
