from django.shortcuts import render
from django.http import JsonResponse

import requests
from requests.exceptions import RequestException
from . import models
from . import openmateo_service
from .models import forecast

def forecast_detail(request, start_time):
    try:
        latitude = request.GET.get("latitude")
        longitude = request.GET.get("longitude")
        forecast = forecast.objects.get(start_time=start_time, latitude=latitude, longitude=longitude)
    except forecast.DoesNotExist:
        return JsonResponse({"error": "Forecast not found"}, status=404)

    return JsonResponse({"data": {
        "id": forecast.start_time,
        "latitude": forecast.latitude,
        "longitude": forecast.longitude,
        "forecast_length": forecast.forecast_length,
        "conditions": forecast.conditions,
        "current_temperature": forecast.current_temperature,
        "max_daily_temperature": forecast.max_daily_temperature,
        "min_daily_temperature": forecast.min_daily_temperature
    }})


def current_forecast(request):
    """GET /weather_forecast/current/ — get the current weather forecast."""
    #input parameters require
    latitude = request.GET.get("latitude", default=32.00)
    longitude = request.GET.get("longitude", default =-118)
    forecast_length = request.GET.get("forecast_length", 7)  # Default to 7 days if not provided
    
    if not latitude or not longitude:
        return JsonResponse({"error": "Latitude and longitude parameters are required"}, status=400)
    
    try:
        forecast_data = openmateo_service.get_weather_forecast(latitude, longitude, forecast_length)
        return JsonResponse(forecast_data)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=503)

def historical_forecast(request):
    """GET /weather_forecast/ — get the historical weather forecast."""
    start_date = request.GET.get("start_date")  # Default to a specific date if not provided
    forecast_length = request.GET.get("forecast_length", 7)  # Default to 7 days if not provided
    if not start_date:
        return JsonResponse({"error": "Need starting date"})
    
    try:
        historical_data = seeded_weather.get(start_date)
        return JsonResponse(historical_data)
    except Exception as e:
        return JsonResponse({"error": str(e)}, status=503)