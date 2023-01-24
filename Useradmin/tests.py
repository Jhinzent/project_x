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

    # def test_vote_cannot_be_changed(self):
    #     # vote must be either up or down, cannot be both authored by the same user
    #     voting = MyUser.objects.get(username="miri")
    #     commented_on = MyUser.objects.get(username="susi")
    #     comment = Comment.objects.get(text="ganz schlecht")
    #     #up_vote = Vote.objects.get(author=voting)
    #     down_vote = Vote.objects.create(up_or_down="D", userprofile=commented_on, author=voting, comment=comment)
    #     #down_vote.save()
    #
    #     #client = Client()
    #
    #     #url = reverse('myuser-comment-vote', args=[MyUser.objects.get(username="susi").pk, "D"])
    #     #client.post(url, {'up_or_down': 'D', 'userprofile': commented_on, 'author': voting, 'comment': comment})
    #     #self.assertTrue(mock_function_vote.called)
    #
    #
    #     # make sure the up vote is deleted
    #     #self.assertIsNone(up_vote)
    #
    #     # make sure the vote by this user is an up vote
    #
    #     votes_by_voting_for_this_comment = Vote.objects.filter(author=voting, comment=comment)
    #     #self.assertEqual(votes_by_voting_for_this_comment.up_or_down, "U")
    #     self.assertEquals(votes_by_voting_for_this_comment, 1)
