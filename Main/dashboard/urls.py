from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.redirect_after_login, name='redirect_after_login'),
    path('entrepreneur/', views.entrepreneur_home, name='entrepreneur_home'),
    path('government/', views.government_home, name='government_home'),
]