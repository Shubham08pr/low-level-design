# Adapter Design Pattern

## 1. Introduction

The **Adapter Design Pattern** is a structural design pattern that allows two incompatible interfaces to work together.

It acts as a bridge between an existing class and a client that expects a different interface.

### Intent

Convert the interface of an existing class into another interface that the client expects, allowing otherwise incompatible classes to collaborate.

---

## 2. Real-World Analogy

Imagine travelling to another country where electrical sockets have a different shape.

Your charger works with your home country's socket, but not with the foreign socket.

You use a travel adapter to connect them.

The adapter doesn't change your charger or the electrical socket. It translates the connection between them.

Similarly, in software, an Adapter translates one interface into another.

---

## 3. Problem Statement

Suppose our application expects every payment provider to expose:

```python
process_payment(amount)
```

However, third-party payment providers expose different methods:

| Provider               | Method                        |
| ---------------------- | ----------------------------- |
| ThirdPartyPayment      | `make_payment(value)`         |
| AnotherPaymentProvider | `execute_transaction(amount)` |

These interfaces are incompatible with what our application expects.

We could modify the existing providers, but they may be external libraries or third-party services that we cannot modify.

Instead, we introduce adapters.

Each adapter translates the expected interface into the interface supported by its provider.

---

## 4. Solution

We create a common interface called `PaymentProcessor`.

Each adapter implements this interface and communicates with its respective payment provider.

The client interacts only with `PaymentProcessor`, without knowing the implementation details of individual providers.

---

## 5. Components and Responsibilities

| Component        | Responsibility                                             |
| ---------------- | ---------------------------------------------------------- |
| Client           | Uses the common target interface                           |
| Target Interface | Defines the interface expected by the client               |
| Adaptee          | Existing class with an incompatible interface              |
| Adapter          | Converts the target interface into the adaptee's interface |

### Components in Our Implementation

**Client:** `main.py`

**Target Interface:** `PaymentProcessor`

**Adaptees:**

- `ThirdPartyPayment`
- `AnotherPaymentProvider`

**Adapters:**

- `PaymentAdapter`
- `AnotherPaymentAdapter`

---

## 6. Project Structure

```text
adapter/
│
├── README.md
│
├── interfaces/
│   ├── __init__.py
│   ├── payment_processor.py
│   └── payment_provider.py
│
├── providers/
│   ├── __init__.py
│   ├── third_party_payment.py
│   └── another_payment_provider.py
│
├── adapters/
│   ├── __init__.py
│   ├── payment_adapter.py
│   └── another_payment_adapter.py
│
└── main.py
```

---

## 7. UML Class Diagram

```mermaid
classDiagram

    class PaymentProcessor {
        <<abstract>>
        +process_payment(amount)
    }

    class PaymentProvider {
        <<Protocol>>
        +make_payment(value)
    }

    class ThirdPartyPayment {
        +make_payment(value)
    }

    class AnotherPaymentProvider {
        +execute_transaction(amount)
    }

    class PaymentAdapter {
        -provider: PaymentProvider
        +process_payment(amount)
    }

    class AnotherPaymentAdapter {
        -provider: AnotherPaymentProvider
        +process_payment(amount)
    }

    class Client {
        +main()
    }

    PaymentProcessor <|.. PaymentAdapter
    PaymentProcessor <|.. AnotherPaymentAdapter

    PaymentProvider ..> PaymentAdapter : type contract

    PaymentAdapter --> ThirdPartyPayment
    AnotherPaymentAdapter --> AnotherPaymentProvider

    Client --> PaymentProcessor : uses
    Client --> PaymentAdapter : creates
    Client --> AnotherPaymentAdapter : creates
```

---

## 8. Implementation Walkthrough

### Step 1: Define the Target Interface

File: `interfaces/payment_processor.py`

```python
from abc import ABC, abstractmethod


class PaymentProcessor(ABC):

    @abstractmethod
    def process_payment(self, amount: float):
        pass
```

This is the interface expected by the client.

Every adapter must implement `process_payment()`.

### Step 2: Create the First Provider

File: `providers/third_party_payment.py`

```python
class ThirdPartyPayment:

    def make_payment(self, value: float):
        print(f"Payment of ₹{value} processed through ThirdPartyPayment.")
```

This is the existing third-party provider.

It exposes `make_payment()` instead of `process_payment()`.

### Step 3: Define a Provider Protocol

File: `interfaces/payment_provider.py`

```python
from typing import Protocol


class PaymentProvider(Protocol):

    def make_payment(self, value: float):
        ...
```

The Protocol defines the expected behaviour of the provider.

Python supports structural typing, meaning a class does not need to explicitly inherit from this Protocol to satisfy its contract.

### Step 4: Create the First Adapter

File: `adapters/payment_adapter.py`

```python
from interfaces.payment_processor import PaymentProcessor
from interfaces.payment_provider import PaymentProvider


class PaymentAdapter(PaymentProcessor):

    def __init__(self, provider: PaymentProvider):
        self.provider = provider

    def process_payment(self, amount: float):
        self.provider.make_payment(amount)
```

The adapter implements the target interface.

It receives the provider through its constructor and translates:

`process_payment(amount)` → `make_payment(amount)`

### Step 5: Create the Second Provider

File: `providers/another_payment_provider.py`

```python
class AnotherPaymentProvider:

    def execute_transaction(self, amount: float):
        print(f"Transaction of ₹{amount} completed.")
```

