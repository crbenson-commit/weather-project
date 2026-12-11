from faker import Faker
from .models import Forecast

def seed_weather(count=10):
    """
    Create the specified number of forecast records
    with randomly generated field values.
    """
    fake = Faker()
    condition_valid_values = [0,1,2,3,45,48,51,53,55,56,57,61,63,65,66,67,71,73,75,77,80,81,82,85,86,95,96,97,99]
    created_records = []
    for _ in range(count):
        examples = Forecast.objects.create(
            start_date=fake.date(),
            latitude=fake.random_number(digits=2),
            longitude=fake.random_number(digits=3),
            forecast_length=fake.random_int(min=0,max=7),
            conditions=fake.random_element(condition_valid_values),
            max_daily_temperature=fake.random_int(min=-4,max=20),
            min_daily_temperature=fake.random_int(min=0,max=30),
        )
        created_records.append(examples)
    return created_records

'''    start_date = models.CharField(max_length=20, default = "2020-01-01T00:00")
    latitude = models.FloatField()
    longitude = models.FloatField()
    forecast_length = models.IntegerField(default=7)
    conditions = models.IntegerField(default=0)
    current_temperature = models.FloatField(default=0.0)
    max_daily_temperature = models.FloatField(default=0.0)
    min_daily_temperature = models.FloatField(default=0.0)

    "0": "Clear sky",
	"1": "Mainly clear",
	"2": "Partly cloudy",
	"3": "Overcast",
	"45": "Fog",
	"48": "Depositing rime fog",
	"51": "Light drizzle",
	"53": "Moderate drizzle",
	"55": "Dense drizzle",
	"56": "Light freezing drizzle",
	"57": "Dense freezing drizzle",
	"61": "Slight rain",
	"63": "Moderate rain",
	"65": "Heavy rain",
	"66": "Light freezing rain",
	"67": "Heavy freezing rain",
	"71": "Slight snowfall",
	"73": "Moderate snowfall",
	"75": "Heavy snowfall",
	"77": "Snow grains",
	"80": "Slight rain showers",
	"81": "Moderate rain showers",
	"82": "Violent rain showers",
	"85": "Slight snow showers",
	"86": "Heavy snow showers",
	"95": "Thunderstorm",
	"96": "Thunderstorm with slight hail",
	"97": "Heavy thunderstorm",
	"99": "Thunderstorm with heavy hail"
'''