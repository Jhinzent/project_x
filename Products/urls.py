from django.urls import path, include
from . import views

urlpatterns = [
    path('show/', views.productListView, name='product-list'),
    path('show/own', views.productListViewOwn, name='product-own'),
    path('show/bought', views.productListViewBought, name='product-bought'),
    path('show/<str:category>/', views.productListView, name='product-list-category'),
    path('show/detail/<int:pk>/', views.product_detail, name='product-detail'),
    path('show/detail/<int:pk>/delete/', views.product_delete, name='product-delete'),
    path('show/detail/<int:pk>/edit/', views.product_edit, name='product-edit'),
    path('add/', views.ProductCreateView.as_view(), name='product-create')
]
