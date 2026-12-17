from datetime import datetime


class Notification:

    def __init__(self, title, message, notification_type):

        self.title = title
        self.message = message
        self.notification_type = notification_type
        self.created_at = datetime.now()
        self.__is_read = False

    def mark_as_read(self):
        self.__is_read = True

    def is_read(self):
        return self.__is_read

    def get_details(self):
        return {
            "title": self.title,
            "message": self.message,
            "type": self.notification_type,
            "created_at": self.created_at,
            "is_read": self.__is_read
        }

    def __str__(self):
        status = "Read" if self.__is_read else "Unread"

        return (
            f"Title: {self.title}\n"
            f"Message: {self.message}\n"
            f"Type: {self.notification_type}\n"
            f"Created At: {self.created_at}\n"
            f"Status: {status}"
        )