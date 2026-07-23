from src.tools.weather_api_client import WeatherAPIClient
from src.tools.weather_api_client.weather_data_client.main import WeatherDataClient


def get_weather_data_client() -> WeatherDataClient:
    return WeatherDataClient(WeatherAPIClient.build_instance())
