from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView
from .forms import ProductForm

from Products.models import Product


def productListView(request):
    if request.method == "POST":
        search = request.POST["searched"]
        print("hier" + search)
        products = Product.objects.filter(title__contains=search)
    elif request.GET.get('q', ''):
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


def product_delete(request, **kwargs):
    product_id = kwargs['pk']
    if request.method == 'POST':
        Product.objects.filter(id=product_id).delete()

        return redirect('product-list')

    else:
        that_one_product_in_my_function_based_view = Product.objects.get(id=product_id)
        context = {'that_one_product': that_one_product_in_my_function_based_view}
        return render(request, 'product-delete.html', context)


def product_edit(request, pk):
    product = Product.objects.get(id=pk)
    if product.myuser == request.user:
        form = ProductForm(instance=product)
    else:
        return redirect('product-detail', pk)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product-detail', pk)

    context = {'form': form}
    return render(request, 'product-edit.html', context)
