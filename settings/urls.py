"""settings URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
import random

from django.contrib.staticfiles.storage import staticfiles_storage
from django.shortcuts import render
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from Products.models import Product
from django.views.generic.base import TemplateView, RedirectView


def home_view(request):
    items = list(Product.objects.all())
    if(len(items) >= 10):
        random_products = random.sample(items, 10)

    else:
        random_products = random.sample(items, len(items))
    context = {'random_products': random_products}
    return render(request, 'home.html', context)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('useradmin/', include('Useradmin.urls')),
    path('useradmin/', include('django.contrib.auth.urls')),
    path('__reload__/', include('django_browser_reload.urls')),
    path('products/', include('Products.urls')),
    path('shoppingcart/', include('Shoppingcart.urls')),
    path('inbox/', include('Chat.urls')),
    path('favicon.ico', RedirectView.as_view(url=staticfiles_storage.url('favicon.ico'))
         )
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

