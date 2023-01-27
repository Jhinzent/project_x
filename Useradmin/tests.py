from django.test import TestCase, Client
from unittest.mock import patch
from Useradmin.models import MyUser
from Useradmin.models import Comment
from Useradmin.models import Vote
from django.urls import reverse
from django.contrib.auth.models import AnonymousUser
from datetime import datetime


# author: Maren Krumbein


# Teste das korrekte Erstellen eines neuen Users mit den eingegebenen Daten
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


# Test Login and Logout is successful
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


# Test if signup fails if requirements are not met
class SignUpTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_signup_fails_if_password_shorter_than_8_characters(self):
        # signup must go wrong, since the password is too short (< 8 characters).
        # so there can't result a user in the signup, which is equivalent to an AnonymousUser object instance
        signup_post = self.client.post('/useradmin/signup/', {'username': 'karl', 'password': 'karl', 'date_of_birth': '1990-11-10'})
        self.assertIsInstance(signup_post.context['user'], AnonymousUser)

    def test_signup_fails_if_date_of_birth_is_empty(self):
        # signup must go wrong, since the date_of_birth is not entered
        # so there can't result a user in the signup, which is equivalent to an AnonymousUser object instance
        signup_post = self.client.post('/useradmin/signup/', {'username': 'karl', 'password': 'karlchen'})
        self.assertIsInstance(signup_post.context['user'], AnonymousUser)


# Teste Erstellen eines Kommentars
class CommentTestCase(TestCase):
    def setUp(self):
        commenting = MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de", date_of_birth="1990-11-10")
        commented_on = MyUser.objects.create(username="susi", password="susususu", email="susi.chen@gmx.de", date_of_birth="1992-1-10")
        Comment.objects.create(text="ganz schlecht", author=commenting, userprofile=commented_on)

    def test_comment_is_created(self):
        comment = Comment.objects.get(text="ganz schlecht")
        self.assertIsNotNone(comment)
        self.assertEqual(comment.author.username, "karl")
        self.assertEqual(comment.userprofile.username, "susi")


# Teste Erstellen eines Votes (Thumbs-Up/-Down)
class VoteTestCase(TestCase):
    def setUp(self):
        commenting = MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de",
                                                   date_of_birth="1990-11-10")
        commented_on = MyUser.objects.create(username="susi", password="susususu", email="susi.chen@gmx.de",
                                                     date_of_birth="1992-1-10")
        voting = MyUser.objects.create(username="miri", password="mumumumu", email="miri.chen@gmx.de",
                                             date_of_birth="1982-3-1")
        comment = Comment.objects.create(text="ganz schlecht", author=commenting, userprofile=commented_on)
        Vote.objects.create(up_or_down="U", userprofile=commented_on, author=voting, comment=comment)

    def test_vote_is_created(self):
        voting = MyUser.objects.get(username="miri")
        comment = Comment.objects.get(text="ganz schlecht")
        up_vote = Vote.objects.get(author=voting)
        self.assertIsNotNone(up_vote)
        self.assertEqual(up_vote.userprofile.username, "susi")
        self.assertEqual(up_vote.up_or_down, "U")
        self.assertEqual(up_vote.comment, comment)

