import copy


class GameCharacter:

    def __init__(self, name: str, health: int, strength: int, weapons: list[str]):
        self.name = name
        self.health = health
        self.strength = strength
        self.weapons = weapons

    def display(self):
        print(f"Name: {self.name}")
        print(f"Health: {self.health}")
        print(f"Strength: {self.strength}")
        print(f"Weapons: {self.weapons}")

    def clone(self):
        return copy.deepcopy(self)