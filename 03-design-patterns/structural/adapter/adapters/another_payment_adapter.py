from interfaces.payment_processor import PaymentProcessor
from providers.another_payment_provider import AnotherPaymentProvider


class AnotherPaymentAdapter(PaymentProcessor):

    def __init__(self, provider: AnotherPaymentProvider):
        self.provider = provider

    def process_payment(self, amount: float):
        self.provider.execute_transaction(amount)