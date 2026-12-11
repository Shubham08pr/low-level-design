from creators.email_creator import EmailNotificationCreator
from creators.sms_creator import SMSNotificationCreator
from creators.whatsapp_creator import WhatsAppNotificationCreator


def main():

    email_creator = EmailNotificationCreator()
    email_creator.notify("Hello! Welcome.")

    sms_creator = SMSNotificationCreator()
    sms_creator.notify("Your OTP is 123456")

    whatsapp_creator = WhatsAppNotificationCreator()
    whatsapp_creator.notify("Your order has been shipped.")


if __name__ == "__main__":
    main()
