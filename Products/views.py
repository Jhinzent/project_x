from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView
from .forms import ProductForm

from Products.models import Product


def productListView(request):
    if request.GET.get('q', ''):
        products = Product.objects.filter(type = request.GET.get('q').replace('andsign', '&'))
    else:
        products = Product.objects.all()
    context = {'products': products}
    return render(request, 'product-list.html', context)


def product_detail(request, **kwargs):
    product_id = kwargs['pk']
    product = Product.objects.get(id=product_id)
    context = {'that_one_product': product}
    return render(request, 'product-detail.html', context)


class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product-create.html'
    success_url = reverse_lazy('product-list')

    def form_valid(self, form):
        form.instance.myuser = self.request.user
        return super().form_valid(form)
