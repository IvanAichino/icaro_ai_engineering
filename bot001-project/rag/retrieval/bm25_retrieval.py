from langchain_openai import OpenAIEmbeddings
from rag.vector_store import get_vectorstore
from langchain_community.retrievers import BM25Retriever
from rag.ingestion.chunking import chunk
from rag.ingestion.loaders.pdf import pdf_loader
from utils.dummy_pdf_creator import PDF_PATH

bm25_retriever_options = {"k": 4}

def get_bm25_retriever(options:dict = bm25_retriever_options):
    documents = pdf_loader(str(PDF_PATH))
    chunks = chunk(documents=documents)
    bm25_retriever = BM25Retriever.from_documents(chunks)
    bm25_retriever.k = options["k"]

    return bm25_retriever