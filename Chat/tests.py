from django.test import TestCase

from Chat.models import ThreadModel
from Useradmin.models import MyUser

class ChatTestCase(TestCase):
    def test_thread_is_created(self):
        # thread is only created if there isn't already a thread with this sender and receiver
        sender = MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de",
                                       date_of_birth="1990-11-10")
        receiver = MyUser.objects.create(username="susi", password="trivial1", date_of_birth="1990-11-10")
        thread = ThreadModel(user=sender, receiver=receiver)
        thread.save()
        self.assertIsNotNone(thread)


