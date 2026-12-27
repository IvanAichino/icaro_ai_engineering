from pathlib import Path
from rag.vector_store import create_vectorstore
from rag.embeddings import get_embeddings
from rag.ingestion.chunking import chunk
from rag.ingestion.loaders.pdf import pdf_loader
from utils.dummy_pdf_creator import PDF_PATH
from src.config import load_env

PROJECT_ROOT = Path(__file__).resolve().parent.parent
VECTORSTORE_PATH = PROJECT_ROOT / "storage" / "faiss_index"

def save_vectorstore():
    load_env()
    documents = pdf_loader(str(PDF_PATH))
    chunks = chunk(documents=documents)
    embedding = get_embeddings()
    create_vectorstore(path=str(VECTORSTORE_PATH), chunks=chunks , embedding=embedding)

if __name__ == "__main__":
    save_vectorstore()
    print('Vectorstore created')