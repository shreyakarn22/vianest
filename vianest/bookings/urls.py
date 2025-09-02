from django.urls import path
from . import views

app_name = 'bookings'
urlpatterns = [
    path('', views.my_bookings, name='list'),
    path('create/<int:pk>/', views.create_booking, name='create'),
    path('<int:pk>/', views.booking_detail, name='detail'),
    path('cancel/<int:pk>/', views.cancel_booking, name='cancel'),
]
