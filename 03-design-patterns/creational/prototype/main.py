from prototypes.game_character import GameCharacter


def main():

    warrior_prototype = GameCharacter(
        name="Warrior",
        health=100,
        strength=80,
        weapons=["Sword", "Shield"]
    )

    warrior_prototype.display()

    warrior1 = warrior_prototype.clone()
    warrior2 = warrior_prototype.clone()

    warrior1.name = "Warrior 1"
    warrior2.name = "Warrior 2"

    warrior1.health = 80
    warrior2.health = 60

    warrior1.weapons.append("Bow")

    print("\nOriginal Prototype:")
    warrior_prototype.display()

    print("\nWarrior 1:")
    warrior1.display()

    print("\nWarrior 2:")
    warrior2.display()


if __name__ == "__main__":
    main()