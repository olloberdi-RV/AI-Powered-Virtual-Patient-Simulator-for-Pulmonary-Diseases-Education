from fastapi import APIRouter, HTTPException
from ..models import ExaminationRequest
from ..patient_data import PATIENTS

router = APIRouter(prefix="/examination", tags=["examination"])

_EXAM_TYPE_MAP = {
    "vital_signs": "vital_signs",
    "auskultatsiya": "physical_exam",
    "lab_results": "lab_results",
    "rentgen_kt": "imaging_description",
    "spirometriya": "spirometry",
}


@router.post("")
def perform_examination(request: ExaminationRequest):
    patient = PATIENTS.get(request.patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Bemor topilmadi")

    if request.exam_type not in _EXAM_TYPE_MAP:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Noto'g'ri tekshiruv turi: '{request.exam_type}'. "
                "Mavjud turlar: vital_signs, auskultatsiya, lab_results, "
                "rentgen_kt, spirometriya"
            ),
        )

    field = _EXAM_TYPE_MAP[request.exam_type]
    result = patient.get(field)

    if result is None:
        return {
            "exam_type": request.exam_type,
            "patient_id": request.patient_id,
            "result": "Bu bemor uchun mazkur tekshiruv ma'lumoti mavjud emas.",
        }

    return {
        "exam_type": request.exam_type,
        "patient_id": request.patient_id,
        "result": result,
    }
