from factories.gui_factory import GUIFactory

from products.button import Button
from products.checkbox import Checkbox
from products.windows_button import WindowsButton
from products.windows_checkbox import WindowsCheckbox


class WindowsFactory(GUIFactory):

    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()