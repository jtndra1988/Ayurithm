from fastapi import APIRouter

from .routes import health, hospitals, patients, ai_proxy

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(hospitals.router, prefix="/hospitals", tags=["hospitals"])
api_router.include_router(patients.router, prefix="/patients", tags=["patients"])
api_router.include_router(ai_proxy.router, prefix="/ai", tags=["ai"])
