from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def order_list(request):
    orders = request.user.order_set.all().order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})