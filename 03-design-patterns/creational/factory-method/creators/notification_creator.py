from abc import ABC, abstractmethod

from products.notification import Notification


class NotificationCreator(ABC):

    @abstractmethod
    def create_notification(self) -> Notification:
        """Factory method to create a notification."""
        pass

    def notify(self, message: str) -> None:
        notification = self.create_notification()
        notification.send(message)