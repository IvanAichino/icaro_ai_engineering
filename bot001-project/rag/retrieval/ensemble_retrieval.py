from langchain_classic.retrievers import EnsembleRetriever
from rag.retrieval.bm25_retrieval import get_bm25_retriever
from rag.retrieval.dense_retrieval import get_dense_retriever
from utils.local_vectorstore_creation import VECTORSTORE_PATH
from rag.embeddings import get_embeddings
from src.config import load_env

def get_hybrid_retriever():
    load_env()
    embeddings = get_embeddings()

    bm25_retriever = get_bm25_retriever()
    dense_retriever = get_dense_retriever(path=str(VECTORSTORE_PATH), embeddings=embeddings)


    hybrid_retriever = EnsembleRetriever(
        retrievers=[bm25_retriever, dense_retriever],
        weights=[0.4, 0.6],
    )

    return hybrid_retriever