from factories.gui_factory import GUIFactory
from factories.windows_factory import WindowsFactory
from factories.mac_factory import MacFactory


def render_ui(factory: GUIFactory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()

    button.render()
    checkbox.render()


def main():
    print("Windows UI:")
    render_ui(WindowsFactory())

    print("\nmacOS UI:")
    render_ui(MacFactory())


if __name__ == "__main__":
    main()