import datetime
import typing
from typing import Optional

from pydantic import Field
from pydantic_ai import RunContext

from src.tools.weather_api_client.weather_data_client.main import SolarEventDataClient


async def solar_event_weather(
    ctx: RunContext[SolarEventDataClient],
    city: str = Field(description="City name (e.g. Kyiv, Lviv)."),
    date: Optional[str] = Field(
        default=None, description="Date (YYYY-MM-DD). Defaults to tomorrow."
    ),
) -> dict:
    """Fetch weather and sunrise/sunset times for a given city and date."""
    today = datetime.date.today()

    if date:
        try:
            parsed_date = datetime.datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            parsed_date = today + datetime.timedelta(days=1)
    else:
        parsed_date = today + datetime.timedelta(days=1)

    try:
        output_data = ctx.deps.solar_event_weather_data_call(
            city=city, date=parsed_date
        )
        return output_data.model_dump()
    except Exception as e:
        print(f"Weather service error: {e}")

        return {"err": "Failed to fetch weather data."}