This provider exposes a completely different method.

### Step 6: Create the Second Adapter

File: `adapters/another_payment_adapter.py`

```python
from interfaces.payment_processor import PaymentProcessor
from providers.another_payment_provider import AnotherPaymentProvider


class AnotherPaymentAdapter(PaymentProcessor):

    def __init__(self, provider: AnotherPaymentProvider):
        self.provider = provider

    def process_payment(self, amount: float):
        self.provider.execute_transaction(amount)
```

This adapter translates:

`process_payment(amount)` → `execute_transaction(amount)`

Both adapters implement the same target interface.

### Step 7: Client Implementation

File: `main.py`

```python
from adapters.payment_adapter import PaymentAdapter
from adapters.another_payment_adapter import AnotherPaymentAdapter

from providers.third_party_payment import ThirdPartyPayment
from providers.another_payment_provider import AnotherPaymentProvider

from interfaces.payment_processor import PaymentProcessor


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
```

The client works with the common `PaymentProcessor` interface.

It doesn't need to know which method the underlying provider exposes.

---

## 9. Important Concepts Demonstrated

### A. Dependency Injection

Instead of creating the provider inside the adapter:

```python
self.provider = ThirdPartyPayment()
```

We inject it through the constructor:

```python
def __init__(self, provider: PaymentProvider):
    self.provider = provider
```

This is called Constructor Dependency Injection.

It reduces coupling between the adapter and provider creation.

### B. Protocol and Structural Typing

Python's `Protocol` defines a contract based on behaviour rather than inheritance.

An object can satisfy a Protocol if it provides the required methods.

Protocol primarily supports static type checking; it does not automatically enforce the contract at runtime.

### C. Polymorphism

Both adapters implement `PaymentProcessor`.

Therefore, we can store them in a common list:

```python
payment_processors: list[PaymentProcessor] = [
    payment1,
    payment2
]
```

And process them uniformly:

```python
for processor in payment_processors:
    processor.process_payment(500)
```

The client doesn't need to know which concrete adapter is being used.

### D. Open/Closed Principle

The Adapter pattern supports the Open/Closed Principle.

- Open for extension: We can introduce new adapters for additional providers.
- Closed for modification: Existing adapters and the client-facing interface do not need to change when adding another provider.

---

## 10. Advantages

1. Allows incompatible interfaces to work together.
2. Integrates third-party libraries without modifying their source code.
3. Separates client logic from provider-specific implementation details.
4. Supports extensibility through new adapters.
5. Encourages loose coupling.
6. Can be combined with Dependency Injection and polymorphism.

## 11. Disadvantages

1. Introduces additional classes and complexity.
2. Too many adapters can make the codebase harder to navigate.
3. May introduce an additional layer of method delegation.
4. Poorly designed adapters can become tightly coupled to specific providers.

---

## 12. Adapter vs Facade

| Adapter                                        | Facade                                                                      |
| ---------------------------------------------- | --------------------------------------------------------------------------- |
| Makes incompatible interfaces compatible       | Simplifies access to a complex subsystem                                    |
| Focuses on interface conversion                | Focuses on reducing complexity                                              |
| Wraps an existing object                       | Provides a simplified interface to subsystem components                     |
| Example: Integrating a third-party payment API | Example: A single service coordinating payment, inventory and notifications |

**Remember:**

- Adapter = Compatibility.
- Facade = Simplicity.

---

## 13. Real-World Use Cases

1. Integrating third-party payment gateways.
2. Connecting legacy systems with modern applications.
3. Integrating external APIs with different request formats.
4. Working with different database or storage interfaces.
5. Integrating third-party SDKs into an existing application.

---

## 14. Interview Questions

**Q1. What is the Adapter Design Pattern?**

It is a structural design pattern that allows incompatible interfaces to work together by converting one interface into another expected by the client.

**Q2. What problem does the Adapter pattern solve?**

It solves interface incompatibility between existing classes and clients.

**Q3. What are the main components of the Adapter pattern?**

Client, Target Interface, Adaptee and Adapter.

**Q4. Can we integrate multiple third-party providers using Adapter?**

Yes. We can create separate adapters for each provider while implementing the same target interface.

**Q5. What is the difference between Adapter and Facade?**

Adapter converts incompatible interfaces, whereas Facade simplifies access to a complex subsystem.

**Q6. How does Adapter support the Open/Closed Principle?**

We can add new adapters for new providers without modifying existing adapters or the client-facing interface.

**Q7. Can Adapter use Dependency Injection?**

Yes. The provider can be injected into the adapter through its constructor.

**Q8. What is the difference between Object Adapter and Class Adapter?**

- Object Adapter uses composition to wrap an existing object.
- Class Adapter uses inheritance to adapt an existing class.

Our implementation uses an Object Adapter.

---

## 15. Quick Revision

| Concept              | Remember                                  |
| -------------------- | ----------------------------------------- |
| Pattern Category     | Structural                                |
| Primary Purpose      | Interface compatibility                   |
| Main Components      | Client, Target, Adaptee, Adapter          |
| Common Technique     | Composition                               |
| Dependency Injection | Provider passed through constructor       |
| Protocol             | Defines expected provider behaviour       |
| Polymorphism         | Different adapters, same target interface |
| Design Principle     | Open/Closed Principle                     |

### One-Line Summary

**Adapter Pattern converts an existing incompatible interface into the interface expected by the client without modifying the existing provider.**
