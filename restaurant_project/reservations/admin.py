from django.contrib import admin
from .models import Table, Reservation

@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ['number', 'table_type', 'capacity', 'is_available']
    list_filter = ['table_type', 'is_available']

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['user', 'table', 'reservation_date', 'reservation_time', 'number_of_guests']
    list_filter = ['reservation_date']