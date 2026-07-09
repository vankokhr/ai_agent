import datetime

from fastapi import APIRouter, HTTPException, Query
from fastapi.params import Depends

from src.api.solar_data.schemas import SolarDataResponse, get_tomorrow
from src.tools.solar_data_client.dependency import get_solar_data_client
from src.tools.solar_data_client.main import SolarDataClient

weather_router = APIRouter(prefix="/solar-data")


@weather_router.get('/sunset-sunrise', response_model=SolarDataResponse)
async def get_weather(city: str = Query(...), date: datetime.date = Query(default_factory=get_tomorrow),
                      solar_data: SolarDataClient = Depends(get_solar_data_client)):
    try:
        output_data = solar_data.solar_data_call(city=city, date=date)

        return SolarDataResponse(sunrise=output_data.sunrise, sunset=output_data.sunset)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Weather API error: {str(e)}"
        )
