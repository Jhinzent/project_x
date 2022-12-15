from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from traitlets import Integer

from Shoppingcart.forms import PaymentForm
from Shoppingcart.models import ShoppingCart, ShoppingCartItem


def show_shopping_cart(request):
    myuser = request.user
    context = {'shopping_cart_is_empty': True}
    shopping_carts = ShoppingCart.objects.filter(myuser=myuser)

    if request.method == 'POST':
        if 'empty' in request.POST:
            ShoppingCart.objects.get(myuser=request.user).delete()

            context = {'shopping_cart_is_empty': False,
                       'shopping_cart_items': None,
                       'amount': 0}
            return render(request, 'shopping-cart.html', context)

        elif 'pay' in request.POST:
            return redirect('shopping-cart-pay')

    if shopping_carts:
        shopping_cart = shopping_carts.first()
        shopping_cart_is_empty = False
        shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)
        total = shopping_cart.get_total()
        balance = myuser.points - total
        print(balance)

        context = {'shopping_cart_is_empty': shopping_cart_is_empty,
                   'shopping_cart_items': shopping_cart_items,
                   'total': total,
                   'balance': balance}

    return render(request, 'shopping-cart.html', context)


@login_required(login_url='/useradmin/login')
def pay(request):
    myuser = request.user
    shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
    shopping_cart = shopping_carts.first()
    total = shopping_cart.get_total()
    balance = myuser.points
    shopping_cart_is_empty = True

    if request.method == 'POST':
        myuser.set_points(total)
        # Empty the shopping cart
        ShoppingCart.objects.get(myuser=myuser).delete()
        return render(request, "home.html")

    else:
        if shopping_cart:
            # shopping_cart = shopping_cart.first()
            shopping_cart_is_empty = False
            # form = PaymentForm(initial={'amount': shopping_cart.get_total()})

    context = {'shopping_cart_is_empty': shopping_cart_is_empty,
               'total': total,
               'balance': balance,
               'difference': balance - total,
               'paid': False,
               }
    return render(request, 'pay.html', context)
