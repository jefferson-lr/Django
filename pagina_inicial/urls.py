from django.urls import path
from . import views

urlpatterns = [
    path('cartas/', views.ver_cartas, name='ver_cartas'),
    path('golem/', views.ver_golem, name = 'ver_golem'),
    ]

