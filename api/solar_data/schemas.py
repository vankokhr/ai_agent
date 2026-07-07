import datetime

from pydantic import BaseModel, Field


def get_tomorrow() -> datetime.date:
    return datetime.date.today() + datetime.timedelta(days=1)


class SolarDataRequest(BaseModel):
    city: str
    date: datetime.date = Field(default_factory=get_tomorrow)


class SolarDataResponse(BaseModel):
    sunrise: datetime.datetime
    sunset: datetime.datetime
