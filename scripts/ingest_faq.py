import pandas as pd

from langchain_core.documents import Document
from langchain_chroma import Chroma

from app.rag.embeddings import embedding_model

CHROMA_DIR = "chroma_store"

CSV_PATH = "data/faq.csv"

def load_faq_documents():

    df = pd.read_csv(CSV_PATH)

    docs = []

    for _, row in df.iterrows():

        content = f"""
Question: {row['question']}

Answer: {row['answer']}
"""

        docs.append(
            Document(
                page_content=content,
                metadata={
                    "source": "faq",
                    "category": row["category"],
                    "faq_id": str(row["id"])
                }
            )
        )

    return docs


def main():

    print("Loading FAQ data...")

    docs = load_faq_documents()

    print(f"Loaded {len(docs)} FAQ documents")

    Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        collection_name="faq",
        persist_directory=CHROMA_DIR,
    )

    print("FAQ ingestion completed")


if __name__ == "__main__":
    main()