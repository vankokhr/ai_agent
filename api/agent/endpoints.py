from fastapi import APIRouter, HTTPException, Depends

from src.api.agent.schemas import AgentResponse, AgentRequest
from src.tools.agent_client import get_agent_client

agent_router = APIRouter(prefix="/agent", tags=["agent"])


@agent_router.get("")
async def get_agent():
    return {"message": "Hello World"}


# TODO: dependency injection - pydantic settings
@agent_router.post("/chat", response_model=AgentResponse)
async def chat_with_agent(request: AgentRequest, agent=Depends(get_agent_client)):
    try:
        output_data = agent.chat_call(request.message)
        return AgentResponse(response=output_data)

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Gemini API error: {str(e)}"
        )
