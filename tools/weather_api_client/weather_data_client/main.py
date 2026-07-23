import datetime
import weatherapi

from datetime import datetime
from weatherapi.rest import ApiException

from src.tools.weather_api_client.weather_data_client.schemas import (
    SolarEventDataModel,
    WeatherApiModel,
    SolarEventWeatherModel,
    HourForecastModel,
)


class SolarEventDataClient:
    TIME_FORMAT = "%I:%M %p"
    WEATHER_FORECAST_DAYS = 1

    def __init__(self, weather_api_client: weatherapi.APIsApi):
        self.weather_api_client = weather_api_client

    def solar_event_weather_data_call(self, city: str, date: datetime.date) -> SolarEventDataModel:

        try:
            api_response = self.weather_api_client.forecast_weather(
                q=city,
                dt=date,
                days=self.WEATHER_FORECAST_DAYS,
            )
        except ApiException as e:
            print("Exception when calling forecast: %s\n" % e)
            raise e

        validated_model = WeatherApiModel.model_validate(api_response)

        print(validated_model)
        parsed_data = self.__parse_data(data=validated_model, date=date)

        return SolarEventDataModel(**parsed_data)

    def __parse_data(
        self, data: WeatherApiModel, date: datetime.date
    ) -> dict[str, SolarEventWeatherModel]:

        forecast_day = data.forecast.forecastday[0]

        sunrise = self.__solar_event_parse_data(
            forecast_day.astro.sunrise,
            forecast_hours=forecast_day.hour,
            date=date,
        )
        sunset = self.__solar_event_parse_data(
            forecast_day.astro.sunset,
            forecast_hours=forecast_day.hour,
            date=date,
        )

        return {"sunrise": sunrise, "sunset": sunset}

    def __solar_event_parse_data(
        self,
        event_time: str,
        forecast_hours: list[HourForecastModel],
        date: datetime.date,
    ) -> SolarEventWeatherModel:

        hour = self.__get_closest_hour(event_time)
        weather = forecast_hours[hour]
        time = self.__transform_date(event_time, date)
        temperature = weather.temp_c
        condition = weather.condition.text

        return SolarEventWeatherModel(
            time=time, temperature=temperature, condition=condition
        )

    def __get_closest_hour(self, time_str: str) -> int:
        time = datetime.strptime(time_str, self.TIME_FORMAT)

        return time.hour + 1 if time.minute >= 30 else time.hour

    def __transform_date(self, time: str, date: datetime.date) -> datetime.datetime:
        return datetime.datetime.combine(
            date, datetime.datetime.strptime(time, self.TIME_FORMAT).time()
        )
