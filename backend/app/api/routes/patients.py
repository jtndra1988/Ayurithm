from fastapi import APIRouter
from pydantic import BaseModel
from typing import List


class PatientBase(BaseModel):
    hospital_id: int
    name: str
    gender: str | None = None
    dob: str | None = None
    phone: str | None = None
    abha: str | None = None


class Patient(PatientBase):
    id: int


router = APIRouter()
_FAKE_PATIENTS: list[Patient] = []


@router.get("/", response_model=List[Patient])
def list_patients():
    return _FAKE_PATIENTS


@router.post("/", response_model=Patient)
def create_patient(payload: PatientBase):
    new = Patient(id=len(_FAKE_PATIENTS) + 1, **payload.model_dump())
    _FAKE_PATIENTS.append(new)
    return new
