from interfaces.payment_processor import PaymentProcessor
from interfaces.payment_provider import PaymentProvider


class PaymentAdapter(PaymentProcessor):

    def __init__(self, provider: PaymentProvider):
        self.provider = provider

    def process_payment(self, amount: float):
        self.provider.make_payment(amount)