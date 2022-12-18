from django import forms
from .models import Product


class ProductForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['product_picture'].required = True

    class Meta:
        model = Product
        fields = ['title', 'type', 'product_picture', 'description', 'price', 'product_picture']
        widgets = {
            'type': forms.Select(choices=Product.PRODUCT_TYPE),
            'date_published': forms.HiddenInput(),
            'myuser': forms.HiddenInput()
        }
