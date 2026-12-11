from django.urls import path
from . import views
from django.contrib.auth import views as auth_view

urlpatterns = [
    path('', views.index, name='main'),
    path('<int:pk>/<slug:slug>/', views.class_detail, name="class_detail"),
    path('users/register/', views.register, name='register'),
    path('users/login/', auth_view.LoginView.as_view(template_name="app/login.html"), name='login'),
    path('accounts/profile/', views.accounts_profile, name='account_profile'),
    path('users/logout/', auth_view.LogoutView.as_view(), name='logout'),    
    
]
