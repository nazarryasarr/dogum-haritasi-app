from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.birth_chart import router as birth_chart_router

app = FastAPI(
    title="Astroloji Doğum Haritası API",
    description="Kullanıcı doğum bilgilerini alarak gezegen konumlarını, yükseleni ve burç analizlerini hesaplayan servis",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(birth_chart_router)


@app.get("/")
def health_check():
    return {
        "status": "online",
        "message": "Astroloji Doğum Haritası API servisi aktif.",
    }
