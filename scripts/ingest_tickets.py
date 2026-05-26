import sqlite3

from langchain_core.documents import Document
from langchain_chroma import Chroma

from app.rag.embeddings import embedding_model

CHROMA_DIR = "chroma_store"

DB_PATH = "data/tickets.db"

def load_ticket_documents():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT * FROM tickets WHERE status='resolved'"
    ).fetchall()

    conn.close()

    docs = []

    for row in rows:

        content = f"""
Issue Type: {row['issue_type']}

Description:
{row['description']}

Resolution:
{row['resolution']}
"""

        docs.append(
            Document(
                page_content=content,
                metadata={
                    "source": "ticket",
                    "ticket_id": row["ticket_id"],
                    "category": row["category"]
                }
            )
        )

    return docs


def main():

    print("Loading tickets...")

    docs = load_ticket_documents()

    print(f"Loaded {len(docs)} tickets")

    Chroma.from_documents(
        documents=docs,
        embedding=embedding_model,
        collection_name="tickets",
        persist_directory=CHROMA_DIR,
    )

    print("Ticket ingestion completed")


if __name__ == "__main__":
    main()