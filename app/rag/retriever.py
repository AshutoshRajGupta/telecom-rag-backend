from langchain_core.runnables import RunnableLambda
from langchain_core.documents import Document

from app.rag.vectorstore import (
    get_faq_store,
    get_tickets_store,
    get_guides_store,
)

faq_retriever = get_faq_store.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.3,
        "k": 3,
    }
)

tickets_retriever = get_tickets_store.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.3,
        "k": 3,
    }
)

guides_retriever = get_guides_store.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.3,
        "k": 3,
    }
)


def retrieve_documents(
    query: str
) -> list[Document]:

    docs = []

    faq_docs = faq_retriever.invoke(query)

    if faq_docs:
        docs.extend(faq_docs)

    ticket_docs = tickets_retriever.invoke(query)

    if ticket_docs:
        docs.extend(ticket_docs)

    guide_docs = guides_retriever.invoke(query)

    if guide_docs:
        docs.extend(guide_docs)

    return docs


retriever = RunnableLambda(
    retrieve_documents
)