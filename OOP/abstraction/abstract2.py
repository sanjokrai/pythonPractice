from abc import ABC,abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self):
        pass

class EmailNotifier(Notifier):
    def send(self):
        return "This notification from Email"

class PushNotifier(Notifier):
    def send(self):
        return "This notification from Email"

class SMSNotifier(Notifier):
    def send(self):
        return "This notification from Email"

n1 = EmailNotifier()
print(n1.send())
