from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_request, name='login'),
    path('signup/', views.signup, name='signup'),
    path('show_myusers', views.my_user_list_view, name='myuser-list'),
    path('show/<int:pk>/', views.myuser_detail, name='myuser-detail'),
    path('edit/myuser/<int:pk>/', views.myuser_edit, name='myuser-edit'),
    path('show/<int:pk>/vote/<str:up_or_down>/', views.vote, name='myuser-comment-vote'),
    path('datenschutz/', views.datenschutz, name='datenschutz')
]
