from django.urls import path
from . import views

urlpatterns = [
    path('registration/', views.register, name='registration'),
    path('login/', views.signin, name='login'),   
    path('signin/', views.signin, name='signin'), 
    path('logout/', views.user_logout, name='logout'),
]
