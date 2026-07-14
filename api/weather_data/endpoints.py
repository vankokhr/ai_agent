import datetime

from fastapi import APIRouter, HTTPException, Query
from fastapi.params import Depends

from src.api.weather_data.schemas import WeatherDataResponse
from src.api.weather_data.schemas import SolarDataResponse, get_tomorrow
from src.tools.weather_api_client.solar_data_client.dependency import get_solar_data_client
from src.tools.weather_api_client.solar_data_client.main import SolarDataClient
from src.tools.weather_api_client.weather_data_client.dependency import get_weather_data_client
from src.tools.weather_api_client.weather_data_client.main import WeatherDataClient

weather_router = APIRouter(prefix="/weather")


@weather_router.get('/sunset-sunrise', response_model=SolarDataResponse)
async def get_solar_data(city: str = Query(...), date: datetime.date = Query(default_factory=get_tomorrow),
                         solar_data: SolarDataClient = Depends(get_solar_data_client)):
    try:
        output_data = solar_data.solar_data_call(city=city, date=date)

        return SolarDataResponse(sunrise=output_data.sunrise, sunset=output_data.sunset)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Weather API error: {str(e)}"
        )


@weather_router.get('/forecast', response_model=WeatherDataResponse)
async def get_forecast_weather(city: str = Query(...),
                               date: datetime.date = Query(default_factory=get_tomorrow),
                               weather_data: WeatherDataClient = Depends(get_weather_data_client)):
    try:
        output_data = weather_data.weather_data_call(city=city, date=date)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Weather API error: {str(e)}"
        )
    return output_data
