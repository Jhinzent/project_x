from datetime import date
from django.db import models
from django.contrib.auth.models import AbstractUser


class MyUser(AbstractUser):
    date_of_birth = models.DateField()
    points = models.IntegerField(default=20)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)

    def execute_after_login(self):
        self.save()

    def __str__(self):
        return self.first_name + ' ' + self.last_name
