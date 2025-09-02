from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F
from django.contrib import messages
from django.utils import timezone
from decimal import Decimal

from travel.models import TravelOption
from .models import Booking

@login_required
def create_booking(request, pk):
    travel = get_object_or_404(TravelOption, pk=pk)
    if request.method == 'POST':
        seats = int(request.POST.get('seats', 1))
        if seats <= 0:
            messages.error(request, "Invalid number of seats.")
            return redirect('travel:detail', pk=pk)

        with transaction.atomic():
            travel_locked = TravelOption.objects.select_for_update().get(pk=pk)
            if travel_locked.available_seats < seats:
                messages.error(request, "Not enough seats available.")
                return redirect('travel:detail', pk=pk)
            total_price = Decimal(seats) * travel_locked.price
            travel_locked.available_seats = F('available_seats') - seats
            travel_locked.save()
            booking = Booking.objects.create(
                user=request.user,
                travel_option=travel_locked,
                number_of_seats=seats,
                total_price=total_price
            )
        messages.success(request, f"Booking confirmed (#{booking.id}).")
        return redirect('bookings:detail', pk=booking.pk)
    return render(request, 'bookings/book.html', {'travel': travel})

@login_required
def my_bookings(request):
    now = timezone.now()
    
    # Get all user bookings with related travel options
    all_bookings = request.user.bookings.select_related('travel_option').order_by('-booking_date')
    
    # Categorize bookings
    current_bookings = []
    past_bookings = []
    cancelled_bookings = []
    
    for booking in all_bookings:
        if booking.status == 'CANCELLED':
            cancelled_bookings.append(booking)
        elif booking.travel_option.date_time > now:
            current_bookings.append(booking)
        else:
            past_bookings.append(booking)
    
    context = {
        'current_bookings': current_bookings,
        'past_bookings': past_bookings,
        'cancelled_bookings': cancelled_bookings,
        'total_bookings': len(all_bookings),
        'current_count': len(current_bookings),
        'past_count': len(past_bookings),
        'cancelled_count': len(cancelled_bookings),
    }
    return render(request, 'bookings/list.html', context)

@login_required
def booking_detail(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    return render(request, 'bookings/detail.html', {'booking': booking})

@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status == 'CANCELLED':
        messages.info(request, "Booking already cancelled.")
        return redirect('bookings:list')
    with transaction.atomic():
        travel_locked = TravelOption.objects.select_for_update().get(pk=booking.travel_option_id)
        travel_locked.available_seats = F('available_seats') + booking.number_of_seats
        travel_locked.save()
        booking.status = 'CANCELLED'
        booking.save()
    messages.success(request, "Booking cancelled.")
    return redirect('bookings:list')
