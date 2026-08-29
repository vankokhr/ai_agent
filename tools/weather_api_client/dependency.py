from src.tools.weather_api_client import WeatherAPIClient


def get_weather_api_client() -> WeatherAPIClient:
    return WeatherAPIClient()
