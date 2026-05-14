from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.routers import analysis, dashboard, sources

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="AI-assisted misinformation detection, credibility scoring, and source reliability analysis.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analysis.router, prefix="/api/v1", tags=["Analysis"])
app.include_router(sources.router, prefix="/api/v1", tags=["Sources"])
app.include_router(dashboard.router, prefix="/api/v1", tags=["Dashboard"])


@app.get("/")
async def root():
    return {
        "message": "Real-time Misinformation Detection API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "environment": settings.app_env}
