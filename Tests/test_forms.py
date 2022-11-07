from django.test import TestCase

from Useradmin.forms import MySignUpForm
from Useradmin.models import MyUser
from Useradmin.views import MyLoginView


class MyUserTestCase(TestCase):
    def setUp(self):
        MyUser.objects.create(username="karl", password="karlchen")

    def test_user_has_password(self):
        """The correct and incorrect password is correctly assigned, respectively correctly identified"""
        karl = MyUser.objects.get(username="karl")
        self.assertEqual(karl.password, "karlchen")
        self.assertNotEqual(karl.password, "karline1")

