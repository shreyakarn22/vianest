from django.contrib import admin
from .models import TravelOption

@admin.register(TravelOption)
class TravelOptionAdmin(admin.ModelAdmin):
    list_display = ('travel_id', 'travel_type', 'source', 'destination', 'date_time', 'price', 'available_seats')
    list_filter = ('travel_type', 'source', 'destination')
    search_fields = ('travel_id','source','destination')
