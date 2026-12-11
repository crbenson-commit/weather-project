from django.db import models

class Forecast(models.Model):
    start_date = models.CharField(max_length=20, default = "2020-01-01T00:00")
    latitude = models.FloatField()
    longitude = models.FloatField()
    forecast_length = models.IntegerField(default=7)
    conditions = models.IntegerField(default=0)
    current_temperature = models.FloatField(default=0.0)
    max_daily_temperature = models.FloatField(default=0.0) # daily temp in celsius name
    min_daily_temperature = models.FloatField(default=0.0)

    # Create your models here.
    def __str__(self):
        return f"For {self.latitude}, {self.longitude} — {self.forecast_length} days // Current Temp: {self.current_temperature}°F // Conditions are: {self.conditions}"