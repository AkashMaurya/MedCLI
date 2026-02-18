from django.urls import path
from . import views

app_name = 'emr'

urlpatterns = [
    path('', views.record_list, name='list'),
    path('add/', views.record_add, name='add'),
    path('<int:pk>/', views.record_detail, name='detail'),
]
