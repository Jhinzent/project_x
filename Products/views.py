from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.views.generic import ListView, CreateView, UpdateView

from Shoppingcart.models import ShoppingCart, ShoppingCartItem
from .forms import ProductForm

from Products.models import Product

# Phillipp
# view function to display products in the shopping cart
def productListView(request, **kwargs):
    # initialize category and search variables
    category = None
    search = None

    # retrieve shopping cart related to current user
    shoppingcarts = ShoppingCart.objects.filter(myuser=request.user)
    shoppinggcart = shoppingcarts.first() # get first cart
    shoppingcart_items = ShoppingCartItem.objects.filter(shopping_cart=shoppinggcart)

    # try to retrieve category from keyword arguments
    try:
        category = kwargs['category']
    except KeyError:
        # if category not found in keyword arguments, do nothing
        print()

    # if category exists
    if(category):
        # filter products based on category and is_sold=False
        products = Product.objects.filter(type=category.replace('andsign', '&'), is_sold=False)
        # exclude already added to shopping cart items from products
        for product in products:
            if not shoppingcart_items is None:
                if shoppingcart_items.filter(product=product):
                    products = Product.objects.filter(type=category.replace('andsign', '&'), is_sold=False).exclude(id=product.id)
    # if category not exists
    else:
        # check if search exists in GET request
        if request.GET.get('searched'):
            # retrieve search keyword
            search = request.GET.get('searched')
            # filter products based on search keyword and is_sold=False
            products = Product.objects.filter(title__contains=search, is_sold=False)
            # exclude already added to shopping cart items from products
            for product in products:
                if not shoppingcart_items is None:
                    if shoppingcart_items.filter(product=product):
                        products = Product.objects.filter(title__contains=search, is_sold=False).exclude(id=product.id)
        # if search not exists in GET request
        else:
            # filter all products with is_sold=False
            products = Product.objects.filter(is_sold=False)
            # exclude already added to shopping cart items from products
            for product in products:
                if not shoppingcart_items is None:
                    if shoppingcart_items.filter(product=product):
                        products = Product.objects.filter(is_sold=False).exclude(id=product.id)

    # retrieve current page number from GET request
    page_num = request.GET.get('page', 1)
    # create paginator object with 8 products per page
    paginator = Paginator(products, 8)

    try:
        # retrieve current page object
        page_obj = paginator.page(page_num)
    except PageNotAnInteger:
        # if page number not an integer, set to first page
        page_obj = paginator.page(1)
    except EmptyPage:
        # if page is empty, set to last page
        page_obj = paginator.page(paginator.num_pages)

    # check if no page object
    no_page_obj = True
    # retrieve number of products
    size_page_obj = 0
    if len(page_obj) > 0:
        no_page_obj = False
        size_page_obj = len(products)
    return render(request, 'product-list.html', {'page_obj': page_obj,
                                                 'search': search,
                                                 'no_page_obj': no_page_obj,
                                                 'size_page_obj': size_page_obj})


#Phillipp
# Definition of the productListViewOwn function
def productListViewOwn(request):
    # Initialize search to None
    search = None
    # Initialize ownProductSize to 0
    ownProductSize = 0
    # Get a queryset of Product objects that belong to the current user
    ownProduct = Product.objects.filter(myuser=request.user)

    # If the queryset is not empty
    if len(ownProduct) > 0:
        # Set ownProductSize to 1
        ownProductSize = 1

    # Get the current page number from the GET request, defaulting to 1
    page_num = request.GET.get('page', 1)

    # Debugging line to print the current page number
    print(page_num);

    # Create a paginator for the queryset with 8 items per page
    paginator = Paginator(ownProduct, 8)

    try:
        # Get the current page of items
        ownproduct = paginator.page(page_num)
    except PageNotAnInteger:
        # If the page number is not an integer, show the first page
        ownproduct = paginator.page(1)
    except EmptyPage:
        # If the page is out of range, show the last page
        ownproduct = paginator.page(paginator.num_pages)

    # Render the product-own.html template with the queryset, search value, and ownProductSize
    return render(request, 'product-own.html', {'ownproduct': ownproduct, 'search': search, 'ownProductSize': ownProductSize})

