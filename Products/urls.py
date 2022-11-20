from django.urls import path, include
from . import views

urlpatterns = [
    path('show/', views.productListView, name='product-list'),
    path('show/<int:pk>/', views.product_detail, name='product-detail'),
    path('show/<int:pk>/delete/', views.product_delete, name='product-delete'),
    path('show/<int:pk>/edit/', views.product_edit, name='product-edit'),
    path('add/', views.ProductCreateView.as_view(), name='product-create'),
    path('reviews/', include('Reviews.urls')),
]
