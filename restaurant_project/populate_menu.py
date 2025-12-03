import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant.settings')
django.setup()

from menu.models import Category, MenuItem
from django.core.files.base import ContentFile

def populate():
    # Categories
    categories = [
        {'name': 'Starters', 'description': 'Appetizers to start your meal'},
        {'name': 'Main Course', 'description': 'Hearty main dishes'},
        {'name': 'Desserts', 'description': 'Sweet treats to finish'},
        {'name': 'Beverages', 'description': 'Refreshing drinks'}
    ]

    created_categories = {}
    for cat_data in categories:
        cat, created = Category.objects.get_or_create(name=cat_data['name'], defaults={'description': cat_data['description']})
        created_categories[cat.name] = cat
        print(f"{'Created' if created else 'Found'} category: {cat.name}")

    # Menu Items
    items = [
        {
            'category': 'Starters',
            'name': 'Spring Rolls',
            'description': 'Crispy vegetable spring rolls served with sweet chili sauce',
            'price': 6.99,
            'is_vegetarian': True,
            'is_spicy': False
        },
        {
            'category': 'Starters',
            'name': 'Spicy Wings',
            'description': 'Chicken wings tossed in hot buffalo sauce',
            'price': 8.99,
            'is_vegetarian': False,
            'is_spicy': True
        },
        {
            'category': 'Main Course',
            'name': 'Grilled Salmon',
            'description': 'Fresh salmon fillet grilled to perfection with lemon butter sauce',
            'price': 18.99,
            'is_vegetarian': False,
            'is_spicy': False
        },
        {
            'category': 'Main Course',
            'name': 'Vegetable Curry',
            'description': 'Mixed vegetables in a rich aromatic curry sauce',
            'price': 14.99,
            'is_vegetarian': True,
            'is_spicy': True
        },
        {
            'category': 'Desserts',
            'name': 'Chocolate Brownie',
            'description': 'Warm chocolate brownie served with vanilla ice cream',
            'price': 7.50,
            'is_vegetarian': True,
            'is_spicy': False
        },
        {
            'category': 'Beverages',
            'name': 'Fresh Lime Soda',
            'description': 'Refreshing lime soda with mint',
            'price': 3.99,
            'is_vegetarian': True,
            'is_spicy': False
        }
    ]

    for item_data in items:
        category = created_categories.get(item_data['category'])
        if category:
            item, created = MenuItem.objects.get_or_create(
                name=item_data['name'],
                category=category,
                defaults={
                    'description': item_data['description'],
                    'price': item_data['price'],
                    'is_vegetarian': item_data['is_vegetarian'],
                    'is_spicy': item_data['is_spicy']
                }
            )
            print(f"{'Created' if created else 'Found'} item: {item.name}")

if __name__ == '__main__':
    print("Populating menu...")
    populate()
    print("Done!")
