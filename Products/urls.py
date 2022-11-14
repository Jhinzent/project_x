from django.urls import path, include
from . import views

urlpatterns = [
    path('show/', views.ProductListView.as_view(), name='product-list'),
    path('show/<int:pk>/', views.product_detail, name='product-detail'),
    path('add/', views.ProductCreateView.as_view(), name='product-create'),
    path('reviews/', include('Reviews.urls')),
]