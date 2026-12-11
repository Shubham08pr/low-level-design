from products.email_notification import EmailNotification

from creators.notification_creator import NotificationCreator


class EmailNotificationCreator(NotificationCreator):

    def create_notification(self) -> EmailNotification:
        return EmailNotification()