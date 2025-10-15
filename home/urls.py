from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_page, name='home'),
    path('members/', views.members_page, name='members area'),

]