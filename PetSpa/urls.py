from django.urls import path
from . import views

urlspatterns = [
    path('', views.index, name='index'),
    path('base/', views.base, name='base'),
    path('header/', views.header, name='header'),
    path('footer/', views.footer, name='footer'),

]