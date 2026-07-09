import datetime

from weatherapi.rest import ApiException
import weatherapi

from src.tools.solar_data_client.schemas import WeatherApiModel, SolarDataInfo
from src.settings import settings


class SolarDataClient:
    TIME_FORMAT = "%I:%M %p"

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or settings.WEATHER_API_KEY

    def solar_data_call(self, city: str, date: datetime.date) -> SolarDataInfo:
        api_instance = weatherapi.APIsApi(weatherapi.ApiClient(self.__build_settings()))

        try:
            api_response = api_instance.astronomy(city, date)
        except ApiException as e:
            print("Exception when calling astronomy: %s\n" % e)
            raise e

        parsed_data = WeatherApiModel.model_validate(api_response)
        astro = parsed_data.astronomy.astro

        sunrise_time = self.__transform_date(time=astro.sunrise, date=date)
        sunset_time = self.__transform_date(time=astro.sunset, date=date)

        return SolarDataInfo(sunrise=sunrise_time, sunset=sunset_time)

    def __build_settings(self):
        solar_data_settings = weatherapi.Configuration()
        solar_data_settings.api_key['key'] = self.api_key
        return solar_data_settings

    def __transform_date(self, time: str, date: datetime.date) -> datetime.datetime:
        return datetime.datetime.combine(
            date, datetime.datetime.strptime(time, self.TIME_FORMAT).time()
        )
