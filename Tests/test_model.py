from datetime import datetime

from django.test import TestCase
from Useradmin.models import MyUser


class MyUserTestCase(TestCase):
    def setUp(self):
        MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de", date_of_birth="1990-11-10", profile_picture='profile_pictures/standard.png')

    def test_user_has_correct_data(self):
        # user data is correctly assigned, and false data identified
        karl = MyUser.objects.get(username="karl")

        # test password
        self.assertEqual(karl.password, "karlchen")
        self.assertNotEqual(karl.password, "karline1")

        # test email
        self.assertEqual(karl.email, "karl.chen@gmx.de")
        self.assertNotEqual(karl.email, "karl.che@gmx.de")

        #test birthday
        print(karl.date_of_birth)
        self.assertEquals(str(karl.date_of_birth), '1990-11-10')
        self.assertNotEqual(str(karl.date_of_birth), '1990-11-11')