#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        if (height >= 0):
            self._height = height
        else:
            print("❌ Invalid height, using defualt height: 10cm")
            self._height = 10
        if (age >= 0):
            self._age = age
        else:
            print("❌ Invalid age, using defualt age: 5 days")
            self._age = 5

    def show(self) -> None:
        print(f"{self.name}", end="")
        self.get_age()
        self.get_height()
        print("")

    def get_age(self) -> None:
        print(f"Age: {self._age} days old ", end="")

    def get_height(self) -> None:
        print(f"Height: {self._height:.2f}cm", end="")

    def set_age(self, user_input: int) -> None:
        if user_input >= 0:
            self._age = user_input
            print(f"Age updated:    {self._age}")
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


def ft_garden_security() -> None:
    print("=== Garden Security System ===")
    plant1 = Plant("Cactus", 1, 10)
    print("Plant created: ", end="")
    plant1.show()
    print("")
    # the next two line show the "privacy", no changes
    # plant1.age = 5
    # plant1.get_age()
    print("")
    # to force overwriting you can use the next line:
    # plant1._age = 5
    # plant1.get_age()
    plant1.set_age(13)
    plant1.set_height(9)
    print("")
    plant1.set_age(-2)
    print("")
    plant1.set_height(-3)
    print("current state: ", end="")
    plant1.get_age()
    plant1.get_height()
    print("")


if __name__ == "__main__":
    ft_garden_security()


"""

the project asks speciffically to use the "protected" (aka: _atriubute_name)
convention
and not the mangling (aka: __atribute_name)

"""

"""

The encapsulation could laso be done using @property and @name.setter
for seemly integration (I know it is a mouthful but it is simpler)
without @property: object.get_info() so this is clearly a method.
on the other hand whith it: object.info without () so it lokks normal
but it hides the control logic. This is useful in case of backward
compatibility
"""

"""

apparantly you ca just dynamically create a new atribute by:
object_name.new_atribute_name = some_value
and if the "new_atribute_name" is not already in the clas python then will
sreate a new one. this is also valid even if the difference is just one
underscore, explame:
self._original
if you set:
self.original, then is now a new created atribute

to catch this errors you should run mypy

"""
