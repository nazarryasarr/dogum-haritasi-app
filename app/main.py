from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.birth_chart import router as birth_chart_router

tags_metadata = [
    {
        "name": "Health",
        "description": "Servisin çalışır durumda olup olmadığını kontrol eden uç noktalar.",
    },
    {
        "name": "Birth Chart",
        "description": "Doğum bilgilerine göre gezegen konumları, yükselen burç ve burç analizleri.",
    },
]

app = FastAPI(
    title="Astroloji Doğum Haritası API",
    description="Kullanıcı doğum bilgilerini alarak gezegen konumlarını, yükseleni ve burç analizlerini hesaplayan servis.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    openapi_tags=tags_metadata,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(birth_chart_router)


@app.get(
    "/",
    tags=["Health"],
    summary="Servis durum kontrolü",
    description="API'nin aktif olup olmadığını ve temel durum mesajını döndürür.",
)
def health_check():
    """API sağlık kontrolü endpoint'i."""
    return {
        "status": "online",
        "message": "Astroloji Doğum Haritası API servisi aktif.",
    }
