# Builder Design Pattern

## 1. Definition

The **Builder Pattern** is a creational design pattern that separates the construction of a complex object from its representation.

It allows us to construct objects step by step, providing better control over object creation.

## 2. Problem Statement

Imagine developing an application that creates different computer configurations.

For example:

**Gaming Computer**

- CPU: Intel i9
- RAM: 32 GB
- Storage: 1 TB SSD
- GPU: NVIDIA RTX

**Office Computer**

- CPU: Intel i5
- RAM: 8 GB
- Storage: 256 GB SSD
- GPU: None

As the number of configuration options increases, constructors become difficult to manage.

Common problems include:

1. Too many constructor parameters.
2. Difficult-to-read object creation.
3. Complicated management of optional parameters.
4. Construction logic becoming difficult to maintain.
5. Difficulty reusing predefined construction sequences.

Python keyword arguments improve readability but do not necessarily solve complex construction workflows.

## 3. Solution

Builder separates object construction from the final product.

Instead of passing every configuration directly through a constructor, the client configures the object step by step through a Builder.

In our implementation:

| Component              | Responsibility                                             |
| ---------------------- | ---------------------------------------------------------- |
| Computer               | Final product being constructed                            |
| ComputerBuilder        | Configures and constructs Computer                         |
| GamingComputerDirector | Defines a predefined gaming computer construction sequence |
| main.py                | Client code that initiates construction                    |

## 4. UML Class Diagram

```mermaid
classDiagram
    class Computer {
        +cpu
        +ram
        +storage
        +gpu
        +display_configuration()
    }

    class ComputerBuilder {
        -computer: Computer
        +set_cpu(cpu)
        +set_ram(ram)
        +set_storage(storage)
        +set_gpu(gpu)
        +build() Computer
    }

    class GamingComputerDirector {
        -builder: ComputerBuilder
        +build_computer() Computer
    }

    ComputerBuilder --> Computer : constructs
    GamingComputerDirector --> ComputerBuilder : uses
```

## 5. Project Structure

```text
builder/
│
├── README.md
│
├── products/
│   ├── __init__.py
│   └── computer.py
│
├── builders/
│   ├── __init__.py
│   ├── computer_builder.py
│   └── gaming_computer_director.py
│
└── main.py
```

## 6. Implementation Explanation

### Step 1: Product

`products/computer.py` defines the `Computer` class.

It represents the final object and contains attributes such as:

- CPU
- RAM
- Storage
- GPU

It also provides `display_configuration()` to display the completed configuration.

The attributes are initially assigned `None` because the Builder populates them during construction.

### Step 2: Concrete Builder

`builders/computer_builder.py` defines `ComputerBuilder`.

Its responsibilities include:

- Creating a Computer object.
- Configuring individual attributes.
- Returning itself from setter methods to support method chaining.
- Returning the completed Computer through `build()`.

Example of method chaining:

```python
builder.set_cpu("Intel i9").set_ram(32).set_storage("1TB SSD")
```

Returning `self` allows multiple configuration methods to be called in a single expression.

The `build()` method returns the configured Computer and creates a fresh Computer object for subsequent construction.

This reset behavior is an implementation choice, not a mandatory requirement of the Builder pattern.

### Step 3: Director

`builders/gaming_computer_director.py` defines `GamingComputerDirector`.

Its responsibility is to encapsulate a predefined construction sequence.

For example, it knows which CPU, RAM, storage and GPU should be configured for a gaming computer.

The Director receives a Builder through its constructor. This demonstrates Dependency Injection.

**Important:** Director is optional.

The client can directly call Builder methods when predefined construction sequences are unnecessary.

### Step 4: Client

`main.py` creates a Builder, passes it to the Director and requests the completed Computer.

The client receives the final Computer object and displays its configuration.

The client does not need to know the internal details of each construction step.

## 7. Execution

Run the application from the `builder` directory:

```bash
python main.py
```

