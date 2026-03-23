# Virtual Bemor Simulyatori — O'pka Kasalliklari

AI-asosida yaratilgan veb-ilova bo'lib, tibbiyot talabalari uchun o'pka (pulmonologik) kasalliklarini simulyatsiya qiluvchi virtual bemorlar bilan ishlash imkonini beradi. Talabalar virtual bemor bilan suhbatlashib, klinik ma'lumotlar to'playdi va diagnostik qarorlar qabul qiladi. AI zamonaviy klinik ko'rsatmalar asosida talabaning tashxisini baholaydi.

---

## Texnologiyalar

| Qatlam | Texnologiya |
|--------|------------|
| Frontend | Next.js 14 (App Router), TypeScript, Tailwind CSS |
| Backend | Python 3.11, FastAPI |
| AI | OpenAI API (GPT-4o-mini, o'zbek tilida) |
| Konteyner | Docker / Docker Compose |

---

## Kasalliklar

| # | Kasallik | Ko'rsatma |
|---|----------|-----------|
| 1 | Pnevmoniya | ATS/ERS |
| 2 | Bronxial Astma | GINA |
| 3 | KOAH (COPD) | GOLD |
| 4 | O'pka Sili (Tuberkulyoz) | WHO DOTS |
| 5 | O'pka Saratoni | NCCN |
| 6 | Interstitsial O'pka Kasalliklari | ATS/ERS |

Har bir kasallik uchun **3 ta murakkablik darajasi** mavjud:
- Boshlang'ich — Klassik simptomlar
- O'rta — Aralash belgilar
- Yuqori — Atipik va komorbid holatlar

---

## O'rnatish va Ishga Tushirish

### Talab etiladigan dasturlar
- Node.js 20+
- Python 3.11+
- Docker & Docker Compose (ixtiyoriy)

---

### 1-usul: Docker Compose (tavsiya etiladi)

```bash
# 1. Repozitoriyni klonlang
git clone <repo-url>
cd AI-Powered-Virtual-Patient-Simulator-for-Pulmonary-Diseases-Education

# 2. OpenAI API kalitini sozlang
echo "OPENAI_API_KEY=your_key_here" > .env

# 3. Ishga tushiring
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API hujjatlari: http://localhost:8000/docs

---

### 2-usul: Qo'lda o'rnatish

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# .env faylini tahrirlang va OPENAI_API_KEY ni kiriting
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd frontend
npm install
cp .env.local.example .env.local
npm run dev
```

Brauzerda oching: http://localhost:3000

---

## Foydalanish

1. **Kasallik va murakkablik darajasini tanlang** — Bosh sahifada 6 ta kasallik va 3 ta daraja ko'rsatiladi.
2. **Bemor ma'lumotlarini ko'ring** — Ismi, yoshi, jinsi va asosiy shikoyatlar chap panelda chiqadi.
3. **Suhbatlashing** — Markaziy chat panelida bemorga savollar yuboring; AI o'zbek tilida bemor rolida javob beradi.
4. **Tekshiruvlarni bajaring** — O'ng paneldagi tablar orqali vital belgilar, auskultatsiya, laborator va instrumental natijalarni ko'ring.
5. **Tashxis kiriting** — Pastki formada asosiy va differensial tashxislarni kiriting, so'ng "Baholash" tugmasini bosing.
6. **Natijalarni o'rganib chiqing** — AI to'g'rilik foizi, xatolar tahlili va ta'limiy fikr-mulohazalarni beradi.

---

## API Endpointlari

| Method | Endpoint | Tavsif |
|--------|----------|--------|
| GET | `/health` | Xizmat holati |
| GET | `/patients` | Bemorlar ro'yxati (filtrlash mumkin) |
| GET | `/patients/{id}` | Bitta bemor ma'lumotlari |
| POST | `/chat` | AI bilan suhbat |
| POST | `/examination` | Tekshiruv natijalarini olish |
| POST | `/diagnosis/evaluate` | Tashxisni baholash |

Interaktiv API hujjatlari: http://localhost:8000/docs

---

## Loyiha tuzilishi

```
.
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI ilovasi
│   │   ├── models.py            # Pydantic modellari
│   │   ├── patient_data.py      # 18 bemor ma'lumotlari
│   │   └── routes/
│   │       ├── patients.py      # Bemorlar endpointi
│   │       ├── chat.py          # AI suhbat endpointi
│   │       ├── examination.py   # Tekshiruv endpointi
│   │       └── diagnosis.py     # Tashxis baholash endpointi
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── app/
│       │   ├── page.tsx                     # Bosh sahifa
│       │   └── simulation/[id]/
│       │       ├── page.tsx                 # Simulyatsiya sahifasi
│       │       └── components/
│       │           ├── ChatPanel.tsx
│       │           ├── ExaminationPanel.tsx
│       │           ├── DiagnosisForm.tsx
│       │           └── PatientInfo.tsx
│       ├── lib/api.ts                        # API mijozi
│       └── types/index.ts                   # TypeScript turlari
├── docker-compose.yml
└── README.md
```

---

## OpenAI API kalitisiz ishlash

Agar `OPENAI_API_KEY` sozlanmagan bo'lsa, ilova **mock rejimida** ishlaydi:
- Chat: kasallik turiga mos o'zbek tilidagi namunali javob qaytaradi
- Tashxis baholash: oddiy satr solishtirish asosida ball beradi

Bu rejim demo va o'quv maqsadlari uchun yetarli.
