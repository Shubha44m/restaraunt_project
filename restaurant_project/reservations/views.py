from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .forms import ReservationForm
from .models import Table, Reservation

@login_required
def reservation_list(request):
    # Get user's reservations, ordered by date and time
    user_reservations = Reservation.objects.filter(
        user=request.user
    ).order_by('-reservation_date', '-reservation_time')

    context = {
        'user_reservations': user_reservations,
    }

    return render(request, 'reservations/reservation_list.html', context)

@login_required
def reservation_create(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            # Find available table based on number of guests
            guests = form.cleaned_data['number_of_guests']
            available_tables = Table.objects.filter(
                capacity__gte=guests,
                is_available=True
            ).order_by('capacity')

            if available_tables.exists():
                table = available_tables.first()
                reservation = form.save(commit=False)
                reservation.user = request.user
                reservation.table = table
                reservation.save()

                messages.success(request, f'Reservation created successfully! Table {table.number} reserved.')
                return redirect('reservations:reservation_create')
            else:
                messages.error(request, 'No available tables for the selected number of guests.')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ReservationForm()

    # Get user's existing reservations
    user_reservations = Reservation.objects.filter(
        user=request.user,
        reservation_date__gte=timezone.now().date()
    ).order_by('reservation_date', 'reservation_time')

    context = {
        'form': form,
        'user_reservations': user_reservations,
    }

    return render(request, 'reservations/reservation_create.html', context)
