from django.urls import path
from . import views  # tüm fonksiyonları topluca import et

urlpatterns = [
    path('', views.index, name='index'),  # sadece index var
]
