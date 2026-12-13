from products.button import Button


class WindowsButton(Button):

    def render(self) -> None:
        print("Rendering Windows Button")