from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from traitlets import Integer

from Shoppingcart.models import ShoppingCart, ShoppingCartItem


def delete_item(request, **kwargs):
    item_id = kwargs['pk']
    if request.method == 'POST':
        ShoppingCartItem.objects.filter(id=item_id).delete()

        return redirect('shopping-cart-show')

    else:
        that_one_item_in_my_function_based_view = ShoppingCartItem.objects.get(id=item_id)
        context = {'that_one_item': that_one_item_in_my_function_based_view}
        return render(request, 'shopping-cart-item-delete.html', context)


@login_required(login_url='/useradmin/login')
def show_shopping_cart(request):
    balance = 0
    if request.method == 'POST':
        if 'empty' in request.POST:
            ShoppingCart.objects.get(myuser=request.user).delete()

            context = {'shopping_cart_is_empty': True,
                       'shopping_cart_items': None,
                       'amount': 0}
            return render(request, 'shopping-cart.html', context)

        elif 'pay' in request.POST:
            return redirect('shopping-cart-pay')

    else:
        shopping_cart_is_empty = True
        shopping_cart_items = None
        total = Integer(0)

        myuser = request.user
        if myuser.is_authenticated:
            shopping_carts = ShoppingCart.objects.filter(myuser=myuser)
            if shopping_carts:
                shopping_cart = shopping_carts.first()
                shopping_cart_is_empty = False
                shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)
                total = shopping_cart.get_total()
                balance = myuser.points - total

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
    shopping_cart_items = ShoppingCartItem.objects.filter(shopping_cart=shopping_cart)
    if shopping_cart:
        total = shopping_cart.get_total()
    else:
        total = 0
    balance = myuser.points
    shopping_cart_is_empty = True
    paid = False

    if request.method == 'POST':
        myuser.set_points(total)
        for x in shopping_cart_items:
            print("was genau ist das ")
            x.product.set_points()
            x.product.set_is_sold()
            x.product.set_is_sold_by(myuser.id)
            ShoppingCartItem.objects.filter(product=x.product).delete()
        # shopping_cart.get_points()
        # Empty the shopping cart
        paid = True
        ShoppingCart.objects.get(myuser=myuser).delete()

        context = {''}

    else:
        if shopping_cart:
            # shopping_cart = shopping_cart.first()
            shopping_cart_is_empty = False
            # form = PaymentForm(initial={'amount': shopping_cart.get_total()})

    context = {'shopping_cart_is_empty': shopping_cart_is_empty,
               'total': total,
               'balance': balance,
               'difference': balance - total,
               'paid': paid,
               'shopping_cart_items': shopping_cart_items
               }
    return render(request, 'pay.html', context)
