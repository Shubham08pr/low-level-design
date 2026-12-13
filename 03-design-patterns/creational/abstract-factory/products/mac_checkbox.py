from products.checkbox import Checkbox


class MacCheckbox(Checkbox):

    def render(self) -> None:
        print("Rendering Mac Checkbox")