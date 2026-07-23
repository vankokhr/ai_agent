import datetime
from typing import List
from pydantic import BaseModel


class SolarEventWeatherModel(BaseModel):
    time: datetime.datetime
    temperature: float
    condition: str


class SolarEventDataModel(BaseModel):
    sunrise: SolarEventWeatherModel
    sunset: SolarEventWeatherModel


class LocationModel(BaseModel):
    name: str
    region: str
    country: str
    lat: float
    lon: float
    tz_id: str
    localtime_epoch: int
    localtime: str


class ConditionModel(BaseModel):
    text: str
    icon: str | None = None
    code: int | None = None


class CurrentWeatherModel(BaseModel):
    last_updated_epoch: int
    last_updated: str
    temp_c: float
    temp_f: float
    is_day: int
    condition: ConditionModel
    wind_mph: float
    wind_kph: float
    wind_degree: int
    wind_dir: str
    cloud: int
    feelslike_c: float
    feelslike_f: float


class AstroModel(BaseModel):
    sunrise: str
    sunset: str


class HourForecastModel(BaseModel):
    time_epoch: int
    time: str
    temp_c: float
    is_day: int
    condition: ConditionModel
    wind_kph: float
    cloud: int
    feelslike_c: float
    chance_of_rain: int


class DaySummaryModel(BaseModel):
    maxtemp_c: float
    mintemp_c: float
    avgtemp_c: float
    maxwind_kph: float
    totalprecip_mm: float
    totalsnow_cm: float
    condition: ConditionModel
    daily_chance_of_rain: int


class ForecastDayModel(BaseModel):
    date: str
    date_epoch: int
    day: DaySummaryModel
    astro: AstroModel
    hour: List[HourForecastModel]


class ForecastModel(BaseModel):
    forecastday: List[ForecastDayModel]


class WeatherApiModel(BaseModel):
    location: LocationModel
    current: CurrentWeatherModel
    forecast: ForecastModel
