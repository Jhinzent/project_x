from decimal import Decimal
from django.conf import settings
from django.db import models
from django.utils import timezone

from Products.models import Product


class ShoppingCart(models.Model):
    timestamp = models.DateTimeField(default=timezone.now)
    myuser = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.CASCADE,
                               )

    def add_item(myuser, product):
        # Get existing shopping cart, or create a new one if none exists
        shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
        # print("das ist mein shoppingcart", shopping_carts)
        if shopping_carts:
            shopping_cart = shopping_carts.first()
            shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)
            for x in shopping_cart_items:
                if x.product == product:
                    print("das ist schon im warenkorb")
                    return
        else:
            shopping_cart = ShoppingCart.objects.create(myuser=myuser)

        # Add book to shopping cart
        # product_id = product.id
        # product_name = product.title + " / " + product.type + " / "
        # price = product.price
        # product_picture = product.product_picture
        # product_owner = product
        # ShoppingCartItem.objects.create(product_id=product_id,
        #                                 product_name=product_name,
        #                                 price=price,
        #                                 quantity=1,
        #                                 shopping_cart=shopping_cart,
        #                                 product_picture=product_picture,
        #                                 product_owner=product_owner
        #                                 )
        ShoppingCartItem.objects.create(product=product,
                                        quantity=1,
                                        shopping_cart=shopping_cart
                                        )

    def get_number_of_items(self):
        shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=self)
        return len(shopping_cart_items)

    def get_total(self):
        total = 0  # Default without Decimal() would be type float
        shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=self)
        for item in shopping_cart_items:
            total += item.product.price * item.quantity
        return total

    def set_owner_points(self):
        shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=self)
        for item in shopping_cart_items:
            item.product_owner.points += item.price
            item.product_owner.save()


class ShoppingCartItem(models.Model):
    # product_id = models.IntegerField()
    # product_name = models.CharField(max_length=100)
    # price = models.IntegerField()
    quantity = models.IntegerField(default=1)
    # product_picture = models.ImageField(upload_to='product_pictures', default='profile_pictures/standard.png')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    shopping_cart = models.ForeignKey(ShoppingCart,
                                      on_delete=models.CASCADE,
                                      )


class Payment(models.Model):
    credit_card_number = models.CharField(max_length=19)
    expiry_date = models.CharField(max_length=7)
    amount = models.DecimalField(decimal_places=2, max_digits=10)
    timestamp = models.DateTimeField(default=timezone.now)
    myuser = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.CASCADE,
                               )

