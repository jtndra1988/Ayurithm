from fastapi import APIRouter
import httpx
from pydantic import BaseModel

AI_BASE_URL = "http://ai-engine:8001"  # docker service name


class AITriageRequest(BaseModel):
    symptoms: list[str]
    vitals: dict[str, float] | None = None


class AITriageResponse(BaseModel):
    triage_level: str
    suggested_speciality: str | None = None
    score: float


router = APIRouter()


@router.post("/triage", response_model=AITriageResponse)
async def ai_triage(payload: AITriageRequest):
    async with httpx.AsyncClient() as client:
        r = await client.post(f"{AI_BASE_URL}/api/v1/triage", json=payload.model_dump())
        r.raise_for_status()
        return r.json()
