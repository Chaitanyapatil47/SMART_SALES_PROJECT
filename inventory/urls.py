# inventory/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('api/forecast/<int:product_id>/', views.get_forecast_data, name='api_forecast'),
]