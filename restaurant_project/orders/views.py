from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Order, OrderItem
from menu.models import MenuItem
from django.db import transaction

@login_required
def add_to_cart(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id, is_available=True)
    order, created = Order.objects.get_or_create(user=request.user, status='pending', defaults={'total_price': 0.00, 'status': 'pending'})
    order_item, created = OrderItem.objects.get_or_create(order=order, menu_item=menu_item, defaults={'quantity': 1, 'price': menu_item.price, 'total_price': menu_item.price * 1})
    if not created:
        order_item.quantity += 1
        order_item.total_price = order_item.quantity * menu_item.price
        order_item.save()
    order.total_price = sum(item.total_price for item in order.items.all())
    order.save()
    messages.success(request, f"{menu_item.name} added to cart!")
    return redirect('menu:menu_list')  # Redirect to menu list or cart page

@login_required
def order_list(request):
    orders = request.user.order_set.all().order_by('-created_at')
    context = {
        'orders': orders
    }
    return render(request, 'orders/order_list.html', context)

@login_required
def cart(request):
    order = Order.objects.filter(user=request.user, status='pending').first()
    context = {
        'order': order,
        'order_items': order.items.all() if order else []
    }
    return render(request, 'orders/cart.html', context)

@login_required
def update_cart_item(request, item_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__status='pending')

        if quantity > 0:
            order_item.quantity = quantity
            order_item.total_price = order_item.quantity * order_item.price
            order_item.save()
        else:
            order_item.delete()

        # Update order total
        order = order_item.order if hasattr(order_item, 'order') else Order.objects.filter(user=request.user, status='pending').first()
        if order:
            order.total_price = sum(item.total_price for item in order.items.all())
            order.save()

        messages.success(request, "Cart updated successfully!")

    return redirect('orders:cart')

@login_required
def remove_cart_item(request, item_id):
    order_item = get_object_or_404(OrderItem, id=item_id, order__user=request.user, order__status='pending')
    order = order_item.order
    order_item.delete()

    # Update order total
    order.total_price = sum(item.total_price for item in order.items.all())
    order.save()

    messages.success(request, f"{order_item.menu_item.name} removed from cart!")
    return redirect('orders:cart')
