from fastapi import APIRouter
from fastapi.responses import StreamingResponse

from app.rag.chain import (
    format_docs,
)

from app.rag.retriever import retrieve_documents
from app.rag.prompt import SYSTEM_PROMPT

from app.core.config import settings

from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq

router = APIRouter()

llm = ChatGroq(
    groq_api_key=settings.GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile",
    temperature=0,
    streaming=True,
)

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{question}")
])

@router.post("/")
async def stream_chat(request: dict):

    question = request["message"]

    docs = retrieve_documents(question)

    context = format_docs(docs)

    formatted_prompt = prompt.format_messages(
        context=context,
        question=question,
    )

    async def generate():

        async for chunk in llm.astream(
        formatted_prompt
    ):

            if chunk.content:

                yield chunk.content

    return StreamingResponse(
        generate(),
        media_type="text/plain",
    )