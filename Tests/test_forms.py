from django.contrib.auth.models import AnonymousUser
from django.db.models import ImageField
from django.test import TestCase
from django.test import Client

from Useradmin import models
from Useradmin.models import MyUser


class LogInTest(TestCase):
    def setUp(self):
        # instantiate client to make requests
        self.client = Client()

        # create test user
        MyUser.objects.create_user(username="karl", password="karlchen", date_of_birth="1990-11-10")

    def test_login(self):
        # send login data
        # client.login will return true if login succeeded
        login_succeeded = self.client.login(username='karl', password='karlchen')
        self.assertTrue(login_succeeded)

        # assert get request will return status code 200 OK
        response = self.client.get('/useradmin/login/')
        self.assertEquals(response.status_code, 200)

    def test_logout(self):
        # logout succeeded if client.logout() is None, ie no user logged in
        logout = self.client.logout()
        self.assertIsNone(logout)


class SignUpTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_signup_fails_if_password_shorter_than_8_characters(self):
        # signup must go wrong, since the password is too short (< 8 characters).
        # so there can't result a user in the signup, which is equivalent to an AnonymousUser object instance
        signup_post = self.client.post('/useradmin/signup/', {'username': 'karl', 'password': 'karl', 'date_of_birth': '1990-11-10'})
        self.assertIsInstance(signup_post.context['user'], AnonymousUser)

        #self.assertContains(s)'This password is too short.It must contain at least 8 characters.'

    def test_signup_fails_if_date_of_birth_is_empty(self):
        # signup must go wrong, since the date_of_birth is not entered
        # so there can't result a user in the signup, which is equivalent to an AnonymousUser object instance
        signup_post = self.client.post('/useradmin/signup/', {'username': 'karl', 'password': 'karlchen'})
        self.assertIsInstance(signup_post.context['user'], AnonymousUser)

    # def test_signup_succeeds_if_all_necessary_data_is_filled_in(self):
    #     # profile_picture is necessary, but set to be blank=true, why?
    #     # how to upload img in test case?
    #     # test no signup with same username possible
    #     img = ImageField()
    #     signup_post = self.client.post('/useradmin/signup/', {'username': 'karl', 'password': 'karlchen', 'profile_picture': img})
    #     print("signup user: ", signup_post.context['user'])
    #     self.assertEquals(signup_post.context['user'].username, "karl")
