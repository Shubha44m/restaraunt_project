import os
import django
from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from menu.models import MenuItem, Category
from orders.models import Order, OrderItem

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant.settings')
django.setup()

User = get_user_model()

def test_add_to_cart():
    # Create test user
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={'email': 'test@example.com'}
    )
    if created:
        user.set_password('password123')
        user.save()

    # Create test category and menu item
    category, _ = Category.objects.get_or_create(name='Test Category', is_active=True)
    menu_item, _ = MenuItem.objects.get_or_create(
        name='Test Item',
        category=category,
        price=10.00,
        is_available=True,
        defaults={'description': 'Test description'}
    )

    # Create client and login
    client = Client()
    client.login(username='testuser', password='password123')

    # Test add to cart
    url = reverse('orders:add_to_cart', args=[menu_item.id])
    response = client.get(url)

    print(f"Add to cart response status: {response.status_code}")
    print(f"Redirect URL: {response.url}")

    # Check if order was created
    order = Order.objects.filter(user=user, status='pending').first()
    if order:
        print(f"Order created: {order.id}, total_price: {order.total_price}")
        order_items = OrderItem.objects.filter(order=order)
        print(f"Order items: {len(order_items)}")
        for item in order_items:
            print(f"  - {item.menu_item.name}: qty {item.quantity}, total {item.total_price}")
    else:
        print("No pending order found")

    # Test cart view
    cart_url = reverse('orders:cart')
    cart_response = client.get(cart_url)
    print(f"Cart view status: {cart_response.status_code}")

if __name__ == '__main__':
    test_add_to_cart()
