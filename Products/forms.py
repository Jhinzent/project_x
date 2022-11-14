from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    class Meta:
        model = Product
        fields = ['title', 'type', 'product_picture', 'description', 'price']
        widgets = {
            'type': forms.Select(choices=Product.PRODUCT_TYPE),
            'date_published': forms.HiddenInput(),
            'myuser': forms.HiddenInput()
        }
