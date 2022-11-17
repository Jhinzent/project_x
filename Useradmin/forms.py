from django.contrib.auth.forms import UserCreationForm
from .models import MyUser
from django import forms


class MySignUpForm(UserCreationForm):

    def __init__(self, *args, **kwargs):
        super(MySignUpForm, self).__init__(*args, **kwargs)

        self.fields['date_of_birth'].widget = forms.SelectDateWidget()

    class Meta:
        model = MyUser
        fields = ('username', 'first_name', 'last_name', 'date_of_birth', 'email', 'profile_picture')
