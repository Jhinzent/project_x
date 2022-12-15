from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.generic import ListView, CreateView, UpdateView

from Shoppingcart.models import ShoppingCart
from .forms import ProductForm

from Products.models import Product


def productListView(request, **kwargs):
    category = None
    search = None
    try:
        category = kwargs['category']
    except KeyError:
        print()

    if (category):
        products = Product.objects.filter(type=category.replace('andsign', '&'))
    else:
        if request.GET.get('searched'):
            search = request.GET.get('searched')
            print("hier" + search)
            products = Product.objects.filter(title__contains=search)
        else:
            products = Product.objects.all()

    page_num = request.GET.get('page', 1)
    print(page_num);
    paginator = Paginator(products, 3)

    try:
        page_obj = paginator.page(page_num)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    return render(request, 'product-list.html', {'page_obj': page_obj, 'search': search})


def product_detail(request, **kwargs):
    if request.method == "POST":
        if "addShoppingCart" in request.POST:
            product = Product.objects.get(id=kwargs['pk'])
            ShoppingCart.add_item(request.user, product)
            print(request.user)
            print(product)
            return redirect('product-detail', kwargs['pk'])

    else:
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


def add_item(request, pk):
    if request.method == "POST":
        if "addShoppingCart" in request.POST:
            product = Product.objects.get(id=pk)
            ShoppingCart.add_item(request.user, product)
            print(request.user)
            print(product)
            return redirect('product-detail', pk)

    return redirect('product-detail', pk)


"""def add_item2(request, pk):
    myuser = request.user
    if request.method == "POST":
        if "addShoppingCart" in request.POST:
            shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
            if shopping_carts:
                shopping_cart = shopping_carts.first()
            else:
                shopping_cart = ShoppingCart.objects.create(myuser=myuser)
            product = Product.objects.get(id=pk)
            product.set_shoppingcard(shoppingcart=shopping_cart)
            print(request.user)
            print(product)
            return redirect('product-detail', pk)

    return redirect('product-detail', pk)"""
