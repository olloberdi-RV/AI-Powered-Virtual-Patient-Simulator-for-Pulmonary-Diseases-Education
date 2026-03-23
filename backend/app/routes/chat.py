import os
from fastapi import APIRouter, HTTPException
from openai import OpenAI, APIConnectionError, AuthenticationError
from ..models import ChatRequest, ChatResponse
from ..patient_data import PATIENTS

router = APIRouter(prefix="/chat", tags=["chat"])

# Mock responses per disease when no API key is available
_MOCK_RESPONSES = {
    "pnevmoniya": (
        "Doktor, menga yaqin bir hafta bo'ldi og'rib. Avval oddiy shamollash deb o'yladim, "
        "lekin haroratim ko'tarilib, yo'talim kuchayib ketdi. Hozir o'ng tomonimdan nafas "
        "olsam og'riyapti va tez-tez nafasim qisib qoladi. Balg'amim ham sariq-yashil bo'lib qoldi."
    ),
    "bronxial_astma": (
        "Doktor, nafasim qisib qolayapti. Ayniqsa kechasi va ertalab juda qiyin bo'ladi. "
        "Ko'kragimdan xirillash eshitiladi. Bahorda va changga tegsa yanada yomonlashadi. "
        "Inhalerimdan foydalansam biroz yengilashaman, lekin uzoq davom etmaydi."
    ),
    "koah": (
        "Voy doktor, nafasim zo'rg'a etmoqda. Ko'p yildan beri yo'talib yuraman, "
        "ertalab ko'proq. Hozir bir pog'ona ko'tarilsam ham nafasim qisiladi. "
        "Yoshligimdan chekardim, endi shu bo'ldi shekilli. Balg'amim ko'p, shilliq."
    ),
    "sil": (
        "Doktor, allaqachondan yo'talib yuraman — uch haftadan oshdi. "
        "Kechasi kiyimlarim nam bo'lib uyg'onaman. Vaznim ham kamayib ketdi, "
        "ishtaham yo'q. Qarindoshim ham o'pka kasali bilan davolanayapti."
    ),
    "opka_saratoni": (
        "Doktor, uch oydan beri yo'talim bor, ba'zan qon ham keladi. "
        "Ovozim ham o'zgarib qoldi, xiraroq bo'ldi. Ko'p chekardim umr bo'yi. "
        "Vaznim ham kamayib ketdi, ishtaham yo'q. Ko'kragimda og'riq sezaman."
    ),
    "interstitsial": (
        "Doktor, ikki yildan beri nafasim asta-sekin qisib bormoqda. "
        "Avval faqat tez yurganimda, endi oddiy yurganimda ham qiynalaman. "
        "Quruq yo'talim ham bor, balg'am chiqmaydi. Charchoq his qilaman."
    ),
}


def _get_openai_client() -> OpenAI | None:
    api_key = os.getenv("OPENAI_API_KEY", "")
    if not api_key or api_key == "your_openai_api_key_here":
        return None
    return OpenAI(api_key=api_key)


@router.post("", response_model=ChatResponse)
def chat_with_patient(request: ChatRequest):
    patient = PATIENTS.get(request.patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Bemor topilmadi")

    client = _get_openai_client()
    if client is None:
        mock_text = _MOCK_RESPONSES.get(
            patient["disease_type"],
            "Doktor, o'zim haqimda gapirib bermoqchiman...",
        )
        return ChatResponse(response=mock_text)

    system_prompt = (
        f"Siz {patient['name']} nomli {patient['age']} yoshli {patient['gender']} bemorsiniz. "
        f"Kasalligingiz: {patient['disease_type']}. "
        f"Shikoyatlaringiz: {', '.join(patient['chief_complaints'])}. "
        f"Tibbiy tarix: {patient['medical_history']}. "
        "Faqat bemor rolida, o'zbek tilida javob bering. "
        "Tibbiy terminlarni o'zbekcha va qavs ichida xalqaro shaklda yozing. "
        "Qisqa va tabiiy gapiruvchan bemor tilida javob bering."
    )

    messages = [{"role": "system", "content": system_prompt}]
    for msg in request.messages:
        messages.append({"role": msg.role, "content": msg.content})
    messages.append({"role": "user", "content": request.student_message})

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            temperature=0.7,
        )
        return ChatResponse(response=completion.choices[0].message.content)
    except AuthenticationError:
        raise HTTPException(status_code=401, detail="OpenAI API kaliti noto'g'ri")
    except APIConnectionError:
        raise HTTPException(status_code=503, detail="OpenAI xizmatiga ulanib bo'lmadi")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Xato yuz berdi: {str(exc)}")
