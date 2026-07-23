from src.tools.weather_api_client import WeatherAPIClient
from src.tools.weather_api_client.solar_data_client import SolarDataClient


def get_solar_data_client() -> SolarDataClient:
    return SolarDataClient(WeatherAPIClient.build_instance())
