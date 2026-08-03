from src.tools.agent_client.main import AgentClient


class AgentService:

    def __init__(self, agent_client: AgentClient):
        self.agent = agent_client

    async def run_agent(self, message: str):

        result = await self.agent.run_agent(message)

        return result


# TODO sql alchemy, project review, JWT - with telegram identify user - insure its users id
