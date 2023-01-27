from django.test import TestCase
from Chat.models import ThreadModel, MessageModel
from Useradmin.models import MyUser

# @author: Maren Krumbein


# Teste, dass Thread und Message erfolgreich erstellt werden
class ChatTestCase(TestCase):
    def test_thread_is_created(self):
        sender = MyUser.objects.create(username="karli", password="karlchen", email="karl.chen@gmx.de",
                                       date_of_birth="1990-11-10")
        receiver = MyUser.objects.create(username="susie", password="trivial1", date_of_birth="1990-11-10")
        thread = ThreadModel.objects.create(user=sender, receiver=receiver)
        self.assertIsNotNone(thread)

    def test_message_is_created(self):
        sender = MyUser.objects.create(username="kalle", password="karlchen", email="karl.chen@gmx.de",
                                       date_of_birth="1990-11-10")
        receiver = MyUser.objects.create(username="betty", password="trivial1", date_of_birth="1990-11-10")
        thread = ThreadModel.objects.create(user=sender, receiver=receiver)
        message = MessageModel.objects.create(thread=thread, sender_user=sender, receiver_user=receiver, body="Hallo")
        self.assertIsNotNone(message)

