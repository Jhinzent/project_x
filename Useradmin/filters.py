import django_filters

from .models import MyUser

class MyUserFilter(django_filters.FilterSet):
    class Meta:
        model = MyUser
        fields = ['username', 'email', 'first_name', 'last_name']