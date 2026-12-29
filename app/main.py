from fastapi import FastAPI

from app.api.chat import router as chat_router
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    debug=settings.debug,
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}


app.include_router(
    chat_router,
    prefix="/api/v1",
    tags=["Chat"],
)
