import datetime

from fastapi import APIRouter, HTTPException, Query
from fastapi.params import Depends

from src.api.weather_data.schemas import SolarEventDataResponse
from src.api.weather_data.schemas import SolarDataResponse, get_tomorrow
# from src.tools.weather_api_client.solar_data_client.dependency import (
#     get_solar_data_client,
# )
# from src.tools.weather_api_client.solar_data_client.main import SolarDataClient
from src.tools.weather_api_client.weather_data_client.dependency import (
    get_solar_event_data_client,
)
from src.tools.weather_api_client.weather_data_client.main import SolarEventDataClient

weather_router = APIRouter(prefix="/weather")


# @weather_router.get("/sunset-sunrise", response_model=SolarDataResponse)
# async def get_solar_data(
#     city: str = Query(...),
#     date: datetime.date = Query(default_factory=get_tomorrow),
#     solar_data: SolarDataClient = Depends(get_solar_data_client),
# ):
#     try:
#         output_data = solar_data.solar_data_call(city=city, date=date)
#
#         return SolarDataResponse(sunrise=output_data.sunrise, sunset=output_data.sunset)
#
#     except Exception as e:
#
#         raise HTTPException(status_code=500, detail=f"Weather API error: {str(e)}")


@weather_router.get("/solar-events", response_model=SolarEventDataResponse)
async def get_solar_events_weather(
    city: str = Query(...),
    date: datetime.date = Query(default_factory=get_tomorrow),
    solar_event_data_client: SolarEventDataClient = Depends(
        get_solar_event_data_client
    ),
):
    try:
        output_data = solar_event_data_client.solar_event_weather_data_call(
            city=city, date=date
        )

    except Exception as e:

        raise HTTPException(status_code=500, detail=f"Weather API error: {str(e)}")
    return output_data
