import datetime

from pydantic import BaseModel


class SolarDataInfoModel(BaseModel):
    sunrise: datetime.datetime
    sunset: datetime.datetime


class AstroDataModel(BaseModel):
    sunrise: str
    sunset: str
    moonrise: str
    moonset: str
    moon_phase: str
    moon_illumination: int
    is_moon_up: int
    is_sun_up: int


class LocationModel(BaseModel):
    name: str
    region: str
    country: str
    lat: float
    lon: float
    tz_id: str
    localtime_epoch: int
    localtime: str


class AstronomyContainerModel(BaseModel):
    astro: AstroDataModel


class WeatherApiModel(BaseModel):
    location: LocationModel
    astronomy: AstronomyContainerModel
