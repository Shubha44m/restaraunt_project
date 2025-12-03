import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'restaurant.settings')
django.setup()

from menu.models import MenuItem

def update_images():
    image_map = {
        'Spring Rolls': 'menu_items/spring_rolls.png',
        'Spicy Wings': 'menu_items/spicy_wings.png',
        'Grilled Salmon': 'menu_items/grilled_salmon.png',
        'Vegetable Curry': 'menu_items/vegetable_curry.png',
        'Chocolate Brownie': 'menu_items/chocolate_brownie.png',
        'Fresh Lime Soda': 'menu_items/fresh_lime_soda.png',
    }

    for name, image_path in image_map.items():
        updated_count = MenuItem.objects.filter(name=name).update(image=image_path)
        if updated_count > 0:
            print(f"Updated image for {name} ({updated_count} items)")
        else:
            print(f"Item {name} not found")

if __name__ == '__main__':
    update_images()
