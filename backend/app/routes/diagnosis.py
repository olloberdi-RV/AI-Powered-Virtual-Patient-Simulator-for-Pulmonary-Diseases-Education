import os
import json
from fastapi import APIRouter, HTTPException
from openai import OpenAI, APIConnectionError, AuthenticationError
from ..models import DiagnosisRequest, DiagnosisResult
from ..patient_data import PATIENTS

router = APIRouter(prefix="/diagnosis", tags=["diagnosis"])

_GUIDELINE_MAP = {
    "koah": "GOLD (Global Initiative for Chronic Obstructive Lung Disease)",
    "bronxial_astma": "GINA (Global Initiative for Asthma)",
    "sil": "JSST (WHO) sil davolash qo'llanmasi",
    "pnevmoniya": "ATS/IDSA jamiyatda orttirilgan pnevmoniya qo'llanmasi",
    "opka_saratoni": "NCCN o'pka saratoni qo'llanmasi",
    "interstitsial": "ATS/ERS interstitsial o'pka kasalliklari qo'llanmasi",
}


def _get_openai_client() -> OpenAI | None:
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key or api_key == "your_openai_api_key_here":
        return None
    return OpenAI(api_key=api_key)


def _mock_evaluate(
    primary_diagnosis: str,
    correct_diagnosis: str,
    differential_diagnoses: list[str],
    disease_type: str,
    guideline: str,
) -> DiagnosisResult:
    primary_lower = primary_diagnosis.lower()
    correct_lower = correct_diagnosis.lower()

    # Extract key words from correct diagnosis for partial matching
    key_terms = [t for t in correct_lower.split() if len(t) > 4]
    match_count = sum(1 for t in key_terms if t in primary_lower)
    match_ratio = match_count / max(len(key_terms), 1)

    if match_ratio >= 0.6:
        accuracy_score = 85
        is_correct = True
        error_analysis = "Tashxis asosan to'g'ri. Klinik fikrlash yaxshi."
    elif match_ratio >= 0.3:
        accuracy_score = 55
        is_correct = False
        error_analysis = (
            "Tashxis qisman to'g'ri, ammo muhim tafsilotlar yetishmayapti. "
            "Kasallikning o'ziga xos belgilarini chuqurroq tahlil qiling."
        )
    else:
        accuracy_score = 20
        is_correct = False
        error_analysis = (
            "Tashxis noto'g'ri. Bemorning simptomlarini, laboratoriya va "
            "rentgen natijalarini qaytadan ko'rib chiqing."
        )

    clinical_thinking_score = min(
        100,
        accuracy_score + (10 if len(differential_diagnoses) >= 2 else 0),
    )

    return DiagnosisResult(
        accuracy_score=accuracy_score,
        is_correct=is_correct,
        correct_diagnosis=correct_diagnosis,
        explanation=(
            f"To'g'ri tashxis: {correct_diagnosis}. "
            f"Tashxis {guideline} qo'llanmasiga asosan qo'yiladi."
        ),
        error_analysis=error_analysis,
        clinical_thinking_score=clinical_thinking_score,
        feedback={
            "pathogenesis": (
                f"{disease_type.replace('_', ' ').capitalize()} kasalligining "
                "patogenezi qo'shimcha o'rganishni talab qiladi."
            ),
            "diagnostic_criteria": (
                f"{guideline} bo'yicha tashxis mezonlarini o'rganing."
            ),
            "references": [guideline, "UpToDate klinik ma'lumotnomasi"],
        },
    )


@router.post("/evaluate", response_model=DiagnosisResult)
def evaluate_diagnosis(request: DiagnosisRequest):
    patient = PATIENTS.get(request.patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Bemor topilmadi")

    correct_diagnosis: str = patient["correct_diagnosis"]
    disease_type: str = patient["disease_type"]
    guideline: str = patient.get("guideline", _GUIDELINE_MAP.get(disease_type, "ATS/ERS"))

    client = _get_openai_client()
    if client is None:
        return _mock_evaluate(
            request.primary_diagnosis,
            correct_diagnosis,
            request.differential_diagnoses,
            disease_type,
            guideline,
        )

    system_prompt = (
        "Siz tajribali o'pka kasalliklari bo'yicha professor-konsultantsiz. "
        "Tibbiyot talabasi qo'ygan tashxisni baholashingiz kerak. "
        f"Ushbu kasallik uchun qo'llaniladigan qo'llanma: {guideline}. "
        "Javobni faqat quyidagi JSON formatida qaytaring (boshqa hech narsa yo'q):\n"
        "{\n"
        '  "accuracy_score": <0-100 orasidagi son>,\n'
        '  "is_correct": <true yoki false>,\n'
        '  "explanation": "<o\'zbek tilida tushuntirish>",\n'
        '  "error_analysis": "<o\'zbek tilida xatolar tahlili>",\n'
        '  "clinical_thinking_score": <0-100>,\n'
        '  "feedback": {\n'
        '    "pathogenesis": "<patogenez haqida o\'zbek tilida>",\n'
        '    "diagnostic_criteria": "<tashxis mezonlari o\'zbek tilida>",\n'
        '    "references": ["<manba1>", "<manba2>"]\n'
        "  }\n"
        "}"
    )

    user_content = (
        f"Bemor: {patient['name']}, {patient['age']} yosh, {patient['gender']}.\n"
        f"Shikoyatlar: {', '.join(patient['chief_complaints'])}.\n"
        f"Muhim laboratoriya: {json.dumps(patient['lab_results'], ensure_ascii=False)}.\n"
        f"Tasvirlash: {patient['imaging_description']}.\n\n"
        f"Talaba qo'ygan asosiy tashxis: {request.primary_diagnosis}\n"
        f"Qo'shimcha tashxislar: {', '.join(request.differential_diagnoses)}\n"
        f"To'g'ri tashxis: {correct_diagnosis}"
    )

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content},
            ],
            temperature=0.7,
            response_format={"type": "json_object"},
        )
        raw = completion.choices[0].message.content
        data = json.loads(raw)
        return DiagnosisResult(
            accuracy_score=int(data.get("accuracy_score", 0)),
            is_correct=bool(data.get("is_correct", False)),
            correct_diagnosis=correct_diagnosis,
            explanation=data.get("explanation", ""),
            error_analysis=data.get("error_analysis", ""),
            clinical_thinking_score=int(data.get("clinical_thinking_score", 0)),
            feedback=data.get(
                "feedback",
                {"pathogenesis": "", "diagnostic_criteria": "", "references": []},
            ),
        )
    except AuthenticationError:
        raise HTTPException(status_code=401, detail="OpenAI API kaliti noto'g'ri")
    except APIConnectionError:
        raise HTTPException(status_code=503, detail="OpenAI xizmatiga ulanib bo'lmadi")
    except (json.JSONDecodeError, KeyError) as exc:
        raise HTTPException(
            status_code=500, detail=f"AI javobi tahlil qilishda xato: {str(exc)}"
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Xato yuz berdi: {str(exc)}")
