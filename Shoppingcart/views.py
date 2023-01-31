from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from traitlets import Integer

from Shoppingcart.models import ShoppingCart, ShoppingCartItem

#Maren
def delete_item(request, **kwargs):
    item_id = kwargs['pk']
    # If the request method is POST, delete the item from the database
    if request.method == 'POST':
        ShoppingCartItem.objects.filter(id=item_id).delete()

        # Redirect to the shopping-cart-show page
        return redirect('shopping-cart-show')

    # If the request method is not POST, render the shopping-cart-item-delete page
    else:
        # Get the item with the given id
        that_one_item_in_my_function_based_view = ShoppingCartItem.objects.get(id=item_id)
        # Create a context object with the item
        context = {'that_one_item': that_one_item_in_my_function_based_view}
        # Render the shopping-cart-item-delete page with the context object
        return render(request, 'shopping-cart-item-delete.html', context)


#Sandra
# Login requirement for the view function 'show_shopping_cart'
@login_required(login_url='/useradmin/login')
def show_shopping_cart(request):
    # Initialize balance as 0
    balance = 0

    # Check if the request method is POST
    if request.method == 'POST':
        # Check if the request contains a value of 'empty'
        if 'empty' in request.POST:
            # Delete the shopping cart associated with the current user
            ShoppingCart.objects.get(myuser=request.user).delete()

            # Set context variables to display an empty shopping cart
            context = {'shopping_cart_is_empty': True,
                       'shopping_cart_items': None,
                       'amount': 0}
            return render(request, 'shopping-cart.html', context)

        # Check if the request contains a value of 'pay'
        elif 'pay' in request.POST:
            # Redirect to the payment page
            return redirect('shopping-cart-pay')

    else:
        # Initialize default context variables for an empty shopping cart
        shopping_cart_is_empty = True
        shopping_cart_items = None
        total = Integer(0)

        # Get the current user
        myuser = request.user

        # Check if the user is authenticated
        if myuser.is_authenticated:
            # Get the shopping cart associated with the current user
            shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
            if shopping_carts:
                shopping_cart = shopping_carts.first()
                shopping_cart_is_empty = False
                shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)
                total = shopping_cart.get_total()
                balance = myuser.points - total

            # Set context variables for the shopping cart and user information
            context = {'shopping_cart_is_empty': shopping_cart_is_empty,
                        'shopping_cart_items': shopping_cart_items,
                        'total': total,
                        'balance': balance}

            # Render the shopping cart template with the context variables
            return render(request, 'shopping-cart.html', context)

#Maren
@login_required(login_url='/useradmin/login')
def pay(request):
    # Get the current user
    myuser = request.user

    # Get the shopping cart for the current user
    shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
    shopping_cart = shopping_carts.first()

    # Get all items in the shopping cart
    shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)

    # Get the total of the shopping cart
    if shopping_cart:
        total = shopping_cart.get_total()
    else:
        total = 0

    # Get the balance of the current user
    balance = myuser.points

    # Initialize the shopping cart status
    shopping_cart_is_empty = True
    paid = False

    # Check if the request method is POST
    if request.method == 'POST':
        # Deduct the total from the user's balance
        myuser.set_points(total)

        # Loop through all items in the shopping cart
        for x in shopping_cart_items:
            x.product.set_points()
            x.product.set_is_sold()
            x.product.set_is_sold_by(myuser.id)

            # Delete the item from the shopping cart
            ShoppingCartItem.objects.filter(product=x.product).delete()

        # Set the paid flag to True
        paid = True

        # Delete the shopping cart
        ShoppingCart.objects.get(myuser=myuser).delete()

    else:
        if shopping_cart:
            # shopping_cart = shopping_cart.first()
            shopping_cart_is_empty = False

    # Create context for the template
    context = {'shopping_cart_is_empty': shopping_cart_is_empty,
               'total': total,
               'balance': balance,
               'difference': balance - total,
               'paid': paid,
               'shopping_cart_items': shopping_cart_items
               }

    # Render the template with the context
    return render(request, 'pay.html', context)
