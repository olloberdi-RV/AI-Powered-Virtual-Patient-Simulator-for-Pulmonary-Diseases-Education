from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from ..patient_data import PATIENTS

router = APIRouter(prefix="/patients", tags=["patients"])

# Fields hidden from students
_HIDDEN_FIELDS = {"correct_diagnosis", "guideline"}


def _sanitize(patient: dict) -> dict:
    return {k: v for k, v in patient.items() if k not in _HIDDEN_FIELDS}


@router.get("")
def list_patients(
    disease_type: Optional[str] = Query(None),
    difficulty: Optional[str] = Query(None),
):
    results = list(PATIENTS.values())
    if disease_type:
        results = [p for p in results if p["disease_type"] == disease_type]
    if difficulty:
        results = [p for p in results if p["difficulty"] == difficulty]
    return [_sanitize(p) for p in results]


@router.get("/{patient_id}")
def get_patient(patient_id: str):
    patient = PATIENTS.get(patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Bemor topilmadi")
    return _sanitize(patient)