Expected output:

```text
CPU: Intel i9
RAM: 32 GB
Storage: 1TB SSD
GPU: NVIDIA RTX
```

## 8. Builder vs Factory Method vs Abstract Factory

| Feature      | Factory Method         | Abstract Factory                  | Builder                                |
| ------------ | ---------------------- | --------------------------------- | -------------------------------------- |
| Type         | Creational             | Creational                        | Creational                             |
| Main purpose | Create a product       | Create related product families   | Construct complex objects step by step |
| Focus        | Which object to create | Which family of objects to create | How an object is constructed           |
| Construction | Factory method         | Multiple factory methods          | Multiple construction steps            |
| Example      | Notification creation  | Cross-platform GUI                | Computer configuration                 |

**Remember:**

- Factory Method → Which concrete product?
- Abstract Factory → Which related product family?
- Builder → How should the complex object be constructed?

## 9. Director in Builder Pattern

A Director is an optional component.

It defines predefined construction sequences using a Builder.

For example:

- GamingComputerDirector
- OfficeComputerDirector
- ServerComputerDirector

Without a Director, the client directly controls the sequence of Builder method calls.

With a Director, the client delegates that responsibility to the Director.

The Builder remains responsible for executing the construction steps.

## 10. Advantages

1. **Step-by-step Construction:** Complex objects can be constructed through individual steps.
2. **Readability:** Object creation becomes easier to understand.
3. **Optional Parameters:** Configuration options can be handled more conveniently.
4. **Reusability:** The same Builder can construct multiple objects.
5. **Separation of Concerns:** Construction logic is separated from the final product representation.
6. **Method Chaining:** Returning `self` enables fluent configuration.

## 11. Disadvantages

1. **More Classes:** Requires additional Builder classes.
2. **Complexity:** Can be excessive for simple objects.
3. **Maintenance:** Changes to product configuration may require changes to the Builder.
4. **Additional Abstraction:** Introduces more structure than a simple constructor.

## 12. Real-World Use Cases

- Computer configuration systems.
- Building complex API request objects.
- Generating PDF and Excel reports.
- Creating configuration objects with many optional parameters.
- Constructing complex JSON payloads.
- Creating database query objects.
- Building application deployment configurations.

## 13. Common Interview Questions

**Q1. What is the Builder Pattern?**

It is a creational design pattern that separates the construction of a complex object from its representation and allows step-by-step construction.

**Q2. Why do we use Builder instead of a constructor?**

Builder is useful when an object has many optional parameters, complex construction steps or predefined configuration sequences.

**Q3. What is a Director?**

A Director is an optional component that defines a predefined sequence of construction steps using a Builder.

**Q4. Is Director mandatory?**

No. The client can directly call Builder methods.

**Q5. Why does a Builder method return `self`?**

To support method chaining, allowing multiple configuration methods to be called in a single expression.

**Q6. What is the responsibility of the Builder?**

It performs the construction steps and returns the completed product.

**Q7. Can the same Builder create multiple objects?**

Yes. Depending on its lifecycle design, the Builder can reset its internal state after building an object and construct another one.

**Q8. What is the difference between Builder and Abstract Factory?**

Builder focuses on constructing a complex object step by step, whereas Abstract Factory focuses on creating families of related objects.

**Q9. Is Builder useful when using Python keyword arguments?**

Yes. Keyword arguments improve constructor readability, but Builder can encapsulate complex construction workflows, validation and predefined sequences.

## 14. Quick Revision

- Builder is a creational design pattern.
- Separates object construction from representation.
- Constructs complex objects step by step.
- Product represents the final object.
- Builder performs construction operations.
- Director defines predefined construction sequences.
- Director is optional.
- Returning `self` enables method chaining.
- A Builder can support multiple object constructions through an appropriate lifecycle design.

**One-line interview answer:**

Builder is a creational design pattern that separates complex object construction from its representation, allowing an object to be constructed step by step.
