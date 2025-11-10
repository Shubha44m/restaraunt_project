from django.shortcuts import render, get_object_or_404
from .models import Category, MenuItem

def menu_list(request):
    categories = Category.objects.filter(is_active=True)
    menu_items = MenuItem.objects.filter(is_available=True)
    
    category_id = request.GET.get('category')
    if category_id:
        menu_items = menu_items.filter(category_id=category_id)
    
    context = {
        'categories': categories,
        'menu_items': menu_items,
        'selected_category': int(category_id) if category_id else None
    }
    return render(request, 'menu/menu_list.html', context)

def menu_item_detail(request, item_id):
    menu_item = get_object_or_404(MenuItem, id=item_id, is_available=True)
    context = {
        'item': menu_item
    }
    return render(request, 'menu/menu_item_detail.html', context)