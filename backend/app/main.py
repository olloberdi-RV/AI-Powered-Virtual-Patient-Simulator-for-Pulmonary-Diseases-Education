from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from .routes import patients, chat, examination, diagnosis

load_dotenv()

app = FastAPI(
    title="O'pka Kasalliklari Virtual Bemor Simulyatori",
    description=(
        "Sun'iy intellekt asosidagi virtual bemor simulyatori — "
        "o'pka kasalliklari bo'yicha tibbiyot ta'limi uchun."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(patients.router)
app.include_router(chat.router)
app.include_router(examination.router)
app.include_router(diagnosis.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
