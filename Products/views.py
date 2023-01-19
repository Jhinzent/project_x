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

    shoppingcarts = ShoppingCart.objects.filter(myuser=request.user)
    shoppinggcart = shoppingcarts.first()
    shoppingcart_items = ShoppingCartItem.objects.filter(shopping_cart=shoppinggcart)

    try:
        category = kwargs['category']
    except KeyError:
        print()

    if(category):
        products = Product.objects.filter(type=category.replace('andsign', '&'), is_sold=False)
        for product in products:
            if not shoppingcart_items is None:
                if shoppingcart_items.filter(product=product):
                    products = Product.objects.filter(type=category.replace('andsign', '&'), is_sold=False).exclude(id=product.id)
    else:
        if request.GET.get('searched'):
            search = request.GET.get('searched')
            print("hier" + search)
            products = Product.objects.filter(title__contains=search, is_sold=False)
            for product in products:
                if not shoppingcart_items is None:
                    if shoppingcart_items.filter(product=product):
                        products = Product.objects.filter(title__contains=search, is_sold=False).exclude(id=product.id)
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

    no_page_obj = True
    size_page_obj = 0
    if len(page_obj) > 0:
        no_page_obj = False
        size_page_obj = len(products)
    return render(request, 'product-list.html', {'page_obj': page_obj,
                                                 'search': search,
                                                 'no_page_obj': no_page_obj,
                                                 'size_page_obj': size_page_obj})


def productListViewOwn(request):
    search = None
    ownProductSize = 0
    ownProduct = Product.objects.filter(myuser=request.user)

    if len(ownProduct) > 0:
        ownProductSize = 1
    page_num = request.GET.get('page', 1)
    print(page_num);
    paginator = Paginator(ownProduct, 8)

    try:
        ownproduct = paginator.page(page_num)
    except PageNotAnInteger:
        ownproduct = paginator.page(1)
    except EmptyPage:
        ownproduct = paginator.page(paginator.num_pages)

    return render(request, 'product-own.html', {'ownproduct': ownproduct, 'search': search, 'ownProductSize': ownProductSize})


def productListViewBought(request):
    search = None
    boughtProductSize = 0
    boughtProduct = Product.objects.filter(is_sold_by=request.user.id)

    if len(boughtProduct) > 0:
        boughtProductSize = 1
    page_num = request.GET.get('page', 1)
    print(page_num);
    paginator = Paginator(boughtProduct, 8)

    try:
        boughtproduct = paginator.page(page_num)
    except PageNotAnInteger:
        boughtproduct = paginator.page(1)
    except EmptyPage:
        boughtproduct = paginator.page(paginator.num_pages)

    return render(request, 'product-bought.html', {'boughtproduct': boughtproduct, 'search': search, 'boughtProductSize': boughtProductSize})


def product_detail(request, **kwargs):

    if request.method == "POST":
        if "addShoppingCart" in request.POST:
            product = Product.objects.get(id=kwargs['pk'])
            ShoppingCart.add_item(request.user, product)
            print(request.user)
            print(product)
            # return redirect('product-detail', kwargs['pk'])
            return redirect('home')
    else:
        product_id = kwargs['pk']
        product = Product.objects.get(id=product_id)
        already_in_cart = False
        context = {'that_one_product': product,
                   'already_in_cart': already_in_cart,
                   'expected_total': 0}
        myuser = request.user

        if myuser.is_authenticated:
            shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
            if shopping_carts:
                shopping_cart = shopping_carts.first()
                shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)
                for item in shopping_cart_items:
                    if item.product == product:
                        already_in_cart = True
                expected_total = shopping_cart.get_total() + product.price
                context = {'expected_total': expected_total,
                           'that_one_product': product,
                           'already_in_cart': already_in_cart}
                return render(request, 'product-detail.html', context)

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
        form = ProductForm(request.POST, request.FILES, instance=product)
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