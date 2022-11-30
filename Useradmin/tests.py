from django.test import TestCase
from unittest.mock import patch
from django.test import Client
from Useradmin.models import MyUser
from Useradmin.models import Comment
from Useradmin.models import Vote
from django.urls import reverse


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

    #def test_edit_comment_returns_200(self):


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

    #TODO: two vote objects for one author seem to be possible, or test is wrong

    # @patch('Useradmin.views.vote')  # path of the file where vote() is to be called
    # def test_vote_is_changed(self, mock_function_vote):
    #     # vote must be either up or down, cannot be both authored by the same user
    #     voting = MyUser.objects.get(username="miri")
    #     commented_on = MyUser.objects.get(username="susi")
    #     comment = Comment.objects.get(text="ganz schlecht")
    #     up_vote = Vote.objects.get(author=voting)
    #     up_vote_id = up_vote.pk
    #     down_vote = Vote.objects.create(up_or_down="D", userprofile=commented_on, author=voting, comment=comment)
    #
    #     client = Client()
    #
    #     #url = reverse('myuser-comment-vote', args=[MyUser.objects.get(username="susi").pk, "D"])
    #     #client.post(url, {'up_or_down': 'D', 'userprofile': commented_on, 'author': voting, 'comment': comment})
    #     #self.assertTrue(mock_function_vote.called)
    #
    #
    #     # make sure the up vote is deleted
    #     #self.assertIsNone(up_vote)
    #
    #     # make sure there is only one vote by this user and that it's a down vote
    #     votes_by_voting = Vote.objects.get(author=voting)
    #     self.assertEqual(votes_by_voting.up_or_down, "D")
    #     self.assertEquals(votes_by_voting, 1)
