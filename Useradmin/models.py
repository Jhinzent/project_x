from datetime import date
from django.db import models
from django.contrib.auth.models import AbstractUser


def calculate_age(born):
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


class MyUser(AbstractUser):
    date_of_birth = models.DateField()
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

    def execute_after_login(self):
        if calculate_age(self.date_of_birth) >= 18:
            print('you are old enough')
            self.save()
        else:
            print('You are not old enough')

    def __str__(self):
        return self.first_name + ' ' + self.last_name
