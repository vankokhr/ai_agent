from typing import Annotated

from fastapi.params import Depends

from src.core.agent.main import AgentService
from src.tools.agent_client.factory import get_agent_client
from src.tools.weather_api_client.weather_data_client.dependency import (
    get_solar_event_data_client,
)
from src.tools.weather_api_client.weather_data_client.main import SolarEventDataClient

SolarEventDataClientDep = Annotated[
    SolarEventDataClient, Depends(get_solar_event_data_client)
]


def get_agent_service(
    solar_event_client: SolarEventDataClientDep,
) -> AgentService:
    agent_client = get_agent_client(solar_event_client)
    return AgentService(agent_client=agent_client)
