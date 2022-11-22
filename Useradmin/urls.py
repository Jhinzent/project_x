from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.MyLoginView.as_view(), name='login'),
    path('signup/', views.MySignUp.as_view(), name='signup'),
    path('show_myusers', views.MyUserListView.as_view(), name='myuser-list'),
    path('show/<int:pk>/', views.myuser_detail, name='myuser-detail'),
    path('edit/myuser/<int:pk>/', views.MyUserEditView.as_view(), name='myuser-edit'),
    path('show/<int:pk>/vote/<str:up_or_down>/', views.vote, name='myuser-comment-vote'),
]
