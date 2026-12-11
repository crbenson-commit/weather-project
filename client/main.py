"""Client application entry point."""
import sys

import requests.exceptions
from openmateo_client import fetch_weather_forecasts
from api_client import get_forecast, get_current_forecast
from weather_filter import (
    parse_forecast,
    filter_by_wmocode,
    filter_by_location,
)
from display import (
    format_forecast,
    display_summary,
)

def parse_args(args):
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
        
        raw_forecasts = fetch_forecast( # Actually calling USGS API directly
            time_period=options["time_period"],
            min_magnitude=options["min_magnitude"],
        )
        

    # if trying to utilize a local database instead of the USGS API, uncomment this and comment out lines 86-90 above.
    # This will need also the parsing to be local as well, as the current parse_earthquake function is designed for the USGS API response format.
    
        #raw_features = get_events() # Used to indirectly call USGS API
  
    
    except requests.exceptions.Timeout:
        print("\nThe USGS API timed out. Try again in a moment.")
        return
    except requests.exceptions.ConnectionError:
        print("\nCould not connect to the USGS API. Check your internet connection.")
        return
    except requests.exceptions.HTTPError as e:
        print(f"\nThe USGS API returned an error: {e}")
        return

    # --- Transform Layer ---

    # Uncomment line below to utilize USGS API direcltly.
    quakes = [parse_earthquake(f) for f in raw_features]

    # Uncomment line below to utilize local database instead of USGS API.
    # quakes = [f for f in raw_features]

    if options["keyword"]:
        quakes = filter_by_keyword(quakes, options["keyword"])

    if options["hours"]:
        quakes = filter_by_time(quakes, options["hours"])

    if options["significant"]:
        quakes = filter_by_magnitude(quakes, 4.5)

    if options["min_magnitude"] is not None:
        quakes = filter_by_magnitude(quakes, options["min_magnitude"])

    quakes = sort_earthquakes(quakes, key=options["sort_by"], reverse=True)

    # --- Display Layer ---
    if options["significant"]:
        display_earthquakes(quakes, formatter=format_significant_earthquake)
    else:
        display_earthquakes(quakes)
    
    display_summary(quakes)

if __name__ == "__main__":
    run()
