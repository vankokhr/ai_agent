from typing import Annotated

from fastapi import APIRouter, HTTPException, Depends

from src.core.agent.factory import get_agent_service
from src.core.agent.main import AgentService
from src.api.agent_call.schemas import AgentResponse, AgentRequest

chat_router = APIRouter(prefix="/chat", tags=["Chat with agent"])


AgentServiceDep = Annotated[AgentService, Depends(get_agent_service)]


@chat_router.post("/call", response_model=AgentResponse)
async def chat_endpoint(
    payload: AgentRequest,
    service: AgentServiceDep,
) -> AgentResponse:
    try:

        result = await service.run_agent(payload.message)

        return AgentResponse(response=result)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Agent execution error: {str(e)}")
