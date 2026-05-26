from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_chroma import Chroma

from app.rag.embeddings import embedding_model

CHROMA_DIR = "chroma_store"

PDF_PATH = "data/telecom_guide.pdf"

def main():

    print("Loading PDF...")

    loader = PyPDFLoader(PDF_PATH)

    pages = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=600,
        chunk_overlap=100,
    )

    chunks = splitter.split_documents(pages)

    for index, chunk in enumerate(chunks):

        chunk.metadata["source"] = "guide"
        chunk.metadata["chunk_index"] = index

    print(f"Generated {len(chunks)} chunks")

    Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        collection_name="guides",
        persist_directory=CHROMA_DIR,
    )

    print("Guide ingestion completed")


if __name__ == "__main__":
    main()