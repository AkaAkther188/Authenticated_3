from django.urls import path
from .views import dashboard, home, add_product, edit_product, delete_product

urlpatterns = [
    path('dashboard/', dashboard, name='dashboard'),
    path("home/", home, name="home"),
    path('add/', add_product, name='add_product'),
    path('edit/<int:id>/', edit_product, name='edit_product'),
    path('delete/<int:id>/', delete_product, name='delete_product'),
]