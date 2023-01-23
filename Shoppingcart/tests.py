from unittest import mock

from django.db.models.fields.files import ImageFieldFile
from django.test import TestCase
# Create your tests here.
from Products.models import Product
from Useradmin.models import MyUser


class ShoppingCartTestCase(TestCase):
    def setUp(self):
        user = MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de", date_of_birth="1990-11-10")
        file = mock.Mock()
        Product.objects.create(title="SchwarzerVWGolf", type="Fahrzeug", product_picture=file.mock_add_spec(ImageFieldFile), description="ganz toll", price=15, myuser=user)

