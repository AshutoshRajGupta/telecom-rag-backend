# from langchain_chroma import Chroma
# from app.rag.embeddings import embedding_model

# CHROMA_DIR = "chroma_store"

# faq_store = Chroma(
#     collection_name="faq",
#     embedding_function=embedding_model,
#     persist_directory=CHROMA_DIR,
# )

# tickets_store = Chroma(
#     collection_name="tickets",
#     embedding_function=embedding_model,
#     persist_directory=CHROMA_DIR,
# )

# guides_store = Chroma(
#     collection_name="guides",
#     embedding_function=embedding_model,
#     persist_directory=CHROMA_DIR,
# )

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

CHROMA_DIR = "chroma_store"

EMBED_MODEL = (
    "sentence-transformers/all-MiniLM-L6-v2"
)


def get_embeddings():

    return HuggingFaceEmbeddings(
        model_name=EMBED_MODEL
    )


def get_faq_store():

    return Chroma(
        collection_name="faq",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )


def get_tickets_store():

    return Chroma(
        collection_name="tickets",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )


def get_guides_store():

    return Chroma(
        collection_name="guides",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )