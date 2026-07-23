from src.tools.weather_api_client import WeatherAPIClient
from src.tools.weather_api_client.weather_data_client.main import SolarEventDataClient


def get_solar_event_data_client() -> SolarEventDataClient:
    return SolarEventDataClient(WeatherAPIClient.build_instance())
