from django.urls import path
from . import views

app_name = 'chat'

urlpatterns = [
    path('', views.message_list, name='list'),
    path('tickets/', views.ticket_list, name='tickets'),
]
