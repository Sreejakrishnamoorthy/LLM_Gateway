from fastapi import FastAPI

from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "Intelligent LLM Gateway "
        "and Evaluation Platform"
    ),
    debug=settings.debug,
)

@app.get("/")
async def root():
    return {
        "service": settings.app_name,
        "version": settings.app_version,
        "status": "running",
    }

@app.get("/health/live")
async def liveness():
    return {
        "status": "alive",
    }