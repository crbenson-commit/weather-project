import requests

API_BASE_URL = "http://localhost:8000/"

def get_forecast():
    response = requests.get(f"{API_BASE_URL}/weather_forecast/", timeout=5)
    response.raise_for_status()
    return response.json().get("events", [])

def get_current_forecast():
    response = requests.get(f"{API_BASE_URL}/weather_forecast/current/", timeout=15)
    response.raise_for_status()
    return response.json().get("earthquakes", [])