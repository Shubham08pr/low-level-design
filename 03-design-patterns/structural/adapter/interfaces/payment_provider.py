from typing import Protocol


class PaymentProvider(Protocol):

    def make_payment(self, value: float):
        ...