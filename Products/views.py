from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.generic import ListView, CreateView, UpdateView

from Shoppingcart.models import ShoppingCart, ShoppingCartItem
from .forms import ProductForm

from Products.models import Product


def productListView(request, **kwargs):
    category = None
    search = None
    shoppingcart_items = None
    shoppingcarts = ShoppingCart.objects.filter(myuser=request.user)
    shoppinggcart = shoppingcarts.first()
    shoppingcart_items = ShoppingCartItem.objects.filter(shopping_cart=shoppinggcart)

    try:
        category = kwargs['category']
    except KeyError:
        print()

    if(category):
        products = Product.objects.filter(type=category.replace('andsign', '&'))
        for product in products:
            if not shoppingcart_items is None:
                if shoppingcart_items.filter(product=product):
                    products = Product.objects.filter(is_sold=False).exclude(id=product.id)
    else:
        if request.GET.get('searched'):
            search = request.GET.get('searched')
            print("hier" + search)
            products = Product.objects.filter(title__contains=search)
            for product in products:
                if not shoppingcart_items is None:
                    if shoppingcart_items.filter(product=product):
                        products = Product.objects.filter(is_sold=False).exclude(id=product.id)
        else:
            products = Product.objects.filter(is_sold=False)
            for product in products:
                if not shoppingcart_items is None:
                    if shoppingcart_items.filter(product=product):
                        products = Product.objects.filter(is_sold=False).exclude(id=product.id)


    page_num = request.GET.get('page', 1)
    print(page_num);
    paginator = Paginator(products, 8)

    try:
        page_obj = paginator.page(page_num)
    except PageNotAnInteger:
        page_obj = paginator.page(1)
    except EmptyPage:
        page_obj = paginator.page(paginator.num_pages)

    return render(request, 'product-list.html', {'page_obj': page_obj, 'search': search})

def productListViewOwn(request):
    search = None

    ownProduct = Product.objects.filter(myuser=request.user)

    page_num = request.GET.get('page', 1)
    print(page_num);
    paginator = Paginator(ownProduct, 8)

    try:
        ownproduct = paginator.page(page_num)
    except PageNotAnInteger:
        ownproduct = paginator.page(1)
    except EmptyPage:
        ownproduct = paginator.page(paginator.num_pages)

    return render(request, 'product-own.html', {'ownproduct': ownproduct, 'search': search})

def productListViewBought(request):
    search = None

    boughtProduct = Product.objects.filter(is_sold_by=request.user.id)

    page_num = request.GET.get('page', 1)
    print(page_num);
    paginator = Paginator(boughtProduct, 8)

    try:
        boughtproduct = paginator.page(page_num)
    except PageNotAnInteger:
        boughtproduct = paginator.page(1)
    except EmptyPage:
        boughtproduct = paginator.page(paginator.num_pages)

    return render(request, 'product-bought.html', {'boughtproduct': boughtproduct, 'search': search})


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