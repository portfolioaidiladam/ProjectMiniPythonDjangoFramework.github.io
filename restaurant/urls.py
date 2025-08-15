from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('menu/', views.menu, name='menu'),
    path('menu_item/<int:pk>/', views.menu_item, name='menu_item'),
    path('about/', views.about, name='about'),
    path('book/', views.book, name='book'),
]