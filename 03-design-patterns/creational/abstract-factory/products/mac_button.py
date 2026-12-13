from products.button import Button


class MacButton(Button):

    def render(self) -> None:
        print("Rendering Mac Button")