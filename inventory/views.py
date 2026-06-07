# inventory/views.py
from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Product
from .ml_models import forecast_sales

# 1. The Secure Dashboard View
@login_required(login_url='login')
def dashboard(request):
    products = Product.objects.all()
    return render(request, 'inventory/dashboard.html', {'products': products})

# 2. The ARIMA Forecasting API
def get_forecast_data(request, product_id):
    # Trigger the ML model
    predictions = forecast_sales(product_id, steps=7)
    
    # Catch the error message if data is insufficient
    if isinstance(predictions, str): 
        return JsonResponse({'error': predictions}, status=400)
        
    # Generate the X-axis labels (Day 1, Day 2, etc.)
    days = [f'Day {i+1}' for i in range(len(predictions))]
    
    # Send the data back to the frontend Chart.js
    return JsonResponse({'forecast': predictions, 'days': days})