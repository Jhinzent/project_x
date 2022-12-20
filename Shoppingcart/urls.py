from django.urls import path
from . import views

urlpatterns = [
    path('show/', views.show_shopping_cart, name='shopping-cart-show'),
    path('pay/', views.pay, name='shopping-cart-pay'),
    path('show/<int:pk>/delete/', views.delete_item, name='item-delete'),
]