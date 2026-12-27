from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader

def pdf_loader(path:str) -> list[Document]:
    documents = PyPDFLoader(path).load()
    return documents