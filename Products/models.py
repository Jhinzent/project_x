from datetime import date
from django.db import models
from django.conf import settings
from django.utils import timezone
from Shoppingcart.models import ShoppingCart


class Product(models.Model):
    PRODUCT_TYPE = [
        ('Fahrzeug', 'Fahrzeug'),
        ('Baby', 'Baby'),
        ('Bastel- & Künstlerbedarf', 'Bastel- & Künstlerbedarf'),
        ('Beauty & Gesundheit', 'Beauty & Gesundheit'),
        ('Briefmarken', 'Briefmarken'),
        ('Bücher & Zeitschriften', 'Bücher & Zeitschriften'),
        ('Büro & Schreibwaren', 'Büro & Schreibwaren'),
        ('Business & Industrie', 'Business & Industrie'),
        ('Computer, Tablets & Netzwerk', 'Computer, Tablets & Netzwerk'),
        ('Feinschmecker', 'Feinschmecker'),
        ('Filme & Serien', 'Filme & Serien'),
        ('Foto & Camcorder', 'Foto & Camcorder'),
        ('Garten & Terrasse', 'Garten & Terrasse'),
        ('Handys & Kommunikation', 'Handys & Kommunikation'),
        ('Haushaltsgeräte', 'Haushaltsgeräte'),
        ('Haustierbedarf', 'Haustierbedarf'),
        ('Heimwerk', 'Heimwerk'),
        ('Immobilien', 'Immobilien'),
        ('Kleidung & Accessoires', 'Kleidung & Accessoires'),
        ('Möbel & Wohnen', 'Möbel & Wohnen'),
        ('Münzen', 'Münzen'),
        ('Musik', 'Musik'),
        ('Musikinstrumente', 'Musikinstrumente'),
        ('PC- & Videospiele', 'PC- & Videospiele'),
        ('Reisen', 'Reisen'),
        ('Sammeln & Seltenes', 'Sammeln & Seltenes'),
        ('Spielzeug', 'Spielzeug'),
        ('Sport', 'Sport'),
        ('Tickets', 'Tickets'),
        ('TV, Video & Audio', 'TV, Video & Audio'),
        ('Uhren & Schmuck', 'Uhren & Schmuck'),
        ('Sonstiges', 'Sonstiges')
    ]

    title = models.CharField(max_length=100)
    type = models.CharField(max_length=28,
                            choices=PRODUCT_TYPE
                            )
    product_picture = models.ImageField(upload_to='product_pictures', default='profile_pictures/standard.png')
    description = models.TextField(max_length=500)
    price = models.PositiveIntegerField(default=0)
    date_published = models.DateField(blank=True,
                                      default=timezone.now
                                      )
    myuser = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.CASCADE,
                               related_name='product_created_by',
                               related_query_name='product_created_by',
                               )
    """is_purchased = models.BooleanField(default=False)
    shoppingcart = models.ForeignKey(ShoppingCart, on_delete=models.DO_NOTHING, default="noshoppingcart")"""

    class Meta:
        ordering = ['date_published']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.title + ' - ' + self.type

    def __repr__(self):
        return self.title + ' / ' + self.type + ' / ' + self.price

    """"def set_points(self):
        self.myuser.points += self.price

    def make_purchased(self):
        self.is_purchased = True

    def set_shoppingcard(self, shoppingcart):
        self.shoppingcart = shoppingcart"""
