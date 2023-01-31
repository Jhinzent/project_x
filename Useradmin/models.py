from datetime import date

from django.conf import settings
from django.db import models
from django.contrib.auth.models import AbstractUser

from Shoppingcart.models import ShoppingCart


class MyUser(AbstractUser): #Sandra
    date_of_birth = models.DateField()
    points = models.IntegerField(default=20)
    profile_picture = models.ImageField(upload_to='profile_pictures/', default='profile_pictures/standard.png')

    def count_shopping_cart_items(self):
        count = 0
        if self.is_authenticated:
            shopping_carts = ShoppingCart.objects.filter(myuser=self)
            if shopping_carts:
                shopping_cart = shopping_carts.first()
                count = shopping_cart.get_number_of_items()

        return count

    def execute_after_login(self):
        self.save()

    def __str__(self):
        return self.first_name + ' ' + self.last_name

    def set_points(self, newPoints):
        self.points -= newPoints
        self.save()

    def set_points2(self, newPoints):
        self.points += newPoints
        self.save()

    def set_superuser(self):
        if self.id == 1:
            self.is_superuser = True
            self.is_staff = True
            self.save()


class Comment(models.Model): # Phillipp, Maren
    text = models.TextField(max_length=500)
    timestamp = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='%(class)s_author')
    userprofile = models.ForeignKey(MyUser, on_delete=models.CASCADE)

    class Meta:
        ordering = ['timestamp']
        verbose_name = 'Comment'
        verbose_name_plural = 'Comments'

    def get_comment_prefix(self):
        if len(self.text) > 50:
            return self.text[:50] + '...'
        else:
            return self.text

    def get_upvotes(self):
        upvotes = Vote.objects.filter(up_or_down='U',
                                      comment=self)
        return upvotes

    def get_upvotes_count(self):
        return len(self.get_upvotes())

    def get_downvotes(self):
        downvotes = Vote.objects.filter(up_or_down='D',
                                        comment=self)
        return downvotes

    def get_downvotes_count(self):
        return len(self.get_downvotes())

    def vote(self, myuser, up_or_down):
        U_or_D = 'U'
        if up_or_down == 'down':
            U_or_D = 'D'

        if Vote.objects.filter(author=myuser, comment=self, userprofile=self.userprofile).exists():
            print('nothing needed')
            # Vote.objects.filter(author=myuser, comment=self, up_or_down=U_or_D, userprofile=self.userprofile).delete()
        else:
            #U_or_D2 = 'D'
            #if up_or_down == 'down':
            #    U_or_D2 = 'U'
            #Vote.objects.filter(author=myuser, comment=self, up_or_down=U_or_D2, userprofile=self.userprofile).delete()
            print('username', myuser.username)
            print('comment id', self.id)
            print('userprofile points:', self.userprofile.points)
            if U_or_D == 'U':
                self.userprofile.points += 1
                self.userprofile.save()
                print('userprofile points new:', self.userprofile.points)
            vote = Vote.objects.create(up_or_down=U_or_D,
                                       author=myuser,
                                       comment=self,
                                       userprofile=self.userprofile
                                       )

        print('voting successfully finished')

    def __str__(self):
        return self.get_comment_prefix() + ' (' + self.author.username + ')'

    def __repr__(self):
        return self.get_comment_prefix() + ' (' + self.author.username + ' / ' + str(self.timestamp) + ')'


class Vote(models.Model): # Laura, Maren
    VOTE_TYPES = [
        ('U', 'up'),
        ('D', 'down'),
    ]

    up_or_down = models.CharField(max_length=1,
                                  choices=VOTE_TYPES,
                                  )

    timestamp = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='%(class)s_author')
    userprofile = models.ForeignKey(MyUser, on_delete=models.CASCADE)
    comment = models.ForeignKey(Comment, on_delete=models.CASCADE)

    def getUpDown(self):
        return self.up_or_down

    def __str__(self):
        return self.up_or_down + ' on ' + self.comment.text + 'by' + self.author.username
