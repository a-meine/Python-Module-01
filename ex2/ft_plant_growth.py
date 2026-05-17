#!/usr/bin/env python3

class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age_in_days: int,
        total_growth: float = 0
    ):
        self.name = name
        self.height = height
        self.age_in_days = age_in_days
        self.total_growth = total_growth

    def show(self) -> None:
        print(f"{self.name}:", end="")
        print(f" {self.age_in_days} days old", end="")
        print(f", {self.height:.2f}cm")

    def grow(self, daily_growth: float = 1,) -> None:
        self.height += daily_growth
        self.total_growth += daily_growth

    def age(self) -> None:
        self.age_in_days += 1


def ft_plant_growth() -> None:
    print("=== Garden Plant Growth ===")
    plant1 = Plant("sunflower", 100, 3)
    plant1.show()
    daily: float = 0.45
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        plant1.age()
        plant1.grow(daily_growth=daily)
        plant1.show()
    print(f"Total growth this week: {plant1.total_growth:.2f}")


if __name__ == "__main__":
    ft_plant_growth()
