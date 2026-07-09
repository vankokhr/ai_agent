import datetime

from pydantic import BaseModel


def get_tomorrow() -> datetime.date:
    return datetime.date.today() + datetime.timedelta(days=1)


class SolarDataResponse(BaseModel):
    sunrise: datetime.datetime
    sunset: datetime.datetime
