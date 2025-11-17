from fastapi import APIRouter
from pydantic import BaseModel
from typing import List


class HospitalBase(BaseModel):
    name: str
    code: str
    state: str | None = None
    district: str | None = None


class Hospital(HospitalBase):
    id: int


router = APIRouter()

# In-memory store for now (later replace with DB)
_FAKE_HOSPITALS: list[Hospital] = []


@router.get("/", response_model=List[Hospital])
def list_hospitals():
    return _FAKE_HOSPITALS


@router.post("/", response_model=Hospital)
def create_hospital(payload: HospitalBase):
    new = Hospital(id=len(_FAKE_HOSPITALS) + 1, **payload.model_dump())
    _FAKE_HOSPITALS.append(new)
    return new
