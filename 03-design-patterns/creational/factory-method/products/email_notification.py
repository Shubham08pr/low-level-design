from products.notification import Notification


class EmailNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending Email: {message}")
