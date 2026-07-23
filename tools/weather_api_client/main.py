import weatherapi

from src.settings import settings


class WeatherAPIClient:
    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or settings.WEATHER_API_KEY

    @staticmethod
    def build_instance(api_key: str | None = None) -> weatherapi.APIsApi:
        api_key = api_key or settings.WEATHER_API_KEY
        weather_api_settings = weatherapi.Configuration()
        weather_api_settings.api_key["key"] = api_key
        api_instance = weatherapi.APIsApi(weatherapi.ApiClient(weather_api_settings))
        return api_instance

    # @staticmethod
    # def build_instance() -> weatherapi.APIsApi:
    #     weather_api_settings = weatherapi.Configuration()
    #     weather_api_settings.api_key['key'] = api_key
    #     api_instance = weatherapi.APIsApi(weatherapi.ApiClient(weather_api_settings))
    #     return api_instance

    # @classmethod
    # def build_instance(cls, api_key: str | None = None) -> weatherapi.APIsApi:
    #     api_key = api_key or settings.WEATHER_API_KEY
    #     weather_api_settings = weatherapi.Configuration()
    #     weather_api_settings.api_key['key'] = api_key
    #     api_instance = weatherapi.APIsApi(weatherapi.ApiClient(weather_api_settings))
    #     return api_instance

    # def build_instance(self) -> weatherapi.APIsApi:
    #     weather_api_settings = weatherapi.Configuration()
    #     weather_api_settings.api_key['key'] = self.api_key
    #     api_instance = weatherapi.APIsApi(weatherapi.ApiClient(weather_api_settings))
    #     return api_instance
