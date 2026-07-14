import datetime

import weatherapi
from weatherapi.rest import ApiException

from src.tools.weather_api_client.weather_data_client.schemas import WeatherDataModel, WeatherApiModel


class WeatherDataClient:
    TIME_FORMAT = "%I:%M %p"
    WEATHER_FORECAST_DAYS = 1

    def __init__(self, weather_client: weatherapi.APIsApi):
        self.weather_client = weather_client

    def weather_data_call(self, city: str, date: datetime.date) -> WeatherDataModel:

        try:
            api_response = self.weather_client.forecast_weather(q=city, dt=date, days=self.WEATHER_FORECAST_DAYS)
        except ApiException as e:
            print("Exception when calling forecast: %s\n" % e)
            raise e

        validated_model = WeatherApiModel.model_validate(api_response)

        parsed_data = {
            "sunrise_time": validated_model.forecast.forecastday[0].astro.sunrise,
            "sunset_time": validated_model.forecast.forecastday[0].astro.sunset,
            "temperature": validated_model.current.temp_c,
            "condition": validated_model.current.condition.text
        }

        sunrise_time = parsed_data["sunrise_time"]
        sunset_time = parsed_data["sunset_time"]
        temperature = parsed_data["temperature"]
        condition = parsed_data["condition"]

        sunrise = self.__transform_date(time=sunrise_time, date=date)
        sunset = self.__transform_date(time=sunset_time, date=date)

        return WeatherDataModel(sunrise_time=sunrise, sunset_time=sunset, temperature=temperature, condition=condition)

    def __transform_date(self, time: str, date: datetime.date) -> datetime.datetime:
        return datetime.datetime.combine(
            date, datetime.datetime.strptime(time, self.TIME_FORMAT).time()
        )
