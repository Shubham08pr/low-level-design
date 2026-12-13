from products.checkbox import Checkbox


class WindowsCheckbox(Checkbox):

    def render(self) -> None:
        print("Rendering Windows Checkbox")