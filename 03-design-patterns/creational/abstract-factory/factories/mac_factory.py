from factories.gui_factory import GUIFactory

from products.button import Button
from products.checkbox import Checkbox
from products.mac_button import MacButton
from products.mac_checkbox import MacCheckbox


class MacFactory(GUIFactory):

    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()