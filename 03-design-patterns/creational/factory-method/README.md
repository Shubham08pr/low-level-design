# Factory Method Design Pattern

**Category:** Creational Design Pattern  
**Difficulty:** Intermediate  
**Language:** Python

## 1. Definition

Factory Method is a creational design pattern that defines an interface for creating objects but allows subclasses to decide which concrete class to instantiate.

It separates object creation logic from the business logic that uses those objects.

**Core Idea:** Instead of directly creating objects using constructors, delegate object creation to a factory method.

---

## 2. Problem Statement

Consider a notification system that supports multiple notification channels:

- Email
- SMS
- WhatsApp

Initially, we might create objects using conditional statements.

```python
class NotificationService:
    def send_notification(self, notification_type, message):

        if notification_type == "email":
            notification = EmailNotification()

        elif notification_type == "sms":
            notification = SMSNotification()

        elif notification_type == "whatsapp":
            notification = WhatsAppNotification()

        notification.send(message)
```

### Problems

1. Object creation and business logic are tightly coupled.
2. Adding a new notification type requires modifying existing code.
3. The class becomes difficult to maintain as supported types increase.
4. Testing object creation independently becomes difficult.

We need a way to separate object creation from object usage.

---

## 3. Solution: Factory Method

Factory Method solves this problem by introducing a separate factory method responsible for creating objects.

Instead of directly creating notification objects, the application works with an abstract Notification interface.

Different concrete creators override the factory method to decide which notification object to instantiate.

### Main Components

| Component        | Responsibility                                            |
| ---------------- | --------------------------------------------------------- |
| Product          | Defines the common interface                              |
| Concrete Product | Implements the product interface                          |
| Creator          | Declares the factory method and contains business logic   |
| Concrete Creator | Overrides the factory method to create a specific product |

---

## 4. UML Class Diagram

```mermaid
classDiagram
    class Notification {
        <<abstract>>
        +send(message: str) void
    }

    class EmailNotification {
        +send(message: str) void
    }

    class SMSNotification {
        +send(message: str) void
    }

    class WhatsAppNotification {
        +send(message: str) void
    }

    class NotificationCreator {
        <<abstract>>
        +create_notification() Notification
        +notify(message: str) void
    }

    class EmailNotificationCreator {
        +create_notification() EmailNotification
    }

    class SMSNotificationCreator {
        +create_notification() SMSNotification
    }

    class WhatsAppNotificationCreator {
        +create_notification() WhatsAppNotification
    }

    Notification <|-- EmailNotification
    Notification <|-- SMSNotification
    Notification <|-- WhatsAppNotification

    NotificationCreator <|-- EmailNotificationCreator
    NotificationCreator <|-- SMSNotificationCreator
    NotificationCreator <|-- WhatsAppNotificationCreator

    EmailNotificationCreator ..> EmailNotification : creates
    SMSNotificationCreator ..> SMSNotification : creates
    WhatsAppNotificationCreator ..> WhatsAppNotification : creates

    NotificationCreator ..> Notification : returns
```

### Relationships

- Concrete Products inherit from `Notification`.
- Concrete Creators inherit from `NotificationCreator`.
- Each Concrete Creator instantiates its corresponding Concrete Product.
- `create_notification()` is the Factory Method.
- `notify()` contains common business logic and uses the abstract Product interface.

**Notation:**

- `<|--` represents inheritance.
- `..>` represents dependency.
- `<<abstract>>` identifies an abstract class.

## 5. Factory Method Workflow

1. Application selects a concrete creator.
2. Application calls the creator's business method.
3. The business method invokes the factory method.
4. The concrete creator creates the required product.
5. The business method uses the returned product.

The business logic does not need to know which concrete product was created.

---

## 6. Python Implementation

Refer to the Python files in this directory:

- `products/notification.py` – Abstract Product.
- `products/email_notification.py` – Email implementation.
- `products/sms_notification.py` – SMS implementation.
- `products/whatsapp_notification.py` – WhatsApp implementation.
- `creators/notification_creator.py` – Abstract Creator.
- `creators/email_creator.py` – Email Creator.
- `creators/sms_creator.py` – SMS Creator.
- `creators/whatsapp_creator.py` – WhatsApp Creator.
- `main.py` – Application entry point.

---

## 7. Example Usage

```python
email_creator = EmailNotificationCreator()
email_creator.notify("Hello!")

sms_creator = SMSNotificationCreator()
sms_creator.notify("Your OTP is 123456")

whatsapp_creator = WhatsAppNotificationCreator()
whatsapp_creator.notify("Your order has been shipped")
```

Output:

```text
Sending Email: Hello!
Sending SMS: Your OTP is 123456
Sending WhatsApp: Your order has been shipped
```

---

## 8. Advantages

1. Separates object creation from business logic.
2. Reduces coupling between the creator and concrete products.
3. Supports extension without modifying existing creator business logic.
4. Improves maintainability and testability.
5. Encourages programming against abstractions.

## 9. Disadvantages

1. Increases the number of classes.
2. Introduces additional abstraction.
3. Can be unnecessarily complex for simple object creation scenarios.
4. Requires additional concrete creator classes for new product types.

---

## 10. SOLID Principles

### Open/Closed Principle (OCP)

Software entities should be open for extension but closed for modification.

Example:

When adding Slack notifications, we create:

- SlackNotification
- SlackNotificationCreator

We don't need to modify the existing notification implementations or creator business logic.

### Dependency Inversion Principle (DIP)

High-level modules should depend on abstractions rather than concrete implementations.

Example:

NotificationCreator works with the Notification abstraction instead of depending directly on EmailNotification or SMSNotification.

---

## 11. Factory Method vs Simple Factory

| Simple Factory                              | Factory Method                                         |
| ------------------------------------------- | ------------------------------------------------------ |
| Usually uses conditional statements         | Uses inheritance and method overriding                 |
| A single factory selects the concrete class | Subclasses decide which concrete class to create       |
| Not a formal GoF design pattern             | Formal GoF creational design pattern                   |
| Simpler implementation                      | More extensible when creation varies across subclasses |

**Interview Tip:** A class containing a method that creates objects is not automatically an implementation of the Factory Method pattern. The defining feature is that subclasses override the factory method to determine which concrete product gets created.

---

## 12. Real-World Use Cases

| Application         | Concrete Products          |
| ------------------- | -------------------------- |
| Notification System | Email, SMS, WhatsApp       |
| Payment Processing  | UPI, Credit Card, PayPal   |
| File Processing     | PDF, CSV, Excel            |
| Cloud Storage       | AWS S3, Azure Blob         |
| Authentication      | Google OAuth, GitHub OAuth |

---

## 13. Common Interview Questions

**Q1. What is Factory Method?**

A creational design pattern that defines an interface for creating objects while allowing subclasses to decide which concrete object to instantiate.

**Q2. Why do we need Factory Method?**

To separate object creation from business logic and reduce coupling between the creator and concrete products.

**Q3. What is the difference between Creator and Concrete Creator?**

Creator declares the factory method and contains business logic. Concrete Creator overrides the factory method to instantiate a specific product.

**Q4. Can Factory Method be implemented without inheritance?**

The classic Factory Method pattern relies on subclassing and overriding. Other object-creation approaches can avoid inheritance, but they are not the classic GoF implementation.

**Q5. Which SOLID principles does Factory Method support?**

Primarily Open/Closed Principle and Dependency Inversion Principle.

**Q6. What is the difference between Factory Method and Abstract Factory?**

Factory Method creates an individual product through an overridable method. Abstract Factory provides an interface for creating families of related products.

**Q7. When should we avoid Factory Method?**

When object creation is simple, stable, and unlikely to vary, introducing multiple creator classes may add unnecessary complexity.

---

## 14. Quick Revision

Remember these five points:

1. Factory Method is a Creational Design Pattern.
2. It separates object creation from business logic.
3. It uses an abstract Creator and Concrete Creators.
4. Concrete Creators override the factory method.
5. It primarily supports OCP and DIP.

**One-line interview answer:**

Factory Method allows subclasses to decide which concrete object to instantiate while keeping object creation separate from the business logic that uses the object.
