# Abstract Factory Design Pattern

## 1. Definition

The **Abstract Factory Pattern** is a creational design pattern that provides an interface for creating families of related objects without specifying their concrete classes.

It allows the client to create related objects while remaining independent of their concrete implementations.

## 2. Problem Statement

Imagine we are developing a cross-platform GUI application that supports Windows and macOS.

Each operating system has its own UI components:

- Windows Button
- Windows Checkbox
- macOS Button
- macOS Checkbox

The application must ensure that components from different operating systems are not mixed.

For example:

- Windows Button + Windows Checkbox → Correct
- macOS Button + macOS Checkbox → Correct
- Windows Button + macOS Checkbox → Incorrect

Without Abstract Factory, the client might directly instantiate concrete classes and contain platform-specific conditions throughout the application.

This creates tight coupling and makes adding new platforms difficult.

## 3. Solution

Abstract Factory introduces a common factory interface responsible for creating a family of related products.

In our implementation:

| Component       | Responsibility             |
| --------------- | -------------------------- |
| Button          | Abstract product interface |
| Checkbox        | Abstract product interface |
| WindowsButton   | Concrete Windows button    |
| WindowsCheckbox | Concrete Windows checkbox  |
| MacButton       | Concrete macOS button      |
| MacCheckbox     | Concrete macOS checkbox    |
| GUIFactory      | Abstract factory interface |
| WindowsFactory  | Creates Windows products   |
| MacFactory      | Creates macOS products     |
| main.py         | Client code                |

The client communicates with `GUIFactory` rather than directly depending on concrete product classes.

## 4. UML Class Diagram

```mermaid
classDiagram
    class Button {
        <<abstract>>
        +render()
    }

    class Checkbox {
        <<abstract>>
        +render()
    }

    class WindowsButton {
        +render()
    }

    class MacButton {
        +render()
    }

    class WindowsCheckbox {
        +render()
    }

    class MacCheckbox {
        +render()
    }

    class GUIFactory {
        <<abstract>>
        +create_button() Button
        +create_checkbox() Checkbox
    }

    class WindowsFactory {
        +create_button() Button
        +create_checkbox() Checkbox
    }

    class MacFactory {
        +create_button() Button
        +create_checkbox() Checkbox
    }

    Button <|-- WindowsButton
    Button <|-- MacButton

    Checkbox <|-- WindowsCheckbox
    Checkbox <|-- MacCheckbox

    GUIFactory <|-- WindowsFactory
    GUIFactory <|-- MacFactory

    WindowsFactory ..> WindowsButton : creates
    WindowsFactory ..> WindowsCheckbox : creates

    MacFactory ..> MacButton : creates
    MacFactory ..> MacCheckbox : creates
```

## 5. Project Structure

```text
abstract-factory/
│
├── README.md
│
├── products/
│   ├── __init__.py
│   ├── button.py
│   ├── checkbox.py
│   ├── windows_button.py
│   ├── mac_button.py
│   ├── windows_checkbox.py
│   └── mac_checkbox.py
│
├── factories/
│   ├── __init__.py
│   ├── gui_factory.py
│   ├── windows_factory.py
│   └── mac_factory.py
│
└── main.py
```

## 6. Implementation Explanation

### Step 1: Define Abstract Products

`button.py` and `checkbox.py` define abstract product interfaces.

Both declare a `render()` method using Python's `ABC` and `@abstractmethod`.

Every concrete product must implement this method.

### Step 2: Implement Concrete Products

The following files implement the platform-specific products:

- `windows_button.py`
- `mac_button.py`
- `windows_checkbox.py`
- `mac_checkbox.py`

Each class inherits from its corresponding abstract product and implements `render()` with platform-specific behavior.

### Step 3: Define Abstract Factory

`gui_factory.py` defines the `GUIFactory` abstract class.

It declares two abstract factory methods:

- `create_button()`
- `create_checkbox()`

The return types are the abstract product interfaces, `Button` and `Checkbox`.

This ensures that concrete factories follow a common contract.

### Step 4: Implement Concrete Factories

`windows_factory.py` implements `WindowsFactory`, which creates:

- `WindowsButton`
- `WindowsCheckbox`

`mac_factory.py` implements `MacFactory`, which creates:

- `MacButton`
- `MacCheckbox`

Each factory is responsible for creating a consistent product family.

### Step 5: Client Code

