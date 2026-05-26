from pydantic import BaseModel
from typing import List, Optional


class ChatRequest(BaseModel):
    message: str
    chat_history: Optional[List[dict]] = []


class ChatResponse(BaseModel):
    answer: str
    sources: Optional[List[str]] = []