from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

def create_vectorstore(path:str, chunks:list[Document], embedding:OpenAIEmbeddings) -> None:
    vectorstore = FAISS.from_documents(documents=chunks, embedding=embedding)
    vectorstore.save_local(path)

def get_vectorstore(path:str, embeddings:OpenAIEmbeddings):
    vectorstore = FAISS.load_local(
        folder_path=path, 
        embeddings=embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstore