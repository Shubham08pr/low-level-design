# Prototype Design Pattern

## 1. Definition

The **Prototype Design Pattern** is a creational design pattern that creates new objects by copying existing objects (prototypes) instead of constructing them from scratch.

It is useful when object creation involves expensive initialization or when multiple objects share a common initial configuration.

## 2. Problem Statement

Imagine developing a game where characters have properties such as:

- Name
- Health
- Strength
- Weapons
- Inventory

Creating every character from scratch can involve repetitive and expensive initialization.

If multiple characters share similar configurations, repeatedly constructing them is unnecessary.

We need a way to create new objects by copying an existing, configured object and then customizing the copies independently.

## 3. Solution

Prototype solves this problem by introducing a cloning mechanism.

1. Create and configure an initial object (prototype).
2. Clone the prototype whenever a new object is required.
3. Customize the cloned object independently.

In our implementation, `GameCharacter` acts as the prototype and exposes a `clone()` method using Python's `copy.deepcopy()`.

## 4. UML Class Diagram

```mermaid
classDiagram
    class GameCharacter {
        +str name
        +int health
        +int strength
        +list weapons
        +display()
        +clone()
    }

    class Client {
        +main()
    }

    Client --> GameCharacter : creates prototype
    Client --> GameCharacter : clones prototype
```

## 5. Project Structure

```text
prototype/
│
├── README.md
├── prototypes/
│   ├── __init__.py
│   └── game_character.py
│
└── main.py
```

## 6. Implementation Explanation

### `prototypes/game_character.py`

Contains the `GameCharacter` class.

Responsibilities:

- Initialize a character with its configuration.
- Store attributes such as name, health, strength, and weapons.
- Provide a `display()` method to display the character's configuration.
- Provide a `clone()` method to create an independent copy of the current character.

The cloning implementation is encapsulated inside the class using Python's `copy.deepcopy()`.

This prevents the client from needing to know the underlying copying mechanism.

### `main.py`

Acts as the client.

Responsibilities:

1. Create the original `warrior_prototype`.
2. Clone the prototype using its `clone()` method.
3. Customize each cloned character.
4. Display the original prototype and its clones.

The client interacts with the cloning interface without depending on the internal copying implementation.

## 7. Shallow Copy vs Deep Copy

Python provides two important copying mechanisms through the `copy` module.

### Shallow Copy — `copy.copy()`

Creates a new outer object but does not recursively copy nested objects.

Consequently, nested mutable objects can be shared between the original and the clone.

Example:

- Original character and cloned character are separate objects.
- Their weapons lists may point to the same list.
- Modifying the shared list affects both characters.

### Deep Copy — `copy.deepcopy()`

Creates a new object and recursively copies nested objects.

Consequently, nested mutable objects such as weapons lists are also copied.

Example:

- Original character and cloned character are separate objects.
- Their weapons lists are independent.
- Modifying the clone's weapons does not affect the original.

### Comparison

| Feature                           | Shallow Copy    | Deep Copy         |
| --------------------------------- | --------------- | ----------------- |
| New outer object                  | Yes             | Yes               |
| Nested objects copied recursively | No              | Yes               |
| Nested mutable objects shared     | Usually yes     | Usually no        |
| Copying cost                      | Generally lower | Generally higher  |
| Python method                     | `copy.copy()`   | `copy.deepcopy()` |

**Important:** Deep copying is not always appropriate. Some objects, such as database connections, loggers, and external resources, should not necessarily be duplicated.

For production applications, custom cloning logic may be necessary.

## 8. Participants

| Participant        | Responsibility                         |
| ------------------ | -------------------------------------- |
| Prototype          | Defines the cloning operation          |
| Concrete Prototype | Provides the actual object to clone    |
| Client             | Creates prototypes and requests clones |

In our implementation:

| Participant                    | Implementation  |
| ------------------------------ | --------------- |
| Prototype / Concrete Prototype | `GameCharacter` |
| Clone operation                | `clone()`       |
| Client                         | `main.py`       |

A separate abstract Prototype interface is not mandatory in Python for a simple implementation.

## 9. Advantages

- Avoids repeating expensive object initialization.
- Simplifies creation of objects with complex configurations.
- Allows objects to be created from existing templates.
- Hides copying implementation behind a cloning interface.
- Supports independent customization of cloned objects.

## 10. Disadvantages

- Deep copying can be expensive for large object graphs.
- Shallow copying can introduce shared-reference bugs.
- Objects containing external resources may require custom cloning logic.
- Complex object relationships can make cloning difficult to manage.

## 11. Real-World Use Cases

- Document editors that create documents from predefined templates.
- Games that create characters from configured prototypes.
- Applications that duplicate predefined configuration objects.
- UI systems that create components from existing templates.
- Systems that repeatedly create objects with similar initial states.

## 12. Comparison with Other Creational Patterns

| Pattern          | Main Responsibility                        | Example                          |
| ---------------- | ------------------------------------------ | -------------------------------- |
| Factory Method   | Decide which concrete object to create     | Email or SMS notification        |
| Abstract Factory | Create families of related objects         | Windows or Mac UI components     |
| Builder          | Construct complex objects step by step     | Gaming computer                  |
| Prototype        | Create objects by copying existing objects | Document templates               |
| Singleton        | Ensure only one instance exists            | Shared application configuration |

### Remember the key question

- Factory Method: Which object should I create?
- Abstract Factory: Which family of objects should I create?
- Builder: How should I construct this complex object?
- Prototype: Can I create this object by copying an existing object?
- Singleton: How can I ensure only one instance exists?

## 13. Interview Questions

**Q1. What is the Prototype Design Pattern?**

A: A creational pattern that creates new objects by cloning existing objects instead of constructing them from scratch.

**Q2. What is the difference between shallow copy and deep copy?**

A: Shallow copy creates a new outer object but shares references to nested objects. Deep copy recursively copies nested objects.

**Q3. Why is Prototype useful?**

A: It avoids repeated expensive initialization when multiple objects share a common configuration.

**Q4. How can Prototype be implemented in Python?**

A: Using the `copy` module, particularly `copy.copy()` or `copy.deepcopy()`, encapsulated behind a cloning method.

**Q5. Why should cloning be encapsulated inside the object?**

A: It hides the copying mechanism from the client and allows the cloning implementation to change without affecting client code.

**Q6. Is `deepcopy()` always the best choice?**

A: No. Some attributes should be shared rather than copied. Custom cloning logic may be more appropriate.

**Q7. Does Prototype require an abstract base class?**

A: No. A simple Python implementation can expose a `clone()` method directly on the concrete class.

**Q8. What happens if we use assignment instead of cloning?**

A: Assignment creates another reference to the same object rather than creating a new independent object.

## 14. Quick Revision

- Prototype is a creational design pattern.
- Creates new objects by copying existing objects.
- Existing configured objects are called prototypes.
- `clone()` provides the cloning interface.
- `copy.copy()` performs shallow copying.
- `copy.deepcopy()` performs deep copying.
- Deep copying recursively copies nested objects.
- Custom cloning logic is useful when some attributes should be shared and others copied.
- Useful when object creation is expensive or objects share common configurations.
