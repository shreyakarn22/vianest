from django.shortcuts import render, get_object_or_404
from .models import TravelOption
from .forms import TravelSearchForm
from django.db.models import Q
from django.utils import timezone

def travel_list(request):
    form = TravelSearchForm(request.GET or None)
    qs = TravelOption.objects.all()

    if form.is_valid():
        ttype = form.cleaned_data.get('travel_type')
        src = form.cleaned_data.get('source')
        dest = form.cleaned_data.get('destination')
        date = form.cleaned_data.get('date')
        q = form.cleaned_data.get('q')

        # Apply filters
        if ttype:
            qs = qs.filter(travel_type=ttype)
        if src:
            qs = qs.filter(source=src)
        if dest:
            qs = qs.filter(destination=dest)
        if date:
            qs = qs.filter(date_time__date=date)
        if q:
            # Enhanced search across multiple fields
            qs = qs.filter(
                Q(travel_id__icontains=q) | 
                Q(source__icontains=q) | 
                Q(destination__icontains=q) |
                Q(travel_type__icontains=q)
            )

    # Order by date (upcoming first)
    qs = qs.filter(date_time__gte=timezone.now()).order_by('date_time')
    
    # Debug information
    debug_info = {
        'total_results': qs.count(),
        'filters_applied': {
            'travel_type': ttype if 'ttype' in locals() else None,
            'source': src if 'src' in locals() else None,
            'destination': dest if 'dest' in locals() else None,
            'date': date if 'date' in locals() else None,
            'search_query': q if 'q' in locals() else None,
        }
    }

    context = {
        'travels': qs,
        'form': form,
        'debug_info': debug_info,
        'total_count': qs.count()
    }
    return render(request, 'travel/list.html', context)

def travel_detail(request, pk):
    travel = get_object_or_404(TravelOption, pk=pk)
    return render(request, 'travel/detail.html', {'travel': travel})
