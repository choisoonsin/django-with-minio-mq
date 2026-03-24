from django.test import TestCase

# Create your tests here.
class Notification:
    def __init__(self, recipient, message):
        self.recipient = recipient
        self.message = message

    def send(self):
        pass


class LoginMixin:
    def send(self):
        print(f"[LOG] 알림 전송 시작 → {self.recipient}")
        super().send()
        print(f"[LOG] 알림 전송 완료")


class EmailNotification(LoginMixin, Notification):
    def __init__(self, recipient, message, cc=None):
        super().__init__(recipient, message)
        self.cc = cc

    def send(self):
        super().send()
        print("이메일 전송")


if __name__ == '__main__':
    n = EmailNotification("user", "upload gogo")
    n.send()