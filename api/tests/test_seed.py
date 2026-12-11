import pytest
from faker import Faker

from weather_forecast.seed import seed_weather

@pytest.mark.django_db
def test_seed_creates_expected_count():
    Faker.seed(42)
    records = seed_weather(3)
    assert len(records) == 3

@pytest.mark.django_db
def test_seeded_records_have_valid_names():
    Faker.seed(42)
    records = seed_weather(5)
    for record in records:
        assert record.start_date
        assert len(record.start_date) <= 100

