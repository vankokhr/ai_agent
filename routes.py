from fastapi import APIRouter

from src.api.agent import agent_router

api_router = APIRouter(prefix="/api")
api_router.include_router(agent_router)
