from adapters.another_payment_adapter import AnotherPaymentAdapter
from adapters.payment_adapter import PaymentAdapter
from interfaces.payment_processor import PaymentProcessor
from providers.another_payment_provider import AnotherPaymentProvider
from providers.third_party_payment import ThirdPartyPayment


def main():

    # Create providers
    provider1 = ThirdPartyPayment()
    provider2 = AnotherPaymentProvider()

    # Inject providers into their respective adapters
    payment1 = PaymentAdapter(provider1)
    payment2 = AnotherPaymentAdapter(provider2)

    # Store both adapters using the common interface
    payment_processors: list[PaymentProcessor] = [
        payment1,
        payment2
    ]

    # Process payments without knowing concrete adapter classes
    for processor in payment_processors:
        processor.process_payment(500)


if __name__ == "__main__":
    main()