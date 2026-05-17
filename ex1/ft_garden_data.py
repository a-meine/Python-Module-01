#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age_in_days: int):
        self.name = name
        self.height = height
        self.age_in_days = age_in_days

    def show(self) -> None:
        print(f"{self.name}:", end="")
        print(f" {self.age_in_days} days old", end="")
        print(f", {self.height:.2f}cm")


def ft_garden_data() -> None:
    print("=== Garden Plant Registry ===")
    plant1 = Plant("sunflower", 100, 3)
    plant1.show()
    plant2 = Plant("Rose", 6, 10)
    plant2.show()
    plant3 = Plant("Carrot", 56, 10)
    plant3.show()


if __name__ == "__main__":
    ft_garden_data()