`main.py` contains the `render_ui()` function.

It accepts a `GUIFactory` instead of depending on a specific concrete factory.

The client requests products through the abstract factory interface and invokes their common methods.

As a result, the client does not need to know which concrete product classes are being created.

## 7. Execution

Run the application from the `abstract-factory` directory:

```bash
python main.py
```

Expected output:

```text
Windows UI:
Rendering Windows Button
Rendering Windows Checkbox

macOS UI:
Rendering Mac Button
Rendering Mac Checkbox
```

## 8. Factory Method vs Abstract Factory

| Feature         | Factory Method                             | Abstract Factory                                |
| --------------- | ------------------------------------------ | ----------------------------------------------- |
| Purpose         | Creates a product through a factory method | Creates families of related products            |
| Product types   | Typically focuses on one product hierarchy | Works with multiple related product hierarchies |
| Factory methods | Usually one factory method per creator     | Multiple creation methods in one factory        |
| Main focus      | Delegating object creation to subclasses   | Ensuring related products are created together  |
| Example         | Notification Creator                       | Cross-platform GUI Factory                      |

**Remember:**

- Factory Method → Creates a product.
- Abstract Factory → Creates a family of related products.

## 9. SOLID Principles

### Open/Closed Principle (OCP)

The system is open for extension but closed for modification.

For example, adding Linux support requires new classes:

- LinuxButton
- LinuxCheckbox
- LinuxFactory

Existing client code (`render_ui()`) does not need modification.

### Dependency Inversion Principle (DIP)

The client depends on the abstract `GUIFactory` interface rather than concrete factories.

Similarly, factory methods return abstract product types rather than exposing concrete implementations.

## 10. Advantages

1. **Consistency:** Ensures related products belong to the same family.
2. **Loose Coupling:** Client code does not depend on concrete product implementations.
3. **Extensibility:** New product families can be introduced with new concrete factories.
4. **Centralized Creation:** Object creation logic stays inside factory classes.
5. **SOLID:** Supports OCP and DIP.

## 11. Disadvantages

1. **More Classes:** Each product family requires a concrete factory and concrete products.
2. **Complexity:** The design can be excessive for applications with only a few simple objects.
3. **Adding Product Types:** Introducing a new product type requires modifying the abstract factory and every concrete factory.

For example, adding a new `Dropdown` product requires adding `create_dropdown()` to `GUIFactory` and implementing it in all concrete factories.

## 12. Real-World Use Cases

- Cross-platform GUI applications.
- Database providers that create related connection, command, and transaction objects.
- Cloud provider integrations with related storage, compute, and networking clients.
- Payment systems with related payment, refund, and settlement components.
- Theme systems that create matching buttons, inputs, and dialogs.

## 13. Common Interview Questions

**Q1. What is Abstract Factory?**

It is a creational design pattern that provides an interface for creating families of related objects without specifying their concrete classes.

**Q2. What problem does Abstract Factory solve?**

It avoids tight coupling between client code and concrete products while ensuring related products are created together.

**Q3. What is the difference between Factory Method and Abstract Factory?**

Factory Method focuses on creating a product through a factory method, whereas Abstract Factory creates families of related products through multiple factory methods.

**Q4. What happens if a concrete factory does not implement all abstract methods?**

Python raises a `TypeError` when we try to instantiate it.

**Q5. How does Abstract Factory support OCP?**

We can introduce new product families by adding new concrete factories and products without modifying existing client code.

**Q6. What happens when we introduce a new product type?**

We must update the abstract factory interface and all concrete factories to implement the new creation method.

**Q7. Can Abstract Factory be implemented without ABC in Python?**

Yes. Python supports duck typing, but using ABC provides explicit contracts and enforces implementation of abstract methods.

**Q8. Why should factory methods return abstract product types?**

It keeps the client independent of concrete implementations and allows different concrete factories to return different implementations through the same interface.

## 14. Quick Revision

- Abstract Factory is a creational design pattern.
- It creates families of related objects.
- Abstract Products define common interfaces.
- Concrete Products implement those interfaces.
- Abstract Factory defines product creation methods.
- Concrete Factories create specific product families.
- Client code depends on abstract interfaces.
- Supports Open/Closed Principle and Dependency Inversion Principle.

**One-line interview answer:**

Abstract Factory provides an interface for creating families of related objects while keeping client code independent of their concrete implementations.
