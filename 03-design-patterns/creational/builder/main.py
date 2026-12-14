from builders.computer_builder import ComputerBuilder
from builders.gaming_computer_director import GamingComputerDirector


def main():

    builder = ComputerBuilder()

    director = GamingComputerDirector(builder)

    computer = director.build_computer()

    computer.display_configuration()


if __name__ == "__main__":
    main()