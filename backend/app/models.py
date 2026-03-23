from enum import Enum
from typing import Optional
from pydantic import BaseModel


class DifficultyLevel(str, Enum):
    boshlangich = "boshlangich"
    orta = "orta"
    yuqori = "yuqori"


class DiseaseType(str, Enum):
    pnevmoniya = "pnevmoniya"
    bronxial_astma = "bronxial_astma"
    koah = "koah"
    sil = "sil"
    opka_saratoni = "opka_saratoni"
    interstitsial = "interstitsial"


class PatientProfile(BaseModel):
    id: str
    name: str
    age: int
    gender: str
    disease_type: str
    difficulty: str
    chief_complaints: list[str]
    medical_history: str
    risk_factors: list[str]
    physical_exam: dict
    vital_signs: dict
    lab_results: dict
    imaging_description: str
    spirometry: Optional[dict] = None


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    patient_id: str
    messages: list[ChatMessage]
    student_message: str


class ChatResponse(BaseModel):
    response: str


class ExaminationRequest(BaseModel):
    patient_id: str
    exam_type: str


class DiagnosisRequest(BaseModel):
    patient_id: str
    primary_diagnosis: str
    differential_diagnoses: list[str]


class DiagnosisResult(BaseModel):
    accuracy_score: int
    is_correct: bool
    correct_diagnosis: str
    explanation: str
    error_analysis: str
    clinical_thinking_score: int
    feedback: dict
