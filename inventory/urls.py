from django.urls import path
from . import views

app_name = 'inventory'

urlpatterns = [
    path('', views.medicine_list, name='list'),
    path('add/', views.medicine_add, name='add'),
    path('<int:pk>/', views.medicine_detail, name='detail'),
    path('alerts/', views.medicine_alerts, name='alerts'),
]
