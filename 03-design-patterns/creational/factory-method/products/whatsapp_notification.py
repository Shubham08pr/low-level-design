from products.notification import Notification


class WhatsAppNotification(Notification):
    def send(self, message: str) -> None:
        print(f"Sending WhatsApp: {message}")
