from django.contrib.auth.forms import UserCreationForm
from .models import MyUser, Comment
from django import forms


class MySignUpForm(UserCreationForm):

    def __init__(self, *args, **kwargs):
        super(MySignUpForm, self).__init__(*args, **kwargs)
        YEARS = [x for x in range(1940, 2022)]
        self.fields['date_of_birth'].widget = forms.SelectDateWidget(years=YEARS)

    class Meta:
        model = MyUser
        fields = (
            'username', 'first_name', 'last_name', 'date_of_birth', 'email', 'password1', 'password2',
            'profile_picture')


class MyUserEditForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(MyUserEditForm, self).__init__(*args, **kwargs)
        YEARS = [x for x in range(1940, 2022)]
        self.fields['date_of_birth'].widget = forms.SelectDateWidget(years=YEARS)

    class Meta:
        model = MyUser
        fields = ['username', 'first_name', 'last_name', 'date_of_birth', 'email', 'profile_picture']


class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'author': forms.HiddenInput(),
            'userprofile': forms.HiddenInput(),
        }

