from unittest import mock

from django.db.models.fields.files import ImageFieldFile
from django.test import TestCase
# Create your tests here.
import Shoppingcart
from Products.models import Product
from Useradmin.models import MyUser


class ShoppingCartTestCase(TestCase):
    def setUp(self):
        user = MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de", date_of_birth="1990-11-10")
        file = mock.Mock()
        Product.objects.create(title="SchwarzerVWGolf", type="Fahrzeug", product_picture=file.mock_add_spec(ImageFieldFile), description="ganz toll", price=15, myuser=user)
        Product.objects.create(title="WeißerVWGolf", myuser=user)
        shoppingcart = Shoppingcart.objects.create(myuser=user)

    def add_product_to_shoppingcart(self):
        myuser = MyUser.objects.get(username="karl")
        product_1 = Product.objects.get(title="SchwarzerVWGolf")
        shoppingcart = Shoppingcart.objects.get(myuser=myuser)

        shoppingcart.add_item(myuser, product_1)
        self.assertEqual(shoppingcart.get_number_of_items(), 1)
        self.assertEqual(shoppingcart.get_total(), 15)