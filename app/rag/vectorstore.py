from langchain_chroma import Chroma
from app.rag.embeddings import embedding_model

CHROMA_DIR = "chroma_store"

faq_store = Chroma(
    collection_name="faq",
    embedding_function=embedding_model,
    persist_directory=CHROMA_DIR,
)

tickets_store = Chroma(
    collection_name="tickets",
    embedding_function=embedding_model,
    persist_directory=CHROMA_DIR,
)

guides_store = Chroma(
    collection_name="guides",
    embedding_function=embedding_model,
    persist_directory=CHROMA_DIR,
)