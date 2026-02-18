from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('', views.bill_list, name='list'),
    path('add/', views.bill_add, name='add'),
    path('<int:pk>/', views.bill_detail, name='detail'),
]
