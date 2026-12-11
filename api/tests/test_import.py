# tests/test_import.py
import pytest
from unittest.mock import patch, MagicMock
import requests as requests_lib

from weather_forecast.models import Forecast

@pytest.mark.django_db
@patch("weather_api.requests.get")
def test_import_creates_new_forecast(mock_get, client):
    # Arrange
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "start_date": "2020-01-01T00:00",
        "latitidue": 34.56,
        "longitude": -178.56,
        "forecast_length" : 5,
        "conditions": 1,
        "current_temperature": 40,
        "max_daily_temperature": 40,
        "min_daily_temperature": 24,
    }
    '''start_date = models.CharField(max_length=20, default = "2020-01-01T00:00")
        latitude = models.FloatField()
        longitude = models.FloatField()
        forecast_length = models.IntegerField(default=7)
        conditions = models.IntegerField(default=0)
        current_temperature = models.FloatField(default=0.0)
        max_daily_temperature = models.FloatField(default=0.0) # daily temp in celsius name
        min_daily_temperature = models.FloatField(default=0.0)'''
    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    # Act
    response = client.post("/weather_forecast/")

    # Assert — verify the response
    assert response.status_code == 201
    data = response.json()
    assert data["start_date"] == "2020-01-01T00:00"
    assert data["latitude"] == 34.56
    assert data["longitude"] == -178.56

    # Assert — verify the database
    assert Forecast.objects.count() == 1
    record = Forecast.objects.get(start_date="2020-01-01T00:00")
    assert record.latitude == 34.56
    assert record.longitude == -178.56

@pytest.mark.django_db
@patch("weather_api.requests.get")
def test_import_returns_502_when_api_fails(mock_get, client):
    # Arrange — simulate an HTTP error from PokeAPI
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = requests_lib.HTTPError()
    mock_get.return_value = mock_response

    # Act
    response = client.post("/weather_forecast/")

    # Assert — verify the error response
    assert response.status_code == 502
    assert "error" in response.json()

    # Assert — verify no record was created
    assert Forecast.objects.count() == 0