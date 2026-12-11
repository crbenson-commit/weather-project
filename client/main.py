"""Client application entry point."""
import sys

import requests.exceptions
from openmateo_client import fetch_weather_forecast
from api_client import get_forecast, get_current_forecast
from weather_filter import (
    parse_forecast,
    filter_by_wmocode,
    filter_by_location,
)
from display import (format_forecast, 
                    display_summary )


def parse_args(args):
    print(args)
    """Parse command-line arguments into an options dict.

    Supported flags:
        --current           Outputs only 1 day forecast
        --latitude FLOAT    Takes in latitude 
        --longitude FLOAT   Takes in longitude
    """
    options = {
        "current": False,
        "latitude": None,
        "longitude": None,
    }

    i = 0
    while i < len(args):
        if args[i] == "--current":
            options["current"] = True
            i += 1
        elif args[i] == "--latitude" and i + 1 < len(args):
            options["latitude"] = args[i + 1]
            i += 2
        elif args[i] == "--longitude" and i + 1 < len(args):
            options["longitude"] = (args[i + 1])
            i += 2
        else:
            i += 1

    return options

def run(args=None):
    """Main application flow: fetch, transform, display.

    Args:
        args: List of CLI arguments (defaults to sys.argv[1:]).
    """
    if args is None:
        args = sys.argv[1:]

    options = parse_args(args)

    print("Weather Forecast Data")
    print("=" * 30)

    # --- Request Layer ---
    try:
        if options["current"] is True:
            forecast_length_in = 1
        else:
            forecast_length_in = 7

        if options["latitude"] is None or options["longitude"] is None:
            print("Error: Required input of Lat and Long of Forecast location")
            return

        raw_forecasts = fetch_weather_forecast( # Actually calling USGS API directly
            latitude=options["latitude"],
            longitude=options["longitude"],
            forecast_length = forecast_length_in
        )
        

    # if trying to utilize a local database instead of the USGS API, uncomment this and comment out lines 86-90 above.
    # This will need also the parsing to be local as well, as the current parse_earthquake function is designed for the USGS API response format.
    
        #raw_features = get_events() # Used to indirectly call USGS API
  
    
    except requests.exceptions.Timeout:
        print("\nThe OpenMateo API timed out. Try again in a moment.")
        return
    except requests.exceptions.ConnectionError:
        print("\nCould not connect to the OpenMateo API. Check your internet connection.")
        return
    except requests.exceptions.HTTPError as e:
        print(f"\nThe OpenMateo API returned an error: {e}")
        return

    # --- Display Layer ---
    format_forecast(raw_forecasts)
    
    display_summary(raw_forecasts)

if __name__ == "__main__":
    run()
