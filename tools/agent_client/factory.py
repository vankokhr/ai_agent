from src.tools.agent_client.main import AgentClient
from src.tools.weather_api_client.weather_data_client.main import SolarEventDataClient



def get_agent_client(solar_client: SolarEventDataClient) -> AgentClient:
    return AgentClient(solar_client=solar_client)
