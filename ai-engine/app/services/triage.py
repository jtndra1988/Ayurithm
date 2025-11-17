from pydantic import BaseModel
from typing import List


class TriageRequest(BaseModel):
    symptoms: List[str]
    vitals: dict[str, float] | None = None


class TriageResponse(BaseModel):
    triage_level: str
    suggested_speciality: str | None = None
    score: float


def simple_triage(payload: TriageRequest) -> TriageResponse:
    # Very basic placeholder logic for now
    s_lower = [s.lower() for s in payload.symptoms]
    level = "Low"
    spec = "General Medicine"
    score = 0.2

    if any("chest pain" in s for s in s_lower) or any("shortness of breath" in s for s in s_lower):
        level = "High"
        spec = "Cardiology / Emergency"
        score = 0.9

    if payload.vitals:
        spo2 = payload.vitals.get("spo2")
        if spo2 is not None and spo2 < 92:
            level = "High"
            score = max(score, 0.95)

    return TriageResponse(
        triage_level=level,
        suggested_speciality=spec,
        score=score,
    )
