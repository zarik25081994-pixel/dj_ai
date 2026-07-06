from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import home_view, dashboard_view, register_view

urlpatterns = [
    path('', home_view, name='home'),
    path('dashboard/', dashboard_view, name='dashboard'),
    path('register/', register_view, name='register'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),
]