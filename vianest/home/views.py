# home/views.py
from django.shortcuts import render
from travel.models import TravelOption
from travel.forms import TravelSearchForm
from django.db.models import Q
from django.utils import timezone
from datetime import datetime, timedelta

def index(request):
    # show simplified hero + search form and featured upcoming trips
    form = TravelSearchForm(request.GET or None)

    # featured = next 6 upcoming trips (soonest)
    featured = TravelOption.objects.filter(
        date_time__gte=timezone.now()
    ).order_by('date_time')[:6]

    # If user submitted quick search from homepage redirect to travel list by preserving GET params
    if request.GET:
        return render(request, 'home.html', {
            'form': form,
            'featured': featured,
            'search_submitted': True
        })

    context = {
        'form': form,
        'featured': featured,
        'search_submitted': False
    }
    return render(request, 'home.html', context)
