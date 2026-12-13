from abc import ABC, abstractmethod

from products.button import Button
from products.checkbox import Checkbox


class GUIFactory(ABC):

    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass