from django.urls import path
from . import views

urlpatterns = [
    path("weather_forecast/current/", views.current_forecast, name="current_forecast"),
    path("weather_forecast", views.historical_forecast, name="historical_forecast")
]
