from google.genai.types import HarmBlockThreshold, HarmCategory, SafetySetting
from pydantic_ai import Agent, ModelSettings
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

from src.settings import settings
from src.tools.agent_client.tools import solar_event_weather
from src.tools.weather_api_client.weather_data_client.main import SolarEventDataClient
from src.tools.agent_client.system_prompt import SYSTEM_PROMPT


class AgentClient:
    GEMINI_DEFAULT_MODEL = "gemini-2.5-flash"

    def __init__(
        self,
        solar_client: SolarEventDataClient,
        api_key: str | None = None,
        model_name: str | None = None,
    ):
        self.solar_client = solar_client
        self.api_key = api_key or settings.GEMINI_API_KEY
        self.model_name = model_name or self.GEMINI_DEFAULT_MODEL

    async def run_agent(self, message: str) -> str:

        model = GoogleModel(
            model_name=self.model_name,
            provider=GoogleProvider(api_key=self.api_key),
        )

        model_settings = ModelSettings(
            temperature=0.2,
            max_tokens=1024,
        )

        agent = Agent(
            model=model,
            deps_type=SolarEventDataClient,
            system_prompt=SYSTEM_PROMPT,
            tools=[solar_event_weather],
            model_settings=model_settings,
        )

        result = await agent.run(
            message,
            deps=self.solar_client,
        )

        return result.output
