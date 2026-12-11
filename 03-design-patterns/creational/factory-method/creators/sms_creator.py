from products.sms_notification import SMSNotification

from creators.notification_creator import NotificationCreator


class SMSNotificationCreator(NotificationCreator):
    def create_notification(self) -> SMSNotification:
        return SMSNotification()
