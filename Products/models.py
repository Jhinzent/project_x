from datetime import date
from django.db import models
from django.conf import settings
from django.utils import timezone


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
    product_picture = models.ImageField(upload_to='product_pictures', default='product_pictures/furniture.png')
    description = models.TextField(max_length=500)
    price = models.PositiveIntegerField(default=0)
    date_published = models.DateField(blank=True,
                                      default=timezone.now
                                      )
    is_sold = models.BooleanField(default=False)
    is_sold_by = models.PositiveIntegerField(default=0)
    myuser = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.CASCADE,
                               )

    class Meta:
        ordering = ['-date_published']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.title + ' - ' + self.type

    def __repr__(self):
        return self.title + ' / ' + self.type + ' / ' + self.price

    def set_points(self):
        print("so viele points hat der verkäufer ", self.myuser.points)
        print("so viel kostet das produkt", self.price)
        self.myuser.points += self.price
        self.myuser.save()
        print("so viele points hat der verkäufer jetzt ", self.myuser.points)

    def set_is_sold(self):
        self.is_sold = True
        self.save()

    def set_is_sold_by(self, shopper):
        self.is_sold_by = shopper
        self.save()
