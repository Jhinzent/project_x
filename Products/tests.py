import mock
from django.urls import reverse
from django.db.models.fields.files import ImageFieldFile
from django.test import TestCase
from django.test import Client
from Products.models import Product
from Useradmin.models import MyUser

# author: Maren Krumbein


# Test CRUD Funktionalitäten für die Produkt-Klasse
class ProductTestCase(TestCase):
    def setUp(self):
        user = MyUser.objects.create(username="karl", password="karlchen", email="karl.chen@gmx.de", date_of_birth="1990-11-10")
        file = mock.Mock()
        Product.objects.create(title="SchwarzerVWGolf", type="Fahrzeug", product_picture=file.mock_add_spec(ImageFieldFile), description="ganz toll", price=15, myuser=user)
        Product.objects.create(title="WeißerVWGolf", myuser=user)

    def test_product_is_created(self):
        # product is created and has the right attributes
        auto = Product.objects.get(title="SchwarzerVWGolf")

        self.assertIsNotNone(auto)
        self.assertEqual(auto.type, "Fahrzeug")
        self.assertEqual(auto.description, "ganz toll")
        self.assertIsNotNone(auto.product_picture)
        self.assertIs(auto.product_picture.__class__, ImageFieldFile)

    def test_edit_product_post_has_status_code_OK(self):
        Product.objects.get(title="SchwarzerVWGolf")
        url = reverse('product-edit', args=[1])
        c = Client()
        new_file = mock.Mock()
        response = c.post(str(url), {'title': 'Basketball', 'type': 'Sport', 'description': 'rund', 'product_picture': f'{new_file.mock_add_spec(ImageFieldFile)}', 'price': '13'}, follow=True)
        self.assertEquals(response.status_code, 200)

    def test_delete_product_post_has_status_code_OK(self):
        Product.objects.get(title="WeißerVWGolf")
        c = Client()
        url = reverse('product-delete', args=[1])
        response = c.delete(url)
        self.assertEquals(response.status_code, 200)


