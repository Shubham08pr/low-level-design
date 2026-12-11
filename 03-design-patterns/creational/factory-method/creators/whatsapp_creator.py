from products.whatsapp_notification import WhatsAppNotification

from creators.notification_creator import NotificationCreator


class WhatsAppNotificationCreator(NotificationCreator):
    def create_notification(self) -> WhatsAppNotification:
        return WhatsAppNotification()
