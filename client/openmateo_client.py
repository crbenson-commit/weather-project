import requests
from datetime import datetime, timedelta, timezone

BASE_URL = "https://api.open-meteo.com/v1/forecast"

def fetch_weather_forecast(latitude, longitude, forecast_length):
    """Fetch weather forecast data from Open-Meteo API."""
    end_date = (datetime.now(timezone.utc) + timedelta(days=forecast_length)).strftime("%Y-%m-%d")
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,temperature_2m_min,weathercode",
        "timezone": "auto",
        "start_date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "end_date": end_date,
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Error fetching weather data: {e}")