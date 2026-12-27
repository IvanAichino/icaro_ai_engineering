from langchain_openai import OpenAIEmbeddings
from rag.vector_store import get_vectorstore

retriever_options = {"k": 4}

def get_dense_retriever(path:str, embeddings:OpenAIEmbeddings, options:dict = retriever_options):
    vectorstore = get_vectorstore(path, embeddings)
    dense_retriever = vectorstore.as_retriever(search_kwargs=options)
    return dense_retriever