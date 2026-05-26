from fastapi import APIRouter

from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
)

from app.rag.chain import generate_rag_response

router = APIRouter()


@router.post("/", response_model=ChatResponse)
async def chat(request: ChatRequest):

    result = generate_rag_response(
        request.message
    )

    return ChatResponse(
        answer=result["answer"],
        sources=result["sources"],
    )