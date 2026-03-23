import os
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

# Allow origins: defaults to "*" for local development.
# In production set ALLOWED_ORIGINS env var to a comma-separated list of domains,
# e.g. ALLOWED_ORIGINS=https://your-frontend.example.com
_raw_origins = os.getenv("ALLOWED_ORIGINS", "*")
allow_origins: list[str] = (
    ["*"] if _raw_origins == "*" else [o.strip() for o in _raw_origins.split(",")]
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=_raw_origins != "*",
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
