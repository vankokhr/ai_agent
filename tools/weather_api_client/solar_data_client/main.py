import datetime

from weatherapi.rest import ApiException
import weatherapi

from src.tools.weather_api_client.solar_data_client.schemas import (
    WeatherApiModel,
    SolarDataInfoModel,
)


class SolarDataClient:
    TIME_FORMAT = "%I:%M %p"

    def __init__(self, weather_client: weatherapi.APIsApi):
        self.weather_client = weather_client

    def solar_data_call(self, city: str, date: datetime.date) -> SolarDataInfoModel:

        try:
            api_response = self.weather_client.astronomy(city, date)
        except ApiException as e:
            print("Exception when calling astronomy: %s\n" % e)
            raise e

        parsed_data = WeatherApiModel.model_validate(api_response)
        astro = parsed_data.astronomy.astro

        sunrise_time = self.__transform_date(time=astro.sunrise, date=date)
        sunset_time = self.__transform_date(time=astro.sunset, date=date)

        return SolarDataInfoModel(sunrise=sunrise_time, sunset=sunset_time)

    def __transform_date(self, time: str, date: datetime.date) -> datetime.datetime:
        return datetime.datetime.combine(
            date, datetime.datetime.strptime(time, self.TIME_FORMAT).time()
        )
