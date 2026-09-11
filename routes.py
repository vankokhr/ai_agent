from fastapi import APIRouter

from src.api import all_routers

api_router = APIRouter(prefix="/api")

for router in all_routers:
    api_router.include_router(router)
