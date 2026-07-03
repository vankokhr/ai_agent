from google.genai import Client

from src.settings import settings


class AgentClient:
    GEMINI_MODEL_NAME = 'gemini-2.5-flash'
    SYSTEM_PROMPT = 'Some prompt'

    def __init__(self):
        self.gemini_client = Client(api_key=settings.GEMINI_API_KEY)

    def chat_call(self, message: str) -> str:
        interaction = self.gemini_client.interactions.create(
            model=self.GEMINI_MODEL_NAME,
            input=message,
            system_instruction=self.SYSTEM_PROMPT,
        )

        return interaction.output_text
