from creators.notification_creator import NotificationCreator
from products.whatsapp_notification import WhatsAppNotification


class WhatsAppNotificationCreator(NotificationCreator):

    def create_notification(self) -> WhatsAppNotification:
        return WhatsAppNotification()