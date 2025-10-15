from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventory_page, name='inventory'),
    path('cars/', views.cars_page, name='cars'),
]
