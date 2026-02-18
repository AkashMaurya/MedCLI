from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('', views.appointment_list, name='list'),
    path('calendar/', views.appointment_calendar, name='calendar'),
    path('add/', views.appointment_add, name='add'),
    path('<int:pk>/', views.appointment_detail, name='detail'),
]
