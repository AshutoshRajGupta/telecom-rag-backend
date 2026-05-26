from fastapi import FastAPI
from app.core.config import settings

from app.api.routes.chat import router as chat_router
from app.api.routes.stream_chat import (
    router as stream_chat_router
)
from app.api.routes.health import router as health_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Telecom AI Assistant API"
    }

app.include_router(
    health_router,
    prefix="/api/health",
    tags=["Health"]
)

app.include_router(
    chat_router,
    prefix="/api/chat",
    tags=["Chat"]
)

app.include_router(
    stream_chat_router,
    prefix="/api/stream-chat",
    tags=["Streaming Chat"]
)