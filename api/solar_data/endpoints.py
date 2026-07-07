from fastapi import APIRouter

import httpx

from api.solar_data.schemas import WeatherResponse, WeatherRequest
from src.settings import settings

weather_router = APIRouter()


@weather_router.get('/', response_model=WeatherResponse)
async def get_weather(request: WeatherRequest):
    url = 'https://api.weatherapi.com/v1/astronomy.json'

    query_params = {
        'q': request.city,
        'key': settings.WEATHER_API_KEY,
        'dt': request.date,
    }

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=query_params)

        # .json() parses the response automatically
        return response.json()
