#!/usr/bin/env python3

def ft_garden_intro() -> None:
    print("=== Welcome to My Garden ===")
    name: str = "Rose"
    height: int = 50
    age: int = 5
    print(f"Plant: {name:>10}")
    print(f"Height: {height:>7}cm")
    print(f"age: {age:>9} days")
    print("\n=== End of Program ===")


if __name__ == "__main__":
    ft_garden_intro()
