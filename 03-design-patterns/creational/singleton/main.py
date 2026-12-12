from threading import Lock


class DatabaseConnection:

    _instance = None
    _lock = Lock()

    def __new__(cls):
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)

            return cls._instance

    def __init__(self):
        with type(self)._lock:
            if not hasattr(self, "_initialized"):
                self.database_name = "production"
                self._initialized = True
                print("Initializing DatabaseConnection")


def main():
    db1 = DatabaseConnection()
    db2 = DatabaseConnection()
    db3 = DatabaseConnection()

    print(db1 is db2)
    print(db2 is db3)
    print(db1.database_name)


if __name__ == "__main__":
    main()