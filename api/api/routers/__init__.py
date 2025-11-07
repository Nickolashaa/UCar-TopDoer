from fastapi import APIRouter

from .incidents import router as incidents_router


def get_routers() -> APIRouter:
    router = APIRouter()
    router.include_router(incidents_router)
    return router
