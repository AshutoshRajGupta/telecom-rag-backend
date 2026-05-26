import re

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document

from langchain_groq import ChatGroq

from app.core.config import settings
from app.rag.prompt import SYSTEM_PROMPT
from app.rag.retriever import retrieve_documents


def format_docs(docs: list[Document]) -> str:

    sections = []

    for doc in docs:

        source = doc.metadata.get("source", "unknown")

        sections.append(
            f"[SOURCE: {source}]\n{doc.page_content}"
        )

    return "\n\n".join(sections)


def clean_response(text: str) -> str:

    cleaned = re.sub(
        r"<think>.*?</think>",
        "",
        text,
        flags=re.DOTALL
    )

    return cleaned.strip()


llm = ChatGroq(
    groq_api_key=settings.GROQ_API_KEY,
    model_name="llama-3.3-70b-versatile",
    temperature=0,
)


prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{question}")
])


def generate_rag_response(question: str):

    docs = retrieve_documents(question)

    context = format_docs(docs)

    formatted_prompt = prompt.format_messages(
        context=context,
        question=question,
    )

    response = llm.invoke(formatted_prompt)

    answer = clean_response(response.content)

    sources = list(
        set(
            [
                doc.metadata.get("source", "unknown")
                for doc in docs
            ]
        )
    )

    return {
        "answer": answer,
        "sources": sources,
    }