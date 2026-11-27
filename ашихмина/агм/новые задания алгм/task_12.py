class Notification:
    """Базовое уведомление."""

    def send(self):
        """Возвращает базовое сообщение."""
        return "Базовое уведомление"


class EmailNotification(Notification):
    """Email-уведомление: своё сообщение."""

    def send(self):
        return "Email: сообщение отправлено"


class SmsNotification(Notification):
    """SMS-уведомление: своё сообщение."""

    def send(self):
        return "SMS: сообщение отправлено"


class PushNotification(Notification):
    """Push-уведомление: своё сообщение."""

    def send(self):
        return "Push: уведомление отправлено"


def broadcast(messages):
    """Отправляет все уведомления через динамическую диспетчеризацию."""
    for n in messages:
        print(n.send())  # метод ищется в классе объекта, а не в списке типов


notifications = [EmailNotification(), SmsNotification(), PushNotification()]
broadcast(notifications)