#Phillipp
# This function implements the view for a list of products that the current user has bought.
def productListViewBought(request):
    # Initialize the search variable to None
    search = None

    # Initialize the boughtProductSize variable to 0
    boughtProductSize = 0

    # Get all products that have been sold by the current user (using the user's id)
    boughtProduct = Product.objects.filter(is_sold_by=request.user.id)

    # Check if the list of bought products is not empty
    if len(boughtProduct) > 0:
        # If the list is not empty, set boughtProductSize to 1
        boughtProductSize = 1

    # Get the page number from the GET request or set it to 1 if not provided
    page_num = request.GET.get('page', 1)

    # Debugging line - prints the current page number
    print(page_num)

    # Create a Paginator object with 8 products per page
    paginator = Paginator(boughtProduct, 8)

    try:
        # Get the current page of products
        boughtproduct = paginator.page(page_num)
    except PageNotAnInteger:
        # If the page number is not an integer, show the first page
        boughtproduct = paginator.page(1)
    except EmptyPage:
        # If the page is empty, show the last page
        boughtproduct = paginator.page(paginator.num_pages)

    # Render the "product-bought.html" template, passing the bought products, search, and boughtProductSize variables
    return render(request, 'product-bought.html',
                  {'boughtproduct': boughtproduct, 'search': search, 'boughtProductSize': boughtProductSize})

#Maren
def product_detail(request, **kwargs):

    # Check if the request method is POST
    if request.method == "POST":

        # Check if the request has the "addShoppingCart" parameter
        if "addShoppingCart" in request.POST:

            # Get the product with the specified primary key
            product = Product.objects.get(id=kwargs['pk'])

            # Add the product to the shopping cart of the user
            ShoppingCart.add_item(request.user, product)

            # Redirect the user to the home page
            return redirect('home')

    # If the request method is not POST
    else:

        # Get the primary key of the product
        product_id = kwargs['pk']

        # Get the product with the specified primary key
        product = Product.objects.get(id=product_id)

        # Flag indicating whether the product is already in the shopping cart
        already_in_cart = False

        # Initialize the context dictionary
        context = {'that_one_product': product,
                   'already_in_cart': already_in_cart,
                   'expected_total': 0}

        # Get the current user
        myuser = request.user

        # Check if the user is authenticated
        if myuser.is_authenticated:

            # Get the shopping cart of the user
            shopping_carts = ShoppingCart.objects.filter(myuser=myuser)

            # Check if the user has a shopping cart
            if shopping_carts:

                # Get the first shopping cart of the user
                shopping_cart = shopping_carts.first()

                # Get the items in the shopping cart
                shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)

                # Check if the product is already in the shopping cart
                for item in shopping_cart_items:
                    if item.product == product:
                        already_in_cart = True

                # Calculate the expected total after adding the product to the shopping cart
                expected_total = shopping_cart.get_total() + product.price

                # Update the context dictionary with the expected total and the updated flag
                context = {'expected_total': expected_total,
                           'that_one_product': product,
                           'already_in_cart': already_in_cart}

                # Render the product detail template with the updated context
                return render(request, 'product-detail.html', context)

        # If the user is not authenticated, render the product detail template with the initial context
        return render(request, 'product-detail.html', context)


#Sandra
class ProductCreateView(CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'product-create.html'
    success_url = reverse_lazy('product-list')

    def form_valid(self, form):
        form.instance.myuser = self.request.user
        return super().form_valid(form)

#Laura
def product_delete(request, **kwargs):
    product_id = kwargs['pk']
    if request.method == 'POST':
        Product.objects.filter(id=product_id).delete()

        return redirect('product-list')

    else:
        that_one_product_in_my_function_based_view = Product.objects.get(id=product_id)
        context = {'that_one_product': that_one_product_in_my_function_based_view}
        return render(request, 'product-delete.html', context)

#Maren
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

#Phillipp
def add_item(request, pk):
    if request.method == "POST":
        if "addShoppingCart" in request.POST:
            product = Product.objects.get(id=pk)
            ShoppingCart.add_item(request.user, product)
            print(request.user)
            print(product)
            return redirect('product-detail', pk)
    return redirect('product-detail', pk)