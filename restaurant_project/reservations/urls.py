from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.reservation_create, name='reservation_create'),
    path('list/', views.reservation_list, name='reservation_list'),
]
