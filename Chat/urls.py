from django.urls import path, include
from . import views
from .views import ListThreads, CreateThread, ThreadView, CreateMessage

urlpatterns = [
    path('', ListThreads.as_view(), name='list-threads'),
    path('create-thread/', CreateThread.as_view(), name='create-thread'),
    path('<int:pk>/', ThreadView.as_view(), name='thread'),
    path('<int:pk>/create-message/', CreateMessage.as_view(), name='create-message')
]
