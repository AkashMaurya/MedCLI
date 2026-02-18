from django.urls import path
from . import views

app_name = 'lab'

urlpatterns = [
    path('', views.lab_order_list, name='list'),
    path('tests/', views.lab_test_list, name='tests'),
    path('add/', views.lab_order_add, name='add'),
    path('<int:pk>/', views.lab_order_detail, name='detail'),
]
