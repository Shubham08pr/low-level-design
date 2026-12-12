# Singleton Design Pattern

## 1. Definition

Singleton is a creational design pattern that ensures:

1. A class has only one instance.
2. That instance provides a global access point.

It is useful when multiple components of an application need to share the same object.

## 2. Problem Statement

Consider a database connection manager used by multiple services.

If every service creates its own instance, we may end up with multiple connection managers.

```python
db1 = DatabaseConnection()
db2 = DatabaseConnection()

print(db1 is db2)  # False
```

This can cause unnecessary resource consumption and inconsistent shared state.

**Requirement:** Ensure that all components use the same instance.

## 3. Solution

Singleton controls object creation so that:

- The first request creates the instance.
- Subsequent requests return the existing instance.
- Initialization happens only once.

## 4. UML Class Diagram

```mermaid
classDiagram
    class DatabaseConnection {
        -DatabaseConnection _instance$
        -Lock _lock$
        +__new__(cls) DatabaseConnection
        +__init__()
        +connect()
    }
```

## 5. Python Implementation

This repository demonstrates a class-based Singleton using `__new__()` and `threading.Lock`.

### Key concepts

- `__new__()` controls object creation.
- `__init__()` initializes the object.
- `_instance` stores the shared instance.
- `Lock` protects concurrent creation and initialization.
- `_initialized` prevents repeated initialization.
- Lazy initialization creates the object only when first requested.

Refer to `main.py` for the complete implementation.

## 6. Implementation Workflow

1. A caller invokes `DatabaseConnection()`.
2. Python calls `__new__()`.
3. The lock protects the instance-creation logic.
4. If no instance exists, one is created.
5. Otherwise, the existing instance is returned.
6. Python invokes `__init__()`.
7. The initialization lock ensures initialization occurs only once.

## 7. Real-World Use Cases

- Application configuration managers.
- Logging managers.
- Shared cache managers.
- Database connection managers (where a shared manager is appropriate).

## 8. Advantages

- Controls the number of instances.
- Provides a shared access point.
- Supports lazy initialization.
- Can protect shared initialization with synchronization.

## 9. Disadvantages

- Introduces global shared state.
- Can make unit testing difficult.
- Can hide dependencies between components.
- Requires additional care in multithreaded applications.
- Does not guarantee one instance across multiple processes or distributed servers.

## 10. Important Python Concepts

| Concept             | Purpose                             |
| ------------------- | ----------------------------------- |
| `__new__()`         | Creates and returns an object       |
| `__init__()`        | Initializes an object               |
| `Lock`              | Synchronizes access between threads |
| `hasattr()`         | Checks whether an attribute exists  |
| Lazy initialization | Creates an object only when needed  |
| Module caching      | Reuses imported module objects      |

## 11. Different Implementation Approaches

1. `__new__()` method.
2. Module-level instance.
3. Decorator.
4. Metaclass.

A module-level instance is often the simplest Pythonic approach when shared process-level state is sufficient.

## 12. Important Interview Questions

**Q1. What is Singleton?**

A creational design pattern that ensures a class has only one instance and provides a global access point.

**Q2. What is the difference between `__new__()` and `__init__()`?**

`__new__()` creates and returns an object. `__init__()` initializes the created object.

**Q3. Why is `__new__()` used in Singleton?**

It allows us to control object creation and return an existing instance.

**Q4. What is lazy initialization?**

Creating an object only when it is first required.

**Q5. Why is thread safety important?**

Without synchronization, multiple threads may attempt to create instances simultaneously.

**Q6. Does Singleton guarantee one instance across multiple processes?**

No. Each process has its own memory space and can have its own Singleton instance.

**Q7. What are the disadvantages of Singleton?**

Global state, tight coupling, testing difficulties, and hidden dependencies.

**Q8. What is the Pythonic alternative to class-based Singleton?**

A module-level instance, because Python caches imported modules.

## 13. Quick Revision

- Category: Creational Design Pattern.
- Main purpose: Ensure a single shared instance.
- Important method: `__new__()`.
- Thread safety: `threading.Lock`.
- Initialization control: `_initialized` flag.
- Initialization strategy: Lazy initialization.
- Scope: Typically one instance per process.

### One-Line Interview Answer

Singleton is a creational design pattern that ensures a class has only one instance and provides a global access point to that instance.
