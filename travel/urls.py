from django.urls import path
from . import views

app_name = 'travel'
urlpatterns = [
    path('', views.travel_list, name='list'),
    path('<int:pk>/', views.travel_detail, name='detail'),
]
