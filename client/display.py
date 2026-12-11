import sys
import requests

def format_forecast(forecast):
 
    max_temp = forecast.get("daily")["temperature_2m_max"][0]
    dates = forecast.get("daily")["time"]
    min_temp = forecast.get("daily")["temperature_2m_min"][0]
    codes = forecast.get("daily")["weathercode"]
    latitude = forecast.get("latitude")
    longitude = forecast.get("longitude")

    print(f" Forecast for the following area: {latitude}, {longitude}\n")
    print(f" Applicable Dates: {dates}\n")
    print(f" Conditions: {codes}\n")
    print(f"Max Daily Temps: {max_temp}\n")
    print(f"Min Daily Temps: {min_temp}\n")


def display_forecast(forecasts):
    """Print a formatted list of earthquakes to the terminal.

    Args:
        quakes: List of parsed earthquake dicts.
        formatter: Optional formatting function (defaults to format_earthquake).
    """


    if not forecasts:
        print("\nNo Forecasts found matching your criteria.")
        return

    print(f"\n{len(forecasts)} forecasts(s) found:\n")
    print("-" * 72)
    for forecast in forecasts:
        format_forecast(forecasts)
    print("-" * 72)


def display_summary(forecasts):
    """Print summary statistics about a list of earthquakes.

    Args:
        quakes: List of parsed earthquake dicts.
    """
    if not forecasts:
        return

    avg_temp = sum(forecasts["daily"]["temperature_2m_min"]) / len(forecasts)
    max_mag = max(forecasts["daily"]["temperature_2m_max"])

    print(f"\nSummary:")
    print(f"  Total:              {len(forecasts)} collected forecasts")
    print(f"  Highest Temperature:  {max_mag} C")
    print(f"  Average temperature:  {avg_temp:.1f} C")


    
