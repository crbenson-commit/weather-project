import requests

"""Pure functions for parsing, filtering, and sorting earthquake data."""

from datetime import datetime, timedelta, timezone

def parse_forecast(forecast):

    longitude = forecast.get("latitude", {})
    latitude = forecast.get("latitude", {})
    start_time = forecast.get("daily")["time"][0]
    forecast_length = forecast.get("daily").get("time").length()

    max_daily_temperature = forecast.get("daily").get("temperature_2m_max", None)
    min_daily_temperature = forecast.get("daily").get("temperature_2m_min", None)
    conditions = forecast.get("daily").get("weathercode", 0)

    current_temperture = forecast.get("daily").get("temperature_2m_max")[0] + forecast.get("daily").get("temperature_2m_min")[0] / 2


    return {
        "start_date":start_time,
        "longitude": longitude,
        "latitude": latitude,
        "forecast_length": forecast_length,
        "conditions" : conditions,
        "current_temperature": current_temperture,
        "max_daily_temperature": max_daily_temperature,
        "min_daily_temperuture": min_daily_temperature,
    }

def filter_by_wmocode(forecasts, code):
    """Filter earthquakes by WMO .

    Args:
        quakes: List of parsed earthquake dicts.
        min_mag: Minimum magnitude threshold (inclusive).

    Returns:
        A new list containing only earthquakes with magnitude == WMO Code.
    """
    return [q for q in forecasts if q.get("conditions", 0) == code]


def filter_by_location(forecasts, latitude, longitude):
    """Filter forecasts by a latitude and longitude.

    Args:
        forecasts: List of parsed earthquake dicts.
        latitutde: latitude of the forecast location.
        longitude: longitude of the forecast location

    Returns:
        A new list containing only forecasts whose place contains the location.
    """
    return [q for q in forecasts if latitude in q.get("latitude")  and longitude in q.get("longitude")]